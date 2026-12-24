from sqlalchemy.orm import Session
from schemas import ProductUpdate, ProductCreate
from models import ProductModel

# Select * from(pegar todos os produtos)

def get_products(db: Session):
    return db.query(ProductModel).all()

def get_product(db: Session, product_id: int):
    return db.query(ProductModel).filter(ProductModel.id == product_id).first().first()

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