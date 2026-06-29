export default function LoadingSpinner({ message = 'Loading...', fullScreen = false }) {
  return (
    <div className={`spinner-wrapper ${fullScreen ? 'spinner-wrapper--fullscreen' : ''}`}>
      <div className="spinner" aria-hidden="true" />
      {message && <p className="spinner-message">{message}</p>}
    </div>
  );
}
