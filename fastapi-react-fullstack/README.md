# FastAPI + React full-stack (MySQL or PostgreSQL + foreign keys)

### 1. About the project

This repository is a **learning-friendly** full-stack example:

- **Backend:** FastAPI, SQLAlchemy 2.x, **MySQL** (`pymysql`) or **PostgreSQL** (`psycopg2`), Alembic migrations, Pydantic v2, multipart uploads, and static file serving for `uploads/`.
- **Frontend:** React 18, Vite, Axios, Tailwind CSS — create products with **foreign keys** to `User` and `Category`, upload an image and a file, and list products with **nested** user and category data.

The domain is a small **shop**: users own products; products belong to categories. Relationships are enforced with **database foreign keys** and exposed in the API as nested JSON.

**Detailed setup (recommended):**

- **Backend — step-by-step:** [backend/README.md](backend/README.md) (venv, `.env`, MySQL URL, Alembic, `uvicorn`, troubleshooting).
- **Frontend — step-by-step:** [frontend/README.md](frontend/README.md).

---

### 2. How foreign keys work in this project

- In **MySQL** or **PostgreSQL**, a foreign key (FK) is a column that **must** reference a primary key in another table. Here:
  - `products.user_id` → `users.id`
  - `products.category_id` → `categories.id`
- **SQLAlchemy** maps those columns with `ForeignKey(...)` on the `Product` model and `relationship(...)` on both sides (`User.products`, `Category.products`, `Product.user`, `Product.category`).
- **ORM queries** use `joinedload()` when listing or fetching a product so each `ProductResponse` includes **`user`** and **`category`** objects without N+1 queries.
- **API validation:** creating or updating a product checks that `user_id` and `category_id` exist before inserting/updating, so you do not store orphan FK values.

Example response shape:

```json
{
  "id": 1,
  "name": "Laptop",
  "price": 1200.0,
  "description": null,
  "image_url": "/uploads/images/....png",
  "file_url": null,
  "user": { "id": 2, "name": "Imroz" },
  "category": { "id": 3, "title": "Electronics" }
}
```

---

### 3. How to install backend

Follow **[backend/README.md](backend/README.md)** for numbered steps: open `backend/`, create a venv, `pip install -r requirements.txt`, configure **`.env`**, run migrations, start the server.

**Short version (Windows PowerShell, from `backend/`):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
copy .env.example .env
# Edit .env: set DATABASE_URL for MySQL or PostgreSQL
python -m alembic upgrade head
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Prerequisites:** Python 3.10+, and **MySQL** or **PostgreSQL** with a database already created.

---

### 4. How to run Alembic migrations

From **`backend/`** with the virtual environment activated:

```powershell
python -m alembic upgrade head
```

This applies migrations under `backend/migrations/versions/` and creates `users`, `categories`, and `products` with foreign keys (skipping objects that already exist on MySQL).

**Create a new migration after model changes** (optional):

```powershell
python -m alembic revision --autogenerate -m "describe change"
python -m alembic upgrade head
```

**MySQL and “Table already exists”:** On MySQL, DDL can auto-commit between statements. If a run fails partway, `alembic_version` might not be updated. The initial migration is **idempotent** — run `python -m alembic upgrade head` again. If the schema already matches and you only need to record the revision: `python -m alembic stamp head`.

---

### 5. How to install frontend

Follow **[frontend/README.md](frontend/README.md)**.

**Short version:**

```powershell
cd frontend
npm install
npm run dev
```

**Prerequisites:** Node.js 18+ and npm.

---

### 6. Environment variables

| Location | Variable | Purpose |
|----------|----------|---------|
| `backend/.env` | `DATABASE_URL` | **MySQL:** `mysql+pymysql://USER:PASS@127.0.0.1:3306/DBNAME` — **PostgreSQL:** `postgresql+psycopg2://USER:PASS@127.0.0.1:5432/DBNAME` |
| `frontend/.env` | `VITE_API_URL` | Optional. API base URL (default: `http://localhost:8000`) |

Copy `backend/.env.example` → `backend/.env` and `frontend/.env.example` → `frontend/.env` as needed.

**Start the API** (from `backend/` — see [backend/README.md](backend/README.md)):

```powershell
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

---

### 7. How image and file upload works

1. **Standalone uploads**
   - `POST /upload/image` — multipart field **`file`**; saves under `backend/uploads/images/` and returns `{ "url": "/uploads/images/..." }`.
   - `POST /upload/file` — same for generic files under `backend/uploads/files/`.

2. **Product create (`POST /products`)**
   - Multipart form fields: `name`, `price`, `user_id`, `category_id`, optional `description`, optional `image`, optional `file`.
   - The server saves files via `app/utils/file_handler.py`, stores **relative paths** in `image_url` / `file_url`, and returns the product with nested user and category.

3. **Static serving**
   - `app/main.py` mounts `StaticFiles` at **`/uploads`**, so a stored path like `/uploads/images/abc.png` is reachable at `http://localhost:8000/uploads/images/abc.png`.

---

### 8. CURL EXAMPLES

#### Create User

```bash
curl -X POST http://localhost:8000/users -H "Content-Type: application/json" -d "{\"name\":\"Imroz\", \"email\":\"test@mail.com\"}"
```

#### Create Category

```bash
curl -X POST http://localhost:8000/categories -H "Content-Type: application/json" -d "{\"title\":\"Electronics\"}"
```

#### Create Product with Foreign Keys + Image

From a file named `test.png` in the current directory:

```bash
curl -X POST http://localhost:8000/products ^
  -F "name=Laptop" ^
  -F "price=1200" ^
  -F "user_id=1" ^
  -F "category_id=1" ^
  -F "image=@test.png"
```

On bash (Linux/macOS/Git Bash), use line continuation with `\` instead of `^`.

**Optional:** JSON create (no multipart) when you already have URLs:

```bash
curl -X POST http://localhost:8000/products/json -H "Content-Type: application/json" -d "{\"name\":\"Desk\",\"price\":\"99.99\",\"user_id\":1,\"category_id\":1}"
```

---

### 9. How to test using Postman collection

1. Install [Postman](https://www.postman.com/).
2. **Import** → **File** → select `postman/Relational_Shop.postman_collection.json`.
3. Set collection variable **`baseUrl`** = `http://localhost:8000` (or your port).
4. Start your database (MySQL or PostgreSQL), run migrations from `backend/` (`python -m alembic upgrade head`), start the API (`python -m uvicorn app.main:app --reload --port 8000`), then:
   - Run **Create user** and **Create category** (adjust IDs in **Create product** to match).
   - Use **Create product (multipart)** and attach a file to the `image` field.
5. Open **List products** to see nested `user` and `category`.

---

### 10. Full folder structure

```
fastapi-react-fullstack/
├── README.md
├── postman/
│   └── Relational_Shop.postman_collection.json
├── backend/
│   ├── README.md                 ← backend setup & troubleshooting
│   ├── alembic.ini
│   ├── requirements.txt
│   ├── .env.example
│   ├── uploads/
│   │   ├── images/
│   │   └── files/
│   ├── migrations/
│   │   ├── env.py
│   │   ├── script.py.mako
│   │   └── versions/
│   │       └── 001_initial_tables.py
│   └── app/
│       ├── __init__.py
│       ├── main.py
│       ├── database.py
│       ├── models/
│       ├── schemas/
│       ├── routes/
│       └── utils/
└── frontend/
    ├── README.md                 ← frontend setup
    ├── index.html
    ├── package.json
    ├── vite.config.js
    ├── tailwind.config.js
    ├── postcss.config.js
    ├── .env.example
    └── src/
        ├── main.jsx
        ├── App.jsx
        ├── index.css
        ├── api/
        └── components/
```

*Note:* Alembic’s script folder is `backend/migrations` (see `alembic.ini`).

---

### 11. Explanation of each file for beginners

| File | Role |
|------|------|
| **backend** | |
| `README.md` | Step-by-step backend start, MySQL `DATABASE_URL`, common errors. |
| `requirements.txt` | Python dependencies (FastAPI, SQLAlchemy, PyMySQL, psycopg2-binary, Alembic, etc.). |
| `alembic.ini` | Alembic configuration; `script_location` = `migrations`. |
| `migrations/env.py` | Connects Alembic to `DATABASE_URL` and SQLAlchemy `Base.metadata`. |
| `migrations/versions/*.py` | Revision scripts that create/alter tables. |
| `app/main.py` | FastAPI app, CORS, `/uploads` static mount, routers. |
| `app/database.py` | SQLAlchemy `engine`, `SessionLocal`, `get_db()`, `Base`. |
| `app/models/user.py` | `User` table and `products` relationship. |
| `app/models/category.py` | `Category` table and `products` relationship. |
| `app/models/product.py` | `Product` table, FKs, relationships. |
| `app/schemas/*.py` | Pydantic request/response models (nested JSON). |
| `app/routes/*.py` | HTTP routes for users, categories, products, uploads. |
| `app/utils/file_handler.py` | Saves uploads and returns `/uploads/...` paths. |
| **frontend** | |
| `README.md` | Install and run Vite dev server. |
| `package.json` | npm scripts and dependencies. |
| `vite.config.js` | Vite + React; dev server and proxy. |
| `tailwind.config.js` | Tailwind content paths. |
| `postcss.config.js` | PostCSS for Tailwind. |
| `index.html` | HTML shell. |
| `src/main.jsx` | React entry. |
| `src/App.jsx` | Page layout. |
| `src/index.css` | Tailwind directives. |
| `src/api/client.js` | Axios `baseURL`. |
| `src/components/*.jsx` | Product form/list, user and category selects. |

---

### API quick reference

| Method | Path | Description |
|--------|------|-------------|
| CRUD | `/users` | Users |
| CRUD | `/categories` | Categories |
| CRUD | `/products` | Products (GET returns nested user + category) |
| POST | `/products/json` | JSON-only product create (optional) |
| POST | `/upload/image` | Image upload |
| POST | `/upload/file` | File upload |
| GET | `/health` | Health check |
| GET | `/docs` | Swagger UI (FastAPI) |

---

### License

Use and modify freely for learning and projects.
