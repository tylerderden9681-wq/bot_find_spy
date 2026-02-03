import os
from dotenv import load_dotenv
import random

from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from aiogram import Router, Bot, F
from aiogram.enums import ParseMode

from lexicon.lexicon_1 import LEXICON_RU
from keyboards import choose_theme, keyboard_players, back_kb, keyboard_show, keyboard_hide, choose_theme_locals, choose_theme_games

load_dotenv()

router = Router()

CHANNEL_ID = os.getenv('CHANNEL_ID')
# Проверяем подписку пользователя на канал
def check_sub_member(chat_member):
    if chat_member.status != 'left':
        return True
    else:
        return False

# Основные команды: /start, /about_dev, /rules.
# Делаем обработчик команды /start
@router.message(CommandStart())
async def start_handler(message:Message, bot: Bot):
    if check_sub_member(await bot.get_chat_member(chat_id=CHANNEL_ID, user_id=message.from_user.id)):
        await message.answer(text=LEXICON_RU['start'])
    else:
        await message.answer(text=LEXICON_RU['not_sub'], parse_mode=ParseMode.HTML)
        
        
# Делаем обработчик команды /new_game:
@router.message(Command(commands='new_game'))
async def new_game_handler(message: Message, bot: Bot):
    if check_sub_member(await bot.get_chat_member(chat_id=CHANNEL_ID, user_id=message.from_user.id)):
        await message.answer(text='Выберите тематику', reply_markup=choose_theme)
    else:
        await message.answer(text=LEXICON_RU['not_sub'], parse_mode=ParseMode.HTML)

# Делаем обработчик команды /about_dev (информация о разработчике)
@router.message(Command('about_dev'))
async def about_dev_handler(message: Message):
    await message.answer(text=LEXICON_RU['about_dev'], parse_mode=ParseMode.HTML)

# Делаем обработчик команды /rules, выводящей информацию о правилах игры
@router.message(Command('rules'))
async def rules_handler(message: Message):
    await message.answer(text=LEXICON_RU['rules'], parse_mode=ParseMode.HTML)
 
# Словарь для хранения количества пользоателей и текущего игрока   
current_game_state = {"players_count": None, "current_player": None} 

# Начинаем настраивать callback's:

@router.callback_query(F.data == 'back_to_home')
async def right_back(callback: CallbackQuery):
    await callback.message.edit_reply_markup(reply_markup=choose_theme)
 

# Выбор темы:   

# Первый выбор темы: Игры или Локации:
@router.callback_query(F.data == 'locals')
async def call_locals(callback: CallbackQuery):
    await callback.message.edit_text(
        text='Вы выбрали тему: <b>"Локации из Real Life"</b>. Ниже представлены соответствующие <b>подразделы</b> темы:',
        reply_markup=choose_theme_locals,
        parse_mode='HTML'
    )
    await callback.answer()

@router.callback_query(F.data == 'games')
async def choose_games(callback: CallbackQuery):
    await callback.message.edit_text(
        text='Вы выбрали тематику: <b>"Игры"</b>. Ниже представлены соответствующие <b>подразделы</b> темы:',
        parse_mode='HTML',
        reply_markup=choose_theme_games
    )
    await callback.answer()

@router.callback_query(F.data == 'city')
async def call_city(callback: CallbackQuery):
    current_game_state["theme"] = "city"  # Сохраняем тему
    await callback.message.edit_text(
        'Выберите количество участников',
        reply_markup=keyboard_players
    )
    await callback.answer()
    
@router.callback_query(F.data == 'work')
async def work_call_handler(callback: CallbackQuery):
    current_game_state['theme'] = 'work'
    await callback.message.edit_text('Выберите количество участников', reply_markup=keyboard_players)

@router.callback_query(F.data == 'trip')
async def call_work(callback: CallbackQuery):
    current_game_state["theme"] = "relax"  # Сохраняем тему
    await callback.message.edit_text(
        'Выберите количество участников',
        reply_markup=keyboard_players
    )
    await callback.answer()
    
@router.callback_query(F.data == 'clash_royale')
async def call_work(callback: CallbackQuery):
    current_game_state["theme"] = "clash"  # Сохраняем тему
    await callback.message.edit_text(
        'Выберите количество участников',
        reply_markup=keyboard_players
    )
    await callback.answer()
    
@router.callback_query(F.data == 'brawl_stars')
async def call_work(callback: CallbackQuery):
    current_game_state["theme"] = "brawl"  # Сохраняем тему
    await callback.message.edit_text(
        'Выберите количество участников',
        reply_markup=keyboard_players
    )
    await callback.answer()
    
@router.callback_query(F.data == 'dota_2')
async def call_work(callback: CallbackQuery):
    current_game_state["theme"] = "dota_2"  # Сохраняем тему
    await callback.message.edit_text(
        'Выберите количество участников',
        reply_markup=keyboard_players
    )
    await callback.answer()
    
    
# Посылка сообщения текущему игроку
async def ask_current_player(user_id: int, bot: Bot):
    player_index = current_game_state["current_player"]
    await bot.send_message(user_id,
                           f"Игрок {player_index}, нажмите \"Показать\", чтобы узнать свою роль",
                           reply_markup=keyboard_show)
    
@router.callback_query(lambda call: call.data.startswith('num_'))
async def choose_num_players(call: CallbackQuery, bot):
    players_count = int(call.data.split('_')[1])
    
    current_game_state["players_count"] = players_count
    current_game_state["current_player"] = 1
    
    theme = current_game_state.get("theme")
    
    global ROLES
    ROLES = []
    
    if theme == 'city':
        locations = LEXICON_RU['city_theme']
    elif theme == 'work':
        locations = LEXICON_RU['work_theme']
    elif theme == 'relax':
        locations = LEXICON_RU['relax_theme']
    elif theme == 'clash':
        locations = LEXICON_RU['clash_royale_theme']
    elif theme == 'brawl':
        locations = LEXICON_RU['brawl_stars_theme']
    elif theme == 'dota_2':
        locations = LEXICON_RU['dota_2_theme']
    
        
    chosen_locations = random.choice(locations)
    
    ROLES = [chosen_locations] * (players_count - 1) + ['Шпион']
    random.shuffle(ROLES)
    await call.message.edit_reply_markup(reply_markup=None)
    await ask_current_player(call.from_user.id, bot)
    await call.answer()
    

# Обработчик кнопки Показать (callback = show_role)
@router.callback_query(lambda call: call.data == 'show_role')
async def show_role(call: CallbackQuery):
    player_index = current_game_state["current_player"]
    role = ROLES[player_index - 1]  # Определяем роль текущего игрока
    
    await call.message.edit_text(text=f"<b>Ваша роль:</b> {role}", reply_markup=keyboard_hide, parse_mode='HTML')
    await call.answer()
    
@router.callback_query(lambda call: call.data == 'hide_role')
async def hide_role(call: CallbackQuery, bot):
    player_index = current_game_state["current_player"]
    
    role = ROLES[player_index - 1]  # Снова получаем роль
    # Если не «Шпион» — просто обновляем подпись (оставляем фото)
    await call.message.edit_text(
            text=f"Игрок {player_index}, ваша роль скрыта."
        ) 
    await call.answer("Роль скрыта!")

    # Переходим к следующему игроку (если есть)
    next_player_index = player_index + 1
    if next_player_index <= current_game_state["players_count"]:
        current_game_state["current_player"] = next_player_index
        await ask_current_player(call.from_user.id, bot)
    else:
        await call.message.answer("Все игроки получили свои роли!\nНачните обсуждение.")