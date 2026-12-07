# Development Environment

## Ашиглах технологи

- Python 3.10+
- FastAPI, SQLAlchemy
- MySQL 8+ (production database) эсвэл SQLite (локал туршилтын default)
- JavaScript ES modules, Node.js 18+
- Git, GitHub

## Хувилбар шалгах

```bash
node --version
python --version
mysql --version
git --version
```

## Backend ажиллуулах

```bash
python -m venv .venv
# Windows PowerShell:
.venv\\Scripts\\Activate.ps1
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
uvicorn backend.app:app --reload
```

Default тохиргоо SQLite ашиглана. MySQL-д холбохдоо database үүсгээд DATABASE_URL environment variable тохируул:

```text
mysql+pymysql://USERNAME:PASSWORD@localhost:3306/burtgel2026?charset=utf8mb4
```

## Frontend

API сервер ажиллаж байхад frontend/index.html файлыг browser-оор нээнэ.

## Тест

```bash
pytest -q
npm test
```

## Нууц мэдээлэл

.env файл, password, API token болон database dump-ийг GitHub repository-д commit хийхгүй. .gitignore нь эдгээр локал файлыг үл тооно.
