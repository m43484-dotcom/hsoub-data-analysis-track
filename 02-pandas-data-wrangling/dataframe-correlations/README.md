# تحليل ارتباط درجات الطلاب

مشروع منظّم مبني على الدفتر `correlation.ipynb` والبيانات الأصلية `stdMarks.csv`. يقرأ المشروع درجات الطلاب ويحسب معامل ارتباط بيرسون بين الرياضيات والفيزياء واللغة، دون تغيير السجلات.

## محتويات المشروع

```text
student_marks/
  data/stdMarks.csv        البيانات الأصلية
  analysis.py              تحميل البيانات والتحقق منها وحساب الارتباط
  __main__.py              نقطة تشغيل سطر الأوامر
tests/
  test_analysis.py         اختبارات التحليل والتحقق من المدخلات
pyproject.toml
requirements.txt
```

## التشغيل

من مجلد المشروع:

```powershell
python -m pip install -r requirements.txt
python -m student_marks
```

لاستخدام ملف CSV آخر:

```powershell
python -m student_marks --data "path\to\stdMarks.csv"
```

## الاختبارات

```powershell
python -m unittest discover -s tests
```
