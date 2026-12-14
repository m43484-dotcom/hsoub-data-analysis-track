import csv
from collections import defaultdict
from datetime import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any


EXPECTED_COLUMNS = (
    "Order ID",
    "Product",
    "Quantity Ordered",
    "Price Each",
    "Order Date",
    "Purchase Address",
)
DATE_FORMAT = "%m/%d/%y %H:%M"
MONEY_FORMAT = Decimal("0.01")


def _money(value: Decimal) -> str:
    return str(value.quantize(MONEY_FORMAT))


def _write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def _normalize_row(row: dict[str, str | None]) -> dict[str, Any]:
    if any(not (row.get(column) or "").strip() for column in EXPECTED_COLUMNS):
        raise ValueError("missing_required_field")

    order_id = (row["Order ID"] or "").strip()
    product = (row["Product"] or "").strip()
    try:
        quantity = int(row["Quantity Ordered"] or "")
    except ValueError as error:
        raise ValueError("invalid_quantity") from error
    try:
        price = Decimal(row["Price Each"] or "")
    except InvalidOperation as error:
        raise ValueError("invalid_price") from error
    try:
        order_date = datetime.strptime(row["Order Date"] or "", DATE_FORMAT)
    except ValueError as error:
        raise ValueError("invalid_date") from error

    if quantity <= 0 or price < 0:
        raise ValueError("invalid_amount")

    address_parts = (row["Purchase Address"] or "").rsplit(",", 2)
    if len(address_parts) < 3 or not address_parts[-2].strip():
        raise ValueError("invalid_address")

    return {
        "Order ID": order_id,
        "Product": product,
        "Quantity Ordered": quantity,
        "Price Each": _money(price),
        "Order Date": order_date.strftime(DATE_FORMAT),
        "Purchase Address": (row["Purchase Address"] or "").strip(),
        "City": address_parts[-2].strip(),
        "Year-Month": order_date.strftime("%Y-%m"),
        "Hour": order_date.hour,
        "Revenue": _money(price * quantity),
        "_order_date": order_date,
        "_price": price,
    }


def run_analysis(raw_dir: Path, processed_dir: Path, reports_dir: Path) -> dict[str, int]:
    """Clean all CSV inputs and write normalized data and sales summary reports."""
    raw_dir = Path(raw_dir)
    processed_dir = Path(processed_dir)
    reports_dir = Path(reports_dir)
    source_files = sorted(raw_dir.glob("*.csv"))
    if not source_files:
        raise FileNotFoundError(f"No CSV input files found in {raw_dir}")

    records: list[dict[str, Any]] = []
    rejected: list[dict[str, str | int]] = []
    quality: list[dict[str, str | int]] = []

    for source in source_files:
        rows_read = clean_rows = blank_rows = repeated_headers = invalid_rows = 0
        with source.open("r", encoding="utf-8-sig", newline="") as input_file:
            reader = csv.DictReader(input_file)
            if reader.fieldnames is None:
                raise ValueError(f"{source.name} has no CSV header")
            if tuple(column.strip() for column in reader.fieldnames) != EXPECTED_COLUMNS:
                raise ValueError(f"Unexpected columns in {source.name}: {reader.fieldnames}")

            for record_number, row in enumerate(reader, start=1):
                rows_read += 1
                values = [value or "" for value in row.values()]
                if not any(value.strip() for value in values):
                    blank_rows += 1
                    rejected.append(
                        {"Source": source.name, "Record": record_number, "Reason": "blank_row"}
                    )
                    continue
                if all((row.get(column) or "").strip() == column for column in EXPECTED_COLUMNS):
                    repeated_headers += 1
                    rejected.append(
                        {
                            "Source": source.name,
                            "Record": record_number,
                            "Reason": "repeated_header",
                        }
                    )
                    continue
                try:
                    records.append(_normalize_row(row))
                    clean_rows += 1
                except ValueError as error:
                    invalid_rows += 1
                    rejected.append(
                        {
                            "Source": source.name,
                            "Record": record_number,
                            "Reason": str(error),
                        }
                    )

        quality.append(
            {
                "Source": source.name,
                "Rows Read": rows_read,
                "Clean Rows": clean_rows,
                "Blank Rows": blank_rows,
                "Repeated Headers": repeated_headers,
                "Invalid Rows": invalid_rows,
            }
        )

    output_columns = [
        "Order ID",
        "Product",
        "Quantity Ordered",
        "Price Each",
        "Order Date",
        "Purchase Address",
        "City",
        "Year-Month",
        "Hour",
        "Revenue",
    ]
    clean_rows = [{key: row[key] for key in output_columns} for row in records]
    _write_csv(processed_dir / "sales_clean.csv", output_columns, clean_rows)

    monthly: dict[str, dict[str, Any]] = defaultdict(
        lambda: {"rows": 0, "orders": set(), "quantity": 0, "revenue": Decimal("0")}
    )
    products: dict[str, dict[str, Any]] = defaultdict(
        lambda: {"quantity": 0, "orders": set(), "revenue": Decimal("0")}
    )
    cities: dict[str, dict[str, Any]] = defaultdict(
        lambda: {"orders": set(), "quantity": 0, "revenue": Decimal("0")}
    )
    hours: dict[int, dict[str, Any]] = defaultdict(
        lambda: {"orders": set(), "revenue": Decimal("0")}
    )
    monthly_products: dict[tuple[str, str], Decimal] = defaultdict(Decimal)

    for row in records:
        month = row["Year-Month"]
        order_id = row["Order ID"]
        quantity = row["Quantity Ordered"]
        revenue = Decimal(row["Revenue"])

        monthly[month]["rows"] += 1
        monthly[month]["orders"].add(order_id)
        monthly[month]["quantity"] += quantity
        monthly[month]["revenue"] += revenue

        products[row["Product"]]["quantity"] += quantity
        products[row["Product"]]["orders"].add(order_id)
        products[row["Product"]]["revenue"] += revenue
        cities[row["City"]]["orders"].add(order_id)
        cities[row["City"]]["quantity"] += quantity
        cities[row["City"]]["revenue"] += revenue
        hours[row["Hour"]]["orders"].add(order_id)
        hours[row["Hour"]]["revenue"] += revenue
        monthly_products[(month, row["Product"])] += revenue

    _write_csv(
        reports_dir / "monthly_sales.csv",
        ["Year-Month", "Order Rows", "Unique Orders", "Units Sold", "Revenue"],
        [
            {
                "Year-Month": month,
                "Order Rows": data["rows"],
                "Unique Orders": len(data["orders"]),
                "Units Sold": data["quantity"],
                "Revenue": _money(data["revenue"]),
            }
            for month, data in sorted(monthly.items())
        ],
    )
    _write_csv(
        reports_dir / "product_sales.csv",
        ["Product", "Units Sold", "Unique Orders", "Revenue"],
        [
            {
                "Product": product,
                "Units Sold": data["quantity"],
                "Unique Orders": len(data["orders"]),
                "Revenue": _money(data["revenue"]),
            }
            for product, data in sorted(
                products.items(), key=lambda item: (-item[1]["revenue"], item[0])
            )
        ],
    )
    _write_csv(
        reports_dir / "city_sales.csv",
        ["City", "Unique Orders", "Units Sold", "Revenue"],
        [
            {
                "City": city,
                "Unique Orders": len(data["orders"]),
                "Units Sold": data["quantity"],
                "Revenue": _money(data["revenue"]),
            }
            for city, data in sorted(
                cities.items(), key=lambda item: (-item[1]["revenue"], item[0])
            )
        ],
    )
    _write_csv(
        reports_dir / "hourly_sales.csv",
        ["Hour", "Unique Orders", "Revenue"],
        [
            {
                "Hour": hour,
                "Unique Orders": len(data["orders"]),
                "Revenue": _money(data["revenue"]),
            }
            for hour, data in sorted(hours.items())
        ],
    )
    _write_csv(
        reports_dir / "top_product_by_month.csv",
        ["Year-Month", "Top Product", "Revenue"],
        [
            {
                "Year-Month": month,
                "Top Product": max(
                    ((product, revenue) for (item_month, product), revenue in monthly_products.items()
                     if item_month == month),
                    key=lambda item: (item[1], item[0]),
                )[0],
                "Revenue": _money(
                    max(
                        ((product, revenue) for (item_month, product), revenue in monthly_products.items()
                         if item_month == month),
                        key=lambda item: (item[1], item[0]),
                    )[1]
                ),
            }
            for month in sorted(monthly)
        ],
    )
    _write_csv(
        reports_dir / "data_quality.csv",
        ["Source", "Rows Read", "Clean Rows", "Blank Rows", "Repeated Headers", "Invalid Rows"],
        quality,
    )
    _write_csv(
        reports_dir / "rejected_rows.csv",
        ["Source", "Record", "Reason"],
        rejected,
    )

    return {"clean_rows": len(records), "rejected_rows": len(rejected)}
