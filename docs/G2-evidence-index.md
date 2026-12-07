# G2 Evidence Index — L09–L16

Кодын хэрэгжүүлэлт болон бодит шалгалтын үр дүнг тусад нь тэмдэглэв. CI PASS болсон нь багшийн G2 PASS шийдвэр гэсэн үг биш.

## Тестийн баталгаатай нотолгоо

- Тестэлсэн commit: 56078cdba0c69b773045c5b3825da94516a6eef0
- GitHub Actions: https://github.com/tulgaaxs/BURTGEL-2026/actions/runs/47807268992
- Python API: 3 passed.
- JavaScript: 10 passed, 0 failed.
- CI дараагийн docs шинэчлэлтүүдэд мөн автоматаар ажиллана.

| Лаб | Код / баримтын нотолгоо | Хэрэгжүүлэлтийн төлөв | Үлдсэн шалгалт |
|---|---|---|---|
| L09 | docs/erd/schema.sql, docs/data-dictionary.md, backend/app.py | Загвар ба ORM нийцүүлсэн | MySQL дээр schema ажиллуулах, FK/PK шалгах |
| L10 | docs/state-rules.md, backend/app.py | Draft/post болон movement logic хэрэгжүүлсэн | MySQL transaction, давхар мөр/давхар post шалгах |
| L11 | backend/app.py, docs/api-contract.md | API route болон SQLite API тест ажилласан | MySQL холболт, Swagger-аар гараар шалгах |
| L12 | frontend/inventory.js, frontend/app.js, frontend/app.test.js | JS хайлт/эрэмбэ/үлдэгдэл тооцооны 6 тест PASS | Аман тайлбар |
| L13 | frontend/index.html, frontend/styles.css, frontend/app.js | Form/DOM UI хэрэгжүүлсэн | Browser keyboard шалгалт, screenshot |
| L14 | frontend/api.js, frontend/api.test.js, tests/test_api.py | Python 3, JavaScript 4 HTTP, нийт JS 10 тест PASS | Browser offline/loading screenshot |
| L15 | docs/design-review.md | Self-review-ийн 3 зөрчил тэмдэглэсэн | Peer review бодитоор хийж peer-ийн санал/нэр/огноо нэмэх |
| L16 | docs/L16.md, docs/reviews/G2.md | Хамгаалалтын загвар байгаа | Хувь хүний хамгаалалт, багшийн оноо/шийдвэр |

## Дахин ажиллуулах

```bash
python -m pytest -q
node --test frontend/app.test.js frontend/api.test.js
```

## Gate-ийн нөхцөл
- MySQL дээр schema болон transaction-ийг шалгах.
- Endpoint-ийн гэрээг бодит хүсэлтээр шалгах.
- Browser keyboard болон network төлөвийн screenshot нэмэх.
- Peer review болон хувь хүний хамгаалалтыг багштай хийж дуусгах.

**Одоогийн үнэлгээ: NOT REVIEWED. Багшийн эцсийн шалгалт шаардлагатай.**
