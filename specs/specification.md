Project: Full-Stack Todo Web Application (Next.js + FastAPI + Neon + Better Auth)

Target audience:
- Developers and reviewers evaluating a spec-driven, production-style full-stack application
- Hackathon judges assessing architecture, correctness, and security

Focus:
- Secure multi-user task management system
- Clean separation between frontend, backend, database, and auth
- JWT-based authentication across service boundaries
- Real-world production patterns (stateless backend, user isolation, persistence)

Success criteria:
- Users can sign up and sign in using Better Auth
- Frontend receives and stores JWT token
- All API requests include Authorization: Bearer <token> header
- Backend verifies JWT on every protected endpoint
- Backend extracts user identity from token, not from client input
- All task CRUD operations work:
  - Create task
  - List tasks
  - Get task details
  - Update task
  - Delete task
  - Toggle completion
- Each user only sees and modifies their own tasks
- Tasks persist in Neon PostgreSQL via SQLModel
- Unauthorized requests return 401
- Cross-user access is impossible
- System works end-to-end in a real multi-user scenario

Constraints:
- Frontend: Next.js 16+ (App Router)
- Backend: Python FastAPI
- ORM: SQLModel
- Database: Neon Serverless PostgreSQL
- Authentication: Better Auth (JWT-based)
- Auth strategy: Stateless JWT verification in backend
- JWT secret shared via environment variable
- API style: REST
- Format: Spec-driven development
- Timeline: Hackathon Phase-2 scope

Not building:
- Role-based access control (RBAC)
- Admin panel or moderation features
- File uploads or attachments
- Realtime sync or websockets
- Team collaboration / shared tasks
- Mobile app
- Offline mode
- Advanced permissions system
- Notifications or reminders