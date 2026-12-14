# مخطط دائري للفواكه

مشروع Python منظّم يستخرج بيانات المثال الموجودة في `Pie_chart.ipynb` إلى ملف CSV، ثم ينشئ مخططًا دائريًا باستخدام Matplotlib.

## البيانات المستخرجة

| الفاكهة | القيمة |
|---|---:|
| Apples | 35 |
| Bananas | 25 |
| Cherries | 25 |
| Dates | 15 |

## بنية المشروع

```text
dataframe-pie-chart/
├── data/
│   └── fruit_data.csv
├── output/                 # تُنشأ عند تشغيل البرنامج
├── src/
│   └── pie_chart.py
├── requirements.txt
└── README.md
```

## التشغيل

فعّل بيئة Python الافتراضية، ثم ثبّت المتطلبات:

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

أنشئ المخطط واحفظه في `output/fruit_distribution.png`:

```powershell
python src/pie_chart.py
```

لعرض المخطط بعد حفظه:

```powershell
python src/pie_chart.py --show
```

يمكن تحديد ملف بيانات أو مسار إخراج مختلف:

```powershell
python src/pie_chart.py --input data/fruit_data.csv --output output/custom_chart.png
```
