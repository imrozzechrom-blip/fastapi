import { useEffect, useState } from "react";
import { api } from "../api/client";

/**
 * Dropdown of users (foreign key selector for Product).
 * Loads GET /users on mount.
 */
export default function UserSelect({ value, onChange, disabled }) {
  const [users, setUsers] = useState([]);
  const [error, setError] = useState(null);

  useEffect(() => {
    api
      .get("/users")
      .then((res) => setUsers(res.data))
      .catch((e) => setError(e.message || "Failed to load users"));
  }, []);

  return (
    <div className="flex flex-col gap-1">
      <label className="text-sm font-medium text-slate-700">User (FK)</label>
      <select
        className="rounded-md border border-slate-300 bg-white px-3 py-2 text-sm shadow-sm focus:border-indigo-500 focus:outline-none focus:ring-1 focus:ring-indigo-500"
        value={value || ""}
        onChange={(e) => onChange(Number(e.target.value))}
        disabled={disabled}
      >
        <option value="">Select a user</option>
        {users.map((u) => (
          <option key={u.id} value={u.id}>
            {u.name} ({u.email})
          </option>
        ))}
      </select>
      {error && <p className="text-xs text-red-600">{error}</p>}
    </div>
  );
}
