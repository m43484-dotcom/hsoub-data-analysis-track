import csv
from collections import defaultdict


def analyze_sales(input_file: str, report_file: str) -> None:
    total_revenue = 0.0
    total_orders = 0
    city_revenue = defaultdict(float)

    with open(input_file, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            quantity = int(row["quantity"])
            unit_price = float(row["unit_price"])
            revenue = quantity * unit_price

            total_revenue += revenue
            total_orders += 1
            city_revenue[row["city"]] += revenue

    top_city = max(city_revenue, key=city_revenue.get)

    print(f"Total Orders: {total_orders}")
    print(f"Total Revenue: {total_revenue:,.2f} SAR")
    print(f"Top Performing City: {top_city} ({city_revenue[top_city]:,.2f} SAR)")

    with open(report_file, mode="w", encoding="utf-8", newline="") as out_file:
        writer = csv.writer(out_file)
        writer.writerow(["City", "Total_Revenue_SAR"])
        for city, revenue in sorted(city_revenue.items(), key=lambda x: x[1], reverse=True):
            writer.writerow([city, f"{revenue:.2f}"])


if __name__ == "__main__":
    analyze_sales("sales_data.csv", "city_summary.csv")