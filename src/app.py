import os
import sqlite3
from nlp_to_sql import translate_to_sql

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "sales.db")


def run_query(sql: str) -> None:
    if not os.path.exists(DB_PATH):
        print("Database not found. Run `python data/seed_db.py` first.")
        return

    with sqlite3.connect(DB_PATH) as conn:
        cur = conn.cursor()
        cur.execute(sql)
        rows = cur.fetchall()
        headers = [desc[0] for desc in cur.description]

    print("\n" + " | ".join(headers))
    print("-" * (len(" | ".join(headers)) + 4))
    for row in rows:
        print(" | ".join(str(val) for val in row))


def main() -> None:
    print("=== NLP-to-SQL Analytics ===")
    print("Type a question (or 'exit' to quit).")
    while True:
        question = input("\nAsk> ").strip()
        if question.lower() in {"exit", "quit"}:
            break
        if not question:
            continue
        try:
            sql = translate_to_sql(question)
            print(f"\nGenerated SQL:\n  {sql}")
            run_query(sql)
        except Exception as exc:
            print(f"Error: {exc}")


if __name__ == "__main__":
    main()
