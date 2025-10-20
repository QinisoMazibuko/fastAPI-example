from typing import Sequence
from interview_pro.repositories.product_repo import ProductRepository
from interview_pro.domain.dtos.productDTO import ProductCreate, ProductUpdate, ProductResponse

class ProductService:
    def __init__(self, repo: ProductRepository):
        self.repo = repo

    async def create(self, data: ProductCreate) -> ProductResponse:
        p = await self.repo.create(data.name, data.price)
        return ProductResponse.model_validate(p)

    async def list(self) -> Sequence[ProductResponse]:
        items = await self.repo.list()
        return [ProductResponse.model_validate(p) for p in items]

    async def get(self, product_id: int) -> ProductResponse | None:
        p = await self.repo.get(product_id)
        return ProductResponse.model_validate(p) if p else None

    async def update(self, product_id: int, data: ProductUpdate) -> ProductResponse | None:
        p = await self.repo.update(product_id, name=data.name, price=data.price)
        return ProductResponse.model_validate(p) if p else None

    async def delete(self, product_id: int) -> bool:
        return await self.repo.delete(product_id)

    async def search_by_name(self, q: str) -> Sequence[ProductResponse]:
        items = await self.repo.search_by_name(q)
        return [ProductResponse.model_validate(p) for p in items]
