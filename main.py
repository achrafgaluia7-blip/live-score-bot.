import os
import requests
import asyncio
from telegram import Bot

# الكود سيأخذ التوكنات من إعدادات Render تلقائياً
TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")
APIFY_TOKEN = os.environ.get("APIFY_TOKEN")
DATASET_ID = "wZKW99Y2ILB4WceF5"

async def main():
    if not TELEGRAM_TOKEN or not CHAT_ID or not APIFY_TOKEN:
        print("تنبيه: تأكد من ضبط متغيرات البيئة في Render")
        return

    bot = Bot(token=TELEGRAM_TOKEN)
    print("🚀 البوت يعمل الآن...")
    
    while True:
        try:
            url = f"https://api.apify.com/v2/datasets/{DATASET_ID}/items?token={APIFY_TOKEN}"
            response = requests.get(url)
            data = response.json()
            
            if isinstance(data, list):
                for match in data:
                    time_str = str(match.get('status_time', '0'))
                    # استخراج الدقيقة كرقم
                    minute = int(''.join(filter(str.isdigit, time_str))) if any(i.isdigit() for i in time_str) else 0
                    
                    if minute >= 75:
                        home = match.get('home_team', 'Unknown')
                        away = match.get('away_team', 'Unknown')
                        msg = f"⚽ {home} vs {away} | الدقيقة: {minute}"
                        await bot.send_message(chat_id=CHAT_ID, text=msg)
            
            await asyncio.sleep(300) # فحص كل 5 دقائق
        except Exception as e:
            print(f"خطأ: {e}")
            await asyncio.sleep(60)

if __name__ == '__main__':
    asyncio.run(main())

