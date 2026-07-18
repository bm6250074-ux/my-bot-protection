import os
import time
from flask import Flask, request
import telebot
from telebot import types

BOT_TOKEN = "8986543081:AAEjglcVFKFbM_yULwhOmyhma-1vAY9fB7Y"
bot = telebot.TeleBot(BOT_TOKEN)

app = Flask(__name__)

# إعدادات البوت الافتراضية
bot_settings = {
    "welcome_msg": "أهلاً بك يا {name} في مجموعتنا! 🌹",
    "bye_msg": "المستخدم {name} غادر المجموعة. 😢",
    "rules": "لا توجد قوانين محددة بعد. استخدم لوحة التحكم لإضافتها.",
    "banned_words": ["شتيمة1", "شتيمة2"]
}

@app.route('/' + BOT_TOKEN, methods=['POST'])
def getMessage():
    json_string = request.get_data().decode('utf-8')
    update = telebot.types.Update.de_json(json_string)
    bot.process_new_updates([update])
    return "!", 200

@app.route("/")
def webhook():
    bot.remove_webhook()
    # استبدل الرابط أدناه برابط موقعك من Vercel فور صدوره
    # bot.set_webhook(url='https://your-project.vercel.app/' + BOT_TOKEN)
    return "البوت يعمل بنجاح!", 200

# أكتب بقية كود الحماية والترحيب هنا (نفس الكود الكبير السابق)
@bot.message_handler(content_types=['new_chat_members'])
def welcome_members(message):
    for member in message.new_chat_members:
        name = member.first_name
        final_msg = bot_settings["welcome_msg"].replace("{name}", name)
        bot.reply_to(message, final_msg)

@bot.message_handler(func=lambda message: True)
def protect_group(message):
    for word in bot_settings["banned_words"]:
        if word in message.text:
            bot.delete_message(message.chat.id, message.message_id)
            return
