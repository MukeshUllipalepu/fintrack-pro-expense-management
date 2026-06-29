import { NavLink, useNavigate } from 'react-router-dom';
import { useAuth } from '../hooks/useAuth';
import { useToast } from '../context/ToastContext';
import ThemeToggle from './ThemeToggle';

const navLinks = [
  { to: '/dashboard', label: 'Dashboard' },
  { to: '/expenses/add', label: 'Add Expense' },
  { to: '/reports', label: 'Reports' },
  { to: '/profile', label: 'Profile' },
];

export default function Navbar() {
  const { user, logout } = useAuth();
  const { success } = useToast();
  const navigate = useNavigate();

  const handleLogout = async () => {
    await logout();
    success('Logged out successfully');
    navigate('/login');
  };

  return (
    <header className="navbar">
      <div className="navbar__brand">
        <NavLink to="/dashboard" className="navbar__logo">
          Smart Expense Tracker
        </NavLink>
      </div>

      <nav className="navbar__links">
        {navLinks.map((link) => (
          <NavLink
            key={link.to}
            to={link.to}
            className={({ isActive }) =>
              `navbar__link ${isActive ? 'navbar__link--active' : ''}`
            }
          >
            {link.label}
          </NavLink>
        ))}
      </nav>

      <div className="navbar__actions">
        <span className="navbar__user" title={user?.email}>
          {user?.name}
        </span>
        <ThemeToggle />
        <button type="button" className="btn btn--outline" onClick={handleLogout}>
          Logout
        </button>
      </div>
    </header>
  );
}
