from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from interview_pro.domain.db import get_async_session
from interview_pro.repositories.product_repo import ProductRepository
from interview_pro.services.productService import ProductService
from interview_pro.domain.dtos.productDTO import ProductCreate, ProductUpdate, ProductResponse
from interview_pro.api.v1.deps import get_request_id
from logging import getLogger

logger = getLogger(__name__)
router = APIRouter(prefix="/products", tags=["products"])

def get_service(session: AsyncSession = Depends(get_async_session)) -> ProductService:
    repo = ProductRepository(session)
    return ProductService(repo)

@router.post("", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
async def create_product(data: ProductCreate, svc: ProductService = Depends(get_service)):
    try:
        return await svc.create(data)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("", response_model=list[ProductResponse])
async def list_products(svc: ProductService = Depends(get_service), request_id: str = Depends(get_request_id)):
    logger.info("Request ID: %s", request_id)
    return await svc.list()

@router.get("/{product_id}", response_model=ProductResponse)
async def get_product(product_id: int, svc: ProductService = Depends(get_service), request_id: str = Depends(get_request_id)):
    logger.info("Request ID: %s", request_id)
    p = await svc.get(product_id)
    if not p:
        raise HTTPException(status_code=404, detail="Not found")
    return p

@router.put("/{product_id}", response_model=ProductResponse)
async def update_product(product_id: int, data: ProductUpdate, svc: ProductService = Depends(get_service)):
    p = await svc.update(product_id, data)
    if not p:
        raise HTTPException(status_code=404, detail="Not found")
    return p

@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product(product_id: int, svc: ProductService = Depends(get_service)):
    ok = await svc.delete(product_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Not found")
    return None

@router.get("/search", response_model=list[ProductResponse])
async def search_products(q: str, svc: ProductService = Depends(get_service), request_id: str = Depends(get_request_id)):
    logger.info("Request ID: %s", request_id)
    return await svc.search_by_name(q)
