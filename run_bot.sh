#!/bin/bash

echo "🚀 Telegram Bot va Ro'yxatdan O'tish Tizimini Ishga Tushirish"
echo "============================================================"

# Python paketlarini tekshirish
echo "📦 Python paketlarini tekshirish..."
if ! python3 -c "import telebot, flask" 2>/dev/null; then
    echo "❌ Kerakli paketlar topilmadi. O'rnatilmoqda..."
    pip3 install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "❌ Paketlarni o'rnatishda xatolik!"
        exit 1
    fi
    echo "✅ Paketlar muvaffaqiyatli o'rnatildi!"
else
    echo "✅ Barcha paketlar mavjud!"
fi

# Bot faylini tekshirish
if [ ! -f "telegram_bot.py" ]; then
    echo "❌ telegram_bot.py fayli topilmadi!"
    exit 1
fi

echo ""
echo "⚠️  DIQQAT: Avval bot sozlamalarini tekshiring!"
echo "1. telegram_bot.py da BOT_TOKEN ni o'zgartiring"
echo "2. admin_chat_id ni o'zgartiring"
echo "3. Keyin Enter bosing..."

read -p "Tayyor bo'lsangiz, Enter bosing: "

echo ""
echo "🚀 Bot ishga tushmoqda..."
echo "📱 Telegram da botingizni sinab ko'ring!"
echo "🌐 Web-sayt: index.html faylini brauzerda oching"
echo ""
echo "Botni to'xtatish uchun Ctrl+C bosing"
echo "============================================================"

python3 telegram_bot.py