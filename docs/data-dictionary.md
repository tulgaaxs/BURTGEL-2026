# Өгөгдлийн толь бичиг (G2)

Энэ баримт нь L09–L10-ийн загварын талбаруудын эхний тодорхойлолт юм. Бодит schema-тай тулгаж нэр, төрөл, NULL болон FK-г эцэслэнэ.

| Хүснэгт | Талбар | Зориулалт | Дүрэм |
|---|---|---|---|
| products | id | Барааны дотоод ID | PK |
| products | sku | Барааны код | UNIQUE, NOT NULL |
| products | name | Барааны нэр | NOT NULL |
| warehouses | id | Агуулахын ID | PK |
| warehouses | name | Агуулахын нэр | NOT NULL |
| balances | warehouse_id | Агуулах | warehouses.id руу FK |
| balances | product_id | Бараа | products.id руу FK |
| balances | quantity | Үлдэгдэл | Тоон утга; сөрөг эсэхийг бизнес дүрмээр шийднэ |
| documents | id | Баримтын ID | PK |
| documents | type | Баримтын төрөл | Бизнесийн зөвшөөрсөн утгууд |
| documents | status | Баримтын төлөв | draft / posted / cancelled |
| document_lines | document_id | Толгой баримт | documents.id руу FK |
| document_lines | product_id | Бараа | products.id руу FK |
| stock_movements | document_id | Эх баримт | documents.id руу FK |
| stock_movements | product_id | Бараа | products.id руу FK |
| stock_movements | warehouse_id | Агуулах | warehouses.id руу FK |

**Нээлттэй шийдвэрүүд:** quantity-ийн нарийвчлал, нэгжийн загвар, snapshot талбарууд, давхар мөр зөвшөөрөх эсэхийг багштай баталгаажуулна.
