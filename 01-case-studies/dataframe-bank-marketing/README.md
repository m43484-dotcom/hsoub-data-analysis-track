# مشروع تحليل حملة التسويق المصرفي

مشروع منظم لاستكشاف بيانات حملة تسويقية مصرفية وفهم العوامل المرتبطة باشتراك العملاء في وديعة لأجل. البيانات المرفقة تحتوي على سجلات العملاء ونتيجة الاشتراك، والدفتر الأصلي محفوظ ضمن مجلد `notebooks`.

## محتويات المشروع

```text
data/
  raw/Bank_Marketing_Campaign.csv     البيانات الأصلية
notebooks/
  Bank_Marketing_Campaign.ipynb      الدفتر الاستكشافي المرفق
src/
  analysis.py                        إنشاء الملخص والرسوم
reports/
  analysis_summary.md                نتائج وصفية مولدة من البيانات
  figures/                            الرسوم البيانية
requirements.txt
```

## إعداد البيئة وتشغيل التحليل

من PowerShell في مجلد المشروع:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python src\analysis.py
```

يعيد الأمر إنشاء `reports\analysis_summary.md` والرسوم داخل `reports\figures`. لفتح الدفتر:

```powershell
jupyter notebook notebooks\Bank_Marketing_Campaign.ipynb
```

الدفتر يبحث عن الملف في `data\raw` سواء شُغّل من جذر المشروع أو من مجلد `notebooks`.

## لمحة عن البيانات

- **31,647 صفاً و18 عموداً**، ولا توجد صفوف مكررة بالكامل.
- المتغير المستهدف `term_deposit_subscribed`: القيمة `1` تعني الاشتراك والقيمة `0` تعني عدم الاشتراك.
- يوجد **3,394 اشتراكاً (10.72%)** مقابل **28,253 حالة عدم اشتراك (89.28%)**.
- أكثر الأعمدة افتقاداً للبيانات هو `days_since_prev_campaign_contact` بنسبة تقارب **81.62%**؛ الفئة النصية `unknown` لا تُحتسب كقيمة فارغة.
- من بين النتائج الوصفية، معدل الاشتراك أعلى لدى أصحاب نتيجة `success` في الحملة السابقة. هذه ملاحظة ارتباطية وليست استنتاجاً سببياً.

## قاموس الأعمدة

| العمود | الوصف |
|---|---|
| `id` | معرّف السجل |
| `customer_age` | عمر العميل |
| `job_type` | المهنة |
| `marital` | الحالة الاجتماعية |
| `education` | مستوى التعليم |
| `default` | وجود تعثر ائتماني مسجل |
| `balance` | رصيد الحساب |
| `housing_loan` | وجود قرض سكني |
| `personal_loan` | وجود قرض شخصي |
| `communication_type` | نوع وسيلة الاتصال |
| `day_of_month`, `month` | يوم وشهر آخر اتصال |
| `last_contact_duration` | مدة آخر اتصال |
| `num_contacts_in_campaign` | عدد الاتصالات خلال الحملة الحالية |
| `days_since_prev_campaign_contact` | الأيام منذ اتصال الحملة السابقة |
| `num_contacts_prev_campaign` | عدد اتصالات الحملة السابقة |
| `prev_campaign_outcome` | نتيجة الحملة السابقة |
| `term_deposit_subscribed` | هل اشترك العميل في وديعة لأجل؟ (الهدف) |

## حدود التحليل

هذا مشروع تحليل استكشافي وصفي، وليس نموذجاً تنبؤياً. لا يعالج القيم المفقودة ولا يثبت السببية. ينبغي فحص تعريفات الحقول ومصدر البيانات قبل تحويل `unknown` أو القيم المفقودة إلى افتراضات عملية.
