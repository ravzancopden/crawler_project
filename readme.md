# Local Search Engine

A purely native Python web crawler and search engine. This project relies entirely on the Python Standard Library and features a modular, separation-of-concerns architecture.

## Features
- **Concurrent Execution:** Run indexing and searching simultaneously via SQLite WAL mode.
- **Language Native:** No external pip dependencies required.
- **Backpressure:** Utilizes bounded queues to prevent out-of-memory errors on massive domains.
- **Resume Capability:** SQLite tracks visited URLs, meaning you can stop the CLI and restart it later without re-crawling identical URLs.

## Project Structure
- `main.py`: The CLI and orchestrator.
- `indexer.py`: Handles multi-threaded crawling and queue management.
- `search.py`: Handles read-only database queries.
- `parser.py`: HTML extraction using `html.parser`.
- `database.py`: SQLite connection and schema definitions.

## How to Run
1. Ensure you have Python 3.8+ installed.
2. Run the command: `python main.py`
3. Use the interactive terminal:
   - `index http://books.toscrape.com 2` (Starts indexing in the background)
   - `status` (Check how many pages are processed)
   - `search books` (Search the indexed content)
   - `exit`