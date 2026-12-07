# HTTP ажиглалтын бүртгэл — L14

| Кейс | Туршилт | Хүлээгдэж буй UI төлөв | Автомат тестийн нотолгоо | Browser гар ажиллагаа |
|---|---|---|---|---|
| HTTP-01 | 200 JSON response | success | PASS — CI run #12 | Хүлээгдэж байна |
| HTTP-02 | 404 JSON response | error (404) | PASS — CI run #12 | Хүлээгдэж байна |
| HTTP-03 | Fetch network reject | network error | PASS — CI run #12 | Offline mode-оор шалгах |
| HTTP-04 | 200 боловч буруу JSON | parse error | Шинэ тест нэмсэн; CI дахин шалгах | Хүлээгдэж байна |

## Тайлбар
Fetch нь HTTP 404/500 response дээр өөрөө заавал reject хийхгүй. response.ok болон response.status-ийг шалгана. Network failure нь fetch promise reject болох үед гарна. JSON parse алдааг тусад нь барина.

**Төлөв:** Автомат тестийн эхний 3 кейс CI-д PASS. Browser-ийн бодит screenshot болон HTTP-04-ийн шинэ CI үр дүнг нэмж баталгаажуулах шаардлагатай.
