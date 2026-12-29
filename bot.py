import telebot
from groq import Groq

TELEGRAM_TOKEN = "9024105989:AAHU9fzADn0v0Cs8PCQABIF_AegX6-VuLxA"
GROQ_API_KEY = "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"

client = Groq(api_key=GROQ_API_KEY)
bot = telebot.TeleBot(TELEGRAM_TOKEN)

models = [m.id for m in client.models.list().data if ("llama" in m.id or "qwen" in m.id) and "guard" not in m.id]
ACTIVE_MODEL = models[0] if models else "llama-3.3-70b-versatile"

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Assalomu alaykum! Men EduAI Uz — AI IELTS/CEFR Writing tekshiruvchi startap botman.\n\nIngliz tilidagi inshoingizni (Essay) yuboring, men uni baholab, xatolaringizni tushuntirib beraman!")

@bot.message_handler(func=lambda message: True)
def check_essay(message):
    bot.send_message(message.chat.id, "⏳ Insho AI tomonidan tahlil qilinmoqda...")
    try:
        prompt = f"""
        Sen tajribali IELTS va CEFR imtihon oluvchisisisan. Quyidagi ingliz tilidagi matnni qisqa, lo'nda va tushunarli qilib tekshir (javob 2000 belgidan oshmasin):
        1. Taxminiy IELTS/CEFR darajasi (balli).
        2. Grammatik va leksik xatolar tahlili.
        3. C1 darajadagi mukammal variant.
        Javobni O'ZBEK TILIDA yoz.
        
        Matn: {message.text}
        """
        chat_completion = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model=ACTIVE_MODEL,
        )
        javob = chat_completion.choices[0].message.content
        for i in range(0, len(javob), 4000):
            bot.reply_to(message, javob[i:i+4000])
    except Exception as e:
        bot.reply_to(message, f"Xatolik yuz berdi: {str(e)}")

bot.polling()
