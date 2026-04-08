import telebot

# Встав сюди свій НОВИЙ токен
bot = telebot.TeleBot('8735218714:AAGFJZ97UibZaDyeXc8KZ1ZtHtJ63IkGqmM')

# Твоя функція (верстат), яку ми писали раніше
def run_line(total_bottles): 
    lab_count = 0
    for i in range(1, total_bottles + 1):
        if i % 5 == 0:
            lab_count = lab_count + 1
    return lab_count

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привіт! Я бот для контролю якості на лінії розливу. Готовий до роботи!")

@bot.message_handler(content_types=['text'])
def analyze_text(message):
    text = message.text # Зберігаємо текст користувача у змінну для зручності

    if text == "Статус":
        bot.reply_to(message, "Лінія розливу працює в штатному режимі. Температура в нормі.")
        
    # Нова логіка: якщо текст починається зі слова "План "
    elif text.startswith("План "):
        # Розрізаємо текст і беремо цифру
        words = text.split() 
        number_str = words[1] 
        
        # Перетворюємо текст на число
        total_bottles = int(number_str)
        
        # Викликаємо твою функцію і передаємо їй це число
        lab_bottles = run_line(total_bottles)
        
        # Формуємо відповідь (буква f перед лапками дозволяє вставляти змінні прямо в текст)
        reply = (
            f"📋 <b>План виробництва</b>\n"
            f"Загальний об'єм: {total_bottles}\n"
            f"Контроль якості: {lab_bottles}"
        )
        bot.reply_to(message, reply, parse_mode='HTML')
        
    else:
        bot.reply_to(message, "Я розумію тільки 'Статус' або команди формату 'План 50'.")

print("Бот запущений! Чекаю команд...")
bot.polling(none_stop=True)