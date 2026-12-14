# تحليل إحصاءات درجات الطلاب | Student Exam Score Statistics

مشروع Python لتحليل درجات 1000 طالب في الرياضيات والقراءة والكتابة. يتضمن ملف البيانات، دفتر Jupyter، وأداة سطر أوامر قابلة لإعادة الاستخدام لحساب الإحصاءات الوصفية.

Python project for analyzing 1,000 students' math, reading, and writing exam scores. It includes the source dataset, a Jupyter notebook, and a reusable command-line tool.

## محتويات المشروع | Project structure

```text
.
├── data/
│   └── Students_exams.csv
├── notebooks/
│   └── student_scores_analysis.ipynb
├── src/
│   └── student_stats/
│       ├── __init__.py
│       ├── analysis.py
│       └── cli.py
├── tests/
│   └── test_analysis.py
├── .gitignore
├── pyproject.toml
└── requirements.txt
```

## البدء | Getting started

يتطلب المشروع Python 3.10 أو أحدث.

Python 3.10 or later is required.

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

## تشغيل التحليل | Run the analysis

```bash
student-stats
```

أو مرّر ملف CSV مختلفًا واحفظ النتيجة:

Pass a different CSV file and save the result:

```bash
student-stats --input data/Students_exams.csv --output reports/summary.csv
```

يتحقق البرنامج من الأعمدة المطلوبة، والقيم المفقودة، وأن الدرجات بين 0 و100. الانحراف المعياري محسوب كعينة (sample standard deviation)، والمنوال المعروض هو أول قيمة منوال عند تعددها.

The program validates required columns, missing values, and score values in the 0–100 range. Standard deviation is the sample standard deviation; when multiple modes exist, the first is reported.

## دفتر Jupyter | Jupyter notebook

افتح `notebooks/student_scores_analysis.ipynb` في Jupyter أو VS Code. يعتمد الدفتر على ملف CSV الموجود في `data/`.

Open `notebooks/student_scores_analysis.ipynb` in Jupyter or VS Code. The notebook reads the CSV from `data/`.

## الاختبارات | Tests

```bash
python -m unittest discover -s tests -v
```

## ملخص البيانات | Dataset summary

- 1,000 سجل و4 أعمدة: النوع الاجتماعي وثلاث درجات.
- لا توجد قيم مفقودة في البيانات الأصلية.
- متوسط الدرجات: الرياضيات **66.09**، القراءة **69.17**، الكتابة **68.05**.

- 1,000 records and 4 columns: gender and three exam scores.
- The source data contains no missing values.
- Mean scores: Math **66.09**, Reading **69.17**, Writing **68.05**.

## بنية البيانات | Data columns

| العمود الأصلي | الوصف |
|---|---|
| `gender` | النوع الاجتماعي |
| `math score` | درجة الرياضيات (0–100) |
| `reading score` | درجة القراءة (0–100) |
| `writing score` | درجة الكتابة (0–100) |

