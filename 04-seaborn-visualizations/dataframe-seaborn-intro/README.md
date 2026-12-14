# مقدمة في Seaborn

مشروع صغير لتحليل مجموعة بيانات أزهار Iris وعرض العلاقة بين طول وعرض السبلات، اعتمادًا على خطوات دفتر `Seaborn_intro.ipynb`.

## محتويات المشروع

```text
dataframe-seaborn-intro/
├── data/
│   └── iris.csv
├── outputs/
│   └── iris_sepal_relationship.png
├── src/
│   └── analysis.py
├── requirements.txt
└── README.md
```

يحتوي ملف البيانات على 150 سجلًا وخمسة أعمدة: `sepal_length` و`sepal_width` و`petal_length` و`petal_width` و`species`. أُخذت البيانات الكاملة من [مجموعة بيانات Seaborn الرسمية](https://github.com/mwaskom/seaborn-data/blob/master/iris.csv)، لأن مخرجات الدفتر تعرض عينة مختصرة من الصفوف فقط.

## التشغيل

من مجلد المشروع، أنشئ بيئة افتراضية وثبّت المتطلبات:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

شغّل التحليل:

```powershell
python src\analysis.py
```

يطبع البرنامج عدد الصفوف وملخصًا لطول السبلات حسب النوع، ثم يحفظ الرسم في `outputs/iris_sepal_relationship.png`.
