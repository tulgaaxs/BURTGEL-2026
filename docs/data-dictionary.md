# Өгөгдлийн толь бичиг (G2)

Энэ толь нь docs/erd/schema.sql болон backend/app.py model-той тааруулсан.

| Хүснэгт | Талбар | Зориулалт | Дүрэм |
|---|---|---|---|
| products | id | Барааны дотоод ID | PK |
| products | sku | Барааны код | UNIQUE, NOT NULL |
| products | name | Барааны нэр | NOT NULL |
| warehouses | id | Агуулахын ID | PK |
| warehouses | name | Агуулахын нэр | UNIQUE, NOT NULL |
| balances | warehouse_id | Агуулах | warehouses.id руу FK; нийлмэл PK-ийн хэсэг |
| balances | product_id | Бараа | products.id руу FK; нийлмэл PK-ийн хэсэг |
| balances | quantity | Үлдэгдэл | DECIMAL(14,3), 0-ээс багагүй |
| documents | id | Баримтын ID | PK |
| documents | document_type | Баримтын төрөл | receipt / issue |
| documents | status | Баримтын төлөв | draft / posted / cancelled |
| document_lines | document_id | Толгой баримт | documents.id руу FK |
| document_lines | product_id | Бараа | products.id руу FK |
| document_lines | warehouse_id | Агуулах | warehouses.id руу FK |
| document_lines | quantity | Баримтын тоо хэмжээ | Эерэг тоо |
| stock_movements | document_id | Эх баримт | documents.id руу FK |
| stock_movements | product_id | Бараа | products.id руу FK |
| stock_movements | warehouse_id | Агуулах | warehouses.id руу FK |
| stock_movements | quantity_delta | Үлдэгдлийн өөрчлөлт | Орлого эерэг, зарлага сөрөг |

## Холбоос

- balances нь (warehouse_id, product_id) нийлмэл primary key-тэй.
- Барааны нэр balances-д давхар хадгалахгүй; products.id-аар JOIN хийж авна.
- document_lines нь тухайн мөрийн агуулахыг тодорхойлно.
- stock_movements нь баталгаажсан баримтын бодит хөдөлгөөнийг хадгална.

**Төлөв:** Schema болон ORM model-той нийцүүлсэн. Бодит MySQL дээр ажиллуулж FK/constraint-ийг шалгах шаардлагатай.
