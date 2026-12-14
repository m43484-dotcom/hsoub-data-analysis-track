# تحليل إحصائي لدرجات الطلاب

مشروع صغير ومنظم لاستكشاف بيانات الدرجات باستخدام Python وPandas. يتضمن مجموعتي البيانات الأصليتين بصيغة CSV ودفتر Jupyter للتحليل الإحصائي والاستكشاف البصري.

## محتويات المشروع

```text
dataframe-describe-stats/
├── data/
│   ├── Students_exams.csv
│   └── results.csv
├── notebooks/
│   └── describe.ipynb
├── .gitignore
├── README.md
└── requirements.txt
```

## البيانات

- **`Students_exams.csv`**: 1,000 سجل، بالأعمدة `gender` و`math score` و`reading score` و`writing score`.
- **`results.csv`**: 10 سجلات، بالأعمدة `Mark` و`Grade`.

الملفات محفوظة كما وردت دون تغيير. يعرض دفتر التحليل أنواع الأعمدة، والقيم المفقودة، والإحصاءات الوصفية، وتوزيع التقديرات، ومتوسط الدرجات حسب الجنس، ورسوماً لمقارنة متوسطات المواد. الارتباطات الوصفية لا تثبت علاقة سببية.

## التشغيل

يتطلب Python 3.10 أو أحدث. من مجلد المشروع:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
jupyter notebook
```

افتح `notebooks/describe.ipynb` وشغّل الخلايا بالترتيب. يدعم الدفتر التشغيل من مجلد المشروع أو من مجلد `notebooks`.

## الاعتماديات

- pandas
- matplotlib
- Jupyter Notebook

## ملاحظات

البيانات كما زُوّدت للمشروع؛ لم تُضف إليها بيانات أو تُعدّل قيمها. لا تتضمن الملفات معلومات تعريفية مباشرة عن الطلاب.
