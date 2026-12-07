# API Contract — G2 (эхний хувилбар)

Энэ нь L11-ийн гэрээний ажлын загвар. Доорх path-уудыг одоо байгаа backend-ийн route-той тулгаж баталгаажуулах шаардлагатай.

| Method | Path | Зориулалт | Гол хариу |
|---|---|---|---|
| GET | /products | Барааны жагсаалт | 200 + products[] |
| GET | /products/{id} | Нэг бараа | 200; олдохгүй бол 404 |
| POST | /products | Бараа үүсгэх | 201; SKU давхардвал 409; validation алдаа 422 |
| GET | /warehouses | Агуулахын жагсаалт | 200 + warehouses[] |
| POST | /documents/{id}/post | Баримт баталгаажуулах | 200/201; төлөвийн зөрчил 409; олдохгүй 404 |

## Алдааны response-ийн санал
```json
{
  "error": {
    "code": "DUPLICATE_SKU",
    "message": "SKU бүртгэлтэй байна",
    "details": {}
  }
}
```

## Гэрээг эцэслэхийн өмнө
- Бодит backend framework, route prefix, request/response schema-г шалгах.
- 5 endpoint-ийн input/output талбар бүрийг тодорхойлох.
- 201/404/409/422-ыг бодит хүсэлтээр турших.
- Бизнесийн дүрэм service давхаргад байгааг кодоор нотлох.

**Төлөв:** DRAFT — ажиллаж буй API-аар баталгаажаагүй.
