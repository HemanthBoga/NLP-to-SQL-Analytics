import re

FORBIDDEN_KEYWORDS = re.compile(
    r"\b(DROP|DELETE|UPDATE|INSERT|ALTER|TRUNCATE|CREATE|REPLACE)\b",
    re.IGNORECASE,
)


def translate_to_sql(question: str) -> str:
    """Translate a natural language question into a safe SELECT SQL query."""
    q = question.strip().lower()

    if "total revenue" in q or "total sales" in q:
        sql = "SELECT ROUND(SUM(quantity * unit_price), 2) AS total_revenue FROM sales;"
    elif "average order" in q or "avg order" in q:
        sql = "SELECT ROUND(AVG(quantity * unit_price), 2) AS avg_order_value FROM sales;"
    elif "how many orders" in q or "order count" in q or "number of orders" in q:
        sql = "SELECT COUNT(*) AS total_orders FROM sales;"
    elif "by region" in q or "per region" in q or "regional" in q:
        sql = (
            "SELECT region, ROUND(SUM(quantity * unit_price), 2) AS revenue "
            "FROM sales GROUP BY region ORDER BY revenue DESC;"
        )
    elif "by category" in q or "per category" in q:
        sql = (
            "SELECT category, ROUND(SUM(quantity * unit_price), 2) AS revenue "
            "FROM sales GROUP BY category ORDER BY revenue DESC;"
        )
    elif "top" in q and "product" in q:
        match = re.search(r"top\s+(\d+)", q)
        limit = int(match.group(1)) if match else 5
        sql = (
            "SELECT product, SUM(quantity) AS units_sold, "
            "ROUND(SUM(quantity * unit_price), 2) AS revenue "
            f"FROM sales GROUP BY product ORDER BY revenue DESC LIMIT {limit};"
        )
    elif "customer" in q and any(r in q for r in ("north", "south", "east", "west")):
        region = next(r for r in ("north", "south", "east", "west") if r in q).capitalize()
        sql = f"SELECT DISTINCT customer, region FROM sales WHERE region = '{region}';"
    else:
        sql = (
            "SELECT id, customer, region, product, quantity, unit_price, "
            "ROUND(quantity * unit_price, 2) AS line_total "
            "FROM sales ORDER BY order_date DESC LIMIT 10;"
        )

    if FORBIDDEN_KEYWORDS.search(sql) or not sql.upper().startswith("SELECT"):
        raise ValueError("Blocked unsafe SQL statement.")

    return sql
