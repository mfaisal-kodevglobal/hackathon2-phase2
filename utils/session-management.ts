// utils/session-management.ts
import { auth } from '@/lib/auth';
import { headers } from 'next/headers';

/**
 * Secure session management utilities
 */

// Function to get the current session securely
export async function getCurrentSession() {
  const session = await auth.api.getSession({
    headers: await headers()
  });

  return session;
}

// Function to check if a user is authenticated
export async function isAuthenticated() {
  const session = await getCurrentSession();
  return !!session;
}

// Function to get user ID from session
export async function getCurrentUserId() {
  const session = await getCurrentSession();
  return session?.user?.id || null;
}

// Function to invalidate a specific session
export async function invalidateSession(sessionToken: string) {
  try {
    await auth.api.revokeSession({
      body: {
        token: sessionToken
      },
      headers: {}
    });
    return true;
  } catch (error) {
    console.error('Error invalidating session:', error);
    return false;
  }
}

// Function to invalidate all sessions for a user
export async function invalidateAllUserSessions(userId: string) {
  try {
    // auth.api.revokeSessions({ body: { userId } }) is not supported without admin plugin or correct type.
    // Stubbing out for now.
    console.warn('invalidateAllUserSessions is not fully supported in this version');
    return false;
    return true;
  } catch (error) {
    console.error('Error invalidating all user sessions:', error);
    return false;
  }
}

// Middleware-like function to protect routes
export async function requireAuthentication(redirectUrl = '/signin') {
  const session = await getCurrentSession();

  if (!session) {
    // In a Next.js environment, you'd typically use redirect here
    // redirect(redirectUrl);
    return { authenticated: false, session: null };
  }

  return { authenticated: true, session };
}

// Function to extend session expiry
export async function extendSession(sessionId: string) {
  try {
    // Better Auth handles automatic session extension,
    // but this is where custom extension logic would go if needed
    // auth.api.updateSession is not available in v1. 
    // Session extension is handled automatically by the library.
    console.warn('extendSession is not supported in Better Auth v1');
    return null;


  } catch (error) {
    console.error('Error extending session:', error);
    return null;
  }
}