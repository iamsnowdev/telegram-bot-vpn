from aiogram import Router, F
from aiogram.types import CallbackQuery
from aiogram.types import InputMediaPhoto

from bot.config import config

from bot.assets import (
    images,
    emoji
)
from bot.assets.texts import get_texts
from bot.keyboards import user as kb_user

from bot.database.tools import get_user


router = Router(name=__name__)


@router.callback_query(F.data=="buy")
async def call_buy(callback: CallbackQuery):
    telegram_id = callback.from_user.id

    user_data = await get_user(telegram_id=telegram_id)
    lang = user_data.lang

    caption = get_texts(lang=lang).buy.format(emoji_time=emoji.TIME.html)
    keyboard = kb_user.get_buy(
        lang=lang,
        months_1=config.months_1,
        months_3=config.months_3,
        months_6=config.months_6,
        months_12=config.months_12
    )

    await callback.message.edit_media(
        media=InputMediaPhoto(
            media=images.BUY,
            caption=caption
        ),
        reply_markup=keyboard
    )