# Netlify Deployment - Yangilangan Yo'riqnoma

## 🚀 Tez Deploy Qilish

### 1. GitHub Repository Yaratish
```bash
git init
git add .
git commit -m "Netlify uchun tayyor"
git remote add origin https://github.com/username/repository-name.git
git push -u origin main
```

### 2. Netlify da Site Yaratish
1. [Netlify](https://netlify.com) ga kiring
2. "New site from Git" ni tanlang
3. GitHub repository ni tanlang
4. Build settings:
   - **Build command:** (bo'sh qoldiring)
   - **Publish directory:** `.`

### 3. Environment Variables Qo'shish
Netlify dashboard da:
- Site settings > Environment variables ga o'ting
- Quyidagi variables qo'shing:

```
BOT_TOKEN = 7405580307:AAFyw0lxRAOiBxMhs_JyDLRKe7Qzxgp_SPE
ADMIN_CHAT_ID = 1533463274
```

### 4. Deploy va Test
1. Netlify avtomatik deploy qiladi
2. URL ni oling: `https://your-site-name.netlify.app`
3. Saytda ro'yxatdan o'tishni sinab ko'ring

## 🔧 Muammolar Hal Qilindi

✅ **Function xatoligi** - Yangi, sodda function yaratildi  
✅ **Environment variables** - To'g'ri sozlandi  
✅ **CORS headers** - Barcha domainlardan qabul qiladi  
✅ **Error handling** - Batafsil xatolik xabarlari  
✅ **Timeout** - 10 soniya timeout qo'shildi  

## 📱 Test Qilish

### Web-saytda:
1. Netlify URL da saytni oching
2. Formani to'ldiring:
   - Ism: Test
   - Familiya: User
   - Email: test@example.com
   - Telefon: +998 90 123 45 67
   - Parol: Test123456
   - Parolni tasdiqlang: Test123456
   - Foydalanish shartlari ✅
3. "Ro'yxatdan O'tish" tugmasini bosing

### Telegram da:
1. Botga `/start` yuboring
2. Yangi ro'yxatdan o'tishda avtomatik xabar keladi

## 🐛 Debug

**Function ishlamasa:**
1. Netlify dashboard > Functions ga o'ting
2. Function logs ni ko'ring
3. Environment variables ni tekshiring

**CORS xatoligi:**
1. Browser Developer Tools > Network tab
2. Request headers ni tekshiring
3. Response headers ni tekshiring

## 📁 Fayl Tuzilishi

```
/
├── index.html                    # Web-sayt
├── netlify.toml                 # Netlify konfiguratsiyasi
└── netlify/
    └── functions/
        ├── webhook.py           # Serverless function
        └── requirements.txt     # Python paketlari
```

## ⚠️ Muhim

1. **Bot Token:** Hech kimga bermang
2. **Admin Chat ID:** Faqat sizning ID ingizni qo'ying
3. **Function:** Faqat Telegram ga xabar yuboradi (database yo'q)
4. **CORS:** Barcha domainlardan so'rovlarni qabul qiladi
