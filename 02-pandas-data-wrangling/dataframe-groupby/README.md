# Ecommerce GroupBy Analysis

تحليل استكشافي لمعاملات تجارة إلكترونية باستخدام **Python** و**Pandas**. يحوّل هذا المشروع تمارين `groupby` في الدفتر الأصلي إلى تحليل منظم، قابل لإعادة التشغيل، وينتج ملخصات CSV ورسمًا بيانيًا.

## نظرة سريعة

| المؤشر | النتيجة |
|---|---:|
| عدد المعاملات | 52 |
| إجمالي المبالغ | 94,500 |
| الدول | 3 |
| أعلى إجمالي حسب الدولة | KSA — 34,000 |
| أعلى متوسط للمعاملة | UAE — 2,033.33 |

> العملة غير مذكورة في البيانات؛ لذلك تُعرض القيم بوصفها مبالغ رقمية دون افتراض عملة.

## محتويات المشروع

```text
data/
  Ecommerce.csv                 # البيانات الأصلية
notebooks/
  groupby_analysis.ipynb        # الدفتر المنظم المستخرج من الملف المرفق
reports/                        # مخرجات التحليل بعد التشغيل
src/
  ecommerce_analysis.py         # التحقق من البيانات، التجميع، والتقارير
tests/
  test_ecommerce_analysis.py    # اختبارات النتائج والتحقق
requirements.txt
```

## الإعداد والتشغيل

يتطلب Python 3.10 أو أحدث.

```bash
python -m venv .venv
```

فعّل البيئة الافتراضية، ثم ثبّت المتطلبات. في Windows PowerShell:

```bash
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

على macOS أو Linux استخدم `source .venv/bin/activate` بدل أمر التفعيل أعلاه.

شغّل التحليل من المجلد الرئيسي للمشروع:

```bash
python src/ecommerce_analysis.py
```

يمكن تحديد ملف بيانات أو مجلد تقارير مختلف:

```bash
python src/ecommerce_analysis.py --data data/Ecommerce.csv --output-dir reports
```

ستُنشأ الملفات التالية داخل `reports/`:

- `country_summary.csv` — عدد المعاملات، مجموع المبالغ، ومتوسطها حسب الدولة.
- `country_gender_summary.csv` — الملخصات نفسها حسب الدولة والجنس.
- `amount_by_country.png` — مقارنة مرئية لإجمالي المبالغ حسب الدولة.

## تشغيل الدفتر والاختبارات

افتح `notebooks/groupby_analysis.ipynb` في Jupyter أو VS Code، واختر بيئة `.venv` كـ kernel، ثم شغّل الخلايا من أعلى إلى أسفل من مجلد المشروع الرئيسي.

```bash
python -m unittest discover -s tests -v
```

## منهجية التحليل

- التحقق من الأعمدة المطلوبة، والقيم المفقودة، وتفرّد `Id`، وصحة `Amount`.
- استخدام `groupby` و`agg` لإنتاج ملخصات على مستويي الدولة والدولة/الجنس.
- فرز الدول تنازليًا حسب إجمالي المبالغ مع إبقاء وحدة القياس كما وردت في الملف.

## English summary

A reproducible exploratory analysis of 52 ecommerce transactions. The project validates the input, groups transactions by country and gender, exports CSV summaries, and generates a chart. The source data does not specify a currency, so amounts are intentionally reported without one.
