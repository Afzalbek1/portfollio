# Afzalbek Usmonov — Portfolio & Blog (Django)

## Loyiha tuzilishi
- `portfolio/` — bosh sahifa (men haqimda, ko'nikmalar, loyihalar)
- `blog/` — maqolalar (ro'yxat + batafsil sahifa)
- `templates/base.html` — umumiy shablon (navbar, footer)
- `static/css/style.css` — dizayn

## Lokal kompyuterda ishga tushirish

```bash
# 1. Virtual environment yaratish
python3 -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# 2. Kerakli kutubxonalarni o'rnatish
pip install -r requirements.txt

# 3. Ma'lumotlar bazasini tayyorlash
python manage.py migrate

# 4. Admin foydalanuvchi yaratish (sayt mazmunini boshqarish uchun)
python manage.py createsuperuser

# 5. Serverni ishga tushirish
python manage.py runserver
```

Brauzerda oching: http://127.0.0.1:8000/
Admin panel: http://127.0.0.1:8000/admin/

## Mazmunni to'ldirish

1. `/admin/` ga superuser bilan kiring
2. **Profile** bo'limida o'zingiz haqida ma'lumot kiriting (ism, unvon, bio, email, rasm, CV fayl)
3. **Skill** bo'limida ko'nikmalaringizni qo'shing
4. **Project** bo'limida loyihalaringizni qo'shing
5. **Post** bo'limida blog maqolalarini yozing

## PythonAnywhere'ga bepul joylashtirish

1. https://www.pythonanywhere.com da bepul akkaunt oching
2. "Files" bo'limidan loyihani yuklang (yoki Git orqali clone qiling)
3. "Web" bo'limida "Add a new web app" → Manual configuration → Python 3.x → Django tanlang
4. Virtualenv yo'lini va WSGI faylni sozlang (PythonAnywhere docs'da batafsil yo'riqnoma bor)
5. "Static files" bo'limida `/static/` va `/media/` papkalarini ko'rsating
6. Saytingiz https://afzalbek.pythonanywhere.com manzilida ochiladi

## Eslatma
- `DEBUG = True` faqat development uchun. Productionga chiqarganda `False` qiling va `ALLOWED_HOSTS` ga o'z domeningizni yozing.
- `SECRET_KEY` ni productionda environment variable orqali bering, kodga yozmang.
