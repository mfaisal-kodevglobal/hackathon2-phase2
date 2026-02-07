---
name: auth-system-builder
description: Implement secure authentication with signup, signin, password hashing, JWT tokens, and Better Auth integration.
---

# Authentication System Builder

## Instructions

1. **User Registration (Signup)**
   - Validate input data (email, password, etc.)
   - Hash passwords before storing
   - Prevent duplicate accounts
   - Return safe success response (no sensitive data)

2. **User Login (Signin)**
   - Verify email and password
   - Compare hashed passwords
   - Return JWT or session token
   - Handle invalid credentials properly

3. **Security**
   - Use bcrypt or argon2 for password hashing
   - Never store plain text passwords
   - Use environment variables for secrets
   - Implement token expiration

4. **JWT & Sessions**
   - Generate JWT tokens on login
   - Verify token for protected routes
   - Implement refresh tokens if needed
   - Handle logout and token invalidation

5. **Better Auth Integration**
   - Configure Better Auth provider
   - Connect database adapter
   - Setup auth routes and callbacks
   - Sync user data with database

## Best Practices

- Always hash passwords
- Never return password fields in responses
- Use short-lived access tokens
- Protect all private routes with middleware
- Rate-limit auth endpoints
- Use HTTPS in production
- Log auth errors (without sensitive data)

## Example Structure

```js
// routes/auth.js
import express from "express";
import { signup, signin } from "../controllers/authController.js";

const router = express.Router();

router.post("/signup", signup);
router.post("/signin", signin);

export default router;
