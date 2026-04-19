# Product Requirements Document (PRD): Multi-Agent Search Engine

## 1. Objective
Develop a localized web crawler and search engine capable of indexing pages up to depth `k` from an `origin` URL, while exposing a search function that runs concurrently. The system must natively manage load (backpressure) and use standard language features without heavy external frameworks.

## 2. Core Requirements
- **Index Module:** `index(origin, k)`
  - Recursively fetches URLs up to depth `k`.
  - Ensures a single URL is never visited twice.
  - Implements backpressure via a bounded queue and fixed thread pool.
- **Search Module:** `search(query)`
  - Accepts a string query and returns a list of triples: `(relevant_url, origin_url, depth)`.
  - Can be queried safely while the index module is concurrently writing data.
- **User Interface:** A CLI terminal to orchestrate and monitor `index`, `search`, and system `status`.

## 3. Technical Constraints
- Must be implemented purely with language-native features (e.g., standard library Python: `urllib`, `sqlite3`, `queue`, `threading`).
- Must operate entirely on `localhost`.
- Must persist state to allow resumption (achieved via SQLite tables `pages` and `visited`).
- **Architecture:** Must utilize a modular, multi-file structure to separate database, parsing, crawling, and CLI logic.