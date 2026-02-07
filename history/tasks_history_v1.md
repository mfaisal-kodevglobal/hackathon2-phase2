Project: Full-Stack Todo Web Application (Next.js + FastAPI + Neon + Better Auth)

Development Tasks:

Setup Phase:
- [ ] Initialize Next.js project with App Router
- [ ] Set up FastAPI backend project
- [ ] Configure Neon PostgreSQL connection
- [ ] Integrate Better Auth authentication
- [ ] Set up shared JWT configuration

Authentication Tasks:
- [ ] Implement user signup endpoint
- [ ] Implement user signin endpoint
- [ ] Create JWT token handling in frontend
- [ ] Implement authentication middleware in backend
- [ ] Test authentication workflows

Database Tasks:
- [ ] Design SQLModel schema for User entity
- [ ] Design SQLModel schema for Task entity
- [ ] Implement user-task relationship
- [ ] Create database migration scripts
- [ ] Set up connection pooling

API Development Tasks:
- [ ] Create GET /api/tasks endpoint (list user's tasks)
- [ ] Create POST /api/tasks endpoint (create task)
- [ ] Create GET /api/tasks/{id} endpoint (get specific task)
- [ ] Create PUT /api/tasks/{id} endpoint (update task)
- [ ] Create DELETE /api/tasks/{id} endpoint (delete task)
- [ ] Implement user isolation in all endpoints
- [ ] Add request validation with Pydantic models

Frontend Tasks:
- [ ] Create task listing component
- [ ] Create task creation form
- [ ] Create task detail/edit view
- [ ] Implement task completion toggle
- [ ] Add loading and error states
- [ ] Ensure responsive design

Security Tasks:
- [ ] Verify JWT tokens on all protected endpoints
- [ ] Ensure user isolation in database queries
- [ ] Implement proper error handling
- [ ] Add rate limiting to authentication endpoints
- [ ] Validate all user inputs

Testing Tasks:
- [ ] Test user signup and signin
- [ ] Test task CRUD operations
- [ ] Verify user isolation
- [ ] Test error conditions
- [ ] Perform security validation