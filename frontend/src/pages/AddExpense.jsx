import { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useToast } from '../context/ToastContext';
import ExpenseForm from '../components/ExpenseForm';
import PageHeader from '../components/PageHeader';
import { createExpense } from '../services/expenseService';

export default function AddExpense() {
  const [submitting, setSubmitting] = useState(false);
  const { success, error } = useToast();
  const navigate = useNavigate();

  const handleSubmit = async (payload) => {
    setSubmitting(true);
    try {
      await createExpense(payload);
      success('Expense added successfully');
      navigate('/dashboard');
    } catch (err) {
      const detail = err.response?.data?.detail;
      error(typeof detail === 'string' ? detail : 'Failed to create expense');
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <section className="page">
      <PageHeader
        title="Add Expense"
        subtitle="Record a new spending transaction."
        action={
          <Link to="/dashboard" className="btn btn--outline">
            Back to Dashboard
          </Link>
        }
      />

      <div className="card card--narrow">
        <ExpenseForm onSubmit={handleSubmit} submitting={submitting} submitLabel="Add Expense" />
      </div>
    </section>
  );
}
