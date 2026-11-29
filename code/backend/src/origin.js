import { ApiError, sendError } from './errors.js';

// Browser cross-origin rule (CORS allow-list). The web page is served by this gateway, so its own
// origin is always allowed. Any other web origin must be listed in ALLOWED_ORIGINS. Requests
// without an Origin header (non-browser clients) pass here and still need a bearer token.
export function originGuard({ allowed = [] } = {}) {
  const list = new Set(allowed.filter(Boolean));
  return (req, res, next) => {
    const origin = req.get('origin');
    res.vary('Origin');
    if (!origin || origin === `${req.protocol}://${req.get('host')}`) return next();
    if (!list.has(origin)) return sendError(res, new ApiError('UNAUTHORIZED', 'origin not allowed'));
    res.set({
      'Access-Control-Allow-Origin': origin,
      'Access-Control-Allow-Methods': 'GET, POST',
      'Access-Control-Allow-Headers': 'authorization, content-type',
      'Access-Control-Max-Age': '600',
    });
    if (req.method === 'OPTIONS') return res.status(204).end();
    return next();
  };
}
