Project: Full-Stack Todo Web Application (Next.js + FastAPI + Neon + Better Auth)

Core principles:
- Correctness of business logic and data integrity
- Security-first design (authentication, authorization, user isolation)
- Spec-driven, modular, and testable architecture
- Clear separation of concerns (frontend, backend, database, auth)
- Maintainability and scalability
- Production-oriented engineering practices

Key standards:
- All API endpoints must follow REST conventions
- All task operations must enforce user ownership
- All protected endpoints must require valid JWT authentication
- Passwords must never be stored in plain text
- All database access must go through ORM (SQLModel)
- All configuration secrets must come from environment variables
- All responses must use consistent JSON formats
- All errors must use proper HTTP status codes
- All frontend API calls must include Authorization headers
- All schema changes must be done through migrations

Constraints:
- Frontend: Next.js 16+ (App Router)
- Backend: Python FastAPI
- ORM: SQLModel
- Database: Neon Serverless PostgreSQL
- Authentication: Better Auth (JWT-based)
- Auth strategy: Stateless JWT verification in backend
- Frontend and backend must share JWT secret via environment variable
- All endpoints must reject unauthenticated requests with 401
- Each user must only see and modify their own tasks
- Codebase must be spec-driven and structured by layers

Success criteria:
- Users can sign up and sign in successfully
- JWT tokens are issued and attached to every API request
- Backend correctly verifies JWT and extracts user identity
- All task CRUD operations work and are scoped to the authenticated user
- No user can access or modify another user's tasks
- Tasks persist correctly in Neon PostgreSQL
- Frontend is responsive and usable
- Backend is stateless and does not rely on frontend sessions
- System works end-to-end in a real multi-user scenario
- Security rules are enforced on every request