from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, CallbackQuery

choose_theme = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='1. Локации из Real Life', callback_data='locals')],
    [InlineKeyboardButton(text='2. Игры', callback_data='games')]
])


choose_theme_locals = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="1. Город и инфраструктура", callback_data="city")],
    [InlineKeyboardButton(text="2. Работа и профессии", callback_data="work")],
    [InlineKeyboardButton(text="3. Путешествия и отдых", callback_data="trip")],
    [InlineKeyboardButton(text='4. Тренажерный зал', callback_data='gym')]
])

choose_theme_games = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='1. Clash Royale', callback_data='clash_royale')],
    [InlineKeyboardButton(text='2. Brawl Stars', callback_data='brawl_stars')],
    [InlineKeyboardButton(text='3. Dota 2', callback_data='dota_2')]
])

# Клавиатуры выбора количества игроков и показа/сокрытия роли
keyboard_players = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text=str(i), callback_data=f"num_{i}") for i in range(3, 11)], 
    [InlineKeyboardButton(text="Назад в главное меню", callback_data="back_to_home")]
])

back_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Назад', callback_data='back_to_menu')]
])

keyboard_show = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Показать", callback_data="show_role")]
])

keyboard_hide = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Скрыть", callback_data="hide_role")]
])

again_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Заново!', callback_data='again')]
])