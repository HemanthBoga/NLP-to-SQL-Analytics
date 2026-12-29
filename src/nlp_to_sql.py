import re

FORBIDDEN_KEYWORDS = re.compile(
    r"\b(DROP|DELETE|UPDATE|INSERT|ALTER|TRUNCATE|CREATE|REPLACE|ATTACH|DETACH|PRAGMA)\b",
    re.IGNORECASE,
)
ALLOWED_REGIONS = {"north", "south", "east", "west"}


def validate_sql(sql: str) -> str:
    """Ensure the generated SQL is a single, read-only SELECT statement."""
    cleaned = sql.strip().rstrip(";").strip()
    if ";" in cleaned:
        raise ValueError("Multiple SQL statements are not allowed.")
    if not cleaned.upper().startswith("SELECT "):
        raise ValueError("Only SELECT statements are allowed.")
    if FORBIDDEN_KEYWORDS.search(cleaned):
        raise ValueError("Blocked unsafe SQL statement.")
    return cleaned + ";"


def translate_to_sql(question: str) -> str:
    """Translate a plain-English question into a validated SELECT SQL query."""
    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    q = question.strip().lower()

    if "total revenue" in q or "total sales" in q:
        sql = "SELECT ROUND(SUM(quantity * unit_price), 2) AS total_revenue FROM sales"
    elif "average order" in q or "avg order" in q:
        sql = "SELECT ROUND(AVG(quantity * unit_price), 2) AS avg_order_value FROM sales"
    elif "how many orders" in q or "order count" in q or "number of orders" in q:
        sql = "SELECT COUNT(*) AS total_orders FROM sales"
    elif "by region" in q or "per region" in q or "regional" in q:
        sql = (
            "SELECT region, ROUND(SUM(quantity * unit_price), 2) AS revenue "
            "FROM sales GROUP BY region ORDER BY revenue DESC"
        )
    elif "by category" in q or "per category" in q:
        sql = (
            "SELECT category, ROUND(SUM(quantity * unit_price), 2) AS revenue "
            "FROM sales GROUP BY category ORDER BY revenue DESC"
        )
    elif "top" in q and "product" in q:
        match = re.search(r"top\s+(\d+)", q)
        limit = max(1, min(int(match.group(1)), 50)) if match else 5
        sql = (
            "SELECT product, SUM(quantity) AS units_sold, "
            "ROUND(SUM(quantity * unit_price), 2) AS revenue "
            f"FROM sales GROUP BY product ORDER BY revenue DESC LIMIT {limit}"
        )
    elif "customer" in q and any(r in q for r in ALLOWED_REGIONS):
        region = next(r for r in ALLOWED_REGIONS if r in q).capitalize()
        sql = f"SELECT DISTINCT customer, region FROM sales WHERE region = '{region}'"
    else:
        sql = (
            "SELECT id, customer, region, product, quantity, unit_price, "
            "ROUND(quantity * unit_price, 2) AS line_total "
            "FROM sales ORDER BY order_date DESC LIMIT 10"
        )

    return validate_sql(sql)
