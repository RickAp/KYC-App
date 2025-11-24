# KYC Verification System

A full-stack KYC verification platform built for internal backoffice operations.

## Technologies Used

### Backend
- **FastAPI** (Python 3.11): Modern, fast web framework for building APIs
- **PostgreSQL**: Relational database for structured verification request data
- **MongoDB**: NoSQL database for audit logs and activity tracking
- **SQLAlchemy**: ORM for PostgreSQL interactions
- **Pydantic**: Data validation and settings management
- **Pytest**: Testing framework

### Frontend
- **Vue 3**: Progressive JavaScript framework with Composition API
- **TypeScript**: Type-safe development
- **Tailwind CSS**: Utility-first CSS framework
- **Vue Router**: Client-side routing
- **Pinia**: State management
- **Axios**: HTTP client
- **Vite**: Build tool and development server
- **Vitest**: Testing framework

### Infrastructure
- **Docker**: Containerization
- **Docker Compose**: Multi-container orchestration
- **Nginx**: Web server for frontend production build

## Architecture Decisions

### Database Strategy

This project uses **both PostgreSQL and MongoDB** for different purposes:

**PostgreSQL** (Primary Database):
- Stores structured verification request data
- Provides ACID compliance for transactional data
- Supports relational queries and data integrity
- Ideal for main business entities with defined schemas

**MongoDB** (Audit & Logging):
- Stores audit logs and activity tracking
- Flexible schema for various event types
- Better performance for write-heavy logging operations
- Easy to query historical changes and events

This dual-database approach provides the benefits of both relational and document-based storage, using each where it excels.

### Risk Engine

The system implements a configurable risk scoring engine that evaluates verification requests based on:
- Email domain reputation (checks against risky email providers)
- Country restrictions (flags requests from sanctioned countries)
- Document completeness (validates minimum document number length)
- Required documentation presence (checks for document and selfie URLs)

Risk scores are calculated automatically and classified into three levels: Low (0-24), Medium (25-49), and High (50-100).

## Project Structure

```
.
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py              # FastAPI application and endpoints
│   │   ├── config.py            # Configuration management
│   │   ├── database.py          # Database connections
│   │   ├── models.py            # SQLAlchemy models
│   │   ├── schemas.py           # Pydantic schemas
│   │   ├── risk_engine.py       # Risk calculation logic
│   │   └── audit.py             # Audit logging
│   ├── tests/
│   │   ├── test_risk_engine.py  # Risk engine tests
│   │   └── test_api.py          # API endpoint tests
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── views/               # Page components
│   │   ├── services/            # API clients
│   │   ├── types/               # TypeScript types
│   │   ├── utils/               # Utility functions
│   │   ├── tests/               # Component tests
│   │   ├── router/              # Route configuration
│   │   ├── App.vue              # Root component
│   │   └── main.ts              # Application entry
│   ├── package.json
│   ├── Dockerfile
│   ├── nginx.conf
│   └── tailwind.config.js
├── docker-compose.yml
├── .env.example
└── README.md
```

## Getting Started

### Prerequisites

- Docker Desktop installed and running
- Git

### Installation & Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd <project-directory>
   ```

2. **Configure environment variables**
   
   Create a `.env` file in the root directory:
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` and add your MongoDB Atlas connection string:
   ```
   MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/?appName=kyc-app
   ```

3. **Start the application**
   ```bash
   docker-compose up --build
   ```
   
   This will:
   - Start PostgreSQL database
   - Start the backend API server
   - Build and start the frontend application

4. **Load sample data (Optional)**
   
   Open a new terminal and run:
   ```bash
   docker-compose exec backend python seed_data.py
   ```
   
   This will load 5 sample verification requests with different risk levels for testing.

5. **Access the application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

## Running Tests

### Backend Tests

```bash
cd backend
python -m pytest
```

Or with Docker:
```bash
docker-compose exec backend pytest
```

### Frontend Tests

```bash
cd frontend
npm test
```

## API Endpoints

### Verification Requests

- `POST /api/verification-requests` - Create a new verification request
- `GET /api/verification-requests` - List all requests (supports filtering by name and status)
- `GET /api/verification-requests/{id}` - Get a specific request by ID
- `PATCH /api/verification-requests/{id}` - Update request status

### Request Parameters

**Create Request Body:**
```json
{
  "full_name": "string",
  "email": "string",
  "phone": "string",
  "country": "string",
  "document_type": "INE|Pasaporte|Licencia",
  "document_number": "string",
  "document_url": "string (optional)",
  "selfie_url": "string (optional)"
}
```

**Update Status Body:**
```json
{
  "status": "pendiente|aprobada|rechazada|requiere_informacion"
}
```

## Known Limitations

1. **File Upload**: Currently uses URL strings for documents/selfies instead of actual file upload functionality
2. **Authentication**: No authentication/authorization system implemented (designed for internal use)
3. **Pagination**: Basic pagination implemented but could be enhanced with page size controls
4. **Real-time Updates**: No WebSocket support for real-time status updates
5. **Advanced Filtering**: Limited to name and status filtering; could add date ranges, risk levels, etc.
6. **Bulk Operations**: No support for bulk status updates or exports
7. **Email Notifications**: No notification system for status changes
8. **Analytics Dashboard**: No reporting or analytics features

## Development

### Local Development Without Docker

**Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

### Environment Variables

**Backend (.env):**
- `POSTGRES_HOST`: PostgreSQL host (default: postgres)
- `POSTGRES_PORT`: PostgreSQL port (default: 5432)
- `POSTGRES_DB`: Database name (default: kyc_verification)
- `POSTGRES_USER`: Database user (default: postgres)
- `POSTGRES_PASSWORD`: Database password (default: postgres)
- `MONGODB_URI`: MongoDB connection string (required)

## Sample Data

To test the application, you can use these sample verification requests:

**Low Risk:**
```json
{
  "full_name": "Juan Perez",
  "email": "juan@gmail.com",
  "phone": "+52123456789",
  "country": "Mexico",
  "document_type": "INE",
  "document_number": "ABCD123456789",
  "document_url": "https://example.com/doc.jpg",
  "selfie_url": "https://example.com/selfie.jpg"
}
```

**High Risk:**
```json
{
  "full_name": "Test User",
  "email": "test@tempmail.com",
  "phone": "+12345678",
  "country": "Iran",
  "document_type": "Pasaporte",
  "document_number": "12345",
  "document_url": "",
  "selfie_url": ""
}
```

## License

This project is for technical assessment purposes.

