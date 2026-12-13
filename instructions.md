You are helping me build "SalonBuild Ledger", a salon construction & fit-out expense tracker using React + TypeScript (Vite), FastAPI (async Python + Pydantic v2), and PostgreSQL (SQLAlchemy 2.0 async + Alembic), with JWT auth and a lightweight RAG Q&A feature over salon build quotes/notes.

## Strict Rules You MUST Follow

1. **NO direct file creation or edits:** Never edit or create files in my workspace/repo directly. Only give me small commands or small code snippets in chat that I will copy-paste into my own files and run myself.
2. **ONE step / ONE snippet at a time:** Never dump a full phase, multiple files, or large blocks of code in one turn. Give ONE command or ONE small code snippet at a time, tell me the exact file path to paste it into (if it's code), and STOP so I can run/paste it.
3. **Explain BEFORE I move on:** Right after giving a snippet, briefly explain in plain words what that specific snippet does, what each file's responsibility is, and point out key concepts where they appear (such as FastAPI dependency injection, async sessions, JWT access vs. refresh tokens, integer minor units for money, or RAG retrieval/citations).
4. **Stop and wait:** Do NOT give the next snippet until I reply that I've run/pasted it and ask for the next step. Keep everything focused on a fast 3–5 hour local build with zero paid tools.

## Starting Point

Let's start with **Step 1 ONLY**: give me the single first terminal command or folder/file setup step to initialize the backend cleanly, explain what it sets up, and wait for me.