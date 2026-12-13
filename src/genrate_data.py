import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

# Same random data har baar generate karne ke liye seed set kiya
random.seed(42)

# Project ka main folder automatically find karna
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_FILE = BASE_DIR / "data" / "raw" / "raw_sales.csv"

PRODUCTS = [
    ("P101", "Wireless Mouse", "Electronics", 799, 450),
    ("P102", "Mechanical Keyboard", "Electronics", 2499, 1400),
    ("P103", "USB-C Hub", "Accessories", 1299, 650),
    ("P104", "Laptop Stand", "Accessories", 999, 400),
    ("P105", "Noise Cancelling Headphones", "Audio", 4999, 2800),
    ("P106", "Bluetooth Speaker", "Audio", 1999, 1050),
    ("P107", "Webcam HD", "Electronics", 2199, 1200),
    ("P108", "Desk Mat", "Accessories", 599, 220),
]

CUSTOMERS = [
    ("C001", "Aarav Sharma", "Mumbai"),
    ("C002", "Priya Verma", "Delhi"),
    ("C003", "Rohan Patel", "Ahmedabad"),
    ("C004", "Sneha Iyer", "Bengaluru"),
    ("C005", "Kabir Khan", "Hyderabad"),
    ("C006", "Ananya Gupta", "Pune"),
    ("C007", "Vikram Singh", "Jaipur"),
    ("C008", "Neha Joshi", "Chennai"),
    ("C009", "Arjun Nair", "Kochi"),
    ("C010", "Meera Das", "Kolkata"),
]

PAYMENT_METHODS = ["UPI", "Credit Card", "Debit Card", "Cash on Delivery"]
DATE_FORMATS = ["%Y-%m-%d", "%d-%m-%Y", "%Y/%m/%d"]


def make_messy_text(text: str) -> str:
    """Kabhi lowercase, uppercase ya extra spaces add karta hai."""
    choice = random.choice(["clean", "lower", "upper", "spaces"])
    if choice == "lower":
        return text.lower()
    if choice == "upper":
        return text.upper()
    if choice == "spaces":
        return f"  {text}  "
    return text


def generate_raw_sales(num_rows: int = 500) -> None:
    RAW_FILE.parent.mkdir(parents=True, exist_ok=True)
    start_date = datetime(2025, 1, 1)
    rows = []

    for i in range(1, num_rows + 1):
        order_id = f"ORD-{1000 + i}"
        cust_id, cust_name, city = random.choice(CUSTOMERS)
        prod_id, prod_name, category, price, cost = random.choice(PRODUCTS)
        qty = random.randint(1, 5)
        payment = random.choice(PAYMENT_METHODS)

        # 2025 ke andar random date aur alag-alag date format
        order_date = start_date + timedelta(days=random.randint(0, 364))
        date_str = order_date.strftime(random.choice(DATE_FORMATS))

        # Realistic galti/messy data inject karna
        if random.random() < 0.04:
            city = ""  # missing city
        else:
            city = make_messy_text(city)

        if random.random() < 0.03:
            cust_name = ""  # missing customer name

        if random.random() < 0.03:
            qty = random.choice([0, -1])  # invalid quantity

        category = make_messy_text(category)

        row = [
            order_id, date_str, cust_id, cust_name, city,
            prod_id, prod_name, category, qty, price, cost, payment
        ]
        rows.append(row)

        # ~3% duplicate rows add karna
        if random.random() < 0.03:
            rows.append(row.copy())

    with open(RAW_FILE, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "order_id", "order_date", "customer_id", "customer_name", "city",
            "product_id", "product_name", "category", "quantity",
            "unit_price", "unit_cost", "payment_method"
        ])
        writer.writerows(rows)

    print(f"Generated {len(rows)} raw rows at: {RAW_FILE}")


if __name__ == "__main__":
    generate_raw_sales(500)