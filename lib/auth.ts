import { betterAuth } from 'better-auth';
import { Pool } from 'pg';

console.log('Initializing BetterAuth...');
console.log('DATABASE_URL present:', !!process.env.DATABASE_URL);

const dbConfig = process.env.DATABASE_URL
  ? new Pool({
    connectionString: process.env.DATABASE_URL,
    ssl: process.env.DATABASE_URL.includes('neon.tech') ? { rejectUnauthorized: false } : false
  })
  : { url: 'sqlite:./dev.db' };

export const auth = betterAuth({
  secret: process.env.BETTER_AUTH_SECRET || 'fallback-dev-secret-for-development',
  database: dbConfig,
  emailAndPassword: {
    enabled: true,
    requireEmailVerification: false,
    password: {
    },
  },
  socialProviders: {
  },
  session: {
    expiresIn: 7 * 24 * 60 * 60, // 7 days
    updateAge: 24 * 60 * 60, // Update session every 24 hours
  },
});

export type Session = typeof auth.$Infer.Session;