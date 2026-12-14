# مشروع مقدمة Matplotlib

مشروع Python منظم يستخرج بيانات الرسم من دفتر `Matplotlib.ipynb` ويعرضها في مخطط خطي.

## البيانات المستخرجة

- قيم Y: `[1, 2, 3]`
- قيم X في المثال الأول: `[2, 5, 6, 7, 10, 11, 13]`
- قيم X في المثال النهائي: `[2, 5, 6]`

استخدم المثال الأول سبع قيم X مقابل ثلاث قيم Y، لذلك لا يمكن رسم القائمتين معًا. يحتفظ ملف البيانات بالقيمتين كما وردتا، ويستخدم البرنامج قيم X النهائية المتوافقة مع قيم Y.

## التشغيل

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
python -m matplotlib_intro
```

## بنية المشروع

```text
data/
  matplotlib_data.json
src/
  matplotlib_intro/
    __init__.py
    __main__.py
    plot.py
pyproject.toml
```
