import axios from 'axios';

const api = axios.create({
  baseURL:
    import.meta.env.VITE_API_URL ||
    'http://127.0.0.1:8000/api',
});

export const getMenu = () => {
  return api.get('/menu/');
};

export const createOrder = (orderData) => {
  return api.post('/orders/', orderData);
};

export const getOrder = (orderId) => {
  return api.get(`/orders/${orderId}/`);
};

export default api;