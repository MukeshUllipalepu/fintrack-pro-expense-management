import { Link } from 'react-router-dom';
import { formatCurrency, formatDate } from '../utils/format';

export default function ExpenseTable({ expenses, onDelete, deletingId }) {
  if (!expenses.length) {
    return (
      <div className="card empty-state">
        <p>No expenses found. Try adjusting filters or add a new expense.</p>
      </div>
    );
  }

  return (
    <div className="table-wrapper card">
      <table className="data-table">
        <thead>
          <tr>
            <th>Date</th>
            <th>Category</th>
            <th>Description</th>
            <th>Amount</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          {expenses.map((expense) => (
            <tr key={expense.id}>
              <td>{formatDate(expense.expense_date)}</td>
              <td>
                <span className="badge">{expense.category}</span>
              </td>
              <td>{expense.description || '—'}</td>
              <td className="data-table__amount">{formatCurrency(expense.amount)}</td>
              <td className="data-table__actions">
                <Link to={`/expenses/edit/${expense.id}`} className="btn btn--outline btn--sm">
                  Edit
                </Link>
                <button
                  type="button"
                  className="btn btn--outline btn--sm btn--danger"
                  disabled={deletingId === expense.id}
                  onClick={() => onDelete(expense.id)}
                >
                  {deletingId === expense.id ? 'Deleting...' : 'Delete'}
                </button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
