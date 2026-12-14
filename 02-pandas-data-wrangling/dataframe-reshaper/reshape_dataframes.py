import pandas as pd


def reshape_sales_data(input_json: str, output_json: str) -> None:
    df = pd.read_json(input_json)

    wide_df = df.pivot_table(
        index=["city", "category"],
        columns="month",
        values="revenue",
        aggfunc="sum",
        fill_value=0,
    ).reset_index()

    if "Jan" in wide_df.columns and "Feb" in wide_df.columns:
        wide_df["total_two_months"] = wide_df["Jan"] + wide_df["Feb"]

    melted_df = wide_df.melt(
        id_vars=["city", "category"],
        value_vars=[col for col in ["Jan", "Feb"] if col in wide_df.columns],
        var_name="month",
        value_name="revenue",
    )

    print(f"Original Rows: {len(df)} | Wide Rows: {len(wide_df)}")
    print("\n--- Wide Pivot Table (City & Category by Month) ---")
    print(wide_df.to_string(index=False))
    print(f"\nMelted Rows Count: {len(melted_df)}")

    wide_df.to_json(output_json, orient="records", indent=2, force_ascii=False)


if __name__ == "__main__":
    reshape_sales_data("sales_long.json", "sales_wide.json")