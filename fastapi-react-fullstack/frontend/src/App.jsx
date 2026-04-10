import { useState } from "react";
import ProductForm from "./components/ProductForm.jsx";
import ProductList from "./components/ProductList.jsx";

export default function App() {
  const [refreshKey, setRefreshKey] = useState(0);

  return (
    <div className="min-h-screen">
      <header className="border-b border-slate-200 bg-white">
        <div className="mx-auto max-w-5xl px-4 py-6">
          <h1 className="text-2xl font-bold tracking-tight text-slate-900">
            Relational Shop
          </h1>
          <p className="mt-1 text-slate-600">
            FastAPI + PostgreSQL foreign keys, React + Vite + Tailwind.
          </p>
        </div>
      </header>
      <main className="mx-auto max-w-5xl space-y-8 px-4 py-8">
        <ProductForm onCreated={() => setRefreshKey((k) => k + 1)} />
        <ProductList refreshKey={refreshKey} />
      </main>
    </div>
  );
}
