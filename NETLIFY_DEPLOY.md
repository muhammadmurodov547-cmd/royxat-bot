# Netlify Deployment Instructions

## 🚀 Netlify ga Deploy Qilish

### 1. GitHub Repository Yaratish
1. GitHub da yangi repository yarating
2. Barcha fayllarni repository ga yuklang:
   - `index.html`
   - `netlify/` papkasi
   - `netlify.toml`

### 2. Netlify da Site Yaratish
1. [Netlify](https://netlify.com) ga kiring
2. "New site from Git" ni tanlang
3. GitHub repository ni tanlang
4. Build settings:
   - **Build command:** (bo'sh qoldiring)
   - **Publish directory:** `.` (nuqta)

### 3. Environment Variables
Netlify dashboard da Site settings > Environment variables ga o'ting va qo'shing:
- `BOT_TOKEN` = `7405580307:AAFyw0lxRAOiBxMhs_JyDLRKe7Qzxgp_SPE`
- `ADMIN_CHAT_ID` = `1533463274`

### 4. Deploy
Netlify avtomatik ravishda deploy qiladi. URL ni oling va test qiling.

## 🔧 Test Qilish

### Web-saytda:
1. Netlify URL da ochilgan saytda ro'yxatdan o'ting
2. Formani to'ldiring va "Ro'yxatdan O'tish" tugmasini bosing

### Telegram da:
1. Botga `/start` komandasini yuboring
2. Yangi ro'yxatdan o'tishda avtomatik xabar keladi

## 📁 Fayl Tuzilishi

```
/
├── index.html                 # Asosiy web-sayt
├── netlify.toml              # Netlify konfiguratsiyasi
└── netlify/
    └── functions/
        ├── webhook.py         # Serverless function
        └── requirements.txt   # Python paketlari
```

## ⚠️ Muhim Eslatmalar

1. **Bot Token:** Hech kimga bermang
2. **Admin Chat ID:** Faqat sizning ID ingizni qo'ying
3. **CORS:** Barcha domainlardan so'rovlarni qabul qiladi
4. **Database:** Netlify da SQLite ishlamaydi, shuning uchun faqat Telegram ga yuboriladi

## 🐛 Muammolar

**Function ishlamasa:**
- Environment variables ni tekshiring
- Netlify logs ni ko'ring
- Bot token ni tekshiring

**CORS xatoligi:**
- `netlify.toml` da headers ni tekshiring
- Function da headers ni tekshiring
