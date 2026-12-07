# BURTGEL-2026 — Warehouse Management System

Сургалтын зориулалттай агуулахын бүртгэлийн веб систем. Repository нь баримт бичиг, FastAPI backend, JavaScript frontend болон автомат тестийг агуулна.

## Боломжууд

- Бараа үүсгэх, жагсаалт харах, SKU/нэрээр хайх.
- Барааны нэр болон SKU-аар эрэмбэлэх.
- Давхардсан SKU-г 409, байхгүй барааг 404, буруу оролтыг 422-оор мэдээлэх.
- Олон агуулахын үлдэгдлийг тусад нь хадгалах.
- Draft орлого/зарлагын баримт үүсгэж, баталгаажуулах үед л үлдэгдэлд нөлөөлөх.
- Үлдэгдэл хүрэлцэхгүй зарлагыг хориглох; нэг баримтыг давхар баталгаажуулахгүй.
- Fetch-ийн loading, success, empty, HTTP error, network error төлөвийг ялгах.

## Шаардлага

- Python 3.10+
- Node.js 18+ (JavaScript тестэд)
- MySQL 8+ (MySQL орчинд холбох бол); эхний туршилтад SQLite default ашиглаж болно.

## Ажиллуулах заавар

### 1. Python орчин

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Өгөгдлийн сан

Default тохиргоо SQLite ашиглаж `warehouse.db` үүсгэнэ.

MySQL ашиглахдаа эхлээд MySQL дээр `burtgel2026` database үүсгэнэ. Дараа нь `DATABASE_URL` environment variable-ийг дараах загвараар тохируулна:

```text
mysql+pymysql://USERNAME:PASSWORD@localhost:3306/burtgel2026?charset=utf8mb4
```

Нууц үгийг кодод бичихгүй, GitHub-д commit хийхгүй.

### 3. API сервер

```bash
uvicorn backend.app:app --reload
```

- API: http://127.0.0.1:8000
- Swagger: http://127.0.0.1:8000/docs
- Health: http://127.0.0.1:8000/health

### 4. Frontend

API ажиллаж байх үед `frontend/index.html` файлыг browser-оор нээнэ. Энэ нь бараа нэмэх, хайх, эрэмбэлэх, жагсаалт харах боломжтой. CORS тохиргоог production-д тодорхой origin-оор хязгаарлах шаардлагатай.

## API гэрээ

| Method | Endpoint | Зориулалт |
|---|---|---|
| GET | /products | Барааны жагсаалт; `q`, `sort_by`, `order` query |
| GET | /products/{id} | Нэг бараа |
| POST | /products | Бараа үүсгэх |
| GET | /warehouses | Агуулахын жагсаалт |
| POST | /warehouses | Агуулах үүсгэх |
| POST | /documents | Draft орлого/зарлагын баримт үүсгэх |
| POST | /documents/{id}/post | Баримтыг баталгаажуулах |
| GET | /balances | Агуулах тус бүрийн үлдэгдэл |

### Жишээ бараа үүсгэх

```bash
curl -X POST http://127.0.0.1:8000/products \
  -H "Content-Type: application/json" \
  -d '{"sku":"SKU-001","name":"Гурил"}'
```

Баримтын `document_type` нь `receipt` эсвэл `issue`. Мөр бүрт product_id, warehouse_id, эерэг quantity шаардлагатай. Draft үед үлдэгдэл өөрчлөгдөхгүй. `/post` амжилттай дуусахад stock movement болон balance нэг transaction-д шинэчлэгдэнэ.

## Тест ажиллуулах

```bash
python -m pytest -q
node --test frontend/app.test.js frontend/api.test.js
```

Тестийг өөрийн компьютер дээр ажиллуулсны дараа бодит гаралт, огноо, commit SHA-г `docs/G2-evidence-index.md` болон холбогдох лабораторийн нотолгоонд тэмдэглэ. Ажиллуулаагүй тестийг PASS гэж тэмдэглэж болохгүй.

## Фолдерын бүтэц

```text
backend/
  app.py
frontend/
  index.html
  styles.css
  app.js
  app.test.js
tests/
  test_api.py
docs/
  L01.md ... L16.md
  erd/schema.sql
  api-contract.md
  G2-evidence-index.md
```

## Өгөгдлийн гол дүрэм

- `balances` хүснэгтийн нийлмэл түлхүүр нь (warehouse_id, product_id). Барааны нэрийг products хүснэгттэй JOIN хийж авна.
- Draft баримт үлдэгдэлд нөлөөлөхгүй.
- Posted баримтыг дахин post хийх боломжгүй.
- Зарлагын дараах үлдэгдэл 0-ээс бага болох ёсгүй.
- Нууц тохиргоо, database password-ийг repository-д хадгалахгүй.
