import { Link } from 'react-router-dom';
import ThemeToggle from '../components/ThemeToggle';

export default function AuthLayout({ children, title, subtitle }) {
  return (
    <div className="auth-layout">
      <div className="auth-layout__top">
        <ThemeToggle />
      </div>
      <div className="auth-card card">
        <div className="auth-card__header">
          <h1>{title}</h1>
          {subtitle && <p>{subtitle}</p>}
        </div>
        {children}
      </div>
      <p className="auth-layout__footer">
        <Link to="/login">Login</Link>
        {' · '}
        <Link to="/register">Register</Link>
      </p>
    </div>
  );
}
