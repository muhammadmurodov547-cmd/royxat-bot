# Telegram Bot va Ro'yxatdan O'tish Tizimi

## 🚀 O'rnatish Qadamlari

### 1. Telegram Bot Yaratish

1. Telegram da [@BotFather](https://t.me/botfather) ga o'ting
2. `/newbot` komandasini yuboring
3. Bot nomini kiriting (masalan: "Ro'yxat Bot")
4. Bot username ni kiriting (masalan: "royxat_bot")
5. Bot token ni oling va saqlang

### 2. Admin Chat ID ni Olish

1. [@userinfobot](https://t.me/userinfobot) ga o'ting
2. `/start` komandasini yuboring
3. Sizning Chat ID ni oling

### 3. Bot Kodini Sozlash

`telegram_bot.py` faylida quyidagi o'zgarishlarni qiling:

```python
BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"  # BotFather dan olgan tokeningizni qo'ying
admin_chat_id = "YOUR_ADMIN_CHAT_ID"  # Sizning Chat ID ni qo'ying
```

### 4. Python Paketlarini O'rnatish

```bash
pip install -r requirements.txt
```

### 5. Botni Ishga Tushirish

```bash
python telegram_bot.py
```

### 6. Web-saytni Ochish

`index.html` faylini brauzerda oching va ro'yxatdan o'tish formasi bilan sinab ko'ring.

## 📋 Bot Komandalari

- `/start` - Botni ishga tushirish
- `/registrations` - Ro'yxatdan o'tganlarni ko'rish
- `/stats` - Statistik ma'lumotlar
- `/help` - Yordam

## 🔧 Sozlash

### Webhook URL (Production uchun)

Agar botni serverda ishga tushirmoqchi bo'lsangiz:

1. `WEBHOOK_URL` ni o'z serveringizga o'zgartiring
2. `bot.set_webhook(url=WEBHOOK_URL)` qatorini faollashtiring
3. `bot.polling(none_stop=True)` qatorini izohga oling

### Ma'lumotlar Bazasi

Barcha ro'yxatdan o'tish ma'lumotlari `registrations.db` faylida SQLite formatida saqlanadi.

## 🛡️ Xavfsizlik

- Parollarni hash qilish uchun `hashlib` kutubxonasidan foydalaning
- Production da HTTPS ishlatishni unutmang
- Bot token ni hech kimga bermang

## 📱 Test Qilish

1. Botni ishga tushiring
2. Web-saytda ro'yxatdan o'ting
3. Telegram da botga `/registrations` komandasini yuboring
4. Yangi ro'yxatdan o'tish ma'lumotlarini ko'ring
