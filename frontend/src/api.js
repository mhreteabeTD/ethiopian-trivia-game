const API_BASE = import.meta.env.VITE_API_URL || '/api';

export async function verifyInitData(initData) {
  const res = await fetch(`${API_BASE}/auth/verify`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ initData }),
  });
  if (!res.ok) throw new Error('Auth failed');
  return res.json();
}
