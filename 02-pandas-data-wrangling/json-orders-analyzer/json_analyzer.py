import pandas as pd


def analyze_json_with_pandas(input_json: str, output_json: str) -> None:
    df = pd.read_json(input_json)
    df["total_amount"] = df["quantity"] * df["unit_price"]

    total_sales = df["total_amount"].sum()
    high_value_orders = df[df["total_amount"] >= 1500]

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

    print(f"Records Loaded: {len(df)} | Columns: {len(df.columns)}")
    print(f"Total Sales: {total_sales:,.2f} SAR")
    print(f"High-Value Orders (>= 1500 SAR): {len(high_value_orders)}")
    print("\n--- Revenue by City ---")
    print(city_summary.to_string(index=False))

    category_summary.to_json(output_json, orient="records", indent=2, force_ascii=False)


if __name__ == "__main__":
    analyze_json_with_pandas("orders.json", "category_summary.json")