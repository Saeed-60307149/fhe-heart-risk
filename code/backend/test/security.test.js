// Security assessment tests 4, 5 and 6 (design/threat-model.md section 6), plus gateway fuzzing.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { describe, test } from 'node:test';

import { currentManifest, FRONTEND_DIR, integrityProblems, servedFiles, sri } from '../src/integrity.js';
import { auth, B64, fakeFhe, goodBody, start } from './helpers.js';

const okFhe = () => fakeFhe(async () => ({ body: { encrypted_result: B64(), output: 'logit' } }));
const post = (srv, headers = auth, body = JSON.stringify(goodBody())) =>
  fetch(`${srv.base}/api/predict`, { method: 'POST', headers, body });
const tally = async (n, send) => {
  const counts = {};
  for (let i = 0; i < n; i++) {
    const { status } = await send(i);
    counts[status] = (counts[status] ?? 0) + 1;
  }
  return counts;
};

describe('test 4: rate limit, quota, load', () => {
  test('changing the token cannot reset the rate limit (regression)', async () => {
    const srv = await start({ fetchImpl: okFhe().impl, perMinute: 5 });
    const counts = await tally(40, (i) => post(srv, { ...auth, authorization: `Bearer guess-${i}` }));
    await srv.close();
    assert.deepEqual(counts, { 401: 5, 429: 35 });
  });

  test('daily quota per valid token', async () => {
    const srv = await start({ fetchImpl: okFhe().impl, perMinute: 1000, quotaPerDay: 3 });
    const counts = await tally(8, () => post(srv));
    await srv.close();
    assert.deepEqual(counts, { 200: 3, 429: 5 });
  });

  test('only maxInFlight requests are processed at once, and the slots are freed', async () => {
    const slow = fakeFhe(async () => {
      await new Promise((r) => setTimeout(r, 300));
      return { body: { encrypted_result: B64(), output: 'logit' } };
    });
    const srv = await start({ fetchImpl: slow.impl, perMinute: 1000, maxInFlight: 2 });
    const statuses = await Promise.all(Array.from({ length: 8 }, async () => (await post(srv)).status));
    assert.equal(statuses.filter((s) => s === 200).length, 2);
    assert.equal(statuses.filter((s) => s === 429).length, 6);
    assert.equal((await post(srv)).status, 200);
    await srv.close();
  });

  test('model metadata requests are limited too', async () => {
    const srv = await start({ fetchImpl: okFhe().impl, modelPerMinute: 3 });
    const counts = await tally(10, () => fetch(`${srv.base}/api/model/cleveland`));
    await srv.close();
    assert.deepEqual(counts, { 200: 3, 429: 7 });
  });
});

describe('test 5: front-end integrity and policy', () => {
  test('integrity.json matches every file the browser runs', () => {
    assert.deepEqual(integrityProblems(), []);
  });

  test('an altered file is detected', () => {
    const manifest = { ...currentManifest(), 'js/fhe.js': sri('tampered') };
    assert.deepEqual(integrityProblems(manifest), ['js/fhe.js']);
  });

  test('index.html carries a correct SRI hash for every script and style sheet', () => {
    const html = fs.readFileSync(path.join(FRONTEND_DIR, 'index.html'), 'utf8');
    const files = new Map(servedFiles());
    const tags = [...html.matchAll(/(?:src|href)="([^"]+\.(?:js|css))"[^>]*?integrity="([^"]*)"/g)];
    assert.equal(tags.length, 6);
    for (const [, ref, hash] of tags) assert.equal(hash, sri(fs.readFileSync(files.get(ref.replace(/^\//, '')))), ref);
    assert.ok(!/<script(?![^>]*\bsrc=)/.test(html), 'no inline scripts');
    assert.ok(!/(?:src|href)="https?:/.test(html), 'nothing loaded from another site');
  });

  test('content security policy is strict', async () => {
    const srv = await start({ fetchImpl: okFhe().impl, tls: true });
    const r = await fetch(`${srv.base}/api/health`);
    const csp = r.headers.get('content-security-policy');
    await srv.close();
    for (const part of ["default-src 'self'", "script-src 'self' 'wasm-unsafe-eval'", "frame-ancestors 'none'", "base-uri 'none'", "connect-src 'self'"]) {
      assert.ok(csp.includes(part), part);
    }
    assert.ok(!csp.includes("'unsafe-inline'") && !csp.includes("'unsafe-eval'"));
    assert.match(r.headers.get('strict-transport-security'), /max-age=\d+/);
  });
});

describe('test 6: authentication and cross-origin rules', () => {
  test('missing, wrong, prefix, longer and wrong-scheme tokens are all refused', async () => {
    const srv = await start({ fetchImpl: okFhe().impl, perMinute: 1000 });
    for (const authorization of ['', 'Bearer ', 'Bearer to', 'Bearer tokk', 'Basic tok', 'tok', 'Bearer TOK']) {
      assert.equal((await post(srv, { 'content-type': 'application/json', authorization })).status, 401, authorization);
    }
    await srv.close();
  });

  test('no token configured means nobody gets in', async () => {
    const srv = await start({ fetchImpl: okFhe().impl, apiTokens: [''] });
    assert.equal((await post(srv)).status, 401);
    await srv.close();
  });

  test('a foreign web origin is refused and gets no CORS headers', async () => {
    const fhe = okFhe();
    const srv = await start({ fetchImpl: fhe.impl });
    for (const origin of ['https://evil.example', 'null']) {
      const r = await post(srv, { ...auth, origin });
      assert.equal(r.status, 401, origin);
      assert.equal(r.headers.get('access-control-allow-origin'), null);
      const pre = await fetch(`${srv.base}/api/predict`, { method: 'OPTIONS', headers: { origin, 'access-control-request-method': 'POST' } });
      assert.equal(pre.headers.get('access-control-allow-origin'), null);
    }
    assert.equal(fhe.calls.length, 0);
    await srv.close();
  });

  test('own origin and listed origins are allowed', async () => {
    const srv = await start({ fetchImpl: okFhe().impl, allowedOrigins: ['https://hospital.example'] });
    assert.equal((await post(srv, { ...auth, origin: srv.base })).status, 200);
    const r = await post(srv, { ...auth, origin: 'https://hospital.example' });
    assert.equal(r.status, 200);
    assert.equal(r.headers.get('access-control-allow-origin'), 'https://hospital.example');
    const pre = await fetch(`${srv.base}/api/predict`, { method: 'OPTIONS', headers: { origin: 'https://hospital.example', 'access-control-request-method': 'POST' } });
    assert.equal(pre.status, 204);
    await srv.close();
  });
});

describe('fuzz: random request bodies', () => {
  // fixed seed so that a failure can be repeated
  let seed = 20261127;
  const rand = (n) => { seed = (seed * 48271) % 2147483647; return seed % n; };
  const word = () => ['dataset', 'parms', 'ciphertexts', 'relin_keys', 'output', 'layout', '__proto__', 'constructor', 'x'][rand(9)];
  const value = (depth = 0) => [
    () => null, () => rand(2) === 0, () => rand(1e6) - 5e5, () => '', () => 'cleveland', () => 'logit',
    () => B64(rand(64) + 1), () => '../'.repeat(rand(20)), () => 'A'.repeat(rand(5000)), () => '\u0000\ud800%s{}',
    () => (depth > 2 ? [] : Array.from({ length: rand(70) }, () => value(depth + 1))),
    () => (depth > 2 ? {} : Object.fromEntries(Array.from({ length: rand(6) }, () => [word(), value(depth + 1)]))),
  ][rand(12)]();

  test('2000 mutated bodies never cause a server error', async () => {
    const srv = await start({ fetchImpl: okFhe().impl, perMinute: 1e9, quotaPerDay: 1e9 });
    const seen = {};
    for (let i = 0; i < 2000; i++) {
      let body;
      if (i % 3 === 0) body = JSON.stringify(value());
      else if (i % 3 === 1) body = JSON.stringify({ ...goodBody(), [word()]: value() });
      else {
        const text = JSON.stringify(goodBody());
        const at = rand(text.length);
        body = text.slice(0, at) + String.fromCharCode(rand(128)) + text.slice(at + rand(3));
      }
      const { status } = await post(srv, auth, body);
      assert.ok(status < 500, `status ${status} for ${body.slice(0, 200)}`);
      seen[status] = (seen[status] ?? 0) + 1;
    }
    await srv.close();
    assert.ok(seen[400] > 0 && seen[200] > 0, JSON.stringify(seen));
  });
});
