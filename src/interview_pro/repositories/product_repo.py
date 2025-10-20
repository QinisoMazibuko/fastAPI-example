from typing import Sequence, Optional
from sqlalchemy import select, update, delete
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import func
from interview_pro.domain.models.product import Product

class ProductRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, name: str, price: float) -> Product:
        p = Product(name=name, price=price)
        self.session.add(p)
        try:
            await self.session.commit()
        except IntegrityError:
            await self.session.rollback()
            raise ValueError("Product with this name already exists")
        await self.session.refresh(p)
        return p

    async def list(self) -> Sequence[Product]:
        res = await self.session.execute(select(Product).order_by(Product.id))
        return list(res.scalars().all())

    async def get(self, product_id: int) -> Optional[Product]:
        res = await self.session.execute(select(Product).where(Product.id == product_id))
        return res.scalar_one_or_none()

    async def update(
        self,
        product_id: int,
        *,
        name: Optional[str],
        price: Optional[float],
    ) -> Optional[Product]:
        values: dict = {}
        if name is not None:
            values["name"] = name
        if price is not None:
            values["price"] = price
        if not values:
            return await self.get(product_id)

        await self.session.execute(
            update(Product).where(Product.id == product_id).values(**values)
        )
        await self.session.commit()
        return await self.get(product_id)

    async def delete(self, product_id: int) -> bool:
        res = await self.session.execute(delete(Product).where(Product.id == product_id))
        await self.session.commit()
        return res.rowcount > 0

    async def search_by_name(self, q: str):
        pattern = f"%{q}%"
        res = await self.session.execute(
            select(Product).where(func.lower(Product.name).like(func.lower(pattern)))
            .order_by(Product.id)
        )
        return list(res.scalars().all())
