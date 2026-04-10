import axios from "axios";

// Set VITE_API_URL in .env (see README) or use default local API
const baseURL = import.meta.env.VITE_API_URL || "http://localhost:8000";

export const api = axios.create({
  baseURL,
  headers: {
    "Content-Type": "application/json",
  },
});
