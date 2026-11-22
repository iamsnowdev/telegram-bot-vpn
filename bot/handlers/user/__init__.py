from aiogram import Router

from bot.handlers.user.start import router as start_router


router = Router()
router.include_routers(
    start_router
)