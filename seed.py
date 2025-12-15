# bot/seed_real.py
import asyncio
from bot.db import SessionLocal
from bot.models import Category, Product

async def run_seed():
    async with SessionLocal() as session:
        # 1) categorias
        cat_names = [
            "CC Full",
            "Crypto",
            "Gift Cards",
            "Serviços",
            "Compra"
        ]
        # cria categorias se não existirem
        for name in cat_names:
            q = await session.execute(
                Category.__table__.select().where(Category.name == name)
            )
            if not q.first():
                session.add(Category(name=name))
        await session.commit()

        # pega ids atuais
        q = await session.execute(Category.__table__.select())
        cats = {c.name: c.id for c in q.fetchall()}

        # 2) produtos
        products = []

        # CC Full
        cc_full = [
            ("CLASSIC", 30.0),
            ("STANDARD", 35.0),
            ("GOLD", 40.0),
            ("CORPORATE", 50.0),
            ("ELO", 40.0),
            ("PLATINUM", 50.0),
            ("BUSINESS", 35.0),
            ("INFINITE", 140.0),
            ("BLACK", 140.0),
            ("AMEX", 130.0),
        ]
        for name, price in cc_full:
            products.append(
                (f"CC Full — {name}", f"Cartão CC Full {name}", price, 9999, cats["CC Full"])
            )

        # Crypto — USDT TRC20, BTC, ETH
        amounts = [100, 200, 500, 1000, 2500, 5000]
        for coin in ["USDT TRC20", "BTC", "ETH"]:
            for amt in amounts:
                products.append(
                    (f"{amt}R$ {coin}", f"Compra de {coin} no valor de {amt} reais", amt, 999999, cats["Crypto"])
                )

        # Gift Cards — preço 75% de 100R$ e para variantes 150/200/300
        # Base 100
        gift_cards_100 = [
            "Amazon 100R$",
            "GooglePlay 100R$",
            "Steam 100R$"
        ]
        # versões 150/200/300 para os mesmos 3, mas mantendo a regra 75%
        extras = [150, 200, 300]
        # regra: preço = 75% do valor nominal
        def preco_de(valor_nominal):
            return round(valor_nominal * 0.75, 2)

        # 100
        for item in gift_cards_100:
            products.append(
                (
                    item,
                    f"Gift Card {item}",
                    preco_de(100),
                    9999,
                    cats["Gift Cards"]
                )
            )

        # 150/200/300 — vamos criar para cada marca
        marcas = ["Amazon", "GooglePlay", "Steam"]
        for valor in extras:
            for marca in marcas:
                nome = f"{marca} {valor}R$"
                products.append(
                    (
                        nome,
                        f"Gift Card {nome}",
                        preco_de(valor),
                        9999,
                        cats["Gift Cards"]
                    )
                )

        # Serviços — puxadas de informações
        servs = [
            "CPF",
            "CNPJ",
            "Placa",
            "Número",
            "Nome"
        ]
        for item in servs:
            products.append(
                (
                    f"Puxada de {item}",
                    f"Serviço de consulta de {item}",
                    5.0,
                    9999,
                    cats["Serviços"]
                )
            )

        # Compra — informação simples
        products.append(
            (
                "Compra — crypto e gift cards",
                "Categoria para registrar interesse de venda/compra",
                0.0,
                9999,
                cats["Compra"]
            )
        )

        # inserir produtos se não existirem
        for name, desc, price, stock, cat_id in products:
            q = await session.execute(
                Product.__table__.select().where(Product.name == name)
            )
            if not q.first():
                session.add(
                    Product(
                        name=name,
                        description=desc,
                        price=price,
                        stock=stock,
                        category_id=cat_id
                    )
                )
        await session.commit()

    print(">>> Seed concluído com sucesso! 🚀")

if __name__ == "__main__":
    asyncio.run(run_seed())
