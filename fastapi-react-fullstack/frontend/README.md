# Frontend (React + Vite + Tailwind + Axios)

This folder is the web UI. It talks to the **FastAPI backend** (default: `http://localhost:8000`).

---

## Prerequisites

- **Node.js 18+** and **npm** installed  
  Check: `node --version` and `npm --version`

---

## Step 1 — Open a terminal in this folder

```powershell
cd path\to\fastapi-react-fullstack\frontend
```

---

## Step 2 — Install dependencies

```powershell
npm install
```

---

## Step 3 — (Optional) API URL

If your API is not at `http://localhost:8000`, copy the example env file and edit it:

```powershell
copy .env.example .env
```

Set:

```env
VITE_API_URL=http://127.0.0.1:8000
```

Use the same host/port as your running `uvicorn` server.

---

## Step 4 — Start the dev server

```powershell
npm run dev
```

Open the URL Vite prints (usually [http://localhost:5173](http://localhost:5173)).

**Important:** Start the **backend** first (see `../backend/README.md`), or the UI will show errors when loading users, categories, and products.

---

## Other commands

| Command | Purpose |
|---------|---------|
| `npm run dev` | Development server with hot reload |
| `npm run build` | Production build to `dist/` |
| `npm run preview` | Preview the production build locally |

---

## Layout

| Path | Purpose |
|------|---------|
| `src/App.jsx` | Main page |
| `src/components/` | `ProductList`, `ProductForm`, `UserSelect`, `CategorySelect` |
| `src/api/client.js` | Axios instance and `baseURL` |

For API details, curl examples, and Postman, see the **`README.md`** in the project root.
