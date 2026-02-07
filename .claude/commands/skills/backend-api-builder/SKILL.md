---
name: backend-api-builder
description: Generate backend routes, handle requests and responses, and connect APIs to databases.
---

# Backend API Builder

## Instructions

1. **Project Structure**
   - Organize routes, controllers, and services
   - Separate business logic from routing
   - Use environment variables for secrets
   - Follow clean folder structure

2. **Routing & Endpoints**
   - Create RESTful routes (GET, POST, PUT, DELETE)
   - Use proper URL naming conventions
   - Validate request data
   - Return consistent JSON responses

3. **Request & Response Handling**
   - Parse request body and query params
   - Handle success and error responses
   - Use proper HTTP status codes
   - Implement global error handling

4. **Database Integration**
   - Connect to database (MongoDB / SQL)
   - Create models/schemas
   - Implement CRUD operations
   - Handle connection errors and timeouts

## Best Practices

- Keep routes thin, logic in controllers/services
- Always validate incoming data
- Use async/await with try/catch
- Never expose secrets in code
- Use consistent response format
- Log errors properly
- Write reusable database functions

## Example Structure

```js
// routes/user.js
import express from "express";
import { getUsers, createUser } from "../controllers/userController.js";

const router = express.Router();

router.get("/users", getUsers);
router.post("/users", createUser);

export default router;
