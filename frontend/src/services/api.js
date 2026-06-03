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


export async function createUser(userData) {
  return await apiRequest('/users', {
    method: 'POST',
    body: userData, // Convert the object to JSON
  });
}


export async function accessToken(username, password) {
  const formData = new URLSearchParams();
  formData.append('username', username);
  formData.append('password', password);

  const response = await fetch(`${API_URL}/token`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: formData,
  });

  const data = await response.json();
  if (!response.ok) {
    throw new Error(data.detail || 'Login failed');
  }
  localStorage.setItem('access_token', data.access_token);  
  return data;
}
 

export async function fetchUserProfile() {
  const token = localStorage.getItem('access_token');
  const response = await apiRequest('/me', {
    method: 'GET',
    headers: { Authorization: `Bearer ${token}` },
  });

  // const data = await response.json();

  console.log("STATUS:", response.ok);
  console.log("DATA:", response);

  // if (!response.ok) {
  //   throw new Error('Failed to fetch user profile');
  // }

  return await response;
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
async function apiRequest(endpoint, options = {}) {
  const response = await fetch(
    `${API_URL}${endpoint}`,
    {
      headers: {
        "Content-Type": "application/json",
        ...(options.headers || {}),
      },
      ...options,
      body: options.body
        ? JSON.stringify(options.body)
        : undefined,
    }
  );

  const data = await response.json();

  // if (!response.ok) {
  //   throw new Error(JSON.stringify(data));
  // }

  return data;
}