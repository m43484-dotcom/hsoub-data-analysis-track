# تحليل سلوك العملاء

مشروع منظم لتحليل بيانات سلوك العملاء وحالات الانسحاب، مع الاحتفاظ بالبيانات
الأصلية والدفتر التحليلي وتوفير سكربت يعيد إنشاء الجداول والرسوم.

## محتويات المشروع

```text
data/raw/customer_behaviour.csv       البيانات الأصلية
notebooks/Customer_behavior.ipynb    الدفتر التحليلي
src/customer_behavior_analysis.py    تنظيف البيانات وإنشاء التقارير
tests/test_customer_behavior_analysis.py
reports/                              مخرجات التحليل (تُنشأ عند التشغيل)
```

## إعداد البيئة وتشغيل التحليل

من مجلد المشروع على Windows:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python src\customer_behavior_analysis.py
```

لتغيير مسار البيانات أو مجلد المخرجات:

```powershell
python src\customer_behavior_analysis.py --data data\raw\customer_behaviour.csv --output reports
```

ينشئ التشغيل ملخصاً بصيغة JSON، وإحصاءات وصفية ومعدلات الانسحاب حسب الفئات
بصيغة CSV، وثلاثة رسوم داخل `reports/figures/`.

يمكن فتح الدفتر في VS Code بعد تثبيت إضافة Jupyter واختيار بيئة المشروع؛ مسار
البيانات فيه نسبي إلى مجلد `notebooks`.

## ملاحظات عن البيانات

- ٣٣٣٣ سجلّاً و٢٠ عموداً.
- الهدف `churn` ثنائي؛ ٤٨٣ حالة انسحاب (نحو ١٤٫٥٪).
- لا توجد قيم مفقودة أو صفوف مكررة في الملف المصدر.
- يفصل الملف بين الأعمدة بعلامة `;` ويستخدم الفاصلة العشرية، ويقرأه التحليل
  بهذه الإعدادات لتفادي تحويل الأعمدة العشرية إلى نصوص.
- لا يدخل `user_id` في الإحصاءات والرسوم العددية لأنه معرّف وليس مقياساً
  لسلوك العميل.
