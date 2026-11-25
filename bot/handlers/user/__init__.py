from aiogram import Router

from bot.handlers.user.start import router as start_router
from bot.handlers.user.buy import router as buy_router


router = Router()
router.include_routers(
    start_router,
    buy_router
)