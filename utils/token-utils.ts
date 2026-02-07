// utils/token-utils.ts
import { auth } from '@/lib/auth';

/**
 * Utility functions for working with authentication tokens
 */

// Function to validate a session token
export async function validateSessionToken(token: string) {
  try {
    // Use getSession with the token in Authorization header
    const session = await auth.api.getSession({
      headers: {
        'Authorization': `Bearer ${token}`
      }
    });
    return session;
  } catch (error) {
    console.error('Error validating session token:', error);
    return null;
  }
}

// Function to refresh a session if needed
export async function refreshSessionIfNeeded(session: any) {
  // Better Auth handles automatic session refresh,
  // but this is where custom refresh logic would go if needed
  if (!session) return null;

  // Check if session is close to expiration and refresh if needed
  const now = Math.floor(Date.now() / 1000); // Current timestamp in seconds
  const timeUntilExpiration = session.expiresAt - now;

  // Refresh if less than 1 hour remaining
  if (timeUntilExpiration < 3600) {
    // Better Auth handles this automatically, but this is illustrative
    return session;
  }

  return session;
}

// Function to extract user info from session
export function getUserFromSession(session: any) {
  if (!session || !session.user) {
    return null;
  }

  return {
    id: session.user.id,
    email: session.user.email,
    name: session.user.name,
    image: session.user.image,
  };
}