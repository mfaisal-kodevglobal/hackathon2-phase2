# Hackathon Auth App

A secure authentication system built with Better Auth for Next.js applications.

## Features

- ✅ Secure user registration and login
- ✅ Password hashing with Argon2
- ✅ JWT-based session management
- ✅ Rate limiting on authentication endpoints
- ✅ Social login capabilities (configurable)
- ✅ Protected routes and pages
- ✅ Type-safe API

## Tech Stack

- Next.js 14 (App Router)
- Better Auth
- TypeScript
- Tailwind CSS (for styling examples)

## Setup

1. Install dependencies:
```bash
npm install
# or
yarn install
# or
pnpm install
```

2. Set up environment variables:
```bash
cp .env.example .env.local
```

Then update the values in `.env.local`:
- `DATABASE_URL`: Your database connection string
- `BETTER_AUTH_SECRET`: A random secret string (use `openssl rand -base64 32` to generate)

3. Run the development server:
```bash
npm run dev
# or
yarn dev
# or
pnpm dev
```

4. Open [http://localhost:3000](http://localhost:3000) in your browser.

## Environment Variables

- `DATABASE_URL`: Database connection string (supports PostgreSQL, MySQL, SQLite)
- `BETTER_AUTH_SECRET`: Secret key for signing tokens (required for production)
- Social provider IDs (optional):
  - `GOOGLE_CLIENT_ID` / `GOOGLE_CLIENT_SECRET`
  - `GITHUB_CLIENT_ID` / `GITHUB_CLIENT_SECRET`

## Key Files

- `lib/auth.ts`: Main Better Auth configuration
- `app/api/auth/[...all]/route.ts`: API route handler
- `lib/auth-client.ts`: Client-side auth utilities
- `components/login-form.tsx`: Login/signup form component
- `middleware.ts`: Rate limiting and security middleware
- `app/(auth)/signin/page.tsx`: Sign in page
- `app/(app)/dashboard/page.tsx`: Protected dashboard page

## Security Features

1. **Password Security**:
   - Automatic password hashing with Argon2
   - Configurable minimum password length (8+ characters)

2. **Session Management**:
   - Automatic session renewal
   - Configurable session expiration (7 days default)
   - Secure session tokens

3. **Rate Limiting**:
   - Protection against brute force attacks
   - Configurable limits per IP address
   - Separate limits for different auth actions

4. **Input Validation**:
   - Built-in email format validation
   - Password strength enforcement

## Adding Social Providers

To add social login providers (Google, GitHub, etc.), update the configuration in `lib/auth.ts`:

```typescript
socialProviders: {
  google: {
    clientId: process.env.GOOGLE_CLIENT_ID!,
    clientSecret: process.env.GOOGLE_CLIENT_SECRET!,
  },
  github: {
    clientId: process.env.GITHUB_CLIENT_ID!,
    clientSecret: process.env.GITHUB_CLIENT_SECRET!,
  },
}
```

## Testing

Run the authentication flow tests:
```bash
npm test
# or
yarn test
# or
pnpm test
```

Or run the manual test script:
```bash
npx tsx scripts/test-auth.ts
```

## Deployment

For production deployment:

1. Ensure `BETTER_AUTH_SECRET` is set to a strong, random value
2. Configure a production database (PostgreSQL recommended)
3. Set up proper SSL certificates
4. Configure your hosting platform's environment variables

## Learn More

- [Better Auth Documentation](https://www.better-auth.com/docs)
- [Next.js Documentation](https://nextjs.org/docs)
- [Authentication Best Practices](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)