import argparse
import csv
import json
import os
import re
import socket
import sqlite3
import ssl
from collections import Counter
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
PROMPT_GROUPS = {"broad": 6, "use case": 8, "constraint": 6}


def read_csv(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def initialize(db):
    prompts = read_csv("prompts.csv")
    products = read_csv("products.csv")
    if Counter(row["group"] for row in prompts) != PROMPT_GROUPS or len(products) != 20:
        raise ValueError("Expected 6 broad, 8 use-case and 6 constraint prompts, plus 20 products.")
    db.executescript((ROOT / "schema.sql").read_text(encoding="utf-8"))
    with db:
        db.execute("BEGIN IMMEDIATE")
        existing_prompts = db.execute('SELECT prompt_id, text, "group" FROM prompt ORDER BY prompt_id').fetchall()
        existing_products = db.execute("SELECT product_id, name, company FROM product ORDER BY product_id").fetchall()
        new_prompts = sorted((row["prompt_id"], row["text"], row["group"]) for row in prompts)
        new_products = sorted((row["product_id"], row["name"], row["company"]) for row in products)
        if db.execute("SELECT EXISTS (SELECT 1 FROM run)").fetchone()[0]:
            if (existing_prompts, existing_products) != (new_prompts, new_products):
                raise ValueError("Collection has started. Use a separate database for revised prompts or products.")
            return
        db.execute("DELETE FROM prompt WHERE prompt_id NOT IN (SELECT value FROM json_each(?))",
                   (json.dumps([row["prompt_id"] for row in prompts]),))
        db.execute("DELETE FROM product WHERE product_id NOT IN (SELECT value FROM json_each(?))",
                   (json.dumps([row["product_id"] for row in products]),))
        db.executemany(
            'INSERT INTO prompt VALUES (?, ?, ?) ON CONFLICT(prompt_id) '
            'DO UPDATE SET text=excluded.text, "group"=excluded."group"',
            new_prompts,
        )
        db.executemany(
            "INSERT INTO product (product_id, name, company) VALUES (?, ?, ?) "
            "ON CONFLICT(product_id) DO UPDATE SET name=excluded.name, company=excluded.company",
            new_products,
        )


def read_api_key():
    key = os.getenv("GEMINI_API_KEY", "").strip()
    env_path = ROOT / ".env"
    if not key and env_path.is_file():
        for line in env_path.read_text(encoding="utf-8").splitlines():
            name, _, value = line.partition("=")
            if name.strip() == "GEMINI_API_KEY":
                key = value.strip().strip("'\042")
                break
    if not key:
        raise ValueError("Set GEMINI_API_KEY in your local .env file.")
    return key


def generate_answer(prompt, model, key):
    payload = {"contents": [{"role": "user", "parts": [{"text": prompt}]}]}
    request = Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "x-goog-api-key": key},
    )
    try:
        with urlopen(request, timeout=90) as response:
            result = json.load(response)
    except HTTPError as error:
        if error.code == 429:
            raise ValueError("Gemini returned HTTP 429. Re-run after your free quota resets.") from None
        raise ValueError(f"Gemini returned HTTP {error.code}. Check your key and selected model.") from None
    except (URLError, TimeoutError) as error:
        reason = error.reason if isinstance(error, URLError) else error
        if isinstance(reason, socket.gaierror):
            raise ValueError("DNS lookup failed for generativelanguage.googleapis.com. "
                             "Retry when the API hostname resolves.") from None
        if isinstance(reason, ssl.SSLCertVerificationError):
            raise ValueError("Python could not verify the Gemini API TLS certificate. "
                             "Check Python's certificate configuration.") from None
        if isinstance(reason, TimeoutError):
            raise ValueError("The Gemini API request timed out. Re-run to resume.") from None
        raise ValueError("Could not reach the Gemini API over HTTPS. Re-run to resume.") from None

    candidates = result.get("candidates", [])
    candidate = candidates[0] if candidates else {}
    if candidate.get("finishReason") != "STOP":
        raise ValueError("Gemini did not finish the answer. This attempt was not counted.")
    if candidate.get("groundingMetadata"):
        raise ValueError("Gemini returned grounding metadata. This attempt was not counted.")
    parts = candidate.get("content", {}).get("parts", [])
    answer = "".join(part.get("text", "") for part in parts if not part.get("thought"))
    if not answer.strip():
        raise ValueError("Gemini returned no answer text. This attempt was not counted.")
    return answer, result.get("modelVersion") or model


def collect_memory(db, model, limit):
    key = read_api_key()
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]*", model):
        raise ValueError("Supply a Gemini model ID without the models/ prefix.")
    with db:
        db.execute("BEGIN IMMEDIATE")
        db.execute("CREATE TABLE IF NOT EXISTS memory_settings (id INTEGER PRIMARY KEY CHECK (id = 1), requested_model TEXT NOT NULL)")
        db.execute("INSERT OR IGNORE INTO memory_settings VALUES (1, ?)", (model,))
        if db.execute("SELECT requested_model FROM memory_settings WHERE id = 1").fetchone()[0] != model:
            raise ValueError("Resume with the same requested Gemini model ID.")

    pending = db.execute(
        "WITH repeats(repeat) AS (VALUES (1), (2), (3)) "
        "SELECT p.prompt_id, p.text, repeats.repeat FROM prompt p CROSS JOIN repeats "
        "WHERE NOT EXISTS (SELECT 1 FROM run r WHERE r.prompt_id = p.prompt_id "
        "AND r.provider = 'Gemini' AND r.mode = 'memory' AND r.repeat = repeats.repeat) "
        "ORDER BY repeats.repeat, p.prompt_id LIMIT ?",
        (limit,),
    ).fetchall()
    for prompt_id, prompt, repeat in pending:
        with db:
            db.execute("BEGIN IMMEDIATE")
            if db.execute(
                "SELECT 1 FROM run WHERE prompt_id = ? AND provider = 'Gemini' AND mode = 'memory' AND repeat = ?",
                (prompt_id, repeat),
            ).fetchone():
                continue
            answer, actual_model = generate_answer(prompt, model, key)
            db.execute(
                "INSERT INTO run (prompt_id, provider, model_id, mode, repeat, timestamp, raw_answer, cost) "
                "VALUES (?, 'Gemini', ?, 'memory', ?, ?, ?, 0)",
                (prompt_id, actual_model, repeat, datetime.now(timezone.utc).isoformat(), answer),
            )
        print(f"Saved {prompt_id} repeat {repeat} ({actual_model})", flush=True)


def main():
    parser = argparse.ArgumentParser(description="Initialize the study or collect Gemini memory answers.")
    parser.add_argument("--db", type=Path, default=ROOT / "study.sqlite3")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("init")
    memory = commands.add_parser("memory")
    memory.add_argument("--model", required=True)
    memory.add_argument("--limit", type=int, choices=range(1, 61), metavar="1–60", default=60)
    memory.add_argument("--free-tier", action="store_true", required=True,
                        help="Confirm the API project and selected model use the free tier.")
    args = parser.parse_args()
    try:
        with closing(sqlite3.connect(args.db, timeout=100)) as db:
            db.execute("PRAGMA foreign_keys = ON")
            initialize(db)
            if args.command == "memory":
                collect_memory(db, args.model, args.limit)
                print("Gemini memory answers saved:",
                      db.execute("SELECT count(*) FROM run WHERE mode = 'memory'").fetchone()[0],
                      "/ 60")
            else:
                print("SQLite ready: 20 prompts and 20 products.")
    except (ValueError, OSError, sqlite3.Error) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
