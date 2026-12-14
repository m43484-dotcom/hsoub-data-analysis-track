# تحليل معدل النجاة في Titanic

مشروع Python منظّم يستخرج التحليلات الأساسية من دفتر `Bar_plot.ipynb` ويستخدم
ملف CSV محليًا بدل تحميل البيانات عند كل تشغيل.

## محتويات المشروع

- `data/titanic.csv`: بيانات الركاب (891 سجلًا و15 عمودًا).
- `src/visualize.py`: تحميل البيانات وإنشاء الرسوم وحفظها.
- `outputs/`: الرسوم الناتجة.
- `requirements.txt`: المكتبات المطلوبة.

## إعداد البيئة والتشغيل

من مجلد المشروع:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m src.visualize
```

ينشئ التشغيل رسمين داخل `outputs/`:

- `survival_by_sex.png`: مقارنة معدل النجاة حسب الجنس.
- `survival_by_class_and_town.png`: مقارنة معدل النجاة حسب الدرجة ومدينة الصعود.

القيم المفقودة في البيانات الأصلية محفوظة كما هي؛ ويستبعد Seaborn الصفوف ذات
القيم المفقودة في المتغيرات المستخدمة في الرسم فقط.

## مصدر البيانات

الدفتر الأصلي يحمّل مجموعة بيانات Titanic المضمّنة في Seaborn عبر
`sns.load_dataset("titanic")`. ملف CSV المرفق هو النسخة العامة من المجموعة
نفسها، منشورة في [مستودع seaborn-data](https://github.com/mwaskom/seaborn-data).
