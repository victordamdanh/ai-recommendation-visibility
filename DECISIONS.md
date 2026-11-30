# Study decisions

## November 19, 2026

### Workflow approved by Victor

- Victor approves the prompts, product list, and mention rules. Once approved, those remain fixed.
- Victor collects all live-search answers by hand. Study support receives pasted answers and preserves each full original text. Study support never opens, controls, or automates the four assistant apps.
- Only the free Gemini API tier may be used for memory-mode collection. Each request starts with one prompt and has search disabled. API keys live in a local `.env` excluded from Git.
- Pause now for approval of the draft prompts and products. Pause again after extracting the first 20 answers for Victor's hand check. Pause after producing metrics and charts so Victor can review them before any write-up.
- Ask Victor when a decision or instruction is unclear. Record decisions and assumptions here with the date, and commit each completed step locally. Publishing and pushing to a public repository require Victor's explicit approval.

### Draft choices awaiting approval

- The proposed category is document and PDF tools, with a PDF-centered prompt set. The plan calls for 6 broad, 8 use-case, and 6 constraint prompts. The proposed product list covers desktop editors, web tools, and built-in or open-source options. Names outside the approved list can still be captured.
- B02 explicitly names Adobe Acrobat to ask about alternatives. Under a proposed mention rule, a reference to the tool being replaced would count only if the answer also recommends it. Mention rules are pending Victor's approval.
- PDF24 is one proposed product family covering PDF24 Creator and PDF24 Tools. Product names and publisher labels are draft values. Pricing models and founding years are left blank pending verification.
- The planned memory batch runs each of the 20 prompts three times. The local collector orders requests by repeat and then prompt ID, uses one requested model ID for the batch, records the version returned where available, and stores timestamps in UTC. It stores cost as zero when operated on the free tier. Model selection and access are pending.
- The memory and live-search samples differ in provider coverage and interface. For analysis review, the draft README proposes reporting the pooled comparison and a Gemini-only comparison. Any differences in model or interface are relevant to interpretation.
- A separate SQLite database was used to simulate 60 successful answers and check that resuming skips saved answers. The study database contains zero collected answers.

### Pending decisions

- Victor's approval or edits for the exact 20 prompts and exact 20 products.
- Approval of the mention rules before live-answer extraction. Candidate cases to resolve include repeated names, parent brands, incidental mentions, ties, and tools outside the fixed list.

## November 30, 2026

- Victor approved the 20 prompts and the 20 products as drafted in commit `62deee6`. This includes B02 asking for Adobe Acrobat alternatives and grouping PDF24 Creator and PDF24 Tools as PDF24. Keep the approved CSV content fixed for this study.
- The approval applies to both lists. The mention rules are still awaiting separate approval.
- The Gemini collector is ready, pending a local API key and the model ID for a verified free-tier Gemini API project. No API requests were made.

- Victor supplied Google Cloud project number `867700228869` for Gemini. The collector can load a credential from the Git-ignored local `.env`. Local loading verifies the file format only. The project's billing tier and Gemini model ID are pending confirmation. No API requests were made.
- Victor confirmed that the Gemini project is on the Free Tier and initially selected `gemini-3.8-flash`. He then approved switching to `gemini-4-hydrogen` if available for free. Google lists both models' standard text input and output as free on the Free Tier ([pricing](https://ai.google.dev/gemini-api/docs/pricing#gemini-4-hydrogen)). The switch was recorded before any answers were saved.
- Both collection attempts stopped at an API connection error. A separate unauthenticated connection check failed to resolve the Gemini API hostname from the workspace. Zero answers are saved. Resume with `python3 study.py memory --model gemini-4-hydrogen --free-tier` when the API endpoint is reachable.
- A follow-up connectivity check on November 30, 2026 confirmed that both Python and curl could not resolve the Gemini API hostname from the workspace. The collector now distinguishes DNS failures, TLS verification errors, timeouts, and other HTTPS connection failures without exposing request details. Retesting the Gemini 4 Hydrogen command returned the DNS-specific message and left the answer count at zero. DNS behavior outside the workspace has not been verified.
- Victor reported HTTP 503 after resolving the connection problem in his environment. Kept the existing eight-attempt retry limit and 4.5-second collection delay, added jitter to transient HTTP retries, and kept the approved model fixed. Simulated tests covered recovery from HTTP 503 and retry exhaustion. The workspace still could not resolve the API hostname, so a live 503 could not be reproduced here.
- Added a read-only Markdown export on November 30, 2026. It shows collection progress and the original saved answer text with its prompt and run metadata. The export does not extract or score mentions.
- Made the Markdown results refresh automatically on initialization and after each committed answer on November 30, 2026. SQLite remains the source of truth. The Markdown file is replaced atomically after each refresh. The current collector's 30-second default delay and retry settings were retained.
- For Victor's preview of the first five answers, counted a named tool at most once per answer. These were five different prompts in the first repeat of memory mode. The preview does not set formal mention rules or write extracted records.
- At Victor's request on November 30, 2026, ran an in-chat live-search pilot on B01–B05 using the exact approved prompt text for each query. Each short answer lists three picks. Compared the first pick with the first recommended product in the corresponding Gemini memory answer. The pilot shares this conversation's context and uses a different assistant and answer length, so it cannot isolate the effect of search. It is separate from the hand-collected study runs and does not set formal mention rules.
- Victor requested adding the ChatGPT and Claude pilot material on November 30, 2026, with five tries only. Recorded the five ChatGPT prompt responses and Claude tries 1–5 in `Live_Search_Pilot.md`. Claude tries 1–4 have unconfirmed search status, and try 5 has only first picks in the supplied recap. The formal SQLite run and citation tables were left untouched.
- On November 30, 2026, Victor approved creating a GitHub repository and adding the project. The repository was created as private. The initial upload includes the five saved Gemini memory answers and the ChatGPT and Claude pilot notes. The local credential file and generated Markdown results remain ignored by Git.
