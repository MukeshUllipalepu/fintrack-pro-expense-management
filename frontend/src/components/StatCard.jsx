import { formatCurrency } from '../utils/format';

export default function StatCard({ label, value, hint, isCurrency = true }) {
  const displayValue = isCurrency ? formatCurrency(value) : value;

  return (
    <article className="stat-card card">
      <p className="stat-card__label">{label}</p>
      <p className="stat-card__value">{displayValue}</p>
      {hint && <p className="stat-card__hint">{hint}</p>}
    </article>
  );
}
