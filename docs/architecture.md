# Архитектурын урсгал — G2

## Санал болгож буй хариуцлагын хуваарилалт
1. **UI / Browser:** хэрэглэгчийн оролт, loading/error төлөв, хүснэгтийн дүрслэл.
2. **Route / Controller:** HTTP хүсэлтийг хүлээн авч validation ба service рүү дамжуулах.
3. **Service:** SKU давхардал, үлдэгдэл хүрэлцээ, баримтын төлөв зэрэг бизнесийн дүрэм.
4. **Repository:** өгөгдлийн сангийн query, insert/update.
5. **Database:** PK, FK, UNIQUE, transaction зэрэг өгөгдлийн бүрэн бүтэн байдал.

## Нэг бараа нэмэх урсгал
Browser form → POST /products → route validation → product service → repository → database → response → UI update.

## Анхаарах зүйл
Энэ нь L11-д шаардагдах архитектурын тайлбарын загвар. Repo дахь бодит файлын бүтэц, framework болон кодын урсгалтай тулгаж засварлана.

**Төлөв:** DRAFT — бодит эх кодын лавлагаа оруулаагүй.
