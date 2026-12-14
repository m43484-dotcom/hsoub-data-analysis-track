# تحليل الارتباط بين درجات الطلاب

مشروع Python منظّم لإعادة تنفيذ التحليل الموجود في الدفتر `correlation.ipynb`:
قراءة درجات الرياضيات والفيزياء واللغة، حساب معامل ارتباط Pearson، وعرض
مصفوفة الارتباط في خريطة حرارية. يتضمن المشروع ملف البيانات المستخرج من
`stdMarks.csv`.

## هيكل المشروع

```text
data/
  stdMarks.csv
src/
  correlation_analysis/
    __init__.py
    __main__.py
    analysis.py
    plotting.py
tests/
  test_analysis.py
pyproject.toml
```

## التشغيل

يتطلب Python 3.10 أو أحدث. من مجلد المشروع ثبّت الحزم:

```bash
python -m pip install -e .
```

شغّل التحليل وافتح الرسم:

```bash
python -m correlation_analysis
```

لحفظ الخريطة الحرارية كصورة بدلاً من فتح نافذة:

```bash
python -m correlation_analysis --output output/correlation.png
```

يمكن تمرير ملف بيانات آخر بنفس أعمدة المواد المطلوبة:

```bash
python -m correlation_analysis --data path/to/marks.csv --output output/correlation.png
```

## الاختبارات

```bash
python -m unittest discover -s tests -v
```
