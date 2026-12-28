from crud import (
    create_product,
    delete_product,
    get_product,
    get_products,
    update_product,
)
from database import get_db
from fastapi import APIRouter, Depends, HTTPException
from schemas import ProductCreate, ProductResponse, ProductUpdate
from sqlalchemy.orm import Session

router = APIRouter()

# criar rota de buscar todos os itens


# sempre path e response
@router.get("/products", response_model=list[ProductResponse])
def read_all_products(db: Session = Depends(get_db)):  # noqa: B008
    products = get_products(db)
    return products


# criar rota de buscar 1 item
@router.get("/products/{product_id}", response_model=ProductResponse)
def read_one_product(product_id: int, db: Session = Depends(get_db)):  # noqa: B008
    product = get_product(db=db, product_id=product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Produto inexistente")
    return product


# criar rota adicionar item
@router.post("/products", response_model=ProductResponse)
def create_new_product(product: ProductCreate, db: Session = Depends(get_db)):  # noqa: B008
    return create_product(product=product, db=db)


# criar rota delete
@router.delete("/products/{product_id}", response_model=ProductResponse)
def remove_product(product_id: int, db: Session = Depends(get_db)):  # noqa: B008
    product = delete_product(db=db, product_id=product_id)

    if product is None:
        raise HTTPException(status_code=404, detail="Produto inexistente")

    return product


# criar rota update
@router.put("/products/{product_id}", response_model=ProductResponse)
def edit_product(
    product_id: int, product: ProductUpdate, db: Session = Depends(get_db)  # noqa: B008
):
    product_db = update_product(db=db, product_id=product_id, product=product)

    if product_db is None:
        raise HTTPException(status_code=404, detail="Produto inexistente")

    return product_db
