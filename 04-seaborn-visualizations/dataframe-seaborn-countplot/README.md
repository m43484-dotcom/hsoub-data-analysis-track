# تحليل مخطط Count Plot

مشروع Python منظّم مستخرج من أمثلة ملف `Count_plot.ipynb`. يتضمن بيانات
`tips` المحلية ورسومًا توضح استخدام `seaborn.countplot`، بما في ذلك ترتيب
الفئات، ترتيبها حسب التكرار، والمقارنة بين الجنس وحالة التدخين.

## محتويات المشروع

```text
data/
  tips.csv                 بيانات المطاعم المستخرجة (244 صفًا، 7 أعمدة)
src/
  countplot_analysis.py    تحميل البيانات وإنشاء الرسوم
outputs/
  figures/                 الرسوم الناتجة بعد التشغيل
requirements.txt           المكتبات المطلوبة
```

## إعداد البيئة وتشغيل المشروع

من PowerShell في مجلد المشروع:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python .\src\countplot_analysis.py
```

يحفظ التشغيل تسعة رسوم بصيغة PNG في `outputs/figures/`. بعد إنشاء البيئة
وتثبيت المكتبات، لا يحتاج التحليل إلى اتصال بالإنترنت؛ فهو يقرأ البيانات
المحفوظة في `data/tips.csv`.

## البيانات

البيانات هي مجموعة `tips` المتاحة من Seaborn. يحتوي الملف على:

| العمود | الوصف |
| --- | --- |
| `total_bill` | إجمالي الفاتورة |
| `tip` | قيمة الإكرامية |
| `sex` | الجنس |
| `smoker` | حالة التدخين |
| `day` | يوم الزيارة |
| `time` | وقت الوجبة |
| `size` | حجم المجموعة |
