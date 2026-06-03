from aiogram import Router
from aiogram.types import Message

from menu import (
    main_menu,
    faq_menu,
    contacts_menu,
    map_menu
)

router = Router()


@router.message()
async def handler(message: Message):

    text = message.text


    if text == "⬅ Назад":

        await message.answer(
            "Главное меню",
            reply_markup=main_menu
        )


    elif text == "🎓 FAQ":

        await message.answer(
            "❓ Часто задаваемые вопросы студентов МУИТ",
            reply_markup=faq_menu
        )

    elif text == "❓ Где находится офис регистратора?":

        await message.answer(
            "🏢 Офис Регистратора находится в главном корпусе МУИТ.\n"
            "Внутренний номер: 2065."
        )

    elif text == "❓ Как посмотреть расписание?":

        await message.answer(
            "📅 Расписание занятий доступно в системе Platonus."
        )

    elif text == "❓ Как узнать свои оценки?":

        await message.answer(
            "📊 Все оценки, РК и итоговые баллы "
            "можно посмотреть в системе Platonus."
        )

    elif text == "❓ Как восстановить пароль от Platonus?":

        await message.answer(
            "💻 Для восстановления пароля обратитесь "
            "в IT-поддержку.\n\n"
            "📧 aseysenbekova@iitu.edu.kz\n"
            "📞 2448372"
        )

    elif text == "❓ Как получить транскрипт?":

        await message.answer(
            "📄 Для получения транскрипта обратитесь "
            "в Офис Регистратора."
        )

    elif text == "❓ Как получить справку об обучении?":

        await message.answer(
            "📑 Справку об обучении можно получить "
            "через Офис Регистратора."
        )


    elif text == "📞 Контакты":

        await message.answer(
            "Выберите подразделение:",
            reply_markup=contacts_menu
        )

    elif text == "🎓 Приемная комиссия":

        await message.answer(
            "🎓 Приемная комиссия\n\n"
            "Ардак Мухамедиева\n"
            "📧 reception@iitu.edu.kz\n"
            "📞 87073433535\n"
            "📞 87477320000"
        )

    elif text == "🏢 Офис регистратора":

        await message.answer(
            "🏢 Офис Регистратора\n\n"
            "Разия Киикбаева\n"
            "Внутренний номер: 2065"
        )

    elif text == "💻 IT-поддержка":

        await message.answer(
            "💻 IT-поддержка\n\n"
            "Асель Сейсенбекова\n"
            "📧 aseysenbekova@iitu.edu.kz\n"
            "📞 2448372"
        )

    elif text == "📚 Библиотека контакт":

        await message.answer(
            "📚 Библиотека\n\n"
            "Жанна Сарсенбаева\n"
            "📧 zh.sarsenbayeva@iitu.edu.kz\n"
            "📞 3308569"
        )

    elif text == "🏫 Кафедры":

        await message.answer(
            "🏫 Кафедры МУИТ\n\n"
            "• Компьютерная инженерия\n"
            "• Кибербезопасность\n"
            "• Информационные системы\n"
            "• Математическое и компьютерное моделирование\n"
            "• Экономика и бизнес\n"
            "• Языки"
        )


    elif text == "🗺 Карта корпусов":

        await message.answer(
            "Выберите корпус:",
            reply_markup=map_menu
        )

    elif text == "🏢 Главный корпус":

        await message.answer(
            "🏢 Главный корпус МУИТ\n\n"
            "📍 Манаса 34/1\n\n"
            "Маршрут:\n"
            "https://maps.google.com/?q=Манаса+34/1+Алматы"
        )

    elif text == "🏫 Второй корпус":

        await message.answer(
            "🏫 Второй корпус МУИТ\n\n"
            "📍 Проспект Абая 52В\n\n"
            "Маршрут:\n"
            "https://maps.google.com/?q=Абая+52В+Алматы"
        )

    elif text == "🏀 Спортзал":

        await message.answer(
            "🏀 Спортзал МУИТ\n\n"
            "📍 Ауэзова 145Д\n\n"
            "Маршрут:\n"
            "https://maps.google.com/?q=Ауэзова+145Д+Алматы"
        )


    elif text == "🎉 События":

        await message.answer(
            "🎉 События МУИТ\n\n"
            "🎓 Прием абитуриентов\n"
            "Период: Июнь – Август\n\n"
            "🌿 Наурыз Мейрамы\n"
            "Дата: 22 марта\n\n"
            "🎉 Посвящение в студенты\n"
            "Период: Сентябрь\n\n"
            "🏆 День открытых дверей\n"
            "Для абитуриентов и родителей"
        )


    elif text == "💰 Стипендии":

        await message.answer(
            "💰 Виды стипендий\n\n"
            "• Государственная стипендия\n"
            "• Повышенная стипендия\n"
            "• Президентская стипендия\n"
            "• Социальная поддержка студентов"
        )


    elif text == "🔗 Полезные ссылки":

        await message.answer(
            "🔗 Полезные ссылки\n\n"
            "🌐 Сайт МУИТ:\n"
            "https://iitu.edu.kz\n\n"
            "📚 Moodle:\n"
            "https://moodle.iitu.kz\n\n"
            "🎓 Platonus:\n"
            "https://platonus.iitu.kz"
        )


    elif text == "📊 Расчет оценки":

        await message.answer(
            "Введите:\n\n"
            "РК1 РК2 Final\n\n"
            "Пример:\n"
            "30 40 80"
        )


    elif text == "🎯 GPA калькулятор":

        await message.answer(
            "Введите оценки через пробел.\n\n"
            "Пример:\n"
            "A A- B+ B"
        )

    else:

        try:

            grades = text.upper().split()

            points = {
                "A": 4.0,
                "A-": 3.67,
                "B+": 3.33,
                "B": 3.0,
                "B-": 2.67,
                "C+": 2.33,
                "C": 2.0,
                "C-": 1.67,
                "D+": 1.33,
                "D": 1.0,
                "F": 0.0
            }

            if grades[0] in points:

                total = sum(points[g] for g in grades)
                gpa = total / len(grades)

                await message.answer(
                    f"🎯 Ваш GPA: {gpa:.2f}"
                )

            else:

                rk1, rk2, final = map(float, text.split())

                result = ((rk1 + rk2) / 2) * 0.6 + final * 0.4

                await message.answer(
                    f"📊 Результат\n\n"
                    f"РК1: {rk1}\n"
                    f"РК2: {rk2}\n"
                    f"Final: {final}\n\n"
                    f"Итоговая оценка: {result:.2f}"
                )

        except:
            await message.answer(
                "Пожалуйста, выберите пункт меню."
            )