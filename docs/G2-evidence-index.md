# G2 Evidence Index — L09–L16

Энэ индекс нь кодын байршил болон багшид үзүүлэх бодит нотолгоог холбох зориулалттай. Тест, MySQL ажиллагаа, screenshot, peer review-г бодитоор шалгаагүй байхад PASS гэж тэмдэглэхгүй.

| Лаб | Код / баримтын нотолгоо | Хэрэгжүүлэлтийн төлөв | Бодит шалгалтаар нөхөх зүйл |
|---|---|---|---|
| L09 | docs/erd/schema.sql, docs/data-dictionary.md | Баримт байгаа | ERD-г MySQL дээр ажиллуулж, FK/PK шалгах |
| L10 | docs/state-rules.md, docs/erd/schema.sql | Дүрмийн баримт байгаа | Movement болон transaction-ийг бодит DB дээр шалгах |
| L11 | backend/app.py, docs/api-contract.md | API хэрэгжүүлсэн | Swagger-аар endpoint бүрийг шалгаж contract-ийг баталгаажуулах |
| L12 | frontend/app.js, frontend/app.test.js | JS хайлт/эрэмбэ хэрэгжүүлсэн | Node тест ажиллуулж гаралтыг хавсаргах |
| L13 | frontend/index.html, frontend/styles.css, frontend/app.js | Form/DOM UI хэрэгжүүлсэн | Browser keyboard шалгалт, screenshot |
| L14 | frontend/api.js, frontend/api.test.js, tests/test_api.py | HTTP болон network error-ийн тестийн код нэмсэн | Node/Pytest бодит үр дүнг хавсаргах |
| L15 | docs/design-review.md | Walkthrough загвар байгаа | Peer review хийж 3 бодит зөрчил, шийдвэр бичих |
| L16 | docs/L16.md, docs/reviews/G2.md | Хамгаалалтын загвар байгаа | Хувь хүний хамгаалалт, оноо, багшийн шийдвэр |

## Ажиллуулах команд

```bash
pytest -q
node --test frontend/app.test.js frontend/api.test.js
```

## Gate-ийн нөхцөл
- MySQL дээр schema болон transaction-ийг шалгах.
- 5 endpoint-ийн гэрээг бодит хүсэлтээр шалгах.
- JS хайлт/эрэмбэ, DOM form, Fetch 200/404/network error кейсийг ажиллуулах.
- Бодит screenshot, тестийн гаралт, шалгасан commit SHA-г нэмэх.
- Peer review болон хувь хүний хамгаалалтыг багштай хийж дуусгах.

**Одоогийн үнэлгээ: NOT REVIEWED. Код нэмэгдсэн нь багшийн PASS шийдвэр гэсэн үг биш.**
