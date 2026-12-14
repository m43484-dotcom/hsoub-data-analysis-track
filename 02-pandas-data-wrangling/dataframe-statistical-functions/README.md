# إحصاءات درجات اختبارات الطلاب

مشروع Python منظم لقراءة بيانات الطلاب وحساب الإحصاءات الوصفية لدرجات الرياضيات والقراءة والكتابة. يتضمن المشروع نسخة البيانات الأصلية، مكتبة قابلة لإعادة الاستخدام، أمر تشغيل من الطرفية، دفتر Jupyter واختبارات.

## محتويات المشروع

```text
dataframe-statistical-functions/
├── data/
│   └── students_exams.csv
├── notebooks/
│   └── Statistics_functions.ipynb
├── src/
│   └── student_exams/
│       ├── __init__.py
│       ├── __main__.py
│       ├── cli.py
│       └── statistics.py
├── tests/
│   └── test_statistics.py
├── .gitignore
├── pyproject.toml
└── README.md
```

## البيانات

الملف `data/students_exams.csv` يحتوي على 1000 سجل وحقول `gender` و`math score` و`reading score` و`writing score`. الدرجات في نطاق 0 إلى 100. لا تُعدّل البيانات المصدرية.

## الإعداد والتشغيل

يتطلب Python 3.10 أو أحدث. من مجلد المشروع نفّذ في PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
python -m student_exams
```

يمكن تمرير ملف CSV آخر بالصيغة نفسها:

```powershell
python -m student_exams "C:\path\to\students.csv"
```

يعرض الأمر عدد السجلات والمتوسط والوسيط والحدين الأدنى والأعلى والربيعين 25% و75% لكل مادة. يوفر `student_exams.statistics` الدالتين `summarize_scores` و`calculate_quantile`، إضافةً إلى تحميل البيانات والتحقق منها.

## دفتر Jupyter

افتح `notebooks/Statistics_functions.ipynb` من VS Code أو Jupyter وشغّل الخلايا بالترتيب. الدفتر يعرض معاينة البيانات وإحصاءات المواد الثلاث باستخدام دوال المشروع نفسها.

## الاختبارات

بعد تثبيت المشروع نفّذ:

```powershell
python -m unittest discover -s tests -v
```
