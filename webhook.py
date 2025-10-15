import json
import os
from datetime import datetime
import requests

def handler(event, context):
    # CORS headers
    headers = {
        'Access-Control-Allow-Origin': '*',
        'Access-Control-Allow-Headers': 'Content-Type',
        'Access-Control-Allow-Methods': 'POST, OPTIONS'
    }
    
    # OPTIONS request uchun
    if event.get('httpMethod') == 'OPTIONS':
        return {
            'statusCode': 200,
            'headers': headers,
            'body': json.dumps({'status': 'OK'})
        }
    
    try:
        # Ma'lumotlarni olish
        body = event.get('body', '{}')
        data = json.loads(body)
        
        # Bot konfiguratsiyasi
        BOT_TOKEN = os.environ.get('BOT_TOKEN', '7405580307:AAFyw0lxRAOiBxMhs_JyDLRKe7Qzxgp_SPE')
        ADMIN_CHAT_ID = os.environ.get('ADMIN_CHAT_ID', '1533463274')
        
        # Telegram bot ga xabar yuborish
        notification = f"""🆕 Yangi Ro'yxatdan O'tish!

👤 Ism: {data.get('firstName', '')} {data.get('lastName', '')}
📧 Email: {data.get('email', '')}
📱 Telefon: {data.get('phone', '')}
📅 Vaqt: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
🌐 Manba: Netlify Web-sayt"""
        
        # Telegram API orqali xabar yuborish
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
        payload = {
            'chat_id': ADMIN_CHAT_ID,
            'text': notification
        }
        
        response = requests.post(url, json=payload, timeout=10)
        
        if response.status_code == 200:
            return {
                'statusCode': 200,
                'headers': headers,
                'body': json.dumps({
                    "success": True,
                    "message": "Ma'lumotlar muvaffaqiyatli yuborildi",
                    "id": datetime.now().strftime('%Y%m%d%H%M%S')
                })
            }
        else:
            return {
                'statusCode': 500,
                'headers': headers,
                'body': json.dumps({
                    "error": f"Telegram ga xabar yuborishda xatolik: {response.status_code}"
                })
            }
            
    except json.JSONDecodeError:
        return {
            'statusCode': 400,
            'headers': headers,
            'body': json.dumps({"error": "JSON formatida xatolik"})
        }
    except Exception as e:
        return {
            'statusCode': 500,
            'headers': headers,
            'body': json.dumps({"error": f"Server xatoligi: {str(e)}"})
        }