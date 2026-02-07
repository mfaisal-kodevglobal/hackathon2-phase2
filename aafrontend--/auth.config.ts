import { betterAuth } from "better-auth";
import { toNextJsHandler } from "better-auth/next-js";

export const auth = betterAuth({
  app: {
    name: "Todo App",
    baseUrl: process.env.NEXT_PUBLIC_APP_URL || "http://localhost:3000",
  },
  database: {
    provider: "sqlite",
    url: process.env.DATABASE_URL!,
  },
  secret: process.env.BETTER_AUTH_SECRET || "fallback-dev-secret",
  emailAndPassword: {
    enabled: true,
  },
  advanced: {
    generateUserId: () => globalThis.crypto.randomUUID(),
  },
});

export const middleware = toNextJsHandler(auth);
