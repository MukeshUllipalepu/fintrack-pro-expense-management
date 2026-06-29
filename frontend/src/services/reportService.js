import api from './api';

export const getMonthlyReport = async (params = {}) => {
  const { data } = await api.get('/reports/monthly', { params });
  return data;
};

export const getCategoryReport = async (params = {}) => {
  const { data } = await api.get('/reports/category', { params });
  return data;
};

export const getDailyReport = async (params = {}) => {
  const { data } = await api.get('/reports/daily', { params });
  return data;
};

export const exportReport = async (reportType = 'monthly', params = {}) => {
  const response = await api.get('/reports/export', {
    params: { report_type: reportType, ...params },
    responseType: 'blob',
  });
  return response;
};
