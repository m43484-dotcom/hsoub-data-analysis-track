import pandas as pd


def analyze_with_pandas(input_csv: str, output_csv: str) -> None:
    df = pd.read_csv(input_csv)
    df["total_amount"] = df["quantity"] * df["unit_price"]

    total_sales = df["total_amount"].sum()
    high_value_orders = df[df["total_amount"] >= 1000]

    city_summary = (
        df.groupby("city", as_index=False)["total_amount"]
        .sum()
        .sort_values(by="total_amount", ascending=False)
    )

    category_summary = (
        df.groupby("category", as_index=False)
        .agg(orders_count=("order_id", "count"), total_revenue=("total_amount", "sum"))
        .sort_values(by="total_revenue", ascending=False)
    )

    print(f"Rows Loaded: {len(df)} | Columns: {len(df.columns)}")
    print(f"Total Sales: {total_sales:,.2f} SAR")
    print(f"High-Value Orders (>= 1000 SAR): {len(high_value_orders)}")
    print("\n--- Revenue by City ---")
    print(city_summary.to_string(index=False))

    category_summary.to_csv(output_csv, index=False, encoding="utf-8")


if __name__ == "__main__":
    analyze_with_pandas("orders.csv", "category_report.csv")
    