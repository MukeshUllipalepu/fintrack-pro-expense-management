# Smart Expense Tracker

A full-stack expense management application with JWT authentication, CRUD operations, analytics dashboards, and CSV report export.

## Tech Stack

| Layer | Technologies |
|-------|-------------|
| **Frontend** | React 19, Vite, React Router, Axios, Context API |
| **Backend** | FastAPI, SQLAlchemy, Pydantic |
| **Database** | SQLite |
| **Auth** | JWT, Passlib + bcrypt |
| **Analytics** | Pandas |

---

## Features

### Authentication
- User registration and login
- JWT-based protected routes
- Password hashing (bcrypt)
- Profile management

### Expense Management
- Add, update, delete expenses
- Paginated expense list
- Search by description/category
- Filter by category, date range, amount range
- Sort by date or amount

### Dashboard
- Total expenses
- This month / last month spending
- Highest spending category
- Recent transactions
- Total transaction count

### Reports (Pandas)
- Monthly expense report
- Category-wise report
- Daily expense report
- Average monthly spending
- Highest / lowest expense
- Export reports to CSV

### UI
- Responsive layout
- Dark mode toggle
- Toast notifications
- Loading states

---

## Project Structure

```
SmartExpenseTracker/
│
├── backend/
│   ├── app/
│   │   ├── routers/          # API route handlers
│   │   ├── models/           # SQLAlchemy ORM models
│   │   ├── schemas/          # Pydantic request/response schemas
│   │   ├── services/         # Business logic layer
│   │   ├── utils/            # Constants, exceptions
│   │   ├── database.py       # DB engine & session
│   │   ├── auth.py           # JWT & password utilities
│   │   ├── config.py           # App settings
│   │   └── main.py           # FastAPI entry point
│   ├── requirements.txt
│   └── expense.db            # SQLite DB (auto-created)
│
├── frontend/
│   ├── src/
│   │   ├── components/       # Reusable UI components
│   │   ├── pages/            # Route pages
│   │   ├── services/         # Axios API clients
│   │   ├── hooks/            # Custom React hooks
│   │   ├── context/          # Auth, Theme, Toast providers
│   │   ├── utils/            # Helpers & constants
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── .env                  # Frontend env (not committed)
│   └── package.json
│
├── .gitignore
└── README.md
```

---

## Architecture

The backend follows a **layered clean architecture**:

```
Router  →  Service  →  Model/Database
   ↑           ↑
Schema      Auth/Utils
```

- **Routers**: Thin HTTP handlers, dependency injection
- **Services**: Business rules, queries, Pandas analytics
- **Schemas**: Input validation and API contracts
- **Models**: SQLAlchemy ORM entities

The frontend uses **Context API** for global state (auth, theme, toasts) and **service modules** for API calls.

---

## Prerequisites

- **Python** 3.10+
- **Node.js** 18+
- **npm**

---

## Getting Started

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd SmartExpenseTracker
```

### 2. Backend setup

```powershell
cd backend
python -m venv venv
.\venv\Scripts\activate        # Windows
# source venv/bin/activate     # macOS/Linux

pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

The API will be available at:
- **API**: http://localhost:8000
- **Swagger docs**: http://localhost:8000/docs
- **Health check**: http://localhost:8000/health

The SQLite database (`expense.db`) is created automatically on first startup.

### 3. Frontend setup

Open a **second terminal**:

```powershell
cd frontend
npm install
```

Create `frontend/.env` (if not present):

```env
VITE_API_URL=http://localhost:8000
```

Start the dev server:

```powershell
npm run dev
```

Open http://localhost:5173

### 4. Create your account

There are **no default credentials**. On first use:

1. Go to **Register**
2. Create an account (password must be at least 8 characters)
3. You will be logged in automatically

Example:

| Field | Value |
|-------|-------|
| Name | Mukesh |
| Email | you@example.com |
| Password | password123 |

---

## Environment Variables

### Backend (`backend/.env` — optional)

| Variable | Default | Description |
|----------|---------|-------------|
| `SECRET_KEY` | (dev default) | JWT signing secret — **change in production** |
| `DATABASE_URL` | `sqlite:///.../expense.db` | Database connection string |
| `DEBUG` | `false` | Enable SQL echo logging |

### Frontend (`frontend/.env`)

| Variable | Default | Description |
|----------|---------|-------------|
| `VITE_API_URL` | `http://localhost:8000` | Backend API base URL |

---

## API Endpoints

### Authentication

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| `POST` | `/register` | No | Register new user |
| `POST` | `/login` | No | Login, returns JWT |
| `POST` | `/logout` | No | Logout acknowledgment |

### Users

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| `GET` | `/users/me` | Yes | Get profile |
| `PUT` | `/users/me` | Yes | Update profile |

### Expenses

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| `GET` | `/expenses` | Yes | List expenses (paginated, filterable) |
| `GET` | `/expenses/{id}` | Yes | Get single expense |
| `POST` | `/expenses` | Yes | Create expense |
| `PUT` | `/expenses/{id}` | Yes | Update expense |
| `DELETE` | `/expenses/{id}` | Yes | Delete expense |
| `GET` | `/expenses/categories` | Yes | List valid categories |

**Query params for `GET /expenses`:** `page`, `page_size`, `search`, `category`, `date_from`, `date_to`, `min_amount`, `max_amount`, `sort_by` (`date` \| `amount`), `sort_order` (`asc` \| `desc`)

### Dashboard & Reports

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| `GET` | `/dashboard` | Yes | Dashboard summary |
| `GET` | `/reports/monthly` | Yes | Monthly report |
| `GET` | `/reports/category` | Yes | Category report |
| `GET` | `/reports/daily` | Yes | Daily report |
| `GET` | `/reports/export` | Yes | Export CSV (`report_type`: monthly, category, daily, all) |

### Auth header

```
Authorization: Bearer <your_jwt_token>
```

---

## Expense Categories

`Food` · `Travel` · `Shopping` · `Bills` · `Medical` · `Education` · `Entertainment` · `Others`

---

## Database Schema

### Users

| Column | Type |
|--------|------|
| id | INTEGER PK |
| name | VARCHAR(100) |
| email | VARCHAR(255) UNIQUE |
| password | VARCHAR(255) hashed |
| created_at | DATETIME |

### Expenses

| Column | Type |
|--------|------|
| id | INTEGER PK |
| user_id | FK → users.id |
| amount | NUMERIC(12,2) |
| category | VARCHAR(50) |
| description | TEXT |
| expense_date | DATE |
| created_at | DATETIME |

---

## Frontend Routes

| Route | Page |
|-------|------|
| `/login` | Login |
| `/register` | Register |
| `/dashboard` | Dashboard + expense list |
| `/expenses/add` | Add expense |
| `/expenses/edit/:id` | Edit expense |
| `/reports` | Analytics & CSV export |
| `/profile` | User profile |

---

## Production Build

### Backend

```powershell
cd backend
.\venv\Scripts\uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Set a strong `SECRET_KEY` in environment variables before deploying.

### Frontend

```powershell
cd frontend
npm run build
npm run preview   # preview production build locally
```

Serve the `frontend/dist` folder with any static file server (Nginx, Vercel, Netlify, etc.).

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Login/register fails | Ensure backend is running on port 8000 |
| CORS errors | Backend allows `http://localhost:5173` by default |
| `Invalid credentials` | Register first — no default user exists |
| Database empty | Normal on fresh install — register and add expenses |
| PowerShell `&&` error | Use `;` to chain commands: `cd path; command` |

---

## License

MIT (or your preferred license)

---

## Author

Built as a production-ready full-stack portfolio project.
