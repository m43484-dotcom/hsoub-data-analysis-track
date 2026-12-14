import pandas as pd


def iterate_over_dataframe(input_json: str, output_json: str) -> None:
    df = pd.read_json(input_json)
    df["total_amount"] = df["quantity"] * df["unit_price"]

    print("--- Columns & Non-Null Counts (.items()) ---")
    for col_name, series in df.items():
        print(f"Column: {col_name} | dtype: {series.dtype} | non-null: {series.count()}")

    print("\n--- Row Iteration via .itertuples() ---")
    enriched_rows = []
    for row in df.itertuples(index=False):
        priority = "Express" if row.total_amount >= 1500 else "Standard"
        print(
            f"Order #{row.order_id} | {row.city} | {row.category} | "
            f"Total: {row.total_amount} SAR | Priority: {priority}"
        )
        enriched_rows.append(
            {
                "order_id": row.order_id,
                "city": row.city,
                "category": row.category,
                "quantity": row.quantity,
                "unit_price": row.unit_price,
                "total_amount": row.total_amount,
                "priority": priority,
            }
        )

    print("\n--- Sample Row via .iterrows() (First 2 Rows) ---")
    for idx, r in df.head(2).iterrows():
        print(f"Index {idx} -> order_id={r['order_id']}, city={r['city']}, total={r['total_amount']}")

    result_df = pd.DataFrame(enriched_rows)
    result_df.to_json(output_json, orient="records", indent=2, force_ascii=False)


if __name__ == "__main__":
    iterate_over_dataframe("orders_iteration.json", "iterated_orders.json")