from datetime import datetime, timedelta, timezone

from aiohttp.client_exceptions import ClientResponseError

from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, InputMediaPhoto
from aiogram.filters import CommandStart

from bot.config import config

from bot.assets import images, emoji
from bot.assets.texts import get_texts
from bot.keyboards import user as kb_user

from bot.database.tools import (
    get_user,
    create_user
)

from bot.services.remnawave.client import remnawave_client
from bot.services.remnawave.enums import UserStatus


router = Router(name=__name__)


# Command start deep_link(referal)
@router.message(CommandStart(
    deep_link=True,
    magic=F.args.regexp(r"^r_[A-Z]{8}$")
))
async def cmd_start_ref(message: Message) -> None:
    telegram_id = message.from_user.id
    referer_refname = message.text.split()[1][2:]

    referer_data = await get_user(refname=referer_refname)
    referer = 0
    
    if referer_data is not None:
        if referer_data.telegram_id != telegram_id:
            referer = referer_data.telegram_id

    user_data = await create_user(
        telegram_id=telegram_id,
        lang=message.from_user.language_code,
        referer=referer
    )
    lang = user_data.lang

    caption = ""

    try:
        remna_user = (await remnawave_client.get_user_by_username(
            username=f"{config.remna_prefix}{telegram_id}"
        )).response
    except ClientResponseError as client_err:
        if client_err.status != 404:
            raise

        expire_at = (datetime.now(timezone.utc) + timedelta(days=config.trial_duration)).isoformat()
        remna_user = (await remnawave_client.create_user(
            username=f"{config.remna_prefix}{telegram_id}",
            expire_at=expire_at,
            traffic_limit_bytes=config.traffic_limit_bytes,
            hwid_device_limit=config.hwid_device_limit,
            active_internal_squads=config.active_internal_squads
        )).response
        caption = get_texts(lang=lang).trial.format(
            emoji_hello=emoji.HELLO.html,
            emoji_gift=emoji.GIFT.html,
            trial_duration=config.trial_duration
        )

    if (
        datetime.now(timezone.utc) < datetime.fromisoformat(remna_user.expire_at)
        and remna_user.status != UserStatus.DISABLED
    ):
        subscription_url = remna_user.subscription_url
    else:
        subscription_url = ""

    caption = caption or get_texts(lang=lang).start.format(emoji_hello=emoji.HELLO.html)
    keyboard = kb_user.get_start(
        lang=lang,
        subscription_url=subscription_url
    )

    await message.answer_photo(
        photo=images.START,
        caption=caption,
        reply_markup=keyboard
    )


# Command start
@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    telegram_id = message.from_user.id

    user_data = await create_user(
        telegram_id=telegram_id,
        lang=message.from_user.language_code
    )
    lang = user_data.lang

    caption = ""

    try:
        remna_user = (await remnawave_client.get_user_by_username(
            username=f"{config.remna_prefix}{telegram_id}"
        )).response
    except ClientResponseError as client_err:
        if client_err.status != 404:
            raise

        expire_at = (datetime.now(timezone.utc) + timedelta(days=config.trial_duration)).isoformat()
        remna_user = (await remnawave_client.create_user(
            username=f"{config.remna_prefix}{telegram_id}",
            expire_at=expire_at,
            traffic_limit_bytes=config.traffic_limit_bytes,
            hwid_device_limit=config.hwid_device_limit,
            active_internal_squads=config.active_internal_squads
        )).response
        caption = get_texts(lang=lang).trial.format(
            emoji_hello=emoji.HELLO.html,
            emoji_gift=emoji.GIFT.html,
            trial_duration=config.trial_duration
        )

    if (
        datetime.now(timezone.utc) < datetime.fromisoformat(remna_user.expire_at)
        and remna_user.status != UserStatus.DISABLED
    ):
        subscription_url = remna_user.subscription_url
    else:
        subscription_url = ""


    caption = caption or get_texts(lang=lang).start.format(emoji_hello=emoji.HELLO.html)
    keyboard = kb_user.get_start(
        lang=lang,
        subscription_url=subscription_url
    )

    await message.answer_photo(
        photo=images.START,
        caption=caption,
        reply_markup=keyboard
    )


@router.callback_query(F.data=="start")
async def call_start(callback: CallbackQuery):
    telegram_id = callback.from_user.id

    user_data = await get_user(telegram_id=telegram_id)
    lang = user_data.lang

    remna_user = (await remnawave_client.get_user_by_username(
        f"{config.remna_prefix}{telegram_id}"
    )).response

    if (
        datetime.now(timezone.utc) < datetime.fromisoformat(remna_user.expire_at)
        and remna_user.status != UserStatus.DISABLED
    ):
        subscription_url = remna_user.subscription_url
    else:
        subscription_url = ""

    caption = get_texts(lang=lang).start.format(emoji_hello=emoji.HELLO.html)
    keyboard = kb_user.get_start(
        lang=lang,
        subscription_url=subscription_url
    )

    await callback.message.edit_media(
        media=InputMediaPhoto(
            media=images.START,
            caption=caption
        ),
        reply_markup=keyboard
    )


@router.message(F.photo)
async def any_photo(message: Message):
    print(message.photo[-1].file_id)