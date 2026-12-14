# تحليل أعطال السيارات

مشروع صغير ومنظم لتحليل بيانات الأعطال ورسم العلاقات بين العمر والأعطال وأيام التوقف. جرى تنظيم أمثلة `subplot` الموجودة في الدفتر حول بيانات CSV المرفقة.

## محتويات المشروع

```text
data/
  car_malfunctions.csv          البيانات الأصلية
notebooks/
  car_malfunctions_analysis.ipynb  دفتر التحليل التفاعلي
src/
  analyze.py                    التحليل القابل للتشغيل من الطرفية
outputs/
  figures/                       الرسم الناتج
  reports/                       ملخص الإحصاءات بصيغة CSV
requirements.txt
```

## الأعمدة

- `Age`: العمر كما ورد في الملف.
- `malfunctions`: عدد الأعطال كما ورد في الملف.
- `DaysOff`: أيام التوقف كما ورد في الملف.

تحتوي البيانات الحالية على 6 سجلات. لا يحدد ملف المصدر وحدة قياس العمر أو تفاصيل سياق القياس؛ لذلك تُعرض القيم كما هي دون افتراض وحدات إضافية.

## التشغيل على Windows

من مجلد المشروع:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python src\analyze.py
```

ينشئ الأمر `outputs\reports\data_summary.csv` و`outputs\figures\car_malfunctions_dashboard.png`. ويمكن تمرير مسارات مخصصة:

```powershell
python src\analyze.py --data data\car_malfunctions.csv --output-dir outputs
```

لفتح الدفتر، افتح `notebooks\car_malfunctions_analysis.ipynb` في Jupyter أو VS Code وشغّل الخلايا من الأعلى إلى الأسفل.
