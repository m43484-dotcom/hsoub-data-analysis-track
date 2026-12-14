# تحليل أعطال السيارات

مشروع منظم لقراءة ملفي CSV وإنشاء رسوم توضح الأعطال حسب العمر واسم الشركة.

## محتويات المشروع

- `data/raw/`: نسخ البيانات الأصلية كما وردت دون تعديل.
- `src/car_malfunctions/`: تحميل البيانات والتحقق منها وإنشاء الرسوم.
- `notebooks/lines_and_bars.ipynb`: دفتر Jupyter مختصر لإعادة تنفيذ التحليل.
- `reports/figures/`: الرسوم الناتجة.
- `tests/`: اختبارات التحميل والتحقق وإنشاء الرسوم.

## البيانات المستخرجة

1. `car_malfunctions.csv`: الأعمدة `Age` (العمر)، `malfunctions` (عدد الأعطال)، و`DaysOff` (أيام التوقف).
2. `car_malfunctions_2.csv`: الأعمدة `Name` (الاسم كما ورد في الملف) و`Malfunctions` (عدد الأعطال).

تتضمن البيانات 6 سجلات حسب العمر و5 سجلات حسب الاسم. أعلى قيمة أعطال في جدول العمر هي 90 عند عمر 40، وأعلى قيمة في الجدول الآخر هي 60 للاسم `Hunday` كما كُتب في المصدر. لم يتم افتراض تصحيح الأسماء أو ربط الجدولين ببعضهما.

## التشغيل

من مجلد المشروع:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
python -m car_malfunctions
```

ينشئ الأمر رسمًا خطيًا في `reports/figures/age_malfunctions.png` ورسمًا شريطيًا أفقيًا في `reports/figures/manufacturer_malfunctions.png`.

لتشغيل الاختبارات:

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests
```
