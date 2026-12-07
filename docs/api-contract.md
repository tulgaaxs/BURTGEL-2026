# API Contract — хэрэгжүүлсэн эхний хувилбар

Backend: FastAPI, backend/app.py. API root: http://127.0.0.1:8000.

| Method | Path | Зориулалт | Амжилттай хариу | Гол алдаа |
|---|---|---|---|---|
| GET | /products | Барааны жагсаалт | 200, products[] | 422 query буруу |
| GET | /products/{id} | Нэг бараа | 200, product | 404 олдохгүй |
| POST | /products | Бараа үүсгэх | 201, product | 409 SKU давхардсан; 422 validation |
| GET | /warehouses | Агуулахын жагсаалт | 200, warehouses[] | — |
| POST | /warehouses | Агуулах үүсгэх | 201, warehouse | 409 нэр давхардсан; 422 validation |
| POST | /documents | Draft орлого/зарлагын баримт үүсгэх | 201, document id/status | 404 product/warehouse байхгүй; 422 оролт буруу |
| POST | /documents/{id}/post | Draft баримт батлах | 200, posted | 404 олдохгүй; 409 давхар post/үлдэгдэл хүрэхгүй |
| GET | /balances | Агуулах тус бүрийн үлдэгдэл | 200, balances[] | — |

## Query параметр

GET /products?q=гур&sort_by=name&order=asc

- q: SKU болон барааны нэрээр хайна.
- sort_by: name эсвэл sku.
- order: asc эсвэл desc.

## Бараа үүсгэх жишээ

```http
POST /products
Content-Type: application/json

{
  "sku": "SKU-001",
  "name": "Гурил"
}
```

Шинэ SKU 201 буцаана. Давхар SKU 409; хоосон/буруу утга 422 буцаана.

## Баримтын жишээ

```json
{
  "document_type": "receipt",
  "lines": [
    {"product_id": 1, "warehouse_id": 1, "quantity": "10"}
  ]
}
```

document_type нь receipt эсвэл issue. quantity нь эерэг тоо байна. Баримт эхлээд draft төлөвтэй үүснэ. Зөвхөн POST /documents/{id}/post амжилттай болох үед үлдэгдэл болон stock_movements нэг database transaction-д шинэчлэгдэнэ. Давхар батлах болон үлдэгдлээс их зарлага 409 буцаана.

## Хэрэгжүүлэлтийн хязгаар

- Бодит MySQL серверт холбож шалгах ажил тусдаа; локал тест default SQLite ашиглана.
- Нэвтрэлт/role authorization болон posted баримтын reversal одоогийн MVP-д хийгдээгүй.
- HTTP гэрээний тестийн код tests/test_api.py; бодит үр дүнг ажиллуулсны дараа evidence index-д тэмдэглэнэ.
