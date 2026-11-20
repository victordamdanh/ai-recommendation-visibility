PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS prompt (
    prompt_id TEXT PRIMARY KEY,
    text TEXT NOT NULL UNIQUE,
    "group" TEXT NOT NULL CHECK ("group" IN ('broad', 'use case', 'constraint'))
);

CREATE TABLE IF NOT EXISTS product (
    product_id TEXT PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    company TEXT NOT NULL,
    price_model TEXT,
    founded_year INTEGER
);

CREATE TABLE IF NOT EXISTS run (
    run_id INTEGER PRIMARY KEY,
    prompt_id TEXT NOT NULL REFERENCES prompt(prompt_id),
    provider TEXT NOT NULL CHECK (provider IN ('ChatGPT', 'Claude', 'Gemini', 'Perplexity')),
    model_id TEXT NOT NULL,
    mode TEXT NOT NULL CHECK (mode IN ('memory', 'search')),
    repeat INTEGER NOT NULL,
    timestamp TEXT NOT NULL,
    raw_answer TEXT NOT NULL CHECK (length(trim(raw_answer)) > 0),
    cost REAL NOT NULL CHECK (cost >= 0),
    UNIQUE (prompt_id, provider, mode, repeat),
    CHECK ((mode = 'memory' AND provider = 'Gemini' AND repeat BETWEEN 1 AND 3)
        OR (mode = 'search' AND repeat BETWEEN 1 AND 2))
);

CREATE TABLE IF NOT EXISTS mention (
    run_id INTEGER NOT NULL REFERENCES run(run_id) ON DELETE CASCADE,
    product_id TEXT REFERENCES product(product_id),
    name_as_written TEXT NOT NULL,
    position INTEGER NOT NULL CHECK (position > 0),
    PRIMARY KEY (run_id, position)
);

CREATE TABLE IF NOT EXISTS citation (
    run_id INTEGER NOT NULL REFERENCES run(run_id) ON DELETE CASCADE,
    url TEXT NOT NULL,
    domain TEXT NOT NULL,
    position INTEGER NOT NULL CHECK (position > 0),
    PRIMARY KEY (run_id, position)
);

CREATE TABLE IF NOT EXISTS signal (
    product_id TEXT PRIMARY KEY REFERENCES product(product_id),
    has_wikipedia_page INTEGER CHECK (has_wikipedia_page IN (0, 1)),
    review_site_listings INTEGER CHECK (review_site_listings >= 0),
    reddit_mention_count INTEGER CHECK (reddit_mention_count >= 0),
    has_comparison_pages INTEGER CHECK (has_comparison_pages IN (0, 1)),
    docs_page_count INTEGER CHECK (docs_page_count >= 0),
    pricing_on_site INTEGER CHECK (pricing_on_site IN (0, 1))
);
