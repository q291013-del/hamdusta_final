# Dönerci Hamdusta - Django Web Sayt

## O'rnatish (Installation)

```bash
# 1. Python paketlarini o'rnating
pip install django pillow

# 2. Ma'lumotlar bazasini yarating
python manage.py migrate

# 3. Demo ma'lumotlarni qo'shing (ixtiyoriy - avtor qo'shgan)
python manage.py shell < seed.py

# 4. Admin foydalanuvchi yarating
python manage.py createsuperuser
# Telefon: +998901234567 / Parol: admin123 (demo)

# 5. Serverni ishga tushiring
python manage.py runserver
```

## Brauzerda oching
- Asosiy sahifa: http://127.0.0.1:8000/
- Admin panel: http://127.0.0.1:8000/admin/
  - Login: +998901234567
  - Parol: admin123

## Imkoniyatlar
- 3 til: O'zbek, Rus, Ingliz
- Kategoriyalar bo'yicha filtrlash
- Saralash (A-Z, narx, reyting)
- Savat (korzinka) - session-based
- SMS orqali login (demo rejimda konsolga chiqadi)
- Profil to'ldirish
- Admin panel: taomlar, kategoriyalar, buyurtmalar, foydalanuvchilar

## SMS integratsiya
`accounts/views.py` faylidagi `send_sms_code()` funksiyasiga
haqiqiy SMS provayder (Eskiz.uz, PlayMobile) API ni ulang.

## Ishlab chiqarish uchun
1. `settings.py` da `SECRET_KEY` ni o'zgartiring
2. `DEBUG = False` qiling
3. PostgreSQL ga o'ting
4. `python manage.py collectstatic` bajaring
5. Nginx + Gunicorn sozlang
