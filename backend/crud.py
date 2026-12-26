from models import ProductModel
from schemas import ProductCreate, ProductUpdate
from sqlalchemy.orm import Session

# Select * from(pegar todos os produtos)


def get_products(db: Session):
    return db.query(ProductModel).all()


def get_product(db: Session, product_id: int):
    return db.query(ProductModel).filter(ProductModel.id == product_id).first()


# Insert inot(create)


def create_product(db: Session, product: ProductCreate):
    # 1. Transformar o schema (Pydantic) em model (SQLAlchemy)
    db_product = ProductModel(**product.model_dump())
    # 2. Adicionar à sessão
    db.add(db_product)
    # 3. Gravar no banco: envia o INSERT
    db.commit()
    # 4. Atualizar o  objeto com o que o banco criou (id e create_at)
    db.refresh(db_product)
    # 5. DEvolve o produto criado
    return db_product


# Delete where id =


def delete_product(db: Session, product_id: int):

    db_product = db.query(ProductModel).filter(ProductModel.id == product_id).first()

    if db_product is None:
        return None

    db.delete(db_product)
    db.commit()
    return db_product


# Update


def update_product(db: Session, product_id: int, product: ProductUpdate):
    db_product = db.query(ProductModel).filter(ProductModel.id == product_id).first()

    if db_product is None:
        return None

    if product.name is not None:
        db_product.name = product.name

    if product.description is not None:
        db_product.description = product.description

    if product.price is not None:
        db_product.price = product.price

    if product.categoria is not None:
        db_product.categoria = product.categoria

    if product.email_fornecedor is not None:
        db_product.email_fornecedor = product.email_fornecedor

    db.commit()
    db.refresh(db_product)
    return db_product
