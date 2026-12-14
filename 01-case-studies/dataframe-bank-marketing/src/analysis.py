"""Exploratory analysis for the bank marketing campaign dataset."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "raw" / "Bank_Marketing_Campaign.csv"
REPORTS_DIR = PROJECT_ROOT / "reports"
FIGURES_DIR = REPORTS_DIR / "figures"
TARGET = "term_deposit_subscribed"
MONTH_ORDER = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]


def load_data(path: Path = DATA_PATH) -> pd.DataFrame:
    """Load the campaign CSV and check for required analysis columns."""
    if not path.is_file():
        raise FileNotFoundError(f"Dataset not found: {path}")

    data = pd.read_csv(path)
    required_columns = {"job_type", "month", TARGET}
    missing_columns = required_columns.difference(data.columns)
    if missing_columns:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing_columns)}")
    return data


def _format_percent(value: float) -> str:
    return f"{value:.2%}"


def write_summary(data: pd.DataFrame) -> Path:
    """Write a data-quality and campaign-outcome summary in Markdown."""
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    missing = data.isna().sum()
    missing = missing[missing > 0].sort_values(ascending=False)
    missing_rows = "\n".join(
        f"| `{column}` | {count:,} | {_format_percent(count / len(data))} |"
        for column, count in missing.items()
    )
    if not missing_rows:
        missing_rows = "| لا توجد قيم مفقودة | 0 | 0.00% |"

    target_counts = data[TARGET].value_counts().sort_index()
    subscribed_count = int(target_counts.get(1, 0))
    not_subscribed_count = int(target_counts.get(0, 0))
    subscription_rate = float(data[TARGET].mean())
    unique_ids = f"{data['id'].nunique():,}" if "id" in data.columns else "غير متاح"

    job_rates = (
        data.groupby("job_type", dropna=False)[TARGET]
        .agg(["count", "mean"])
        .sort_values("mean", ascending=False)
    )
    previous_rates = (
        data.groupby("prev_campaign_outcome", dropna=False)[TARGET]
        .agg(["count", "mean"])
        .sort_values("mean", ascending=False)
        if "prev_campaign_outcome" in data.columns
        else pd.DataFrame(columns=["count", "mean"])
    )
    month_rates = (
        data.groupby("month", dropna=False)[TARGET]
        .agg(["count", "mean"])
        .assign(_order=lambda frame: frame.index.map({month: i for i, month in enumerate(MONTH_ORDER)}))
        .sort_values("_order")
        .drop(columns="_order")
    )

    job_rows = "\n".join(
        f"| {job} | {int(row['count']):,} | {_format_percent(float(row['mean']))} |"
        for job, row in job_rates.iterrows()
    )
    previous_rows = "\n".join(
        f"| {outcome} | {int(row['count']):,} | {_format_percent(float(row['mean']))} |"
        for outcome, row in previous_rates.iterrows()
    )
    month_rows = "\n".join(
        f"| {month} | {int(row['count']):,} | {_format_percent(float(row['mean']))} |"
        for month, row in month_rates.iterrows()
    )

    summary = f"""# ملخص تحليل حملة التسويق المصرفي

## نظرة عامة

- عدد السجلات: **{len(data):,}**
- عدد الأعمدة: **{len(data.columns)}**
- عدد المعرّفات الفريدة: **{unique_ids}**
- الصفوف المكررة بالكامل: **{int(data.duplicated().sum()):,}**
- الاشتراكات: **{subscribed_count:,}** ({_format_percent(subscription_rate)})
- عدم الاشتراك: **{not_subscribed_count:,}** ({_format_percent(1 - subscription_rate)})

## جودة البيانات

| العمود | القيم المفقودة | نسبة القيم المفقودة |
|---|---:|---:|
{missing_rows}

> القيمة `unknown` في بعض الأعمدة فئة مسجلة في البيانات وليست قيمة فارغة؛ لذلك لا تظهر ضمن القيم المفقودة أعلاه.

## معدل الاشتراك حسب المهنة

| المهنة | عدد السجلات | معدل الاشتراك |
|---|---:|---:|
{job_rows}

## معدل الاشتراك حسب نتيجة الحملة السابقة

| النتيجة السابقة | عدد السجلات | معدل الاشتراك |
|---|---:|---:|
{previous_rows}

## معدل الاشتراك حسب الشهر

| الشهر | عدد السجلات | معدل الاشتراك |
|---|---:|---:|
{month_rows}

## ملاحظات تفسيرية

- الهدف `term_deposit_subscribed` غير متوازن: نسبة الاشتراك أقل بكثير من عدم الاشتراك؛ يجب مراعاة ذلك عند بناء نموذج تصنيفي.
- عمود `days_since_prev_campaign_contact` يحتوي على نسبة مرتفعة من القيم المفقودة. قد تعني هذه القيم عدم وجود اتصال سابق، لكن يجب التحقق من تعريف البيانات قبل استبدالها أو تفسيرها.
- معدلات المهنة والشهر ونتائج الحملة السابقة أوصاف للعينة وليست دليلاً على علاقة سببية. كما أن المعدلات المرتفعة في الفئات ذات العينات الصغيرة قد تكون أقل استقراراً.
- لم يُجرِ هذا المشروع تعويضاً للقيم المفقودة أو تدريباً لنموذج تنبؤي؛ يحتفظ التحليل بالبيانات كما وردت في الملف.
"""
    report_path = REPORTS_DIR / "analysis_summary.md"
    report_path.write_text(summary, encoding="utf-8")
    return report_path


def create_figures(data: pd.DataFrame) -> list[Path]:
    """Create reusable plots for target balance, missingness, and response rates."""
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    outputs: list[Path] = []

    counts = data[TARGET].value_counts().reindex([0, 1], fill_value=0)
    fig, ax = plt.subplots(figsize=(7, 4))
    bars = ax.bar(["No subscription (0)", "Subscribed (1)"], counts.values, color=["#7b8da6", "#2a9d8f"])
    ax.set(title="Term deposit subscription", ylabel="Customers")
    ax.bar_label(bars, labels=[f"{value:,}" for value in counts.values], padding=3)
    fig.tight_layout()
    output = FIGURES_DIR / "target_distribution.png"
    fig.savefig(output, dpi=160)
    plt.close(fig)
    outputs.append(output)

    missing = (data.isna().mean() * 100).loc[lambda values: values > 0].sort_values()
    if not missing.empty:
        fig, ax = plt.subplots(figsize=(8, max(3, 0.38 * len(missing))))
        missing.plot(kind="barh", ax=ax, color="#e76f51")
        ax.set(title="Missing values by column", xlabel="Missing values (%)", ylabel="")
        fig.tight_layout()
        output = FIGURES_DIR / "missing_values.png"
        fig.savefig(output, dpi=160)
        plt.close(fig)
        outputs.append(output)

    job_rates = data.groupby("job_type")[TARGET].mean().sort_values()
    fig, ax = plt.subplots(figsize=(8, 6))
    job_rates.mul(100).plot(kind="barh", ax=ax, color="#457b9d")
    ax.set(title="Subscription rate by job", xlabel="Subscribed customers (%)", ylabel="")
    fig.tight_layout()
    output = FIGURES_DIR / "subscription_by_job.png"
    fig.savefig(output, dpi=160)
    plt.close(fig)
    outputs.append(output)

    month_rates = data.groupby("month")[TARGET].mean()
    month_rates = month_rates.reindex([month for month in MONTH_ORDER if month in month_rates.index])
    fig, ax = plt.subplots(figsize=(9, 4))
    month_rates.mul(100).plot(kind="bar", ax=ax, color="#2a9d8f")
    ax.set(title="Subscription rate by month", xlabel="Month", ylabel="Subscribed customers (%)")
    fig.tight_layout()
    output = FIGURES_DIR / "subscription_by_month.png"
    fig.savefig(output, dpi=160)
    plt.close(fig)
    outputs.append(output)

    return outputs


def main() -> None:
    data = load_data()
    report_path = write_summary(data)
    figures = create_figures(data)
    print(f"Summary written to: {report_path}")
    print(f"Created {len(figures)} figures in: {FIGURES_DIR}")


if __name__ == "__main__":
    main()
