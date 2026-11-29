import { ApiError, sendError } from './errors.js';

// Fixed-window limiter in memory (one process). For several instances use a shared store.
// The key must never come from something the caller can change freely: before authentication
// it is the network address only; after authentication it may be the verified token.
export function rateLimit({ perMinute = 20, limit = perMinute, windowMs = 60_000, key = (req) => req.ip,
  now = () => Date.now(), header = 'RateLimit', message = 'too many requests, try again later' } = {}) {
  const hits = new Map();
  return (req, res, next) => {
    const k = key(req, res);
    const t = now();
    let entry = hits.get(k);
    if (!entry || t - entry.start >= windowMs) {
      entry = { start: t, count: 0 };
      hits.set(k, entry);
    }
    entry.count += 1;
    res.set(`${header}-Limit`, String(limit));
    res.set(`${header}-Remaining`, String(Math.max(0, limit - entry.count)));
    if (entry.count > limit) {
      res.set('Retry-After', String(Math.ceil((entry.start + windowMs - t) / 1000)));
      return sendError(res, new ApiError('RATE_LIMITED', message));
    }
    if (hits.size > 10_000) { // drop stale windows
      for (const [old, v] of hits) if (t - v.start >= windowMs) hits.delete(old);
    }
    return next();
  };
}

// At most `max` requests being worked on at once (large bodies, heavy computation).
export function inFlightLimit({ max = 4 } = {}) {
  let running = 0;
  return (req, res, next) => {
    if (running >= max) {
      res.set('Retry-After', '1');
      return sendError(res, new ApiError('RATE_LIMITED', 'server is busy, try again shortly'));
    }
    running += 1;
    res.once('close', () => { running -= 1; });
    return next();
  };
}
