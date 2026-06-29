import { useEffect, useState } from 'react';
import { Link, useNavigate, useParams } from 'react-router-dom';
import { useToast } from '../context/ToastContext';
import ExpenseForm from '../components/ExpenseForm';
import LoadingSpinner from '../components/LoadingSpinner';
import PageHeader from '../components/PageHeader';
import { getExpense, updateExpense } from '../services/expenseService';

export default function EditExpense() {
  const { id } = useParams();
  const [expense, setExpense] = useState(null);
  const [loading, setLoading] = useState(true);
  const [submitting, setSubmitting] = useState(false);
  const { success, error } = useToast();
  const navigate = useNavigate();

  useEffect(() => {
    const loadExpense = async () => {
      try {
        const data = await getExpense(id);
        setExpense(data);
      } catch {
        error('Expense not found');
        navigate('/dashboard');
      } finally {
        setLoading(false);
      }
    };
    loadExpense();
  }, [id, error, navigate]);

  const handleSubmit = async (payload) => {
    setSubmitting(true);
    try {
      await updateExpense(id, payload);
      success('Expense updated successfully');
      navigate('/dashboard');
    } catch (err) {
      const detail = err.response?.data?.detail;
      error(typeof detail === 'string' ? detail : 'Failed to update expense');
    } finally {
      setSubmitting(false);
    }
  };

  if (loading) {
    return <LoadingSpinner fullScreen message="Loading expense..." />;
  }

  return (
    <section className="page">
      <PageHeader
        title="Edit Expense"
        subtitle={`Update expense #${id}`}
        action={
          <Link to="/dashboard" className="btn btn--outline">
            Back to Dashboard
          </Link>
        }
      />

      <div className="card card--narrow">
        <ExpenseForm
          initialValues={{
            amount: expense.amount,
            category: expense.category,
            description: expense.description,
            expense_date: expense.expense_date,
          }}
          onSubmit={handleSubmit}
          submitting={submitting}
          submitLabel="Update Expense"
        />
      </div>
    </section>
  );
}
