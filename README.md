# NLP-to-SQL Analytics

A Python-based Natural Language to SQL analytics project that translates plain-English business questions into safe, read-only SQL queries and runs them against a sample SQLite sales database.

> **Note:** The current implementation uses a **rule-based NLP parser** (keyword and regex pattern matching), not an LLM.

## Features
- Translates natural language questions (revenue, top products, regional sales, customer counts, averages) into SQL `SELECT` queries using a deterministic rule-based NLP parser.
- Uses a self-contained SQLite database seeded with realistic sample sales data—no external server required.
- Includes strict SQL validation that allows only single `SELECT` statements, blocks semicolons inside queries, and blocks forbidden keywords (`DROP`, `DELETE`, `UPDATE`, `INSERT`, `ALTER`, `TRUNCATE`, `CREATE`, `REPLACE`, `ATTACH`, `DETACH`, `PRAGMA`).
- Prints both the generated SQL query and the formatted query results.

## Tech Stack
- **Python 3.9+**
- **SQLite3** (built into Python standard library)
- **Regex / Rule-based NLP parser** (no LLM)

## Project Structure
- `data/seed_db.py` - Creates and seeds the sample SQLite database
- `src/nlp_to_sql.py` - Translates natural language prompts into validated SQL
- `src/app.py` - Interactive CLI runner
- `tests/test_nlp_to_sql.py` - Unit tests for SQL translation and validation
- `requirements.txt`

## Quick Start
1. Clone the repository and enter the directory.
2. Run `python data/seed_db.py` to create and seed the sample database.
3. Run `python src/app.py` to start the interactive CLI.

## Running Tests
Run the unit test suite with:
```bash
python -m unittest discover -s tests
```
