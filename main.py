main.py
import os
import telebot
import stripe


TOKEN = "8614496265:AAF1UxotY6bMulPdtfMDrKgKXJ3p-T0btk4"
stripe.api_key = os.environ.get('STRIPE_KEY')

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Bot Active ✅")

@bot.message_handler(commands=['check'])
def check(message):
    try:
        data = message.text.split()[1].split('|')
        res = stripe.Token.create(
            card={"number": data[0], "exp_month": int(data[1]), "exp_year": int(data[2]), "cvc": data[3]}
        )
        bot.reply_to(message, f"✅ Live\nCard: {res.card.brand}\nToken: {res.id}")
    except Exception as e:
        bot.reply_to(message, f"❌ Dead: {str(e)}")

bot.infinity_polling()
