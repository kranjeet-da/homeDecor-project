const API_URL = 'http://localhost:8000/api/v1'; // adjust if your backend URL differs

async function handleResponse(res) {
  if (!res.ok) {
    const text = await res.text().catch(() => null);
    const message = text || `Request failed with status ${res.status}`;
    const error = new Error(message);
    error.status = res.status;
    throw error;
  }
  return res.json().catch(() => null);
}

export async function fetchIdeas() {
  try {
    const res = await fetch(`${API_URL}/ideas`);
    return await handleResponse(res);
  } catch (err) {
    // Re-throw with a clearer message for UI
    throw new Error(err.message || 'Failed to fetch ideas');
  }
}

export async function fetchIdeaById(id) {
  try {
    const res = await fetch(`${API_URL}/ideas/${encodeURIComponent(id)}`);
    return await handleResponse(res);
  } catch (err) {
    throw new Error(err.message || `Failed to fetch idea ${id}`);
  }
}

export async function fetchIdeaByName(name) {
  try {
    const res = await fetch(`${API_URL}/ideas/${encodeURIComponent(name)}/items`);
    return await handleResponse(res);
  } catch (err) {
    throw new Error(err.message || `Failed to fetch idea ${name}`);
  }
}

// Optional: a helper to POST/PUT/DELETE if needed by the app
export async function apiRequest(path, options = {}) {
  try {
    const res = await fetch(`${API_URL}${path}`, {
      headers: { 'Content-Type': 'application/json' },
      ...options,
      body: options.body ? JSON.stringify(options.body) : undefined,
    });
    return await handleResponse(res);
  } catch (err) {
    throw err;
  }
}