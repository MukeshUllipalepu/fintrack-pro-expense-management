/** Format a number as USD currency. */
export const formatCurrency = (value) => {
  const num = Number(value);
  if (Number.isNaN(num)) return '$0.00';
  return new Intl.NumberFormat('en-US', {
    style: 'currency',
    currency: 'USD',
  }).format(num);
};

/** Format an ISO date string for display. */
export const formatDate = (value) => {
  if (!value) return '—';
  return new Date(value).toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'short',
    day: 'numeric',
  });
};

/** Today's date in YYYY-MM-DD for input[type=date]. */
export const todayInputValue = () => new Date().toISOString().split('T')[0];
