import { useState } from 'react';
import { useAuth } from '../hooks/useAuth';
import { useToast } from '../context/ToastContext';
import PageHeader from '../components/PageHeader';
import { updateProfile } from '../services/authService';

export default function Profile() {
  const { user, setUser } = useAuth();
  const [name, setName] = useState(user?.name || '');
  const [email, setEmail] = useState(user?.email || '');
  const [submitting, setSubmitting] = useState(false);
  const { success, error } = useToast();

  const handleSubmit = async (event) => {
    event.preventDefault();
    setSubmitting(true);
    try {
      const updated = await updateProfile({ name, email });
      setUser(updated);
      success('Profile updated successfully');
    } catch (err) {
      const detail = err.response?.data?.detail;
      error(typeof detail === 'string' ? detail : 'Failed to update profile');
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <section className="page">
      <PageHeader
        title="Profile"
        subtitle="Manage your account information."
      />

      <div className="card card--narrow">
        <form className="form" onSubmit={handleSubmit}>
          <label className="form-field">
            <span>Full Name</span>
            <input
              type="text"
              value={name}
              onChange={(e) => setName(e.target.value)}
              required
              minLength={2}
            />
          </label>

          <label className="form-field">
            <span>Email</span>
            <input
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              required
            />
          </label>

          <div className="profile-meta">
            <p>
              <strong>Member since:</strong>{' '}
              {user?.created_at
                ? new Date(user.created_at).toLocaleDateString('en-US', {
                    year: 'numeric',
                    month: 'long',
                    day: 'numeric',
                  })
                : '—'}
            </p>
          </div>

          <div className="form-actions">
            <button type="submit" className="btn btn--primary" disabled={submitting}>
              {submitting ? 'Saving...' : 'Save Changes'}
            </button>
          </div>
        </form>
      </div>
    </section>
  );
}
