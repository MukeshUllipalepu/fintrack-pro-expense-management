import { EXPENSE_CATEGORIES } from '../utils/constants';

const defaultFilters = {
  search: '',
  category: '',
  date_from: '',
  date_to: '',
  min_amount: '',
  max_amount: '',
  sort_by: 'date',
  sort_order: 'desc',
};

export default function ExpenseFilters({ filters, onChange, onReset }) {
  const values = { ...defaultFilters, ...filters };

  const handleChange = (event) => {
    const { name, value } = event.target;
    onChange({ ...values, [name]: value });
  };

  const handleSubmit = (event) => {
    event.preventDefault();
    onChange({ ...values, page: 1 });
  };

  return (
    <form className="card filters" onSubmit={handleSubmit}>
      <div className="filters__grid">
        <label className="form-field">
          <span>Search</span>
          <input
            type="search"
            name="search"
            value={values.search}
            onChange={handleChange}
            placeholder="Description or category"
          />
        </label>

        <label className="form-field">
          <span>Category</span>
          <select name="category" value={values.category} onChange={handleChange}>
            <option value="">All categories</option>
            {EXPENSE_CATEGORIES.map((category) => (
              <option key={category} value={category}>
                {category}
              </option>
            ))}
          </select>
        </label>

        <label className="form-field">
          <span>From date</span>
          <input
            type="date"
            name="date_from"
            value={values.date_from}
            onChange={handleChange}
          />
        </label>

        <label className="form-field">
          <span>To date</span>
          <input
            type="date"
            name="date_to"
            value={values.date_to}
            onChange={handleChange}
          />
        </label>

        <label className="form-field">
          <span>Min amount</span>
          <input
            type="number"
            name="min_amount"
            value={values.min_amount}
            onChange={handleChange}
            min="0"
            step="0.01"
            placeholder="0.00"
          />
        </label>

        <label className="form-field">
          <span>Max amount</span>
          <input
            type="number"
            name="max_amount"
            value={values.max_amount}
            onChange={handleChange}
            min="0"
            step="0.01"
            placeholder="0.00"
          />
        </label>

        <label className="form-field">
          <span>Sort by</span>
          <select name="sort_by" value={values.sort_by} onChange={handleChange}>
            <option value="date">Date</option>
            <option value="amount">Amount</option>
          </select>
        </label>

        <label className="form-field">
          <span>Order</span>
          <select name="sort_order" value={values.sort_order} onChange={handleChange}>
            <option value="desc">Descending</option>
            <option value="asc">Ascending</option>
          </select>
        </label>
      </div>

      <div className="filters__actions">
        <button type="submit" className="btn btn--primary">
          Apply filters
        </button>
        <button type="button" className="btn btn--outline" onClick={onReset}>
          Reset
        </button>
      </div>
    </form>
  );
}
