"""Command-line entry point for generating the project figures."""

from pathlib import Path

from .analysis import create_figures


def main() -> None:
    project_root = Path(__file__).resolve().parents[2]
    figures = create_figures(project_root / "data" / "raw", project_root / "reports" / "figures")
    for figure in figures:
        print(f"Created: {figure.relative_to(project_root)}")


if __name__ == "__main__":
    main()
