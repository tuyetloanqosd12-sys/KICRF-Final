// Utility to get the correct backend URL
export const getBackendURL = () => {
  // If REACT_APP_BACKEND_URL is explicitly set, use it
  if (process.env.REACT_APP_BACKEND_URL) {
    return process.env.REACT_APP_BACKEND_URL;
  }
  
  // Otherwise, use relative URLs (same origin)
  // This works both for localhost and production domains
  return '';
};

// Helper for making authenticated API requests
export const makeAuthRequest = async (url, options = {}) => {
  const token = localStorage.getItem('admin_token');
  
  const headers = {
    ...options.headers,
  };
  
  if (token) {
    headers['Authorization'] = `Bearer ${token}`;
  }
  
  if (options.body && typeof options.body === 'object') {
    headers['Content-Type'] = 'application/json';
  }
  
  return fetch(url, {
    ...options,
    headers,
    body: options.body ? (typeof options.body === 'string' ? options.body : JSON.stringify(options.body)) : undefined
  });
};
