export default function Pagination({ page, totalPages, onPageChange }) {
  if (totalPages <= 1) return null;

  const pages = Array.from({ length: totalPages }, (_, i) => i + 1);
  const visiblePages = pages.filter(
    (p) => p === 1 || p === totalPages || Math.abs(p - page) <= 1,
  );

  return (
    <nav className="pagination" aria-label="Pagination">
      <button
        type="button"
        className="btn btn--outline"
        disabled={page <= 1}
        onClick={() => onPageChange(page - 1)}
      >
        Previous
      </button>

      <div className="pagination__pages">
        {visiblePages.map((p, index) => {
          const prev = visiblePages[index - 1];
          const showEllipsis = prev && p - prev > 1;
          return (
            <span key={p} className="pagination__page-group">
              {showEllipsis && <span className="pagination__ellipsis">…</span>}
              <button
                type="button"
                className={`btn btn--outline ${p === page ? 'pagination__btn--active' : ''}`}
                onClick={() => onPageChange(p)}
              >
                {p}
              </button>
            </span>
          );
        })}
      </div>

      <button
        type="button"
        className="btn btn--outline"
        disabled={page >= totalPages}
        onClick={() => onPageChange(page + 1)}
      >
        Next
      </button>
    </nav>
  );
}
