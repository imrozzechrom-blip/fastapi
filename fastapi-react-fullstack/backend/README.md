# Backend (FastAPI + SQLAlchemy + Alembic)

This folder is the API server. It supports **MySQL** (via `pymysql`) and **PostgreSQL** (via `psycopg2`). Your connection string in `.env` decides which database is used.

---

## Before you start (checklist)

1. **Python 3.10+** installed. Check: `python --version`
2. **MySQL** or **PostgreSQL** installed and **running**
3. An **empty database** created (for example `fastapi_db` in MySQL)

**MySQL example (run in MySQL client or Workbench):**

```sql
CREATE DATABASE fastapi_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

**PostgreSQL example:**

```sql
CREATE DATABASE appdb;
```

---

## Step 1 — Open a terminal in this folder

You must run commands from the **`backend`** directory (the folder that contains `app/`, `requirements.txt`, and `alembic.ini`).

**Windows PowerShell:**

```powershell
cd C:\Users\Admin\Desktop\fastapi-react-fullstack\backend
```

(Change the path if your project lives somewhere else.)

---

## Step 2 — Create and activate a virtual environment

**Windows PowerShell:**

```powershell
python -m venv .venv
```

If `python` fails, try `py -3 -m venv .venv`.

**Activate the venv:**

```powershell
.\.venv\Scripts\Activate.ps1
```

If you see an execution policy error, run **once** (as Administrator or for current user):

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then try activating again.

You should see `(.venv)` at the start of your prompt. **Every new terminal** must activate the venv again before running the API or Alembic.

> If you already use a venv named `myvenv`, activate it instead: `.\myvenv\Scripts\Activate.ps1`

---

## Step 3 — Install Python dependencies

With the venv **activated**:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Wait until it finishes with no errors.

---

## Step 4 — Create `.env` with `DATABASE_URL`

1. Copy the example file:

```powershell
copy .env.example .env
```

2. Open **`backend\.env`** in an editor and set **`DATABASE_URL`**.

### MySQL (recommended if you use MySQL)

Format:

```env
DATABASE_URL=mysql+pymysql://USERNAME:PASSWORD@HOST:3306/DATABASE_NAME
```

**Real example** (user `root`, password `root`, database `fastapi_db` on this PC):

```env
DATABASE_URL=mysql+pymysql://root:root@127.0.0.1:3306/fastapi_db
```

**Important:**

- Use **`mysql+pymysql://`** (not plain `mysql://`).
- If your password has special characters (`@`, `#`, `%`, etc.), you must **URL-encode** them (for example `@` → `%40`).
- Prefer **`127.0.0.1`** instead of `localhost` if you see odd connection errors on Windows.

### PostgreSQL

```env
DATABASE_URL=postgresql+psycopg2://postgres:postgres@127.0.0.1:5432/appdb
```

Save the file. The app reads `.env` automatically via `pydantic-settings`.

---

## Step 5 — Run database migrations (Alembic)

Still in **`backend`**, venv **activated**:

```powershell
python -m alembic upgrade head
```

- Use **`python -m alembic`** so you do not depend on `alembic` being on the system PATH.
- This creates tables `users`, `categories`, `products` (if they do not exist yet).

**If MySQL says a table already exists:** the first migration in this project is **idempotent**; run `python -m alembic upgrade head` again after updating the repo. If the schema is already correct and only Alembic’s version table is missing, you can run `python -m alembic stamp head` (see root `README.md`).

---

## Step 6 — Start the API server

Still in **`backend`**, venv **activated**:

```powershell
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

- **`app.main:app`** means: module `app.main`, variable `app` (the FastAPI instance).
- **`--reload`** restarts the server when you edit code (development only).

**Success looks like:** lines such as `Uvicorn running on http://0.0.0.0:8000`.

**Check in a browser:**

- [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health) → should return `{"status":"ok"}`
- [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) → Swagger UI

Leave this terminal window open while you develop.

---

## Quick reference (copy-paste order)

```powershell
cd path\to\fastapi-react-fullstack\backend
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
copy .env.example .env
# Edit .env — set DATABASE_URL for MySQL or PostgreSQL
python -m alembic upgrade head
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

---

## Troubleshooting

| Problem | What to try |
|--------|-------------|
| `'uvicorn' is not recognized` | Use `python -m uvicorn ...` (venv must be activated). |
| `'alembic' is not recognized` | Use `python -m alembic ...`. |
| `ModuleNotFoundError: No module named 'app'` | You are not in the **`backend`** folder, or venv is not activated. `cd` to `backend` first. |
| Database connection errors | Confirm MySQL/PostgreSQL is running, database exists, user/password/host/port in `DATABASE_URL` are correct. |
| MySQL authentication plugin errors | Install `cryptography` (`pip install cryptography`) or change MySQL user to `mysql_native_password` (MySQL 8 docs). |
| Port 8000 already in use | Stop the other program or use another port: `--port 8001` and point the frontend to that port. |
| CORS errors from the React app | `app/main.py` allows `http://localhost:5173`; add your origin if you use another URL. |

---

## Project layout (this folder)

| Path | Purpose |
|------|---------|
| `app/main.py` | FastAPI app entry, CORS, static `/uploads` |
| `app/database.py` | Engine and sessions; reads `DATABASE_URL` |
| `app/models/` | SQLAlchemy models and foreign keys |
| `app/routes/` | HTTP routes |
| `migrations/` | Alembic revisions |
| `uploads/` | Saved images and files |
| `.env` | Your secrets (not committed); copy from `.env.example` |

For the full repository overview, see the **`README.md`** in the project root.
