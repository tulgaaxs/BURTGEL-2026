# Design walkthrough ба peer review — L15

## Walkthrough: бараа бүртгэх ба орлого батлах урсгал

1. Хэрэглэгч frontend form дээр SKU болон барааны нэр оруулна.
2. frontend/app.js нь утгыг trim хийж шалгаад frontend/api.js-ээр POST /products хүсэлт илгээнэ.
3. FastAPI route Pydantic validation хийнэ.
4. SQLAlchemy products хүснэгтэд хадгалж 201 response буцаана; SKU давхардвал 409.
5. UI барааны жагсаалтыг GET /products-оор дахин ачаална.
6. Орлогын draft баримтыг POST /documents-оор үүсгэнэ.
7. POST /documents/{id}/post үед backend үлдэгдлийг шалгаж balances болон stock_movements-ийг нэг transaction-д шинэчилнэ.

## Кодын тулгалтаар олдсон 3 зөрчил ба шийдвэр

| # | Илэрсэн зөрчил | Шийдвэр / засвар | Баталгаажуулах үлдсэн ажил |
|---|---|---|---|
| 1 | Анхны ERD-д document_lines.warehouse_id байгаагүй боловч API нэг мөр аль агуулахад хамаарахыг шаардсан. | docs/erd/schema.sql болон data dictionary-д warehouse_id FK нэмсэн. | MySQL дээр schema-г ажиллуулж FK-г шалгах. |
| 2 | API contract нь зөвхөн эхний endpoint-уудыг draft байдлаар бичсэн; бодит backend-д POST warehouses, POST documents, GET balances нэмэгдсэн. | docs/api-contract.md-г бодит route-уудтай тааруулсан. | Swagger дээр бүх route-ийг бодитоор шалгах. |
| 3 | Архитектурын анхны баримт service/repository тусдаа мэт тайлбарласан ч MVP код route ба ORM үйлдлийг backend/app.py-д хамтад нь агуулж байсан. | docs/architecture.md-г бодит хэрэгжүүлэлттэй нийцүүлж, дараагийн refactor-ийг тодорхойлсон. | Багш/peer-тэй хамт архитектурын шийдвэрийг review хийх. |

## Peer review-ийн талбарын тулгалт

| Талбар | ERD | API | UI | Зөрчил/шийдвэр |
|---|---|---|---|---|
| product id | products.id PK | product_id | API response id | Нэг ID-аар холбогдоно |
| SKU | UNIQUE, NOT NULL | POST /products | SKU form | Давхардлыг 409-өөр хориглоно |
| product name | products.name | ProductRead.name | Name input | Барааны нэр products-д хадгалагдана |
| quantity | DECIMAL | эерэг quantity | balance calculation utility | Сөрөг оролтыг хориглоно |
| warehouse id | FK | document line warehouse_id | Одоогийн UI form-д агуулах сонголт хараахан байхгүй | UI document workflow-г дараагийн шатанд нэмэх |

**Төлөв:** Дээрх нь кодын self-review. Бодит peer review хийгдээгүй; peer-ийн нэр, огноо, санал болон баталгаажуулалт багштай хамт нэмэх шаардлагатай.
