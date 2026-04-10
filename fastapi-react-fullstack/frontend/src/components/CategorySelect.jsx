import { useEffect, useState } from "react";
import { api } from "../api/client";

/**
 * Dropdown of categories (foreign key selector for Product).
 */
export default function CategorySelect({ value, onChange, disabled }) {
  const [categories, setCategories] = useState([]);
  const [error, setError] = useState(null);

  useEffect(() => {
    api
      .get("/categories")
      .then((res) => setCategories(res.data))
      .catch((e) => setError(e.message || "Failed to load categories"));
  }, []);

  return (
    <div className="flex flex-col gap-1">
      <label className="text-sm font-medium text-slate-700">Category (FK)</label>
      <select
        className="rounded-md border border-slate-300 bg-white px-3 py-2 text-sm shadow-sm focus:border-indigo-500 focus:outline-none focus:ring-1 focus:ring-indigo-500"
        value={value || ""}
        onChange={(e) => onChange(Number(e.target.value))}
        disabled={disabled}
      >
        <option value="">Select a category</option>
        {categories.map((c) => (
          <option key={c.id} value={c.id}>
            {c.title}
          </option>
        ))}
      </select>
      {error && <p className="text-xs text-red-600">{error}</p>}
    </div>
  );
}
