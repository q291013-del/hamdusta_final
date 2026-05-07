# Telegram Bot Sozlash

## 1. Bot yaratish
1. Telegramda @BotFather ga xabar yuboring
2. `/newbot` buyrug'ini kiriting
3. Bot nomini kiriting (masalan: `Hamdusta Buyurtmalar`)
4. Bot username kiriting (masalan: `hamdusta_orders_bot`)
5. BotFather sizga **BOT TOKEN** beradi — uni saqlang

## 2. Chat ID olish
1. Botingizga `/start` yuboring
2. Brauzerda oching: `https://api.telegram.org/bot<TOKEN>/getUpdates`
   (TOKEN o'rniga o'z tokeningizni qo'ying)
3. JSON javobda `"chat":{"id": 123456789}` ni toping — bu **CHAT_ID**

## 3. settings.py ga kiriting
`hamdusta/settings.py` faylida quyidagilarni o'zgartiring:

```python
TELEGRAM_BOT_TOKEN = '1234567890:ABCdefGHIjklMNOpqrSTUvwxYZ'  # O'z tokeningiz
TELEGRAM_CHAT_ID = '123456789'  # O'z chat ID ingiz
```

## Telegram xabar ko'rinishi:
```
🆕 YANGI BUYURTMA #42
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
👤 Mijoz: Fayoz Aslonov
📞 Telefon: guest_abc123...
📍 Manzil: Toshkent, Chilonzor, 5-uy

🚗 Turi: Yetkazib berish
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🛒 Buyurtma tarkibi:
  1. Köfte — 2 ta × 25,000 UZS
  2. Içecek — 1 ta × 8,000 UZS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
💰 Jami summa: 58,000 UZS
```
