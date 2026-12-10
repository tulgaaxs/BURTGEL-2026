# G2 Evidence Index — L09–L16

Энэ индекс кодын нотолгоо, автомат тест, бодит орчны баталгаажуулалтыг тусад нь ялгана. Автомат тестийн CI PASS нь багшийн G2 PASS гэсэн үг биш.

## Одоогийн кодын өөрчлөлт
- Үндсэн салбар: main
- Засварласан хэсэг: SQL/ORM schema alignment, document lifecycle, reversal API, balances UI, API tests.
- Одоогийн засварын commit SHA: CI ажилласны дараа энэ мөрийг бодит SHA болон workflow URL-аар шинэчилнэ.

## Автомат тест
Дараах тестүүдийг repository-д нэмсэн; CI workflow-ийн бодит үр дүн гарсны дараа PASS/FAIL болон commit SHA-г энд тэмдэглэнэ.
- Python API: product validation, draft/post, duplicate post, multi-warehouse, duplicate document lines, transaction rollback, reversal, cancel.
- JavaScript: frontend utility болон HTTP tests (өмнөх тестүүд).
- Workflow: `.github/workflows/tests.yml`

## Лабораторийн нотолгоо

| Лаб | Код / баримтын нотолгоо | Кодын төлөв | Бодит шалгалтаар үлдсэн |
|---|---|---|---|
| L09 | docs/erd/schema.sql, backend/app.py | INT, DECIMAL, enum, timestamp, FK/check constraint-ийг ORM-той тааруулсан | MySQL 8 дээр schema-г ажиллуулж батлах |
| L10 | docs/state-rules.md, backend/app.py, tests/test_api.py | DRAFT/POSTED/REVERSED/CANCELLED lifecycle, reversal endpoint | MySQL transaction ба багшийн review |
| L11 | backend/app.py, docs/api-contract.md | CRUD болон document/balance endpoint | Swagger-аар бодит DB дээр шалгах |
| L12 | frontend/inventory.js, frontend/app.js, frontend/app.test.js | Хайлт, эрэмбэ, үлдэгдлийн UI | Browser дээр ажиллуулж шалгах |
| L13 | frontend/index.html, frontend/styles.css, frontend/app.js | Form, accessible status, хүснэгт, disabled loading controls | Keyboard walkthrough болон screenshot |
| L14 | frontend/api.js, frontend/api.test.js, tests/test_api.py | HTTP/network/JSON handling; API tests өргөжсөн | CI бодит үр дүн, browser offline/loading screenshot |
| L15 | docs/design-review.md | Self-review | Өөр оюутны бодит peer review: нэр, огноо, санал |
| L16 | docs/L16.md, docs/reviews/G2.md | Хамгаалалтын материал | Хувь хүний хамгаалалт, багшийн оноо/шийдвэр |

## Бодит орчны шалгах команд
```bash
python -m pytest -q
node --test frontend/app.test.js frontend/api.test.js
```

MySQL:
1. MySQL 8 дээр хоосон `burtgel2026` database үүсгэнэ.
2. `DATABASE_URL`-ийг нууц үгийг repository-д бичилгүй тохируулна.
3. API-г асааж product, warehouse, receipt, issue, reverse, /balances урсгалыг туршина.
4. Команд, серверийн хувилбар, бодит үр дүнг screenshot/log-оор хадгална.

Browser:
- Keyboard-only form navigation, required validation, loading, empty, API error, refresh, balances хүснэгтийг шалгаж screenshot хавсаргана.

Peer review:
- Өөр оюутан кодыг уншиж санал өгсний дараа нэр, огноо, шалгасан файлууд, санал/засварыг бодитоор тэмдэглэнэ. Өөрөө peer review зохиож бөглөхгүй.

**Үнэлгээ: NOT REVIEWED.** CI, MySQL, browser, peer review болон багшийн эцсийн шийдвэрийг баталгаажуулсны дараа л шинэчилнэ.
