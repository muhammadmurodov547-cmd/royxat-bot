#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import json
import sqlite3
from datetime import datetime
from flask import Flask, request, jsonify
from flask_cors import CORS
import telebot
from telebot import types
import logging

# Bot konfiguratsiyasi
BOT_TOKEN = "7405580307:AAFyw0lxRAOiBxMhs_JyDLRKe7Qzxgp_SPE"
WEBHOOK_URL = "https://your-domain.com/webhook"

# Bot va Flask app yaratish
bot = telebot.TeleBot(BOT_TOKEN)
app = Flask(__name__)
CORS(app)

# Logging sozlash
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Ma'lumotlar bazasi yaratish
def init_database():
    conn = sqlite3.connect('registrations.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS registrations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            phone TEXT NOT NULL,
            password_hash TEXT NOT NULL,
            registration_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            status TEXT DEFAULT 'active'
        )
    ''')
    
    conn.commit()
    conn.close()
    logger.info("Ma'lumotlar bazasi yaratildi")

# Bot komandalari
@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_text = """
🤖 *Ro'yxatdan O'tish Botiga Xush Kelibsiz!*

Bu bot orqali siz:
• Yangi ro'yxatdan o'tganlarni ko'rishingiz mumkin
• Statistik ma'lumotlarni olishingiz mumkin
• Ro'yxatdan o'tganlarni boshqarishingiz mumkin

📋 *Mavjud komandalar:*
/registrations - Barcha ro'yxatdan o'tganlarni ko'rish
/stats - Statistik ma'lumotlar
/help - Yordam

Bot faol! Yangi ro'yxatdan o'tganlar avtomatik ravishda saqlanadi.
    """
    bot.reply_to(message, welcome_text, parse_mode='Markdown')

@bot.message_handler(commands=['help'])
def send_help(message):
    help_text = """
📖 *Yordam*

🔹 /start - Botni ishga tushirish
🔹 /registrations - Ro'yxatdan o'tganlarni ko'rish
🔹 /stats - Statistik ma'lumotlar
🔹 /help - Bu yordam xabari

Bot web-sayt orqali kelgan ro'yxatdan o'tish ma'lumotlarini avtomatik saqlaydi.
    """
    bot.reply_to(message, help_text, parse_mode='Markdown')

@bot.message_handler(commands=['registrations'])
def show_registrations(message):
    try:
        conn = sqlite3.connect('registrations.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT first_name, last_name, email, phone, registration_date 
            FROM registrations 
            ORDER BY registration_date DESC 
            LIMIT 10
        ''')
        
        registrations = cursor.fetchall()
        conn.close()
        
        if not registrations:
            bot.reply_to(message, "❌ Hozircha ro'yxatdan o'tganlar yo'q")
            return
        
        response = "📋 *So'nggi 10 ta ro'yxatdan o'tganlar:*\n\n"
        
        for i, reg in enumerate(registrations, 1):
            first_name, last_name, email, phone, reg_date = reg
            response += f"{i}. *{first_name} {last_name}*\n"
            response += f"   📧 {email}\n"
            response += f"   📱 {phone}\n"
            response += f"   📅 {reg_date}\n\n"
        
        bot.reply_to(message, response, parse_mode='Markdown')
        
    except Exception as e:
        logger.error(f"Xatolik: {e}")
        bot.reply_to(message, "❌ Ma'lumotlarni olishda xatolik yuz berdi")

@bot.message_handler(commands=['stats'])
def show_stats(message):
    try:
        conn = sqlite3.connect('registrations.db')
        cursor = conn.cursor()
        
        # Jami ro'yxatdan o'tganlar soni
        cursor.execute('SELECT COUNT(*) FROM registrations')
        total_count = cursor.fetchone()[0]
        
        # Bugungi ro'yxatdan o'tganlar
        cursor.execute('''
            SELECT COUNT(*) FROM registrations 
            WHERE DATE(registration_date) = DATE('now')
        ''')
        today_count = cursor.fetchone()[0]
        
        # O'tgan haftadagi ro'yxatdan o'tganlar
        cursor.execute('''
            SELECT COUNT(*) FROM registrations 
            WHERE registration_date >= datetime('now', '-7 days')
        ''')
        week_count = cursor.fetchone()[0]
        
        conn.close()
        
        stats_text = f"""
📊 *Statistik Ma'lumotlar*

🔹 *Jami ro'yxatdan o'tganlar:* {total_count}
🔹 *Bugungi:* {today_count}
🔹 *O'tgan hafta:* {week_count}

📅 *Oxirgi yangilanish:* {datetime.now().strftime('%Y-%m-%d %H:%M')}
        """
        
        bot.reply_to(message, stats_text, parse_mode='Markdown')
        
    except Exception as e:
        logger.error(f"Xatolik: {e}")
        bot.reply_to(message, "❌ Statistikani olishda xatolik yuz berdi")

# Webhook uchun Flask endpoint
@app.route('/webhook', methods=['POST', 'OPTIONS'])
def webhook():
    # CORS preflight request uchun
    if request.method == 'OPTIONS':
        response = jsonify({'status': 'OK'})
        response.headers.add('Access-Control-Allow-Origin', '*')
        response.headers.add('Access-Control-Allow-Headers', 'Content-Type')
        response.headers.add('Access-Control-Allow-Methods', 'POST, OPTIONS')
        return response
    
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({"error": "Ma'lumot yo'q"}), 400
        
        # Ma'lumotlarni bazaga saqlash
        conn = sqlite3.connect('registrations.db')
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO registrations (first_name, last_name, email, phone, password_hash)
                VALUES (?, ?, ?, ?, ?)
            ''', (
                data.get('firstName', ''),
                data.get('lastName', ''),
                data.get('email', ''),
                data.get('phone', ''),
                data.get('password', '')
            ))
            
            conn.commit()
            registration_id = cursor.lastrowid
            
            # Adminlarga xabar yuborish
            admin_chat_id = "1533463274"
            
            notification = f"""
🆕 *Yangi Ro'yxatdan O'tish!*

👤 *Ism:* {data.get('firstName')} {data.get('lastName')}
📧 *Email:* {data.get('email')}
📱 *Telefon:* {data.get('phone')}
🆔 *ID:* #{registration_id}
📅 *Vaqt:* {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            """
            
            bot.send_message(admin_chat_id, notification, parse_mode='Markdown')
            
            conn.close()
            
            response = jsonify({
                "success": True,
                "message": "Ma'lumotlar muvaffaqiyatli saqlandi",
                "id": registration_id
            })
            response.headers.add('Access-Control-Allow-Origin', '*')
            return response
            
        except sqlite3.IntegrityError:
            conn.close()
            response = jsonify({"error": "Bu email allaqachon mavjud"})
            response.headers.add('Access-Control-Allow-Origin', '*')
            return response, 400
            
    except Exception as e:
        logger.error(f"Webhook xatoligi: {e}")
        response = jsonify({"error": "Server xatoligi"})
        response.headers.add('Access-Control-Allow-Origin', '*')
        return response, 500

# Botni ishga tushirish
def run_bot():
    try:
        # Ma'lumotlar bazasini ishga tushirish
        init_database()
        
        logger.info("Bot ishga tushdi!")
        bot.polling(none_stop=True, interval=1, timeout=20)
        
    except Exception as e:
        logger.error(f"Bot ishga tushmadi: {e}")
        try:
            bot.stop_polling()
        except:
            pass

# Flask serverni ishga tushirish
def run_webhook():
    app.run(host='0.0.0.0', port=5001, debug=True)

if __name__ == '__main__':
    # Bot va webhook ni parallel ishga tushirish
    import threading
    
    # Bot ni alohida thread da ishga tushirish
    bot_thread = threading.Thread(target=run_bot)
    bot_thread.daemon = True
    bot_thread.start()
    
    # Flask serverni ishga tushirish
    run_webhook()