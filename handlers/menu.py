from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder

router = Router()

@router.message(Command("start"))
async def menu_start(msg: Message):
    kb = InlineKeyboardBuilder()
    kb.button(text="🛒 Loja", callback_data="shop")
    kb.button(text="👤 Perfil", callback_data="profile")
    kb.button(text="📦 Meus pedidos", callback_data="orders")
    kb.adjust(1)  # 1 botão por linha

    await msg.answer(
        "Bem-vindo ao NexTrustX Bot!\nEscolha uma opção:",
        reply_markup=kb.as_markup()
    )
