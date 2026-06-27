import telebot
from telebot import types
import requests
import re
import sys
from content import *

TOKEN = '8864799553:AAH9_981XsiLWigb_1gtMpCWUk15ngwjwkE'
bot = telebot.TeleBot(TOKEN)

DEBUG = False
if len(sys.argv) > 1:
    if sys.argv[1].lower() == "debug":
        DEBUG = True
        print("DEBUG MODE ENABLED")

def main_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True,row_width=2)
    buttons = [
        "О себе",
        "Моя цель",
        "Как я пришла в IT",
        "Мой ментор",
        "Точка А → Точка Б",
        "Хобби",
        "Лучшие работы",
        "GitHub",
        "Фото котика",
        "Случайный факт"]
    markup.add(*buttons)
    return markup

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "Добро пожаловать! Здесь ты можешь узнать немного обо мне.",
        reply_markup=main_menu()
    )

def works_keyboard():
    markup = types.InlineKeyboardMarkup()
    btn1 = types.InlineKeyboardButton(
        "Камень-Ножницы-Бумага",
        callback_data="rps"
    )
    btn2 = types.InlineKeyboardButton(
        "Dino Game",
        callback_data="dino"
    )
    btn3 = types.InlineKeyboardButton(
        "Telegram Бот",
        callback_data="tg"
    )
    markup.add(btn1)
    markup.add(btn2)
    markup.add(btn3)
    return markup

@bot.message_handler(commands=["help"])
def help_command(message):
    bot.send_message(message.chat.id, HELP_TEXT)

@bot.message_handler(commands=["check"])
def check_name(message):
    try:
        text = message.text.replace("/check","").strip()
        if not text:
            bot.reply_to(message,"Например:\n/check Даяна")
            return
        pattern = r"^[А-Яа-яA-Za-zЁё ]+$"
        if re.fullmatch(pattern, text):
            bot.reply_to(message,f"Имя прошло проверку.")
        else:
            bot.reply_to(message,"Имя должно содержать только буквы.")
    except Exception as e:
        bot.reply_to(message,"Ошибка проверки.")
        if DEBUG:
            print(e)

def get_fact():
    try:
        url = "https://uselessfacts.jsph.pl/api/v2/facts/random"
        response = requests.get(url,timeout=10)
        data = response.json()
        return data["text"]
    except:
        return "Не удалось получить факт."

@bot.message_handler(func=lambda message: True)
def menu(message):
    try:
        text = message.text
        if text == "О себе":
            bot.send_message(message.chat.id,ABOUT)
        elif text == "Моя цель":
            bot.send_message(message.chat.id,GOAL)
        elif text == "Как я пришла в IT":
            bot.send_message(message.chat.id,IT_PATH)
        elif text == "Мой ментор":
            bot.send_message(message.chat.id,MENTOR)
        elif text == "Точка А → Точка Б":
            bot.send_message(message.chat.id,PROGRESS)
        elif text == "Хобби":
            bot.send_message(message.chat.id,HOBBY)
        elif text == "GitHub":
            bot.send_message(message.chat.id,GITHUB)
        elif text == "Лучшие работы":
            bot.send_message(message.chat.id,"Выберите работу:",reply_markup=works_keyboard())
        elif text == "Случайный факт":
            bot.send_message(message.chat.id,get_fact())
        elif text == "Фото котика":
            try:
                photo = open("cat.jpg","rb")
                bot.send_photo(message.chat.id,photo,caption="Это моя кошечка, по кличке Юки!")
            except:
                bot.send_message(message.chat.id,"Файл cat.jpg не найден")
    except Exception as e:
        bot.send_message(message.chat.id,"Произошла ошибка.")
        if DEBUG:
            print(e)

@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    try:
        if call.data == "rps":
            photo = open("rps.png","rb")
            bot.send_photo(call.message.chat.id,photo,caption=RPS_TEXT)
        elif call.data == "dino":
            photo = open("dino.png","rb")
            bot.send_photo(call.message.chat.id,photo,caption=DINO_TEXT)
        elif call.data == "tg":
            photo = open("telegram_bot.png","rb")
            bot.send_photo(call.message.chat.id,photo,caption=BOT_TEXT)
        bot.answer_callback_query(call.id)
    except Exception as e:
        bot.send_message(call.message.chat.id,"Не удалось открыть проект.")
        if DEBUG:
            print(e)

bot.infinity_polling()