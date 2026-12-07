# Архитектурын урсгал — G2

## Одоогийн хэрэгжүүлсэн бүтэц

1. **Frontend / Browser:** frontend/index.html, styles.css, app.js. Form, хайлт, эрэмбэ, loading/error төлөв.
2. **HTTP client:** frontend/api.js. Fetch хүсэлт, JSON parse, response.ok/status шалгалт.
3. **API / Controller:** backend/app.py доторх FastAPI route-ууд. Request validation болон HTTP status code.
4. **ORM / Database:** SQLAlchemy model болон session. MySQL URL тохируулбал MySQL, default үед SQLite ашиглана.
5. **Inventory rules:** баримт post хийх үед draft төлөв, орлого/зарлагын тэмдэг, үлдэгдэл хүрэлцээ, давхар post-оос хамгаалах шалгалт.

## Бараа нэмэх урсгал

Browser form → POST /products → Pydantic validation → SQLAlchemy session → products table → 201 response → frontend жагсаалтыг дахин ачаална.

## Баримт батлах урсгал

Draft document → POST /documents/{id}/post → баримтын төлөв шалгах → үлдэгдлийг түгжиж шалгах → balances шинэчлэх + stock_movements нэмэх → transaction commit.

Алдаа гарвал transaction rollback хийгдэж, үлдэгдэл өөрчлөгдөхгүй.

## Архитектурын хязгаар ба дараагийн сайжруулалт

Одоогийн сургалтын MVP-д route, бизнесийн дүрэм, өгөгдлийн сангийн үйлдэл backend/app.py нэг файлд байна. Дараагийн шатанд service болон repository модулиудад салгаж болно. Authentication/role authorization болон reversal одоогоор хэрэгжээгүй.

**Төлөв:** Одоогийн кодын бүтэцтэй нийцүүлсэн тайлбар. MySQL болон transaction-ийг бодит орчинд шалгах шаардлагатай.
