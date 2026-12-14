# تحليل توزيع درجات الطلاب

مشروع صغير لتحليل درجات الطلاب في الرياضيات والفيزياء واللغة، باستخدام البيانات المستخرجة من `Students_Marks.csv`.

## هيكل المشروع

```text
data/
  Students_Marks.csv       البيانات الأصلية
notebooks/
  Data_distribution.ipynb التحليل التفاعلي
src/
  analyze.py               تشغيل التحليل وحفظ الرسم
outputs/                   الرسوم الناتجة (تُنشأ عند التشغيل)
requirements.txt
```

## الإعداد والتشغيل

أنشئ بيئة افتراضية وثبّت المتطلبات:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

لتشغيل التحليل من جذر المشروع:

```powershell
python src\analyze.py
```

يطبع البرنامج الإحصاءات الوصفية والالتواء لكل مادة، ويحفظ مخطط الكثافة في `outputs/subject_distributions.png`.

لفتح الدفتر التفاعلي:

```powershell
jupyter notebook notebooks\Data_distribution.ipynb
```

يُستخدم عمود `Id` لتعريف الطالب فقط، ولا يدخل في إحصاءات الدرجات أو الرسوم.
