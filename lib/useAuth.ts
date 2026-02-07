// lib/useAuth.ts
import { useState, useEffect } from 'react';
import { signIn, signUp, signOut, useSession } from '@/lib/auth-client';

export const useAuth = () => {
  const { data: session } = useSession();
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSignIn = async (email: string, password: string) => {
    setLoading(true);
    setError(null);

    try {
      const result = await signIn.email({
        email,
        password,
        callbackURL: '/dashboard', // Redirect after login
      });

      if (result?.error) {
        setError(result.error.message || 'An error occurred');
      } else {
        // Session updates automatically
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An error occurred during sign in');
    } finally {
      setLoading(false);
    }
  };

  const handleSignUp = async (email: string, password: string, name: string) => {
    setLoading(true);
    setError(null);

    try {
      const result = await signUp.email({
        email,
        password,
        name,
        callbackURL: '/dashboard', // Redirect after signup
      });

      if (result?.error) {
        setError(result.error.message || 'An error occurred');
      } else {
        // Session updates automatically
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An error occurred during sign up');
    } finally {
      setLoading(false);
    }
  };

  const handleSignOut = async () => {
    setLoading(true);
    setError(null);

    try {
      await signOut();
      // Session updates automatically
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An error occurred during sign out');
    } finally {
      setLoading(false);
    }
  };

  return {
    session,
    loading,
    error,
    handleSignIn,
    handleSignUp,
    handleSignOut,
    isAuthenticated: !!session?.user,
  };
};