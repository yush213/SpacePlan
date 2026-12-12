// One place for all calls to the FastAPI backend.
export const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

export async function getHealth() {
  const res = await fetch(`${API_URL}/health`)
  if (!res.ok) throw new Error(`Backend answered ${res.status}`)
  return res.json()
}
