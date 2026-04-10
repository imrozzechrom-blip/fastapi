import { useEffect, useState } from "react";
import { api } from "../api/client";

const API_BASE = import.meta.env.VITE_API_URL || "http://localhost:8000";

function mediaUrl(path) {
  if (!path) return null;
  if (path.startsWith("http")) return path;
  return `${API_BASE}${path}`;
}

/**
 * Lists products with nested user + category (relational API response).
 */
export default function ProductList({ refreshKey }) {
  const [products, setProducts] = useState([]);
  const [error, setError] = useState(null);

  useEffect(() => {
    api
      .get("/products")
      .then((res) => setProducts(res.data))
      .catch((e) => setError(e.message || "Failed to load products"));
  }, [refreshKey]);

  if (error) {
    return (
      <div className="rounded-lg border border-red-200 bg-red-50 p-4 text-red-800">
        {error}
      </div>
    );
  }

  return (
    <div className="overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm">
      <div className="border-b border-slate-100 px-4 py-3">
        <h2 className="text-lg font-semibold text-slate-800">Products</h2>
        <p className="text-sm text-slate-500">
          Each row shows related user and category from foreign keys.
        </p>
      </div>
      <div className="divide-y divide-slate-100">
        {products.length === 0 && (
          <p className="px-4 py-6 text-sm text-slate-500">No products yet.</p>
        )}
        {products.map((p) => (
          <article key={p.id} className="flex flex-col gap-3 px-4 py-4 sm:flex-row sm:items-start">
            <div className="h-24 w-32 shrink-0 overflow-hidden rounded-md bg-slate-100">
              {p.image_url ? (
                <img
                  src={mediaUrl(p.image_url)}
                  alt={p.name}
                  className="h-full w-full object-cover"
                />
              ) : (
                <div className="flex h-full items-center justify-center text-xs text-slate-400">
                  No image
                </div>
              )}
            </div>
            <div className="min-w-0 flex-1">
              <h3 className="font-medium text-slate-900">{p.name}</h3>
              <p className="text-sm text-slate-600">${p.price}</p>
              {p.description && (
                <p className="mt-1 text-sm text-slate-500">{p.description}</p>
              )}
              <div className="mt-2 flex flex-wrap gap-2 text-xs">
                <span className="rounded-full bg-indigo-50 px-2 py-0.5 text-indigo-800">
                  User: {p.user?.name} (id {p.user?.id})
                </span>
                <span className="rounded-full bg-emerald-50 px-2 py-0.5 text-emerald-800">
                  Category: {p.category?.title} (id {p.category?.id})
                </span>
                {p.file_url && (
                  <a
                    href={mediaUrl(p.file_url)}
                    className="text-indigo-600 underline"
                    target="_blank"
                    rel="noreferrer"
                  >
                    Download file
                  </a>
                )}
              </div>
            </div>
          </article>
        ))}
      </div>
    </div>
  );
}
