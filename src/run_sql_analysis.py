import csv
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CLEAN_DIR = BASE_DIR / "data" / "cleaned"
DB_PATH = CLEAN_DIR / "ecommerce.db"
SQL_FILE = BASE_DIR / "sql" / "analysis_queries.sql"


def create_tables(conn: sqlite3.Connection) -> None:
    """SQLite mein 3 relational tables banata hai."""
    conn.executescript(
        """
        DROP TABLE IF EXISTS orders;
        DROP TABLE IF EXISTS customers;
        DROP TABLE IF EXISTS products;

        CREATE TABLE customers (
            customer_id TEXT PRIMARY KEY,
            customer_name TEXT NOT NULL,
            city TEXT NOT NULL
        );

        CREATE TABLE products (
            product_id TEXT PRIMARY KEY,
            product_name TEXT NOT NULL,
            category TEXT NOT NULL,
            unit_price REAL NOT NULL,
            unit_cost REAL NOT NULL
        );

        CREATE TABLE orders (
            order_id TEXT PRIMARY KEY,
            order_date TEXT NOT NULL,
            order_month TEXT NOT NULL,
            customer_id TEXT NOT NULL,
            product_id TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            total_revenue REAL NOT NULL,
            total_cost REAL NOT NULL,
            profit REAL NOT NULL,
            payment_method TEXT NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        );
        """
    )


def load_csv_data(conn: sqlite3.Connection) -> None:
    """Cleaned CSV files ko SQLite tables mein insert karta hai."""
    with open(CLEAN_DIR / "customers_clean.csv", encoding="utf-8") as f:
        customers = [
            (r["customer_id"], r["customer_name"], r["city"])
            for r in csv.DictReader(f)
        ]
    conn.executemany(
        "INSERT INTO customers (customer_id, customer_name, city) VALUES (?, ?, ?)",
        customers,
    )

    with open(CLEAN_DIR / "products_clean.csv", encoding="utf-8") as f:
        products = [
            (
                r["product_id"],
                r["product_name"],
                r["category"],
                float(r["unit_price"]),
                float(r["unit_cost"]),
            )
            for r in csv.DictReader(f)
        ]
    conn.executemany(
        "INSERT INTO products (product_id, product_name, category, unit_price, unit_cost) VALUES (?, ?, ?, ?, ?)",
        products,
    )

    with open(CLEAN_DIR / "orders_clean.csv", encoding="utf-8") as f:
        orders = [
            (
                r["order_id"],
                r["order_date"],
                r["order_month"],
                r["customer_id"],
                r["product_id"],
                int(r["quantity"]),
                float(r["total_revenue"]),
                float(r["total_cost"]),
                float(r["profit"]),
                r["payment_method"],
            )
            for r in csv.DictReader(f)
        ]
    conn.executemany(
        """
        INSERT INTO orders (
            order_id, order_date, order_month, customer_id, product_id,
            quantity, total_revenue, total_cost, profit, payment_method
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        orders,
    )
    conn.commit()
    print(f"Loaded {len(customers)} customers, {len(products)} products, {len(orders)} orders into {DB_PATH}")


def run_queries(conn: sqlite3.Connection) -> None:
    """sql/analysis_queries.sql se queries padh kar run aur print karta hai."""
    sql_text = SQL_FILE.read_text(encoding="utf-8")
    blocks = sql_text.split("-- QUERY:")

    cursor = conn.cursor()
    for block in blocks[1:]:
        lines = block.strip().splitlines()
        title = lines[0].strip()
        query = "\n".join(lines[1:]).strip()

        print(f"\n--- {title} ---")
        cursor.execute(query)
        headers = [desc[0] for desc in cursor.description]
        rows = cursor.fetchall()

        print(" | ".join(headers))
        print("-" * 60)
        for row in rows:
            print(" | ".join(str(val) for val in row))


def main() -> None:
    with sqlite3.connect(DB_PATH) as conn:
        create_tables(conn)
        load_csv_data(conn)
        run_queries(conn)


if __name__ == "__main__":
    main()