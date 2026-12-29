# NLP-to-SQL Analytics

A Python-based Natural Language to SQL analytics project that translates plain-English business questions into safe, read-only SQL queries and runs them against a sample SQLite sales database.

## Features
- Translates natural language questions (revenue, top products, regional sales, customer counts, averages) into SQL `SELECT` queries.
- Uses a self-contained SQLite database seeded with realistic sample sales data—no external server required.
- Includes a safety guard that blocks non-`SELECT` statements (`DROP`, `DELETE`, `UPDATE`, `INSERT`, `ALTER`).
- Prints both the generated SQL query and the formatted query results.

## Tech Stack
- **Python 3.9+**
- **SQLite3** (built into Python standard library)
- **Regex / Rule-based NLP parser**

## Project Structure
- `data/seed_db.py` — Creates and seeds the sample SQLite database
- `src/nlp_to_sql.py` — Translates natural language prompts into SQL
- `src/app.py` — Interactive CLI runner
- `requirements.txt`

## Quick Start
1. Clone the repository and enter the directory.
2. Run `python data/seed_db.py` to create and seed the sample database.
3. Run `python src/app.py` to start the interactive CLI.
