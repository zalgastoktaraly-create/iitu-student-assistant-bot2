from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

# Главное меню

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🎓 FAQ"),
            KeyboardButton(text="📞 Контакты")
        ],
        [
            KeyboardButton(text="🗺 Карта корпусов"),
            KeyboardButton(text="🎉 События")
        ],
        [
            KeyboardButton(text="💰 Стипендии"),
            KeyboardButton(text="📊 Расчет оценки")
        ],
        [
            KeyboardButton(text="🎯 GPA калькулятор")
        ],
        [
            KeyboardButton(text="🔗 Полезные ссылки")
        ]
    ],
    resize_keyboard=True
)

# FAQ

faq_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="❓ Где находится офис регистратора?")],
        [KeyboardButton(text="❓ Как посмотреть расписание?")],
        [KeyboardButton(text="❓ Как узнать свои оценки?")],
        [KeyboardButton(text="❓ Как восстановить пароль от Platonus?")],
        [KeyboardButton(text="❓ Как получить транскрипт?")],
        [KeyboardButton(text="❓ Как получить справку об обучении?")],
        [KeyboardButton(text="⬅ Назад")]
    ],
    resize_keyboard=True
)

# Контакты

contacts_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🎓 Приемная комиссия")],
        [KeyboardButton(text="🏢 Офис регистратора")],
        [KeyboardButton(text="💻 IT-поддержка")],
        [KeyboardButton(text="📚 Библиотека контакт")],
        [KeyboardButton(text="🏫 Кафедры")],
        [KeyboardButton(text="⬅ Назад")]
    ],
    resize_keyboard=True
)

# Карта

map_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🏢 Главный корпус")],
        [KeyboardButton(text="🏫 Второй корпус")],
        [KeyboardButton(text="🏀 Спортзал")],
        [KeyboardButton(text="⬅ Назад")]
    ],
    resize_keyboard=True
)