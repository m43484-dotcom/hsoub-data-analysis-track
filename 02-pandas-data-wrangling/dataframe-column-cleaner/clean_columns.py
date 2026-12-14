import pandas as pd


def clean_dataframe_columns(input_csv: str, output_csv: str) -> None:
    df = pd.read_csv(input_csv)

    print("Original Columns:", list(df.columns))
    print(f"Rows: {len(df)} | Missing Values: {int(df.isna().sum().sum())}")

    cleaned_df = df.copy()
    cleaned_df.columns = [
        col.strip().lower().replace(" ", "_") for col in cleaned_df.columns
    ]

    score_cols = ["math_score", "reading_score", "writing_score"]
    cleaned_df["average_score"] = cleaned_df[score_cols].mean(axis=1).round(2)

    print("Cleaned Columns:", list(cleaned_df.columns))
    print("\n--- Mean Scores by Gender ---")
    gender_summary = (
        cleaned_df.groupby("gender", as_index=False)[score_cols + ["average_score"]]
        .mean()
        .round(2)
    )
    print(gender_summary.to_string(index=False))

    cleaned_df.to_csv(output_csv, index=False, encoding="utf-8")


if __name__ == "__main__":
    clean_dataframe_columns("students_exams.csv", "cleaned_students_exams.csv")