# 🚀 NETLIFY DEPLOY - TO'LIQ YO'RIQNOMA

## 📋 QADAM-BAQADAM KO'RSATMA

### 1️⃣ GitHub Repository Yaratish (Manual)

**Agar Git ishlamasa, quyidagi usulni ishlating:**

1. **GitHub.com** ga kiring
2. **"New repository"** tugmasini bosing
3. Repository nomini kiriting: `royxat-bot`
4. **"Create repository"** tugmasini bosing
5. **"uploading an existing file"** tugmasini bosing
6. Barcha fayllarni drag & drop qiling:
   - `index.html`
   - `netlify/` papkasi
   - `netlify.toml`
   - `README.md`
   - `DEPLOY_INSTRUCTIONS.md`
7. **"Commit changes"** tugmasini bosing

### 2️⃣ Netlify da Site Yaratish

1. **[Netlify.com](https://netlify.com)** ga kiring
2. **"New site from Git"** tugmasini bosing
3. **GitHub** ni tanlang
4. Repository ni tanlang: `royxat-bot`
5. **Build settings:**
   - **Build command:** (bo'sh qoldiring)
   - **Publish directory:** `.` (nuqta)
6. **"Deploy site"** tugmasini bosing

### 3️⃣ Environment Variables Qo'shish

Netlify dashboard da:
1. **Site settings** > **Environment variables** ga o'ting
2. **"Add variable"** tugmasini bosing
3. Quyidagi variables qo'shing:

```
BOT_TOKEN = 7405580307:AAFyw0lxRAOiBxMhs_JyDLRKe7Qzxgp_SPE
ADMIN_CHAT_ID = 1533463274
```

### 4️⃣ Deploy va Test

1. Netlify avtomatik deploy qiladi
2. URL ni oling: `https://your-site-name.netlify.app`
3. Saytda ro'yxatdan o'tishni sinab ko'ring

## 🎯 TEST QILISH

### Web-saytda:
1. Netlify URL da saytni oching
2. Formani to'ldiring:
   - **Ism:** Test
   - **Familiya:** User
   - **Email:** test@example.com
   - **Telefon:** +998 90 123 45 67
   - **Parol:** Test123456
   - **Parolni tasdiqlang:** Test123456
   - **Foydalanish shartlari** ✅
3. **"Ro'yxatdan O'tish"** tugmasini bosing

### Telegram da:
1. Botga `/start` yuboring
2. Yangi ro'yxatdan o'tishda avtomatik xabar keladi

## 🔧 MUAMMOLAR HAL QILINDI

✅ **Function xatoligi** - Yangi, sodda function yaratildi  
✅ **Environment variables** - To'g'ri sozlandi  
✅ **CORS headers** - Barcha domainlardan qabul qiladi  
✅ **Error handling** - Batafsil xatolik xabarlari  
✅ **Timeout** - 10 soniya timeout qo'shildi  
✅ **UI/UX** - Zamonaviy va chiroyli dizayn  
✅ **Validation** - Real-time form validatsiyasi  

## 📁 FAYL TUZILISHI

```
/
├── index.html                    # Asosiy web-sayt
├── netlify.toml                 # Netlify konfiguratsiyasi
├── README.md                    # Umumiy ma'lumot
├── DEPLOY_INSTRUCTIONS.md       # Deploy yo'riqnomasi
└── netlify/
    └── functions/
        ├── webhook.py           # Serverless function
        └── requirements.txt     # Python paketlari
```

## 🐛 DEBUG

**Function ishlamasa:**
1. Netlify dashboard > Functions ga o'ting
2. Function logs ni ko'ring
3. Environment variables ni tekshiring

**CORS xatoligi:**
1. Browser Developer Tools > Network tab
2. Request/Response headers ni tekshiring

## ⚠️ MUHIM ESLATMALAR

1. **Bot Token:** Hech kimga bermang
2. **Admin Chat ID:** Faqat sizning ID ingizni qo'ying
3. **Function:** Faqat Telegram ga xabar yuboradi (database yo'q)
4. **CORS:** Barcha domainlardan so'rovlarni qabul qiladi

## 🌐 URL STRUKTURASI

- **Web-sayt:** `https://your-site.netlify.app`
- **Function:** `https://your-site.netlify.app/.netlify/functions/webhook`

## 📱 BOT KOMANDALARI

- `/start` - Botni ishga tushirish
- `/help` - Yordam

---

**🎉 Tayyor! Endi Netlify ga deploy qiling va test qiling!**
