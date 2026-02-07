// lib/rate-limit.ts
// Simple in-memory rate limiter (for production, use Redis or similar)
class MemoryStore {
  hits: Map<string, number[]> = new Map();
  resetTime: Map<string, number> = new Map();

  constructor(private windowMs: number) {}

  increment(key: string): { count: number; resetTime: number } {
    const now = Date.now();
    const windowStart = now - this.windowMs;
    
    // Clean up old hits
    let hits = this.hits.get(key) || [];
    hits = hits.filter(timestamp => timestamp > windowStart);
    
    hits.push(now);
    this.hits.set(key, hits);
    
    // Set reset time to the end of the current window
    const resetTime = Math.ceil(now / this.windowMs) * this.windowMs;
    this.resetTime.set(key, resetTime);
    
    return {
      count: hits.length,
      resetTime
    };
  }
}

// Rate limiter configuration
const DEFAULT_WINDOW_MS = 15 * 60 * 1000; // 15 minutes
const DEFAULT_MAX_REQUESTS = 5; // 5 requests per window

interface RateLimitResult {
  success: boolean;
  limit: number;
  remaining: number;
  resetTime: number;
}

// Store for rate limiting (in production, use Redis)
const stores = new Map<string, MemoryStore>();

export async function rateLimit(
  identifier: string, 
  endpoint: string,
  maxRequests: number = DEFAULT_MAX_REQUESTS,
  windowMs: number = DEFAULT_WINDOW_MS
): Promise<RateLimitResult> {
  // Create a unique key combining identifier and endpoint
  const key = `${identifier}:${endpoint}`;
  
  // Get or create store for this window duration
  let store = stores.get(windowMs.toString());
  if (!store) {
    store = new MemoryStore(windowMs);
    stores.set(windowMs.toString(), store);
  }
  
  const { count, resetTime } = store.increment(key);
  
  return {
    success: count <= maxRequests,
    limit: maxRequests,
    remaining: Math.max(0, maxRequests - count),
    resetTime
  };
}

// Specific rate limiting for auth endpoints
export async function rateLimitAuth(identifier: string): Promise<RateLimitResult> {
  // More restrictive limits for auth endpoints
  return rateLimit(identifier, 'auth', 5, 15 * 60 * 1000); // 5 attempts per 15 minutes
}

export async function rateLimitLogin(identifier: string): Promise<RateLimitResult> {
  // Even more restrictive for login attempts
  return rateLimit(identifier, 'login', 3, 5 * 60 * 1000); // 3 attempts per 5 minutes
}

export async function rateLimitSignup(identifier: string): Promise<RateLimitResult> {
  // Moderate limits for signup
  return rateLimit(identifier, 'signup', 2, 60 * 60 * 1000); // 2 attempts per hour
}