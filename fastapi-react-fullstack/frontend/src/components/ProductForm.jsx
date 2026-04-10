import { useState } from "react";
import axios from "axios";
import UserSelect from "./UserSelect.jsx";
import CategorySelect from "./CategorySelect.jsx";

const API_BASE = import.meta.env.VITE_API_URL || "http://localhost:8000";

/**
 * Create product with multipart: FK user + category, optional image preview + file upload.
 */
export default function ProductForm({ onCreated }) {
  const [name, setName] = useState("");
  const [price, setPrice] = useState("");
  const [description, setDescription] = useState("");
  const [userId, setUserId] = useState("");
  const [categoryId, setCategoryId] = useState("");
  const [imageFile, setImageFile] = useState(null);
  const [fileFile, setFileFile] = useState(null);
  const [preview, setPreview] = useState(null);
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState(null);

  function onImageChange(e) {
    const f = e.target.files?.[0];
    setImageFile(f || null);
    if (preview) URL.revokeObjectURL(preview);
    setPreview(f ? URL.createObjectURL(f) : null);
  }

  async function handleSubmit(e) {
    e.preventDefault();
    setMessage(null);
    if (!userId || !categoryId) {
      setMessage("Please select both user and category.");
      return;
    }
    const fd = new FormData();
    fd.append("name", name);
    fd.append("price", price);
    fd.append("user_id", String(userId));
    fd.append("category_id", String(categoryId));
    if (description) fd.append("description", description);
    if (imageFile) fd.append("image", imageFile);
    if (fileFile) fd.append("file", fileFile);

    setLoading(true);
    try {
      await axios.post(`${API_BASE}/products`, fd, {
        headers: { "Content-Type": "multipart/form-data" },
      });
      setName("");
      setPrice("");
      setDescription("");
      setUserId("");
      setCategoryId("");
      setImageFile(null);
      setFileFile(null);
      if (preview) URL.revokeObjectURL(preview);
      setPreview(null);
      setMessage("Product created.");
      onCreated?.();
    } catch (err) {
      setMessage(err.response?.data?.detail || err.message || "Error");
    } finally {
      setLoading(false);
    }
  }

  return (
    <form
      onSubmit={handleSubmit}
      className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm"
    >
      <h2 className="mb-4 text-lg font-semibold text-slate-800">New product</h2>
      <div className="grid gap-4 sm:grid-cols-2">
        <div className="flex flex-col gap-1">
          <label className="text-sm font-medium text-slate-700">Name</label>
          <input
            required
            className="rounded-md border border-slate-300 px-3 py-2 text-sm"
            value={name}
            onChange={(e) => setName(e.target.value)}
          />
        </div>
        <div className="flex flex-col gap-1">
          <label className="text-sm font-medium text-slate-700">Price</label>
          <input
            required
            type="number"
            step="0.01"
            min="0"
            className="rounded-md border border-slate-300 px-3 py-2 text-sm"
            value={price}
            onChange={(e) => setPrice(e.target.value)}
          />
        </div>
        <div className="sm:col-span-2">
          <UserSelect value={userId} onChange={setUserId} disabled={loading} />
        </div>
        <div className="sm:col-span-2">
          <CategorySelect value={categoryId} onChange={setCategoryId} disabled={loading} />
        </div>
        <div className="sm:col-span-2 flex flex-col gap-1">
          <label className="text-sm font-medium text-slate-700">Description</label>
          <textarea
            rows={3}
            className="rounded-md border border-slate-300 px-3 py-2 text-sm"
            value={description}
            onChange={(e) => setDescription(e.target.value)}
          />
        </div>
        <div className="flex flex-col gap-1">
          <label className="text-sm font-medium text-slate-700">Image</label>
          <input type="file" accept="image/*" onChange={onImageChange} />
          {preview && (
            <img
              src={preview}
              alt="Preview"
              className="mt-2 max-h-40 rounded border border-slate-200 object-contain"
            />
          )}
        </div>
        <div className="flex flex-col gap-1">
          <label className="text-sm font-medium text-slate-700">Attachment</label>
          <input
            type="file"
            onChange={(e) => setFileFile(e.target.files?.[0] || null)}
          />
        </div>
      </div>
      {message && <p className="mt-3 text-sm text-slate-600">{message}</p>}
      <button
        type="submit"
        disabled={loading}
        className="mt-4 rounded-md bg-indigo-600 px-4 py-2 text-sm font-medium text-white hover:bg-indigo-700 disabled:opacity-50"
      >
        {loading ? "Saving…" : "Create product"}
      </button>
    </form>
  );
}
