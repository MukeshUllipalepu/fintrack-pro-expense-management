import { EXPENSE_CATEGORIES } from '../utils/constants';
import { todayInputValue } from '../utils/format';

const defaultValues = {
  amount: '',
  category: 'Food',
  description: '',
  expense_date: todayInputValue(),
};

export default function ExpenseForm({
  initialValues = defaultValues,
  onSubmit,
  submitting = false,
  submitLabel = 'Save Expense',
}) {
  const values = { ...defaultValues, ...initialValues };

  const handleSubmit = (event) => {
    event.preventDefault();
    const formData = new FormData(event.target);
    onSubmit({
      amount: Number(formData.get('amount')),
      category: formData.get('category'),
      description: formData.get('description') || null,
      expense_date: formData.get('expense_date'),
    });
  };

  return (
    <form className="form expense-form" onSubmit={handleSubmit}>
      <div className="form-grid">
        <label className="form-field">
          <span>Amount</span>
          <input
            type="number"
            name="amount"
            defaultValue={values.amount}
            min="0.01"
            step="0.01"
            placeholder="0.00"
            required
          />
        </label>

        <label className="form-field">
          <span>Category</span>
          <select name="category" defaultValue={values.category} required>
            {EXPENSE_CATEGORIES.map((category) => (
              <option key={category} value={category}>
                {category}
              </option>
            ))}
          </select>
        </label>

        <label className="form-field">
          <span>Date</span>
          <input
            type="date"
            name="expense_date"
            defaultValue={values.expense_date}
            required
          />
        </label>
      </div>

      <label className="form-field">
        <span>Description</span>
        <textarea
          name="description"
          defaultValue={values.description || ''}
          rows={3}
          placeholder="Optional notes about this expense"
        />
      </label>

      <div className="form-actions">
        <button type="submit" className="btn btn--primary" disabled={submitting}>
          {submitting ? 'Saving...' : submitLabel}
        </button>
      </div>
    </form>
  );
}
