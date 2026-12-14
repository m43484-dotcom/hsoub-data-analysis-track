# Euro Currency Line Plot

مشروع لتحليل أسعار صرف اليورو مقابل الدولار الأمريكي والدولار الأسترالي والدولار الكندي، باستخدام Pandas وSeaborn وMatplotlib.

## بنية المشروع

- `data/raw/`: بيانات المصدر الأصلية بصيغة CSV.
- `notebooks/`: دفتر Jupyter الأصلي بعد استخراج البيانات.
- `src/analyze_euro_rates.py`: سكربت تنظيف وتجهيز وإنتاج الرسوم.
- `outputs/`: صور الرسوم النهائية.
- `tests/`: اختبارات التحقق من تحميل وتجهيز البيانات.

## التشغيل

فعّل البيئة الافتراضية الموجودة في المشروع، ثم نفذ:

```powershell
.venv\Scripts\python.exe src\analyze_euro_rates.py
```

لتشغيل الاختبارات:

```powershell
.venv\Scripts\python.exe -m pytest -q
```

النتائج تُحفظ في مجلد `outputs/`:

- `euro_usd_lineplot.png`
- `currency_comparison.png`
