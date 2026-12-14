# تحليل أعطال المركبات

مشروع صغير لتحليل العلاقة بين عمر المركبة وعدد الأعطال وأيام التوقف، اعتمادًا على البيانات المرفقة.

## محتويات المشروع

- `data/car_malfunctions.csv` — البيانات الأصلية، وتتضمن 6 سجلات و3 أعمدة.
- `src/analysis.py` — تحميل البيانات والتحقق منها وإنشاء الملخص والرسم.
- `notebooks/car_malfunctions_analysis.ipynb` — دفتر تفاعلي للتحليل.
- `tests/test_analysis.py` — اختبارات التحميل والتحقق وإنشاء الملفات.
- `outputs/` — ملفات التحليل التي ينشئها البرنامج.

## الأعمدة

| العمود | الوصف |
|---|---|
| `Age` | عمر المركبة |
| `malfunctions` | عدد الأعطال |
| `DaysOff` | أيام التوقف |

## التشغيل

من مجلد المشروع، ثبّت المتطلبات ثم شغّل التحليل:

```powershell
python -m pip install -r requirements.txt
python src\analysis.py
```

ينشئ التشغيل `outputs/descriptive_statistics.csv` و`outputs/malfunctions_scatter.png`.

لتشغيل الاختبارات:

```powershell
python -m unittest discover -s tests
```
