# AI Recommendation Visibility Study

## Status (November 30, 2026)

Pilot complete: 5 prompts × 3 runs on Gemini, ChatGPT and Claude (45 answers). The answers named 12 distinct document tools. Only 4 of them (Adobe Acrobat, PDF-XChange Editor, PDFgear and Apple Preview) appeared across all three assistants, and the top recommendation for the same prompt sometimes changed between runs. A sample of the answers is in this repo; the full set will be added when collection finishes.

## About the study

This study compares how AI assistants recommend document and PDF tools when they answer from model memory and when they use live web search. The study design has 20 prompts and 20 products, stored in the SQLite database and the approved CSV files.

## Approved study inputs

- The approved inputs are in `prompts.csv` and `products.csv`. The study uses 6 broad, 8 use-case, and 6 constraint questions.
- B02 intentionally names Adobe Acrobat to test what alternatives are recommended. When coding that answer later, a reference to Acrobat as the tool being replaced does not count as a recommendation. PDF24 is one draft product family covering PDF24 Creator and PDF24 Tools. Product pricing and founding-year fields are left open for verification from public sources.
- After the first answer is saved, the initializer requires the original prompt text and product list. A changed study design needs a separate database, selected with `python3 study.py --db new.sqlite3 init`.

## Collect the 60 Gemini memory-mode answers

1. Create a Gemini API key in [Google AI Studio](https://aistudio.google.com/apikey) for a free-tier project. Check the project's model access and quota in AI Studio, and select one model for all 60 answers. Google publishes [model pricing](https://ai.google.dev/gemini-api/docs/pricing).
2. Copy `.env.example` to `.env` and set `GEMINI_API_KEY` in that file. Keep the key local. Git ignores `.env`.
3. From this folder, run `env -u GEMINI_API_KEY python3 study.py memory --model gemini-4-hydrogen --free-tier` to use the local `.env` and the selected model. To cap a batch, add `--limit 10`. After a quota error, run the same command when quota returns. Completed prompt-repeat pairs are skipped and each answer is saved as soon as it arrives.

The collector uses Python's standard library and sends each prompt as a standalone Gemini API request with no search tools configured. It saves the full answer, returned model version when available, and UTC timestamp. The `--free-tier` flag asks you to confirm that the API project and model are free-tier. Check that in AI Studio before running.

The collector retries transient HTTP errors such as 503 up to eight total attempts for the same prompt and model. If Gemini remains unavailable, run the same command later to resume. Use `--delay` to change the pause between saved answers from its 30-second default.

To check connectivity without a key or a study prompt, run:

```bash
curl -sS --max-time 10 -o /dev/null -w 'HTTP %{http_code}\n' https://generativelanguage.googleapis.com/v1beta/models
```

A server response such as HTTP 401 or 403 confirms that DNS and HTTPS are working for this check. A “Could not resolve host” error means the environment running the command could not resolve the API hostname.

## View saved answers

Open `Study_Results.md` next to `study.sqlite3`. The collector refreshes it when a run starts and after each answer is saved. It includes the full answer with its prompt, model, repeat, and timestamp. To refresh the file between runs without contacting Gemini, run `python3 study.py init`. Use `python3 study.py export` to print the same view.

## Next collection phase

The [live-search pilot records](Live_Search_Pilot.md) contain the five in-chat ChatGPT answers and Claude tries 1–5 with their collection notes.

Collect live-search answers manually in fresh chats on ChatGPT, Claude, Gemini, and Perplexity. Use identical prompt text and the two repeats defined by the plan. Capture the full answer, cited links, displayed model, timestamp, and relevant search and personalization settings.

The memory-mode comparison uses only Gemini API. Treat the pooled search-minus-memory gap as a comparison between the study's two samples. A Gemini app versus Gemini API breakdown provides a narrower comparison, and any model or interface differences still matter when interpreting it.

## Decision log and checkpoints

See [DECISIONS.md](DECISIONS.md) for the dated assumptions and review checkpoints. Victor approved the two lists on November 30, 2026. Keep the approved CSV files fixed.
