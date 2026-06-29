import { useCallback, useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { useToast } from '../context/ToastContext';
import ExpenseFilters from '../components/ExpenseFilters';
import ExpenseTable from '../components/ExpenseTable';
import LoadingSpinner from '../components/LoadingSpinner';
import PageHeader from '../components/PageHeader';
import Pagination from '../components/Pagination';
import StatCard from '../components/StatCard';
import { getDashboard } from '../services/dashboardService';
import { deleteExpense, getExpenses } from '../services/expenseService';
import { formatCurrency, formatDate } from '../utils/format';

const initialFilters = {
  page: 1,
  page_size: 10,
  search: '',
  category: '',
  date_from: '',
  date_to: '',
  min_amount: '',
  max_amount: '',
  sort_by: 'date',
  sort_order: 'desc',
};

const buildQueryParams = (filters) => {
  const params = {
    page: filters.page,
    page_size: filters.page_size,
    sort_by: filters.sort_by,
    sort_order: filters.sort_order,
  };

  if (filters.search) params.search = filters.search;
  if (filters.category) params.category = filters.category;
  if (filters.date_from) params.date_from = filters.date_from;
  if (filters.date_to) params.date_to = filters.date_to;
  if (filters.min_amount !== '') params.min_amount = filters.min_amount;
  if (filters.max_amount !== '') params.max_amount = filters.max_amount;

  return params;
};

export default function Dashboard() {
  const [dashboard, setDashboard] = useState(null);
  const [expenseData, setExpenseData] = useState(null);
  const [filters, setFilters] = useState(initialFilters);
  const [loading, setLoading] = useState(true);
  const [tableLoading, setTableLoading] = useState(false);
  const [deletingId, setDeletingId] = useState(null);
  const { success, error } = useToast();

  const fetchDashboard = useCallback(async () => {
    const data = await getDashboard();
    setDashboard(data);
  }, []);

  const fetchExpenses = useCallback(async (activeFilters) => {
    setTableLoading(true);
    try {
      const data = await getExpenses(buildQueryParams(activeFilters));
      setExpenseData(data);
    } finally {
      setTableLoading(false);
    }
  }, []);

  useEffect(() => {
    const load = async () => {
      setLoading(true);
      try {
        await Promise.all([fetchDashboard(), fetchExpenses(initialFilters)]);
      } catch {
        error('Failed to load dashboard data');
      } finally {
        setLoading(false);
      }
    };
    load();
  }, [fetchDashboard, fetchExpenses, error]);

  const handleFiltersChange = async (nextFilters) => {
    const updated = { ...filters, ...nextFilters, page: nextFilters.page || 1 };
    setFilters(updated);
    try {
      await fetchExpenses(updated);
    } catch {
      error('Failed to load expenses');
    }
  };

  const handlePageChange = async (page) => {
    const updated = { ...filters, page };
    setFilters(updated);
    try {
      await fetchExpenses(updated);
    } catch {
      error('Failed to load expenses');
    }
  };

  const handleDelete = async (id) => {
    if (!window.confirm('Delete this expense?')) return;

    setDeletingId(id);
    try {
      await deleteExpense(id);
      success('Expense deleted');
      await Promise.all([fetchDashboard(), fetchExpenses(filters)]);
    } catch {
      error('Failed to delete expense');
    } finally {
      setDeletingId(null);
    }
  };

  const handleResetFilters = async () => {
    setFilters(initialFilters);
    try {
      await fetchExpenses(initialFilters);
    } catch {
      error('Failed to load expenses');
    }
  };

  if (loading) {
    return <LoadingSpinner fullScreen message="Loading dashboard..." />;
  }

  return (
    <section className="page">
      <PageHeader
        title="Dashboard"
        subtitle="Overview of your spending and recent activity."
        action={
          <Link to="/expenses/add" className="btn btn--primary">
            + Add Expense
          </Link>
        }
      />

      <div className="stats-grid">
        <StatCard label="Total Expenses" value={dashboard?.total_expenses} />
        <StatCard label="This Month" value={dashboard?.this_month_expenses} />
        <StatCard label="Last Month" value={dashboard?.last_month_expenses} />
        <StatCard
          label="Top Category"
          value={dashboard?.highest_spending_category_amount}
          hint={dashboard?.highest_spending_category || 'No data yet'}
        />
        <StatCard
          label="Transactions"
          value={dashboard?.total_transactions ?? 0}
          isCurrency={false}
        />
      </div>

      <div className="card">
        <div className="card__header-row">
          <h2>Recent Transactions</h2>
        </div>
        {dashboard?.recent_transactions?.length ? (
          <div className="table-wrapper">
            <table className="data-table">
              <thead>
                <tr>
                  <th>Date</th>
                  <th>Category</th>
                  <th>Description</th>
                  <th>Amount</th>
                </tr>
              </thead>
              <tbody>
                {dashboard.recent_transactions.map((item) => (
                  <tr key={item.id}>
                    <td>{formatDate(item.expense_date)}</td>
                    <td>
                      <span className="badge">{item.category}</span>
                    </td>
                    <td>{item.description || '—'}</td>
                    <td className="data-table__amount">{formatCurrency(item.amount)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        ) : (
          <p className="empty-state">No recent transactions yet.</p>
        )}
      </div>

      <div className="section-header">
        <h2>All Expenses</h2>
        <p>Search, filter, sort, and manage your expense records.</p>
      </div>

      <ExpenseFilters
        filters={filters}
        onChange={handleFiltersChange}
        onReset={handleResetFilters}
      />

      {tableLoading ? (
        <LoadingSpinner message="Loading expenses..." />
      ) : (
        <>
          <ExpenseTable
            expenses={expenseData?.items || []}
            onDelete={handleDelete}
            deletingId={deletingId}
          />
          <Pagination
            page={expenseData?.page || 1}
            totalPages={expenseData?.total_pages || 0}
            onPageChange={handlePageChange}
          />
        </>
      )}
    </section>
  );
}
