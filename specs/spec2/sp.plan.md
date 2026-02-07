# Spec 2 Implementation Plan: Authentication & Security Layer

## Project: Full-Stack Todo Web Application (Spec 2 - Authentication & Security Layer)

### Implementation Strategy:
- Integrate Better Auth in Next.js frontend
- Configure JWT plugin for token issuance
- Implement FastAPI JWT verification middleware
- Update all backend endpoints to enforce authenticated access
- Remove trust in client-provided user_id
- Enforce user data isolation

### Phase 2 — Authentication & Security Layer

#### Step 1: Frontend Auth Setup
- Install Better Auth dependencies in Next.js project
- Configure Better Auth with JWT plugin
- Set up shared JWT secret in environment variables
- Create authentication context/provider

#### Step 2: Frontend UI Components
- Implement login page component
- Implement signup page component
- Create protected route wrapper
- Add logout functionality

#### Step 3: Frontend API Client
- Create API client utility that intercepts requests
- Attach JWT token to Authorization header for all API calls
- Handle token refresh if needed
- Manage authentication state

#### Step 4: Backend Middleware Development
- Create JWT verification middleware for FastAPI
- Implement token decoding and validation
- Extract user identity (id, email) from token
- Handle invalid/expired token cases

#### Step 5: Backend Endpoint Updates
- Update all task endpoints to use authenticated user from token
- Remove user_id parameter from request body/query
- Implement 401 response for unauthenticated requests
- Implement 403/404 response for cross-user access attempts

#### Step 6: Security Hardening
- Ensure all endpoints require valid JWT
- Verify no endpoint accessible without token
- Test cross-user access prevention
- Validate proper error responses

#### Step 7: Integration Testing
- Test complete auth flow: signup → signin → API access → logout
- Verify user isolation: login as user A, verify cannot access user B's data
- Test error conditions: invalid token, expired token, no token

### Deliverables:
- Fully secured backend with JWT-based authentication
- Stateless authentication system
- No endpoint accessible without valid token
- Cross-user data access prevented

### Quality Gates (must pass before completion):
- All endpoints secured with JWT
- All task operations scoped to authenticated user
- 401 returned for requests without token
- 403/404 returned for cross-user access attempts
- No plaintext passwords in code
- No hardcoded secrets
- All core flows tested manually:
  - Signup with Better Auth
  - Signin with Better Auth
  - Create task with authenticated user
  - List tasks for authenticated user
  - Update task for authenticated user
  - Delete task for authenticated user
  - Attempt to access other user's data → should fail
  - Logout and attempt API access → should return 401