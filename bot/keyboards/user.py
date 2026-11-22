from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.enums import ButtonStyle

from bot.config import config

from bot.assets import emoji
from bot.assets.texts import keyboard_texts


def get_start(
    lang: str,
    subscription_url: str | None = None
) -> InlineKeyboardMarkup:
    texts = keyboard_texts(lang=lang).start
    support_username = config.support_username
    support_link = f"https://t.me/{support_username}"
    keyboard = [
        [
            InlineKeyboardButton(text=texts.buy, callback_data="buy", style=ButtonStyle.SUCCESS, icon_custom_emoji_id=emoji.CARD.emoji_id)
        ],
        [
            InlineKeyboardButton(text=texts.refresh, callback_data="refresh", style=ButtonStyle.SUCCESS, icon_custom_emoji_id=emoji.REFRESH.emoji_id)
        ],
        [
            InlineKeyboardButton(text=texts.profile, callback_data="profile", style=ButtonStyle.PRIMARY, icon_custom_emoji_id=emoji.PROFILE.emoji_id),
            InlineKeyboardButton(text=texts.language, callback_data="language", style=ButtonStyle.PRIMARY, icon_custom_emoji_id=emoji.LANGUAGE.emoji_id)
        ],
        [
            InlineKeyboardButton(text=texts.info, callback_data="info", style=ButtonStyle.PRIMARY, icon_custom_emoji_id=emoji.INFO.emoji_id),
            InlineKeyboardButton(text=texts.support, url=support_link, style=ButtonStyle.PRIMARY, icon_custom_emoji_id=emoji.SUPPORT.emoji_id)
        ]
    ]

    if subscription_url:
        connect_btn = InlineKeyboardButton(text=texts.connect, url=subscription_url, style=ButtonStyle.SUCCESS, icon_custom_emoji_id=emoji.LIGHTNING.emoji_id)
        keyboard.insert(0, [connect_btn])

    return InlineKeyboardMarkup(inline_keyboard=keyboard)