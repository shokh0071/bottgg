import asyncio
import google.generativeai as genai
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
import nest_asyncio

nest_asyncio.apply()

# 1. SOZLAMALAR
# Rasmdagi ...qqtg bilan tugaydigan kalitni ishlating (u yangiroq ko'rinyapti)
TOKEN = "8390997204:AAGizOuWdqKqlkbw7poA4nvH3fldq1l0sj8" 
API_KEY = "AIzaSyDgfLnVZYNhSrbPsF7SiyH_qhjHEDVqqtg" 

genai.configure(api_key=API_KEY)

# 2. JAVOB BERISH FUNKSIYASI
async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    print(f"📩 Xabar keldi: {user_text}")
    
    # Modellarni ketma-ket sinab ko'rish ro'yxati
    models_to_try = [
        'gemini-1.5-flash-latest', 
        'gemini-1.5-flash', 
        'gemini-pro'
    ]
    
    success = False
    for model_name in models_to_try:
        try:
            print(f"🔄 {model_name} modeli bilan urinish...")
            model = genai.GenerativeModel(model_name)
            response = model.generate_content(user_text)
            await update.message.reply_text(response.text)
            success = True
            print(f"✅ {model_name} muvaffaqiyatli javob berdi!")
            break # Javob olingach, sikldan chiqish
        except Exception as e:
            print(f"⚠️ {model_name} ishlamadi: {e}")
            continue
            
    if not success:
        await update.message.reply_text("Kechirasiz, hozircha barcha modellar band yoki limitda. Birozdan so'ng urinib ko'ring.")

# 3. ISHGA TUSHIRISH
async def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))
    print("🚀 Bot ishga tushdi! Telegramdan yozib ko'ring...")
    await app.run_polling()

if __name__ == "__main__":
    asyncio.run(main())