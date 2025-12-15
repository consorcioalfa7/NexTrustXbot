from aiogram import Router, F
from aiogram.types import CallbackQuery
from aiogram.utils.keyboard import InlineKeyboardBuilder
from sqlalchemy.future import select
from ..db import SessionLocal
from ..models import Category, Product

router = Router()

# Tela inicial da loja - lista categorias
@router.callback_query(F.data == "shop")
async def shop_home(cb: CallbackQuery):
    async with SessionLocal() as session:
        result = await session.execute(select(Category))
        categories = result.scalars().all()

    kb = InlineKeyboardBuilder()
    for category in categories:
        kb.button(text=category.name, callback_data=f"shop_cat_{category.id}")
    kb.adjust(1)

    await cb.message.edit_text(
        "Categorias da Loja:",
        reply_markup=kb.as_markup()
    )

# Listagem de produtos por categoria
@router.callback_query(F.data.startswith("shop_cat_"))
async def shop_category(cb: CallbackQuery):
    category_id = int(cb.data.split("_")[2])

    async with SessionLocal() as session:
        result = await session.execute(
            select(Product).where(Product.category_id == category_id)
        )
        items = result.scalars().all()

    kb = InlineKeyboardBuilder()
    if not items:
        await cb.message.edit_text("Nenhum item disponível nesta categoria no momento.")
        return

    for item in items:
        kb.button(text=f"{item.name} - R${item.price}", callback_data=f"shop_item_{item.id}")
    kb.adjust(1)

    await cb.message.edit_text(
        "Produtos disponíveis:",
        reply_markup=kb.as_markup()
    )
