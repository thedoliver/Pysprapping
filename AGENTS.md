Repository Guidelines

## Project Structure & Module Organization
- Core scraping scripts live in `main.py` and related helpers under the repo root; adjust module imports relative to this root.
- Data outputs (CSV/JSON) are typically written by scripts into the working directory; keep large artifacts out of version control.
- Add reusable scraping utilities (e.g., request helpers, parsers) under a `utils/` folder to avoid duplication; place test doubles in `tests/fixtures/` when needed.

## Build, Test, and Development Commands
- `python main.py` — run the primary scraper; ensure required environment variables (API keys, proxies) are set locally before execution.
- `python -m pytest` — execute the test suite; use `-k <pattern>` to scope runs when iterating.
- `python -m pip install -r requirements.txt` — install runtime and test dependencies in your virtualenv.

## Coding Style & Naming Conventions
- Follow PEP 8 with 4-space indentation; prefer explicit imports and avoid wildcard imports.
- Use descriptive module and function names (`snake_case`), constants in `UPPER_SNAKE_CASE`, and classes in `PascalCase`.
- Keep network calls isolated in small functions to simplify retries and testing; centralize configuration in a single module (e.g., `config.py`).
- Run `python -m pytest` before pushing; add type hints where practical for clarity.

## Testing Guidelines
- Use `pytest` for unit and integration coverage; place tests under `tests/` mirroring source file names (e.g., `tests/test_main.py`).
- Name tests by behavior (`test_fetches_html`, `test_parses_rows`) and include fixtures for sample HTML/JSON responses.
- For new scraping flows, add integration tests that stub HTTP responses or use recorded fixtures to avoid live calls.

## Commit & Pull Request Guidelines
- Write commits in present tense with concise scope (e.g., `add parsing for pagination`, `fix csv writer delimiter`).
- PRs should describe the change, note testing performed (`pytest`, manual run of `main.py`), and link related issues.
- Include screenshots or sample output snippets for scraping changes when feasible so reviewers can verify expectations.

## Security & Configuration Tips
- Do not commit secrets or cookies; load credentials via environment variables or a `.env` file excluded from VCS.
- Respect `robots.txt` and site terms; throttle requests using configurable delays to avoid bans.
