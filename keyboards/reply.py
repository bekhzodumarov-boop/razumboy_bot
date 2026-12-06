from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton


def main_menu(is_admin: bool = False):
    keyboard = [
        [KeyboardButton(text="🎯 Ближайшие игры"), KeyboardButton(text="📝 Регистрация")],
        [KeyboardButton(text="📸 Фотографии с игр"), KeyboardButton(text="🗂 Мои регистрации")],
        [KeyboardButton(text="🎁 Бонусы"), KeyboardButton(text="❓ Задать вопрос")],
    ]
    if is_admin:
        keyboard.append([KeyboardButton(text="⚙️ Панель администратора")])
    return ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True)


def admin_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="➕ Создать игру"), KeyboardButton(text="📋 Список игр")],
            [KeyboardButton(text="📨 Рассылка"), KeyboardButton(text="📥 Заявки")],
            [KeyboardButton(text="📊 Экспорт в Excel"), KeyboardButton(text="👥 Подписчики")],
            [KeyboardButton(text="📈 Отчёт по играм"), KeyboardButton(text="👥 Явка")],
            [KeyboardButton(text="❌ Отменить игру"), KeyboardButton(text="📬 История рассылок")],
            [KeyboardButton(text="🗓 Прошедшие игры"), KeyboardButton(text="📋 Шаблоны рассылок")],
            [KeyboardButton(text="🎲 Рандомбой"), KeyboardButton(text="⚡️ Блиц-квиз")],
            [KeyboardButton(text="🎟 Проходка"), KeyboardButton(text="📸 Фото с игр")],
            [KeyboardButton(text="🏆 Победители Рандомбой")],
            [KeyboardButton(text="🔗 Рефералы (панель)"), KeyboardButton(text="🏠 Главное меню")],
        ],
        resize_keyboard=True,
    )


def phone_request_kb():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📱 Поделиться своим номером", request_contact=True)],
        ],
        resize_keyboard=True,
        one_time_keyboard=True,
    )


def broadcast_type_kb():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="📅 Анонс активной игры", callback_data="broadcast_event")],
            [InlineKeyboardButton(text="⏰ Напоминание за день до игры", callback_data="broadcast_reminder")],
            [InlineKeyboardButton(text="📨 Напоминание в день игры", callback_data="broadcast_dayof")],
            [InlineKeyboardButton(text="📣 Подтверждение участников", callback_data="broadcast_gameday_confirm")],
            [InlineKeyboardButton(text="✍️ Свой пост", callback_data="broadcast_custom")],
            [InlineKeyboardButton(text="📋 Из шаблона", callback_data="broadcast_from_template")],
            [InlineKeyboardButton(text="🔙 Отмена", callback_data="broadcast_cancel")],
        ]
    )


def events_list_kb(events, prefix="broadcast_event"):
    buttons = []
    for event in events:
        buttons.append([InlineKeyboardButton(
            text=f"📅 {event['title']} ({event['event_date']})",
            callback_data=f"{prefix}_{event['id']}"
        )])
    return InlineKeyboardMarkup(inline_keyboard=buttons)
