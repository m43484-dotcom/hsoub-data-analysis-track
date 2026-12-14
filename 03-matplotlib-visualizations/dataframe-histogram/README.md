# تحليل درجات الطلاب

مشروع صغير لتحليل بيانات درجات الطلاب واستخراج الرسوم البيانية ومقارنة ملف البيانات الأصلي بالملف الذي يحتوي على أخطاء.

## محتويات المشروع

```text
data/
└── raw/
    ├── Students_exams.csv
    └── Students_exams_error.csv
notebooks/
└── Histogram.ipynb
src/
└── analyze.py
tests/
└── test_analyze.py
outputs/                 # تُنشأ عند تشغيل التحليل، ولا تُرفع إلى Git
```

## التشغيل

يتطلب المشروع Python 3.10 أو أحدث.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python src\analyze.py
```

ينشئ الأمر ملف `outputs/summary.json` بملخص الملفين، ورسم `outputs/score_histograms.png` لتوزيع الدرجات والجنس في الملف الأصلي. لا يعدّل البرنامج ملفات البيانات الخام.

يمكن تشغيل التحليل الاستكشافي التفاعلي بفتح `notebooks/Histogram.ipynb` بعد تثبيت المتطلبات.

## ملاحظات عن البيانات

يحتوي كل ملف على 1000 سجل وأعمدة `gender` و`math score` و`reading score` و`writing score`. في الملف الأصلي تقع الدرجات ضمن النطاق من 0 إلى 100 ولا توجد درجات مفقودة. أما ملف الأخطاء فيحتوي على 14 درجة قراءة خارج النطاق، و3 درجات كتابة خارج النطاق، ودرجتي كتابة مفقودتين. يحافظ المشروع على الملفين كما استُلما، ويعرض هذه المشكلات في الملخص دون تصحيحها تلقائياً.

## الاختبارات

```powershell
python -m unittest discover -s tests -v
```

