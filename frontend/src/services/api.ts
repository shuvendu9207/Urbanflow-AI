const BASE_URL = 'http://localhost:8001/api';

export const fetchAnalytics = async () => {
  const res = await fetch(`${BASE_URL}/analytics`);
  return res.json();
};

export const fetchViolations = async () => {
  const res = await fetch(`${BASE_URL}/violations`);
  return res.json();
};
