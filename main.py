import random
import asyncio
import logging
import os
from dotenv import load_dotenv

from aiogram import Bot, Dispatcher, F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, InlineKeyboardButton, InlineKeyboardMarkup, CallbackQuery
from lexicon.lexicon_1 import LEXICON_RU


load_dotenv()

bot_token = os.getenv('BOT_TOKEN')
channel_id = os.getenv('CHANNEL_ID')

bot = Bot(token=bot_token)
dp = Dispatcher()

CHANNEL_ID = channel_id

choose_theme = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="1. Город и инфраструктура", callback_data="city")],
    [InlineKeyboardButton(text="2. Работа и профессии", callback_data="work")],
    [InlineKeyboardButton(text="3. Путешествия и отдых", callback_data="trip")]
])
# Клавиатуры выбора количества игроков и показа/сокрытия роли
keyboard_players = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text=str(i), callback_data=f"num_{i}") for i in range(3, 11)], 
    [InlineKeyboardButton(text="Назад в главное меню", callback_data="back_to_home"), InlineKeyboardButton(text='Подсказки', callback_data='advice')]
])

back_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Назад', callback_data='back_to_menu')]
])

keyboard_show = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Показать", callback_data="show_role"), InlineKeyboardButton(text='Новая игра', callback_data='new_game')]
])

keyboard_hide = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Скрыть", callback_data="hide_role"), InlineKeyboardButton(text='Новая игра', callback_data='new_game')]
])

# Словарь состояний игры
current_game_state = {"players_count": None, "current_player": None}

# Список возможных ролей
ROLES = []

# Проверяем подписку пользователя на канал
def check_sub_member(chat_member):
    if chat_member.status != 'left':
        return True
    else:
        return False
    

@dp.message(CommandStart())
async def start_handler(message:Message):
    if check_sub_member(await bot.get_chat_member(chat_id=CHANNEL_ID, user_id=message.from_user.id)):
        await message.answer(text=LEXICON_RU['start'])
        await message.answer(text='Выберите тематику', reply_markup=choose_theme)
    else:
        await message.answer(text=LEXICON_RU['not_sub'], parse_mode=ParseMode.HTML)

@dp.message(Command('about_dev'))
async def about_dev_handler(message: Message):
    await message.answer(text=LEXICON_RU['about_dev'], parse_mode=ParseMode.HTML)

@dp.message(Command('rules'))
async def rules_handler(message: Message):
    await message.answer(text=LEXICON_RU['rules'], parse_mode=ParseMode.HTML)

@dp.callback_query(F.data == 'back_to_home')
async def right_back(callback: CallbackQuery):
    await callback.message.edit_reply_markup(reply_markup=choose_theme)

@dp.callback_query(F.data == 'city')
async def call_city(callback: CallbackQuery):
    current_game_state["theme"] = "city"  # Сохраняем тему
    await callback.message.edit_text(
        'Выберите количество участников',
        reply_markup=keyboard_players
    )
    await callback.answer()

@dp.callback_query(F.data == 'work')
async def call_work(callback: CallbackQuery):
    current_game_state["theme"] = "work"  # Сохраняем тему
    await callback.message.edit_text(
        'Выберите количество участников',
        reply_markup=keyboard_players
    )
    await callback.answer()

@dp.callback_query(F.data == 'trip')
async def call_work(callback: CallbackQuery):
    current_game_state["theme"] = "relax"  # Сохраняем тему
    await callback.message.edit_text(
        'Выберите количество участников',
        reply_markup=keyboard_players
    )
    await callback.answer()

@dp.callback_query(F.data == 'new_game')
async def new_game(callback: CallbackQuery):
    # 1. Очищаем состояние игры
    current_game_state.clear()
    global ROLES
    ROLES = []

    # 2. Проверяем подписку (как в start_handler)
    try:
        chat_member = await bot.get_chat_member(chat_id=CHANNEL_ID, user_id=callback.from_user.id)
        is_subscribed = chat_member.status != 'left'
    except Exception as e:
        await callback.answer("Ошибка проверки подписки. Попробуйте снова.")
        return

    # 3. Отправляем стартовое сообщение и клавиатуру
    if is_subscribed:
        await callback.message.edit_text(
            text=LEXICON_RU['start'],
            reply_markup=choose_theme,
            parse_mode=ParseMode.HTML
        )
    else:
        await callback.message.edit_text(
            text=LEXICON_RU['not_sub'],
            parse_mode=ParseMode.HTML
        )

    await callback.answer()  # Убираем "часы" с кнопки



@dp.callback_query(F.data == 'advice')
async def get_advice(callback:CallbackQuery):
    if current_game_state['theme'] == 'city':
        message = '1. Возможные слова в категории "Город и инфраструктура":\n'
        for item in LEXICON_RU['city_theme']:
            message += f"• {item}\n"
        await callback.message.edit_text(message, reply_markup=back_kb)
    elif current_game_state['theme'] == 'work':
        message = '2. Возможные слова в категории "Работа и профессии":\n'
        for item in LEXICON_RU['work_theme']:
            message += f"• {item}\n"
        await callback.message.edit_text(message, reply_markup=back_kb)
    elif current_game_state['theme'] == 'relax':
        message = '3. Возможные слова в категории "Путешествия и отдых":\n'
        for item in LEXICON_RU['relax_theme']:
            message += f"• {item}\n"
        await callback.message.edit_text(message, reply_markup=back_kb)



@dp.callback_query(F.data == 'back_to_menu')
async def back_to_menu(callback: CallbackQuery):
    theme = current_game_state.get("theme")
    
    if not theme:
        # Если тема не выбрана (маловероятно, но на всякий случай)
        await callback.message.edit_text(
            text=LEXICON_RU['start'],
            reply_markup=choose_theme
        )
        return

    # Определяем, откуда пришли:
    # - Если в сообщении есть текст про количество участников → уже в выборе числа
    # - Если текст про подсказки → из подсказок
    current_text = callback.message.text

    if "Выберите количество участников" in current_text:
        # Уже находимся в меню выбора числа — ничего не меняем (странный кейс, но пусть будет)
        await callback.answer()
        return
    elif "Возможные слова в категории" in current_text:
        # Пришли из подсказок → возвращаем в выбор числа игроков
        await callback.message.edit_text(
            text='Выберите количество участников',
            reply_markup=keyboard_players
        )
    else:
        # Общий случай: возвращаем в выбор числа игроков (например, после ошибки)
        await callback.message.edit_text(
            text='Выберите количество участников',
            reply_markup=keyboard_players
        )

    await callback.answer()



# Обработка выбора количества игроков
@dp.callback_query(lambda call: call.data.startswith('num_'))
async def choose_num_players(call: CallbackQuery):
    # Получаем число игроков
    players_count = int(call.data.split('_')[1])
    
    # Берём сохранённую тему (должна быть установлена ранее)
    theme = current_game_state.get("theme")
    if not theme:
        await call.answer("Ошибка: тема не выбрана!")
        return

    # Сохраняем состояние
    current_game_state["players_count"] = players_count
    current_game_state["current_player"] = 1
    global ROLES

    # Выбираем список локаций по теме
    if theme == 'city':
        locations = LEXICON_RU['city_theme']
    elif theme == 'work':
        locations = LEXICON_RU['work_theme']
    elif theme == 'relax':
        locations = LEXICON_RU['relax_theme']
    else:
        await call.answer("Ошибка: неизвестная тема!")
        return

    # Берём случайную локацию из выбранного списка
    choose_bot = random.choice(locations)

    # Формируем роли: (players_count - 1) раз локация + 'Шпион'
    ROLES = [choose_bot] * (players_count - 1) + ['Шпион']
    random.shuffle(ROLES)

    # Уведомляем пользователя и переходим к игре
    await ask_current_player(call.from_user.id)
    await call.answer()


# Посылка сообщения текущему игроку
async def ask_current_player(user_id):
    player_index = current_game_state["current_player"]
    await bot.send_message(user_id,
                           f"Игрок {player_index}, нажмите \"Показать\", чтобы узнать свою роль",
                           reply_markup=keyboard_show)

# Обработка нажатия кнопки "Показать"
@dp.callback_query(lambda call: call.data == 'show_role')
async def show_role(call: CallbackQuery):
    player_index = current_game_state["current_player"]
    role = ROLES[player_index - 1]  # Определяем роль текущего игрока
    await call.message.edit_text(f"Ваша роль: {role}",
                                 reply_markup=keyboard_hide)
    await call.answer()

# Обработка нажатия кнопки "Скрыть"
@dp.callback_query(lambda call: call.data == 'hide_role')
async def hide_role(call: CallbackQuery):
    player_index = current_game_state["current_player"]
    await call.message.edit_text(f"Игрок {player_index}, ваша роль скрыта.")
    next_player_index = player_index + 1
    if next_player_index > current_game_state["players_count"]:
        await call.message.answer("Все игроки получили свои роли!\nНачните обсуждение.")
    else:
        current_game_state["current_player"] = next_player_index
        await ask_current_player(call.from_user.id)
    await call.answer()

# Основной цикл запуска бота
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())