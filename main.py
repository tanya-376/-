import telebot
import bot_logic
import gen_read
import hello

# Замени 'TOKEN' на токен твоего бота
# Этот токен ты получаешь от BotFather, чтобы бот мог работать
bot = telebot.TeleBot("8204230758:AAEs-uQgwAqmvjBUOFoiq8RBV9_jMefY2OQ")

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Здравствуй.")

@bot.message_handler(commands=["rule"])

def send_rules(message):
    bot.send_message(message.chat.id,hello.helloing())


@bot.message_handler(commands=["poll"])
def create_poll(message):
    bot.send_message(message.chat.id, "Тест по книгам")
    answer_options = ["Дюма", "Верн", "Крапивин", "Достоевский"]

    bot.send_poll(
        chat_id=message.chat.id,
        question="Кто написал книгу Таинственный остров?",
        options=answer_options,
        type="quiz",
        correct_option_id=1,
        is_anonymous=False,
    )

    answer_options = ["Три мушкетёра", "Маленький принц", "Пятнадцатилетний капитан", "Карабли и капитаны"]
    bot.send_poll(
        chat_id=message.chat.id,
        question="Дик Сэнд герой книги....",
