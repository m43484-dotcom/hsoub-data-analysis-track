from pathlib import Path

from .pipeline import run_analysis


ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    summary = run_analysis(ROOT / "data" / "raw", ROOT / "data" / "processed", ROOT / "reports")
    print(
        f"Analysis complete: {summary['clean_rows']:,} clean rows, "
        f"{summary['rejected_rows']:,} rejected rows."
    )
    print(f"Processed data: {ROOT / 'data' / 'processed' / 'sales_clean.csv'}")
    print(f"Reports: {ROOT / 'reports'}")


if __name__ == "__main__":
    main()
