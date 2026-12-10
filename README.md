# BURTGEL-2026 — Warehouse Management System

Сургалтын зориулалттай агуулахын бүртгэлийн веб систем. Repository нь FastAPI backend, JavaScript frontend, MySQL schema болон автомат тестийг агуулна.

## Боломжууд
- Бараа үүсгэх, жагсаах, SKU/нэрээр хайх, эрэмбэлэх.
- Олон агуулахын үлдэгдлийг тусад нь хадгалах, UI дээр харах.
- Draft орлого/зарлагын баримт үүсгэх; зөвхөн батлахад үлдэгдэл өөрчлөгдөнө.
- Олон мөрийн ижил барааг агуулахын түвшинд нэгтгэн тооцох.
- Давхар post хийх, сөрөг үлдэгдэл үүсгэхийг хориглох.
- Posted баримтыг эсрэг хөдөлгөөнөөр буцаах (REVERSED); draft баримтыг тусад нь цуцлах (CANCELLED).
- UI дээр loading, empty, HTTP/network error болон success төлөв харуулах.
- SQL schema ба SQLAlchemy model нь ижил багана, төрөл, үндсэн constraint ашиглана.

## Шаардлага
- Python 3.10+
- Node.js 18+
- MySQL 8+ (бодит DB туршилтад); тестүүд SQLite in-memory ашиглана.

## Ажиллуулах
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn backend.app:app --reload
```

Default database нь SQLite (`warehouse.db`). MySQL ашиглах бол эхлээд `burtgel2026` database үүсгээд орчны хувьсагч тохируул:
```text
DATABASE_URL=mysql+pymysql://USERNAME:PASSWORD@localhost:3306/burtgel2026?charset=utf8mb4
```
Нууц үгийг кодод болон repository-д бүү хадгал.

- API: http://127.0.0.1:8000
- Swagger: http://127.0.0.1:8000/docs
- Health: http://127.0.0.1:8000/health

Frontend: `frontend/index.html` файлыг API ажиллаж байх үед browser-оор нээнэ.

## API товч жагсаалт
| Method | Endpoint | Зориулалт |
|---|---|---|
| GET | /products | Барааны жагсаалт; q, sort_by, order |
| GET | /products/{id} | Нэг бараа |
| POST | /products | Бараа үүсгэх |
| GET/POST | /warehouses | Агуулах харах/үүсгэх |
| POST | /documents | Draft баримт үүсгэх |
| POST | /documents/{id}/post | Draft баримт батлах |
| POST | /documents/{id}/reverse | Posted баримтын хөдөлгөөнийг буцаах |
| POST | /documents/{id}/cancel | Draft баримт цуцлах |
| GET | /balances | Агуулах, бараа, SKU, үлдэгдэл |

Баримтын `document_type` нь `receipt` эсвэл `issue`. Мөр бүрт product_id, warehouse_id, эерэг quantity шаардлагатай; unit_price нь optional, сөрөг биш байна. Буцаалт нь эх баримтын хөдөлгөөний эсрэг stock movement үүсгэж, үлдэгдлийг нэг transaction-д шинэчилнэ. Буцаалт сөрөг үлдэгдэл үүсгэх бол 409 буцааж ямар ч өөрчлөлт хадгалахгүй.

## Тест
```bash
python -m pytest -q
node --test frontend/app.test.js frontend/api.test.js
```
CI нь main push болон pull request дээр Python, JavaScript тест ажиллуулна. Бодит тестийн үр дүн, MySQL/browser нотолгоог `docs/G2-evidence-index.md`-д зөвхөн ажиллуулж баталгаажуулсны дараа тэмдэглэнэ.

## Бүтэц
```text
backend/app.py
frontend/index.html
frontend/styles.css
frontend/app.js
frontend/api.js
frontend/inventory.js
tests/test_api.py
docs/L01.md ... docs/L16.md
docs/erd/schema.sql
docs/state-rules.md
docs/api-contract.md
docs/G2-evidence-index.md
.github/workflows/tests.yml
```
