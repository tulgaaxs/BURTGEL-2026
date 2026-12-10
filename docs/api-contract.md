# API Contract — G2 implementation

Backend: FastAPI, `backend/app.py`. API root: `http://127.0.0.1:8000`.

| Method | Path | Зориулалт | Амжилттай хариу | Гол алдаа |
|---|---|---|---|---|
| GET | /health | Health check | 200 | — |
| GET | /products | Барааны жагсаалт | 200 | 422 query буруу |
| GET | /products/{id} | Нэг бараа | 200 | 404 олдохгүй |
| POST | /products | Бараа үүсгэх | 201 | 409 SKU давхардсан; 422 validation |
| GET | /warehouses | Агуулахын жагсаалт | 200 | — |
| POST | /warehouses | Агуулах үүсгэх | 201 | 409 нэр давхардсан; 422 validation |
| POST | /documents | Draft баримт үүсгэх | 201 | 404 product/warehouse байхгүй; 422 оролт буруу |
| POST | /documents/{id}/post | Draft баримт батлах | 200, POSTED | 404 олдохгүй; 409 давхар post/үлдэгдэл хүрэхгүй |
| POST | /documents/{id}/reverse | Posted баримтын хөдөлгөөнийг буцаах | 200, REVERSED | 404 олдохгүй; 409 төлөв буруу/сөрөг үлдэгдэл |
| POST | /documents/{id}/cancel | Draft баримт цуцлах | 200, CANCELLED | 404 олдохгүй; 409 төлөв буруу |
| GET | /balances | Агуулах тус бүрийн үлдэгдэл | 200 | — |

## Query параметр
`GET /products?q=гур&sort_by=name&order=asc`
- q: SKU болон барааны нэрээр хайна.
- sort_by: name эсвэл sku.
- order: asc эсвэл desc.

## Баримтын хүсэлтийн жишээ
```json
{
  "document_type": "receipt",
  "lines": [
    {"product_id": 1, "warehouse_id": 1, "quantity": "10", "unit_price": "2500.00"}
  ]
}
```
`document_type` нь receipt эсвэл issue. `quantity` нь эерэг; `unit_price` нь optional, 0 буюу эерэг байна. Баримт эхлээд DRAFT төлөвтэй үүснэ.

## Transaction ба төлөв
- POST нь бүх мөрийн үлдэгдлийг урьдчилан шалгаж, balance болон stock_movements-ийг нэг transaction-д хадгална.
- Нэг баримтын ижил агуулах/барааны мөрүүдийг нэгтгэж үлдэгдэл шалгана.
- Аль нэг мөрийн шалгалт унавал бүх өөрчлөлт rollback хийнэ.
- REVERSE нь эх баримтын movement-үүдийн эсрэг movement үүсгэж, status-ийг reversed болгоно.
- CANCEL нь зөвхөн draft баримтад ажиллана.

## Хязгаарлалт ба нотолгоо
- SQLite автомат тест нь MySQL 8-ийн бодит интеграцийн тестийг орлохгүй.
- MySQL сервер болон browser-ийн бодит шалгалтын нотолгоог ажиллуулж дууссаны дараа G2 evidence index-д нэмнэ.
