# Multi-Agent Workflow Documentation

This project was developed using a simulated multi-agent AI collaboration workflow to manage system complexity, ensuring different aspects of the software lifecycle were handled by specialized AI personas.

## 1. The Agents & Responsibilities

* **Agent 1: The Product Manager (PM)**
    * *Responsibility:* Translate the assignment prompt into actionable requirements (the PRD).
    * *Output:* Defined the interface constraints (`index(origin, k)` and `search(query)`) and determined what "language-native" meant practically (restricting development to Python's Standard Library).
* **Agent 2: The Systems Architect**
    * *Responsibility:* Design the database schema, concurrency model, and file architecture.
    * *Output:* Proposed using SQLite in Write-Ahead Logging (WAL) mode (`PRAGMA journal_mode=WAL;`) to allow concurrent reads/writes. Demanded a flat, modular file structure (`database.py`, `indexer.py`, `search.py`, `parser.py`, `main.py`) to enforce Separation of Concerns (SoC) and prevent merge conflicts between agents.
* **Agent 3: The Backend Developer**
    * *Responsibility:* Write the core logic.
    * *Output:* Implemented `urllib.request` for fetching, `html.parser` for native DOM traversal, and the `queue.Queue(maxsize=X)` object to implement standard backpressure, dropping new links if the system is overloaded.
* **Agent 4: The DevOps / QA Agent**
    * *Responsibility:* Provide the CLI and deployment recommendations.
    * *Output:* Built the `main.py` interactive loop and authored the `recommendation.md` file regarding future distributed scale.

## 2. Interaction Protocol
1. PM Agent drafted the requirements.
2. Architect Agent reviewed requirements, mandated SQLite WAL mode, and established the 5-file modular layout.
3. Developer Agent generated the individual modules (`parser.py`, `indexer.py`, `search.py`, `database.py`) based on Architect's constraints.
4. QA Agent stitched the modules together in `main.py`, verified standard-library compliance, and ensured the `indexer` runs on daemon threads.