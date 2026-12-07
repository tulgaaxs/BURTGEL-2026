# HTTP ажиглалтын бүртгэл — L14

| Кейс | Туршилт | Хүлээгдэж буй үр дүн | CI бодит үр дүн | Browser гар ажиллагаа |
|---|---|---|---|---|
| HTTP-01 | 200 JSON response | Өгөгдөл амжилттай уншигдана | PASS — CI run #15 | Хүлээгдэж байна |
| HTTP-02 | 404 JSON response | HTTP error detail гарна | PASS — CI run #15 | Хүлээгдэж байна |
| HTTP-03 | Fetch network reject | Network error тусдаа гарна | PASS — CI run #15 | Offline mode-оор шалгах |
| HTTP-04 | 200 боловч буруу JSON | JSON parse error гарна | PASS — CI run #15 | Хүлээгдэж байна |

## CI тестийн үр дүн
- Python API: 3 passed.
- JavaScript: 10 passed, 0 failed.
- Workflow: https://github.com/tulgaaxs/BURTGEL-2026/actions/runs/47807268992
- Тестэлсэн кодын commit: 56078cdba0c69b773045c5b3825da94516a6eef0

## Тайлбар
Fetch нь HTTP 404/500 response дээр өөрөө заавал reject хийхгүй. response.ok болон response.status-ийг шалгана. Network failure нь fetch promise reject болох үед гарна. JSON parse алдааг тусад нь барина.

**Төлөв:** Автомат HTTP тестүүд CI-д PASS. Browser дээрх бодит offline/loading screenshot нэмж хавсаргах шаардлагатай.
