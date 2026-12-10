from contextlib import asynccontextmanager
from datetime import datetime
from decimal import Decimal
import os

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import (
    CheckConstraint, DateTime, Enum, ForeignKey, Integer, Numeric, String,
    UniqueConstraint, create_engine, func, select,
)
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, sessionmaker
from sqlalchemy.pool import StaticPool


class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "products"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    sku: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    name: Mapped[str] = mapped_column(String(255), index=True)


class Warehouse(Base):
    __tablename__ = "warehouses"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(255), unique=True)


class Balance(Base):
    __tablename__ = "balances"
    __table_args__ = (CheckConstraint("quantity >= 0", name="chk_balances_nonnegative"),)
    warehouse_id: Mapped[int] = mapped_column(ForeignKey("warehouses.id"), primary_key=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"), primary_key=True)
    quantity: Mapped[Decimal] = mapped_column(Numeric(14, 3), default=Decimal("0"))


class Document(Base):
    __tablename__ = "documents"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    document_type: Mapped[str] = mapped_column(Enum("receipt", "issue", name="document_type"))
    status: Mapped[str] = mapped_column(
        Enum("draft", "posted", "reversed", "cancelled", name="document_status"),
        default="draft",
        nullable=False,
    )
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), nullable=False)
    lines: Mapped[list["DocumentLine"]] = relationship(
        back_populates="document", cascade="all, delete-orphan"
    )


class DocumentLine(Base):
    __tablename__ = "document_lines"
    __table_args__ = (CheckConstraint("quantity > 0", name="chk_document_line_quantity"),)
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    document_id: Mapped[int] = mapped_column(ForeignKey("documents.id"))
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"))
    warehouse_id: Mapped[int] = mapped_column(ForeignKey("warehouses.id"))
    quantity: Mapped[Decimal] = mapped_column(Numeric(14, 3))
    unit_price: Mapped[Decimal | None] = mapped_column(Numeric(14, 2), nullable=True)
    document: Mapped[Document] = relationship(back_populates="lines")


class StockMovement(Base):
    __tablename__ = "stock_movements"
    __table_args__ = (CheckConstraint("quantity_delta <> 0", name="chk_movement_nonzero"),)
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    document_id: Mapped[int] = mapped_column(ForeignKey("documents.id"))
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"))
    warehouse_id: Mapped[int] = mapped_column(ForeignKey("warehouses.id"))
    quantity_delta: Mapped[Decimal] = mapped_column(Numeric(14, 3))
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), nullable=False)


class ProductCreate(BaseModel):
    sku: str = Field(min_length=1, max_length=64)
    name: str = Field(min_length=1, max_length=255)


class ProductRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    sku: str
    name: str


class WarehouseCreate(BaseModel):
    name: str = Field(min_length=1, max_length=255)


class WarehouseRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str


class DocumentLineCreate(BaseModel):
    product_id: int
    warehouse_id: int
    quantity: Decimal = Field(gt=0)
    unit_price: Decimal | None = Field(default=None, ge=0)


class DocumentCreate(BaseModel):
    document_type: str = Field(pattern="^(receipt|issue)$")
    lines: list[DocumentLineCreate] = Field(min_length=1)


def create_app(database_url: str | None = None) -> FastAPI:
    url = database_url or os.getenv("DATABASE_URL", "sqlite:///./warehouse.db")
    options = {}
    pool_options = {}
    if url in {"sqlite://", "sqlite:///:memory:"}:
        options = {"check_same_thread": False}
        pool_options = {"poolclass": StaticPool}
    elif url.startswith("sqlite"):
        options = {"check_same_thread": False}

    db_engine = create_engine(url, connect_args=options, pool_pre_ping=True, **pool_options)
    sessions = sessionmaker(bind=db_engine, expire_on_commit=False)

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        Base.metadata.create_all(bind=db_engine)
        yield
        db_engine.dispose()

    app = FastAPI(title="BURTGEL-2026 API", version="1.1.0", lifespan=lifespan)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=False,
        allow_methods=["GET", "POST"],
        allow_headers=["*"],
    )

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.get("/products", response_model=list[ProductRead])
    def list_products(
        q: str = Query(default="", max_length=100),
        sort_by: str = Query(default="name", pattern="^(name|sku)$"),
        order: str = Query(default="asc", pattern="^(asc|desc)$"),
    ):
        with sessions() as db:
            column = Product.name if sort_by == "name" else Product.sku
            statement = (
                select(Product)
                .where(Product.name.contains(q) | Product.sku.contains(q))
                .order_by(column.desc() if order == "desc" else column.asc())
            )
            return db.scalars(statement).all()

    @app.get("/products/{product_id}", response_model=ProductRead)
    def get_product(product_id: int):
        with sessions() as db:
            product = db.get(Product, product_id)
            if product is None:
                raise HTTPException(status_code=404, detail="Бараа олдсонгүй")
            return product

    @app.post("/products", response_model=ProductRead, status_code=201)
    def create_product(payload: ProductCreate):
        sku, name = payload.sku.strip(), payload.name.strip()
        if not sku or not name:
            raise HTTPException(status_code=422, detail="SKU болон барааны нэр хоосон байж болохгүй")
        with sessions() as db:
            product = Product(sku=sku, name=name)
            db.add(product)
            try:
                db.commit()
                db.refresh(product)
            except IntegrityError:
                db.rollback()
                raise HTTPException(status_code=409, detail="Энэ SKU бүртгэлтэй байна")
            return product

    @app.get("/warehouses", response_model=list[WarehouseRead])
    def list_warehouses():
        with sessions() as db:
            return db.scalars(select(Warehouse).order_by(Warehouse.name)).all()

    @app.post("/warehouses", response_model=WarehouseRead, status_code=201)
    def create_warehouse(payload: WarehouseCreate):
        name = payload.name.strip()
        if not name:
            raise HTTPException(status_code=422, detail="Агуулахын нэр хоосон байж болохгүй")
        with sessions() as db:
            warehouse = Warehouse(name=name)
            db.add(warehouse)
            try:
                db.commit()
                db.refresh(warehouse)
            except IntegrityError:
                db.rollback()
                raise HTTPException(status_code=409, detail="Агуулахын нэр бүртгэлтэй байна")
            return warehouse

    @app.post("/documents", status_code=201)
    def create_document(payload: DocumentCreate):
        with sessions() as db:
            for line in payload.lines:
                if db.get(Product, line.product_id) is None:
                    raise HTTPException(status_code=404, detail=f"Бараа олдсонгүй: {line.product_id}")
                if db.get(Warehouse, line.warehouse_id) is None:
                    raise HTTPException(status_code=404, detail=f"Агуулах олдсонгүй: {line.warehouse_id}")
            document = Document(document_type=payload.document_type, status="draft")
            document.lines = [DocumentLine(**line.model_dump()) for line in payload.lines]
            db.add(document)
            db.commit()
            db.refresh(document)
            return {"id": document.id, "document_type": document.document_type, "status": document.status}

    def apply_document(db, document: Document, direction: int):
        """Apply original movement (1) or its exact inverse (-1), atomically."""
        totals: dict[tuple[int, int], Decimal] = {}
        line_deltas = []
        for line in document.lines:
            amount = Decimal(line.quantity)
            delta = amount if document.document_type == "receipt" else -amount
            delta *= direction
            key = (line.warehouse_id, line.product_id)
            totals[key] = totals.get(key, Decimal("0")) + delta
            line_deltas.append((line, delta))

        balances = {}
        for (warehouse_id, product_id), total_delta in totals.items():
            balance = db.scalar(
                select(Balance).where(
                    Balance.warehouse_id == warehouse_id,
                    Balance.product_id == product_id,
                ).with_for_update()
            )
            current = Decimal(balance.quantity) if balance else Decimal("0")
            if current + total_delta < 0:
                raise HTTPException(status_code=409, detail="Үлдэгдэл хүрэлцэхгүй")
            balances[(warehouse_id, product_id)] = (balance, current + total_delta)

        for (warehouse_id, product_id), (balance, new_quantity) in balances.items():
            if balance is None:
                balance = Balance(
                    warehouse_id=warehouse_id, product_id=product_id, quantity=new_quantity
                )
                db.add(balance)
            else:
                balance.quantity = new_quantity

        for line, delta in line_deltas:
            db.add(StockMovement(
                document_id=document.id,
                product_id=line.product_id,
                warehouse_id=line.warehouse_id,
                quantity_delta=delta,
            ))

    @app.post("/documents/{document_id}/post")
    def post_document(document_id: int):
        with sessions() as db:
            try:
                document = db.scalar(
                    select(Document).where(Document.id == document_id).with_for_update()
                )
                if document is None:
                    raise HTTPException(status_code=404, detail="Баримт олдсонгүй")
                if document.status != "draft":
                    raise HTTPException(status_code=409, detail="Зөвхөн draft баримтыг баталгаажуулна")
                if not document.lines:
                    raise HTTPException(status_code=422, detail="Баримт мөргүй байна")
                apply_document(db, document, 1)
                document.status = "posted"
                db.commit()
                return {"id": document.id, "status": document.status}
            except Exception:
                db.rollback()
                raise

    @app.post("/documents/{document_id}/reverse")
    def reverse_document(document_id: int):
        """Reverse a posted document by recording inverse movements; retain original audit history."""
        with sessions() as db:
            try:
                document = db.scalar(
                    select(Document).where(Document.id == document_id).with_for_update()
                )
                if document is None:
                    raise HTTPException(status_code=404, detail="Баримт олдсонгүй")
                if document.status != "posted":
                    raise HTTPException(status_code=409, detail="Зөвхөн posted баримтыг буцаана")
                apply_document(db, document, -1)
                document.status = "reversed"
                db.commit()
                return {"id": document.id, "status": document.status}
            except Exception:
                db.rollback()
                raise

    @app.post("/documents/{document_id}/cancel")
    def cancel_document(document_id: int):
        with sessions() as db:
            document = db.get(Document, document_id)
            if document is None:
                raise HTTPException(status_code=404, detail="Баримт олдсонгүй")
            if document.status != "draft":
                raise HTTPException(status_code=409, detail="Зөвхөн draft баримтыг цуцална")
            document.status = "cancelled"
            db.commit()
            return {"id": document.id, "status": document.status}

    @app.get("/balances")
    def list_balances():
        with sessions() as db:
            rows = db.execute(
                select(Balance, Product.name, Product.sku, Warehouse.name)
                .join(Product, Balance.product_id == Product.id)
                .join(Warehouse, Balance.warehouse_id == Warehouse.id)
                .order_by(Warehouse.name, Product.name)
            ).all()
            return [
                {
                    "product_id": balance.product_id,
                    "sku": sku,
                    "product_name": product_name,
                    "warehouse_id": balance.warehouse_id,
                    "warehouse_name": warehouse_name,
                    "quantity": str(balance.quantity),
                }
                for balance, product_name, sku, warehouse_name in rows
            ]

    return app


app = create_app()
