import api from './api';

export const register = async (name, email, password) => {
  const { data } = await api.post('/register', { name, email, password });
  return data;
};

export const login = async (email, password) => {
  const { data } = await api.post('/login', { email, password });
  return data;
};

export const logout = async () => {
  try {
    await api.post('/logout');
  } catch {
    // Logout is client-side; ignore network errors
  }
};

export const getProfile = async () => {
  const { data } = await api.get('/users/me');
  return data;
};

export const updateProfile = async (payload) => {
  const { data } = await api.put('/users/me', payload);
  return data;
};
