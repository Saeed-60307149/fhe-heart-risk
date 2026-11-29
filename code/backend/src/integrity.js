// Integrity of everything the browser runs (threat model T4, T13). integrity.json holds a hash of
// each front-end file and each node-seal file. The server refuses to start if any file differs,
// and index.html carries Subresource Integrity (SRI) hashes for the scripts and style sheet.
// This catches altered or swapped files. It does NOT protect against an attacker who controls
// the server, because that attacker can also change this check.
import crypto from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
export const FRONTEND_DIR = path.resolve(HERE, '..', '..', 'frontend');
export const MANIFEST = path.resolve(HERE, '..', 'integrity.json');
const sealDir = () => path.dirname(fileURLToPath(import.meta.resolve('node-seal')));

// [name in the manifest, file on disk]
export function servedFiles() {
  const own = ['index.html', 'css/styles.css', 'js/app.js', 'js/fhe.js', 'js/fields.js']
    .map((f) => [f, path.join(FRONTEND_DIR, f)]);
  const seal = ['index_throws.js', 'seal_throws.js', 'seal_throws.wasm']
    .map((f) => [`vendor/node-seal/${f}`, path.join(sealDir(), f)]);
  return [...own, ...seal];
}

export const sri = (data) => `sha384-${crypto.createHash('sha384').update(data).digest('base64')}`;

export function currentManifest() {
  return Object.fromEntries(servedFiles().map(([name, file]) => [name, sri(fs.readFileSync(file))]));
}

// Returns the names of files that are missing or differ from the committed manifest.
export function integrityProblems(manifest = JSON.parse(fs.readFileSync(MANIFEST, 'utf8'))) {
  const problems = [];
  const files = servedFiles();
  for (const [name, file] of files) {
    if (!fs.existsSync(file) || sri(fs.readFileSync(file)) !== manifest[name]) problems.push(name);
  }
  for (const name of Object.keys(manifest)) if (!files.some(([n]) => n === name)) problems.push(name);
  return problems;
}
