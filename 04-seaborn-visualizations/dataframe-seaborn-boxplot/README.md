# Seaborn Box Plot Project

مشروع منظم لتحليل توزيعات الفواتير والإكراميات في مجموعة بيانات `tips` باستخدام Pandas وSeaborn.

## هيكل المشروع

- `data/tips.csv`: نسخة محلية من مجموعة بيانات Seaborn Tips.
- `src/boxplot_analysis.py`: سكربت التحميل والتحقق وإنشاء الرسوم وملخص البيانات.
- `notebooks/boxplot_analysis.ipynb`: دفتر تفاعلي منظم للتحليل.
- `outputs/`: صور المخططات الناتجة.

## التشغيل

من جذر المشروع:

```powershell
& ".\.venv\Scripts\python.exe" src\boxplot_analysis.py
```

للتشغيل مع بيئة افتراضية جديدة:

```powershell
python -m venv .venv
& ".\.venv\Scripts\python.exe" -m pip install -r requirements.txt
& ".\.venv\Scripts\python.exe" src\boxplot_analysis.py
```

## المخططات

- توزيع إجمالي الفاتورة حسب اليوم.
- توزيع الإكرامية حسب حجم الحضور.
- مقارنة إجمالي الفاتورة حسب اليوم وحالة التدخين.
