from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import CommandStart

from bot.assets import images
from bot.assets.texts import all_texts
from bot.keyboards.user import get_start


router = Router(name=__name__)


