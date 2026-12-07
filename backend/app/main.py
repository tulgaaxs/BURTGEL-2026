from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from .database import Base, engine, get_db
from .models import Product
from .schemas import ProductCreate, ProductRead

app = FastAPI(
    title="Warehouse Management API",
    version="0.1.0",
    description="G2 практик: барааны жагсаалт ба бүртгэл",
)


@app.on_event("startup")
def create_development_tables() -> None:
    # Сургалтын орчинд хүснэгт үүсгэнэ. Production-д migration хэрэглэх ёстой.
    Base.metadata.create_all(bind=engine)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/products", response_model=list[ProductRead])
def list_products(db: Session = Depends(get_db)):
    return db.scalars(select(Product).order_by(Product.id)).all()


@app.post("/products", response_model=ProductRead, status_code=status.HTTP_201_CREATED)
def create_product(payload: ProductCreate, db: Session = Depends(get_db)):
    existing = db.scalar(select(Product).where(Product.sku == payload.sku))
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={"code": "DUPLICATE_SKU", "message": "Энэ SKU бүртгэлтэй байна"},
        )

    product = Product(sku=payload.sku, name=payload.name)
    db.add(product)
    try:
        db.commit()
        db.refresh(product)
    except IntegrityError:
        db.rollback()
        # Давхардлыг зэрэг хүсэлт ирсэн үед DB-ийн UNIQUE constraint хамгаална.
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={"code": "DUPLICATE_SKU", "message": "Энэ SKU бүртгэлтэй байна"},
        )
    return product
