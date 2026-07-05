import telebot 
from config import token

from logic import Pokemon

bot = telebot.TeleBot(token) 

@bot.message_handler(commands=['go'])
def go(message):
    if message.from_user.username not in Pokemon.pokemons.keys():
        pokemon = Pokemon(message.from_user.username)
        bot.send_message(message.chat.id, pokemon.info())
        bot.send_photo(message.chat.id, pokemon.show_img())
    else:
        bot.reply_to(message, "Ты уже создал себе покемона")


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Привет! Я бот для игры в покемонов, скорее попробуй создать себе покемона, нажимай - /go")

@bot.message_handler(commands=['attack'])
def attack(message):
    if message.replay_to_message:
        my_username = message.from_user.username
        enemy_username = message.reply_to_message.from_user.username

        if enemy_username not in Pokemon.pokemons.keys():
            bot.reply_to(message, "У врага нет покемона")
            return
        if my_username not in Pokemon.pokemons.keys():
            bot.reply_to(message, "У вас нет покемона")
            return
        
        my_pokemon = Pokemon.pokemons[my_username]
        enemy_pokemon = Pokemon.pokemons[enemy_username]

        result = my_pokemon.attack(enemy_pokemon)

        bot.reply_to(message,result)
    else:
        bot.replay_to(message, "Нужно написать команду /attack в ответ на сообщение того, кого хотите атаковать")

@bot.message_handler(commands=['feed'])
def feed(message):
    my_username = message.from_user.username
    if my_username not in Pokemon.pokemons.keys():
            bot.reply_to(message, "У вас нет покемона")
            return
    my_pokemon = Pokemon.pokemons[my_username]

    result = my_pokemon.feed()
    bot.reply_to(message, result)


bot.infinity_polling(none_stop=True)

