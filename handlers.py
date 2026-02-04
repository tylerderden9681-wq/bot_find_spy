import os
from dotenv import load_dotenv
import random

from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from aiogram import Router, Bot, F
from aiogram.enums import ParseMode

from lexicon.lexicon_1 import LEXICON_RU
from keyboards import choose_theme, keyboard_players, back_kb, keyboard_show, keyboard_hide, choose_theme_locals, choose_theme_games, again_kb

load_dotenv()

router = Router()

CHANNEL_ID = os.getenv('CHANNEL_ID')
# Проверяем подписку пользователя на канал
def check_sub_member(chat_member):
    if chat_member.status != 'left':
        return True
    else:
        return False

current_game_state_for_much_users = {}
# Основные команды: /start, /about_dev, /rules.
# Делаем обработчик команды /start
@router.message(CommandStart())
async def start_handler(message:Message, bot: Bot):
    user_id = message.from_user.id
    current_game_state_for_much_users[user_id] = {} 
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
    await message.answer(text=LEXICON_RU['about_dev'], parse_mode='HTML')

# Делаем обработчик команды /rules, выводящей информацию о правилах игры
@router.message(Command('rules'))
async def rules_handler(message: Message):
    await message.answer(text=LEXICON_RU['rules'], parse_mode=ParseMode.HTML)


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
    user_id = callback.from_user.id
    current_game_state_for_much_users[user_id] = {}   # Сохраняем тему
    current_game_state_for_much_users[user_id]['theme'] = 'city'
    await callback.message.edit_text(
        'Выберите количество участников',
        reply_markup=keyboard_players
    )
    await callback.answer()
    
@router.callback_query(F.data == 'work')
async def work_call_handler(callback: CallbackQuery):
    user_id = callback.from_user.id
    current_game_state_for_much_users[user_id] = {}   # Сохраняем тему
    current_game_state_for_much_users[user_id]['theme'] = 'work'
    await callback.message.edit_text('Выберите количество участников', reply_markup=keyboard_players)

@router.callback_query(F.data == 'trip')
async def call_work(callback: CallbackQuery):
    user_id = callback.from_user.id
    current_game_state_for_much_users[user_id] = {}   # Сохраняем тему
    current_game_state_for_much_users[user_id]['theme'] = 'relax'
    await callback.message.edit_text(
        'Выберите количество участников',
        reply_markup=keyboard_players
    )
    await callback.answer()
    
@router.callback_query(F.data == 'clash_royale')
async def call_work(callback: CallbackQuery):
    user_id = callback.from_user.id
    current_game_state_for_much_users[user_id] = {}   # Сохраняем тему
    current_game_state_for_much_users[user_id]['theme'] = 'clash'
    await callback.message.edit_text(
        'Выберите количество участников',
        reply_markup=keyboard_players
    )
    await callback.answer()
    
@router.callback_query(F.data == 'brawl_stars')
async def call_work(callback: CallbackQuery):
    user_id = callback.from_user.id
    current_game_state_for_much_users[user_id] = {}   # Сохраняем тему
    current_game_state_for_much_users[user_id]['theme'] = 'brawl'
    await callback.message.edit_text(
        'Выберите количество участников',
        reply_markup=keyboard_players
    )
    await callback.answer()
    
@router.callback_query(F.data == 'dota_2')
async def call_work(callback: CallbackQuery):
    user_id = callback.from_user.id
    current_game_state_for_much_users[user_id] = {}   # Сохраняем тему
    current_game_state_for_much_users[user_id]['theme'] = 'dota_2'
    await callback.message.edit_text(
        'Выберите количество участников',
        reply_markup=keyboard_players
    )
    await callback.answer()
    
@router.callback_query(F.data == 'gym')
async def call_work(callback: CallbackQuery):
    user_id = callback.from_user.id
    current_game_state_for_much_users[user_id] = {}   # Сохраняем тему
    current_game_state_for_much_users[user_id]['theme'] = 'gym'
    await callback.message.edit_text(
        'Выберите количество участников',
        reply_markup=keyboard_players
    )
    await callback.answer()
    
    
# Посылка сообщения текущему игроку
async def ask_current_player(user_id: int, bot: Bot):
    player_index = current_game_state_for_much_users[user_id]['current_player'] 
    await bot.send_message(user_id,
                           f"Игрок {player_index}, нажмите \"Показать\", чтобы узнать свою роль",
                           reply_markup=keyboard_show)
    
@router.callback_query(lambda call: call.data.startswith('num_'))
async def choose_num_players(call: CallbackQuery, bot):
    players_count = int(call.data.split('_')[1])
    user_id = call.from_user.id
    current_game_state_for_much_users[user_id]["players_count"] = players_count
    current_game_state_for_much_users[user_id]["current_player"] = 1
    
    theme = current_game_state_for_much_users[user_id].get("theme")
    
    current_game_state_for_much_users[user_id]['roles'] = []
    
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
    elif theme == 'gym':
        locations = LEXICON_RU['gym_theme']
    
        
    chosen_locations = random.choice(locations)
    
    current_game_state_for_much_users[user_id]['roles'] = [chosen_locations] * (players_count - 1) + ['Шпион']
    random.shuffle(current_game_state_for_much_users[user_id]['roles'])
    await call.message.edit_reply_markup(reply_markup=None)
    await ask_current_player(call.from_user.id, bot)
    await call.answer()
    

@router.callback_query(lambda call: call.data == 'show_role')
async def show_role(call: CallbackQuery):
    user_id = call.from_user.id
    
    # Проверяем, есть ли состояние игры
    if user_id not in current_game_state_for_much_users:
        await call.answer("Игра не начата!")
        return
    
    state = current_game_state_for_much_users[user_id]
    
    # Проверяем наличие необходимых данных
    if "current_player" not in state or "roles" not in state:
        await call.answer("Ошибка состояния игры!")
        return

    player_index = state["current_player"]
    roles = state["roles"]

    # ПРАВИЛЬНО: берём элемент по индексу
    role = roles[player_index - 1]  # <-- Вот так!

    await call.message.edit_text(
        text=f"<b>Ваша роль:</b> {role}",
        reply_markup=keyboard_hide,
        parse_mode='HTML'
    )
    await call.answer()

    
@router.callback_query(lambda call: call.data == 'hide_role')
async def hide_role(call: CallbackQuery, bot):
    user_id = call.from_user.id

    if user_id not in current_game_state_for_much_users:
        await call.answer("Игра не начата!")
        return

    state = current_game_state_for_much_users[user_id]
    if "current_player" not in state or "roles" not in state:
        await call.answer("Ошибка состояния игры!")
        return

    player_index = state["current_player"]
    roles = state["roles"]
    role = roles[player_index - 1]  # <-- Правильный доступ


    # Логика скрытия (можно добавить спец. сообщение для шпиона)
    if role == "Шпион":
        await call.message.edit_text(
            text=f"Игрок {player_index}, ваша роль скрыта.",
            parse_mode="HTML"
        )
    else:
        await call.message.edit_text(
            text=f"Игрок {player_index}, ваша роль скрыта."
        )

    await call.answer("Роль скрыта!")

    # Переход к следующему игроку
    next_player_index = player_index + 1
    if next_player_index <= state["players_count"]:
        state["current_player"] = next_player_index
        await ask_current_player(user_id, bot)
    else:
        await call.message.answer(
            "Все игроки получили свои роли!\nНачните обсуждение.",
            reply_markup=again_kb
        )

# Обработчик кнопки Заново, чтобы пользователь мог начать новую игру
@router.callback_query(F.data == 'again')
async def start_new_game(callback: CallbackQuery, bot: Bot):
    # Проверяем подписку
    user_id = callback.from_user.id
    if not check_sub_member(await bot.get_chat_member(chat_id=CHANNEL_ID, user_id=callback.message.from_user.id)):
        await callback.answer(text=LEXICON_RU['not_sub'], parse_mode=ParseMode.HTML)
        return

    # Очищаем текущее состояние игры
    current_game_state_for_much_users[user_id].clear()
    current_game_state_for_much_users[user_id]['roles'] = []

    # Отправляем к выбору темы
    await callback.message.edit_text(
        text='Начинаем новую игру! Выберите тематику:',
        reply_markup=choose_theme
    )
    await callback.answer()