from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import CommandStart

from bot.assets import images, emoji
from bot.assets.texts import get_texts
from bot.keyboards import user as kb_user

from bot.database.requests import db_tools


router = Router(name=__name__)


# Command start deep_link(referal)
@router.message(CommandStart(
    deep_link=True,
    magic=F.args.startswith("r_")
))
async def cmd_start_ref(message: Message) -> None:
    telegram_id = message.from_user.id
    referer_refname = message.text.split()[1][2:]

    db_referer = await db_tools.get_user(refname=referer_refname)
    db_user = await db_tools.get_user(telegram_id=telegram_id)

    if db_user is None:
        if db_referer is not None:
            referer = db_referer.telegram_id

        db_user = await db_tools.create_user(
            telegram_id=telegram_id,
            lang=message.from_user.language_code,
            referer=referer
        )

    lang = db_user.lang
    caption = get_texts(lang=lang).start.format(emoji_hello=emoji.HELLO.html)
    keyboard = kb_user.get_start(lang=lang)

    await message.answer_photo(
        photo=images.START,
        caption=caption,
        reply_markup=keyboard
    )


# Command start
@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    telegram_id = message.from_user.id

    db_user = await db_tools.get_user(telegram_id=telegram_id)

    if db_user is None:
        db_user = await db_tools.create_user(
            telegram_id=telegram_id,
            lang=message.from_user.language_code
        )

    lang = db_user.lang
    caption = get_texts(lang=lang).start.format(emoji_hello=emoji.HELLO.html)
    keyboard = kb_user.get_start(lang=lang)

    await message.answer_photo(
        photo=images.START,
        caption=caption,
        reply_markup=keyboard
    )


@router.message()
async def any_message(message: Message):
    print(message.from_user.language_code)


@router.message(F.photo)
async def any_photo(message: Message):
    print(message.photo[-1].file_id)