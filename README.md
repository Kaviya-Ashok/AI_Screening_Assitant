# AI Candidate Prequalification & Screening Assistant

> Placeholder README — full documentation to be completed in Phase 7.

## Overview

Two Streamlit applications backed by shared business logic:

- **`hr_app/`** — interface for HR to post roles and review screened candidates.
- **`candidate_app/`** — interface for candidates to apply and be prequalified.
- **`services/`** — shared business logic imported by both apps (no duplication).
- **`models/`** — SQLAlchemy models and Pydantic schemas.
- **`tests/`** — test suite.

## Setup

1. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate       # Windows
   # source .venv/bin/activate  # macOS / Linux
   ```

2. Install dependencies:

   ```bash
   pip install -e ".[dev]"
   ```

3. Copy the environment template and fill in your values:

   ```bash
   cp .env.example .env
   ```

## Running

HR app:

```bash
streamlit run hr_app/main.py
```

Candidate app:

```bash
streamlit run candidate_app/main.py
```
