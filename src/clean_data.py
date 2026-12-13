import csv
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_FILE = BASE_DIR / "data" / "raw" / "raw_sales.csv"
CLEAN_DIR = BASE_DIR / "data" / "cleaned"

DATE_FORMATS = ["%Y-%m-%d", "%d-%m-%Y", "%Y/%m/%d"]


def parse_date(date_str: str) -> str:
    """Alag-alag date formats ko standard YYYY-MM-DD mein convert karta hai."""
    date_str = date_str.strip()
    for fmt in DATE_FORMATS:
        try:
            dt = datetime.strptime(date_str, fmt)
            return dt.strftime("%Y-%m-%d")
        except ValueError:
            continue
    return ""


def clean_text(text: str) -> str:
    """Extra spaces hatata hai aur proper Title Case banata hai."""
    return text.strip().title()


def save_csv(filename: str, fieldnames: list[str], data: list[dict]) -> None:
    """Clean data ko CSV file mein save karta hai."""
    out_path = CLEAN_DIR / filename
    with open(out_path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)


def clean_sales_data() -> None:
    CLEAN_DIR.mkdir(parents=True, exist_ok=True)

    with open(RAW_FILE, mode="r", encoding="utf-8") as f:
        raw_rows = list(csv.DictReader(f))

    # Valid rows se customer_id -> (name, city) ka lookup dictionary banana
    customer_lookup = {}
    for row in raw_rows:
        cid = row["customer_id"].strip()
        cname = clean_text(row["customer_name"])
        city = clean_text(row["city"])
        if cid and cname and city:
            customer_lookup[cid] = (cname, city)

    seen_orders = set()
    cleaned_orders = []
    customers_map = {}
    products_map = {}

    # Data Quality Report ke counters
    duplicates_removed = 0
    invalid_qty_removed = 0
    missing_values_fixed = 0

    for row in raw_rows:
        order_id = row["order_id"].strip()

        # 1. Duplicate order_id hatana
        if order_id in seen_orders:
            duplicates_removed += 1
            continue
        seen_orders.add(order_id)

        # 2. Invalid quantity (0 ya negative) hatana
        qty = int(row["quantity"])
        if qty <= 0:
            invalid_qty_removed += 1
            continue

        # 3. Date format standard banana
        clean_date = parse_date(row["order_date"])
        if not clean_date:
            continue
        order_month = clean_date[:7]  # e.g. "2025-03"

        # 4. Text cleaning & missing values fix karna
        cid = row["customer_id"].strip()
        cname = clean_text(row["customer_name"])
        city = clean_text(row["city"])

        if not cname:
            cname = customer_lookup.get(cid, ("Unknown Customer", "Unknown"))[0]
            missing_values_fixed += 1

        if not city:
            city = customer_lookup.get(cid, ("Unknown Customer", "Unknown"))[1]
            missing_values_fixed += 1

        pid = row["product_id"].strip()
        pname = row["product_name"].strip()
        category = clean_text(row["category"])
        unit_price = float(row["unit_price"])
        unit_cost = float(row["unit_cost"])
        payment_method = row["payment_method"].strip()

        # 5. Business metrics calculate karna
        total_revenue = round(qty * unit_price, 2)
        total_cost = round(qty * unit_cost, 2)
        profit = round(total_revenue - total_cost, 2)

        cleaned_orders.append({
            "order_id": order_id,
            "order_date": clean_date,
            "order_month": order_month,
            "customer_id": cid,
            "customer_name": cname,
            "city": city,
            "product_id": pid,
            "product_name": pname,
            "category": category,
            "quantity": qty,
            "unit_price": unit_price,
            "unit_cost": unit_cost,
            "total_revenue": total_revenue,
            "total_cost": total_cost,
            "profit": profit,
            "payment_method": payment_method,
        })

        customers_map[cid] = {
            "customer_id": cid,
            "customer_name": cname,
            "city": city,
        }
        products_map[pid] = {
            "product_id": pid,
            "product_name": pname,
            "category": category,
            "unit_price": unit_price,
            "unit_cost": unit_cost,
        }

    order_fields = [
        "order_id", "order_date", "order_month", "customer_id", "customer_name",
        "city", "product_id", "product_name", "category", "quantity",
        "unit_price", "unit_cost", "total_revenue", "total_cost", "profit",
        "payment_method",
    ]
    save_csv("orders_clean.csv", order_fields, cleaned_orders)
    save_csv(
        "customers_clean.csv",
        ["customer_id", "customer_name", "city"],
        sorted(customers_map.values(), key=lambda x: x["customer_id"]),
    )
    save_csv(
        "products_clean.csv",
        ["product_id", "product_name", "category", "unit_price", "unit_cost"],
        sorted(products_map.values(), key=lambda x: x["product_id"]),
    )

    print("=== DATA CLEANING SUMMARY ===")
    print(f"Raw rows read        : {len(raw_rows)}")
    print(f"Duplicates removed   : {duplicates_removed}")
    print(f"Invalid qty removed  : {invalid_qty_removed}")
    print(f"Missing fields fixed : {missing_values_fixed}")
    print(f"Final clean orders   : {len(cleaned_orders)}")
    print(f"Saved clean files to : {CLEAN_DIR}")


if __name__ == "__main__":
    clean_sales_data()