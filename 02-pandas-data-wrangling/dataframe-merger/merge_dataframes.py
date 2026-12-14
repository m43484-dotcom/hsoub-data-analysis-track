import pandas as pd


def merge_orders_and_customers(
    orders_path: str, customers_path: str, output_path: str
) -> None:
    orders_df = pd.read_json(orders_path)
    customers_df = pd.read_json(customers_path)

    orders_df["total_amount"] = orders_df["quantity"] * orders_df["unit_price"]

    merged_df = pd.merge(orders_df, customers_df, on="customer_id", how="left")

    tier_summary = (
        merged_df.groupby("tier", dropna=False, as_index=False)
        .agg(orders_count=("order_id", "count"), total_revenue=("total_amount", "sum"))
        .sort_values(by="total_revenue", ascending=False)
    )

    print(f"Merged Rows: {len(merged_df)} | Columns: {len(merged_df.columns)}")
    print(f"Total Merged Revenue: {merged_df['total_amount'].sum():,.2f} SAR")
    print("\n--- Revenue by Customer Tier ---")
    print(tier_summary.to_string(index=False))

    merged_df.to_json(output_path, orient="records", indent=2, force_ascii=False)


if __name__ == "__main__":
    merge_orders_and_customers("orders.json", "customers.json", "merged_orders.json")