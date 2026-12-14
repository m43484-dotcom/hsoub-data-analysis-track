import pandas as pd


def select_from_dataframe(input_json: str, output_json: str) -> None:
    df = pd.read_json(input_json)
    df["total_amount"] = df["quantity"] * df["unit_price"]

    # 1. تحديد أعمدة محددة
    summary_cols = df[["order_id", "city", "category", "total_amount", "status"]]

    # 2. تحديد صفوف وأعمدة بالأسماء (.loc) وبالفهرس الرقمي (.iloc)
    first_two_loc = df.loc[0:1, ["order_id", "city", "total_amount"]]
    third_row_iloc = df.iloc[2, [0, 1, 4, 6]]

    # 3. تصفية شرطية للطلبات المسلمة في مكة أو الرياض بقيمة >= 1000
    filtered_df = df[
        (df["status"] == "Delivered")
        & (df["city"].isin(["Makkah", "Riyadh"]))
        & (df["total_amount"] >= 1000)
    ]

    print(f"Total Rows: {len(df)} | Selected Rows: {len(filtered_df)}")
    print("\n--- Selected Columns Preview (.head(3)) ---")
    print(summary_cols.head(3).to_string(index=False))
    print("\n--- .loc Preview (First 2 Rows) ---")
    print(first_two_loc.to_string(index=False))
    print("\n--- .iloc Single Row Selection ---")
    print(third_row_iloc.to_string())
    print("\n--- Filtered High-Value Delivered Orders (Makkah & Riyadh) ---")
    print(filtered_df.to_string(index=False))

    filtered_df.to_json(output_json, orient="records", indent=2, force_ascii=False)


if __name__ == "__main__":
    select_from_dataframe("orders_selection.json", "selected_orders.json")