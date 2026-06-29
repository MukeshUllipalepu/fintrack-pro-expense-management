import { useCallback, useEffect, useState } from 'react';
import { useToast } from '../context/ToastContext';
import LoadingSpinner from '../components/LoadingSpinner';
import PageHeader from '../components/PageHeader';
import StatCard from '../components/StatCard';
import {
  exportReport,
  getCategoryReport,
  getDailyReport,
  getMonthlyReport,
} from '../services/reportService';
import { formatCurrency, formatDate } from '../utils/format';

const TABS = [
  { id: 'monthly', label: 'Monthly' },
  { id: 'category', label: 'Category' },
  { id: 'daily', label: 'Daily' },
];

const downloadBlob = (blob, filename) => {
  const url = window.URL.createObjectURL(blob);
  const link = document.createElement('a');
  link.href = url;
  link.download = filename;
  document.body.appendChild(link);
  link.click();
  link.remove();
  window.URL.revokeObjectURL(url);
};

export default function Reports() {
  const [activeTab, setActiveTab] = useState('monthly');
  const [monthlyData, setMonthlyData] = useState(null);
  const [categoryData, setCategoryData] = useState(null);
  const [dailyData, setDailyData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [exporting, setExporting] = useState(false);
  const { success, error } = useToast();

  const fetchReports = useCallback(async () => {
    setLoading(true);
    try {
      const [monthly, category, daily] = await Promise.all([
        getMonthlyReport(),
        getCategoryReport(),
        getDailyReport(),
      ]);
      setMonthlyData(monthly);
      setCategoryData(category);
      setDailyData(daily);
    } catch {
      error('Failed to load reports');
    } finally {
      setLoading(false);
    }
  }, [error]);

  useEffect(() => {
    fetchReports();
  }, [fetchReports]);

  const activeSummary =
    activeTab === 'monthly'
      ? monthlyData?.summary
      : activeTab === 'category'
        ? categoryData?.summary
        : dailyData?.summary;

  const handleExport = async (reportType) => {
    setExporting(true);
    try {
      const response = await exportReport(reportType);
      const disposition = response.headers['content-disposition'] || '';
      const match = disposition.match(/filename="(.+)"/);
      const filename = match?.[1] || `${reportType}_expense_report.csv`;
      downloadBlob(new Blob([response.data], { type: 'text/csv' }), filename);
      success('Report exported successfully');
    } catch {
      error('Failed to export report');
    } finally {
      setExporting(false);
    }
  };

  if (loading) {
    return <LoadingSpinner fullScreen message="Loading reports..." />;
  }

  return (
    <section className="page">
      <PageHeader
        title="Reports"
        subtitle="Analytics powered by Pandas — monthly, category, and daily breakdowns."
        action={
          <div className="btn-group">
            <button
              type="button"
              className="btn btn--primary"
              disabled={exporting}
              onClick={() => handleExport(activeTab)}
            >
              {exporting ? 'Exporting...' : `Export ${activeTab}`}
            </button>
            <button
              type="button"
              className="btn btn--outline"
              disabled={exporting}
              onClick={() => handleExport('all')}
            >
              Export all
            </button>
          </div>
        }
      />

      {activeSummary && (
        <div className="stats-grid stats-grid--compact">
          <StatCard label="Total Spent" value={activeSummary.total_expenses} />
          <StatCard label="Avg Monthly" value={activeSummary.average_monthly_spending} />
          <StatCard label="Highest Expense" value={activeSummary.highest_expense} />
          <StatCard label="Lowest Expense" value={activeSummary.lowest_expense} />
          <StatCard
            label="Transactions"
            value={activeSummary.total_transactions}
            isCurrency={false}
          />
        </div>
      )}

      <div className="tabs">
        {TABS.map((tab) => (
          <button
            key={tab.id}
            type="button"
            className={`tabs__btn ${activeTab === tab.id ? 'tabs__btn--active' : ''}`}
            onClick={() => setActiveTab(tab.id)}
          >
            {tab.label}
          </button>
        ))}
      </div>

      {activeTab === 'monthly' && (
        <div className="table-wrapper card">
          <table className="data-table">
            <thead>
              <tr>
                <th>Month</th>
                <th>Total</th>
                <th>Transactions</th>
              </tr>
            </thead>
            <tbody>
              {monthlyData?.monthly?.length ? (
                monthlyData.monthly.map((row) => (
                  <tr key={`${row.year}-${row.month}`}>
                    <td>{row.month_label}</td>
                    <td className="data-table__amount">{formatCurrency(row.total_amount)}</td>
                    <td>{row.transaction_count}</td>
                  </tr>
                ))
              ) : (
                <tr>
                  <td colSpan={3} className="empty-state">
                    No monthly data available.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      )}

      {activeTab === 'category' && (
        <div className="table-wrapper card">
          <table className="data-table">
            <thead>
              <tr>
                <th>Category</th>
                <th>Total</th>
                <th>Share</th>
                <th>Transactions</th>
              </tr>
            </thead>
            <tbody>
              {categoryData?.categories?.length ? (
                categoryData.categories.map((row) => (
                  <tr key={row.category}>
                    <td>
                      <span className="badge">{row.category}</span>
                    </td>
                    <td className="data-table__amount">{formatCurrency(row.total_amount)}</td>
                    <td>{row.percentage}%</td>
                    <td>{row.transaction_count}</td>
                  </tr>
                ))
              ) : (
                <tr>
                  <td colSpan={4} className="empty-state">
                    No category data available.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      )}

      {activeTab === 'daily' && (
        <div className="table-wrapper card">
          <table className="data-table">
            <thead>
              <tr>
                <th>Date</th>
                <th>Total</th>
                <th>Transactions</th>
              </tr>
            </thead>
            <tbody>
              {dailyData?.daily?.length ? (
                dailyData.daily.map((row) => (
                  <tr key={row.expense_date}>
                    <td>{formatDate(row.expense_date)}</td>
                    <td className="data-table__amount">{formatCurrency(row.total_amount)}</td>
                    <td>{row.transaction_count}</td>
                  </tr>
                ))
              ) : (
                <tr>
                  <td colSpan={3} className="empty-state">
                    No daily data available.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      )}
    </section>
  );
}
