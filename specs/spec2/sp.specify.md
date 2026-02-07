# Spec 2: Authentication & Security Layer (Better Auth + JWT + FastAPI)

## Target Audience
- Developers implementing secure authentication across frontend and backend
- Hackathon reviewers evaluating security, correctness, and architecture

## Focus
- User authentication using Better Auth on the frontend
- JWT-based stateless authentication
- Secure communication between Next.js frontend and FastAPI backend
- Enforcing user isolation at the API level

## Success Criteria
- Users can successfully sign up and sign in via Better Auth
- Better Auth issues a JWT token on successful login
- Frontend includes JWT token in Authorization header for every API request
- FastAPI backend verifies JWT signature using shared secret
- Backend extracts user identity (id, email) from JWT
- Backend no longer trusts user_id from client input
- All API endpoints require a valid JWT
- Requests without a token return 401 Unauthorized
- Users can only access and modify their own tasks
- Cross-user data access is impossible

## Constraints
- Authentication library: Better Auth (Next.js)
- Auth method: JWT (JSON Web Tokens)
- Backend framework: FastAPI
- Token verification must be stateless
- JWT secret must be shared via environment variable
- Token must be passed using: Authorization: Bearer <token>
- No backend session storage
- No direct calls from backend to frontend for auth verification
- Timeline: Hackathon Phase-2 scope

## Not Building
- OAuth providers (Google, GitHub, etc.)
- Role-based access control (RBAC)
- Refresh token rotation
- Email verification
- Password reset flows
- Multi-factor authentication
- Admin or super-user roles

## Technical Implementation Details

### Frontend (Next.js)
- Integrate Better Auth client-side
- Configure JWT plugin
- Implement login/signup UI components
- Create API client that attaches JWT to all requests
- Handle authentication state management

### Backend (FastAPI)
- Create JWT verification middleware
- Extract user identity from token
- Update all endpoints to use authenticated user from token
- Return 401 for unauthenticated requests
- Return 403/404 for cross-user access attempts

### Security Measures
- Secure JWT signing with strong secret
- Proper token expiration
- Secure transmission via HTTPS
- Protection against token leakage