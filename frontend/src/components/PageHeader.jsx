export default function PageHeader({ title, subtitle, action }) {
  return (
    <header className="page-header page-header--row">
      <div>
        <h1>{title}</h1>
        {subtitle && <p>{subtitle}</p>}
      </div>
      {action && <div className="page-header__action">{action}</div>}
    </header>
  );
}
