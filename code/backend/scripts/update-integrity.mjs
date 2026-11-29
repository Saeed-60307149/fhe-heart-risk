// Run after any intended change to the front end or to node-seal:  npm run integrity
import fs from 'node:fs';
import path from 'node:path';

import { currentManifest, FRONTEND_DIR, MANIFEST, servedFiles, sri } from '../src/integrity.js';

const index = path.join(FRONTEND_DIR, 'index.html');
const files = new Map(servedFiles());
const html = fs.readFileSync(index, 'utf8').replace(
  /((?:src|href)="([^"]+)"[^>]*?integrity=")[^"]*(")/g,
  (all, head, ref, tail) => {
    const file = files.get(ref.replace(/^\//, ''));
    if (!file) throw new Error(`index.html has an integrity attribute for an unknown file: ${ref}`);
    return head + sri(fs.readFileSync(file)) + tail;
  });
fs.writeFileSync(index, html);
fs.writeFileSync(MANIFEST, `${JSON.stringify(currentManifest(), null, 2)}\n`);
console.log('integrity.json and index.html updated');
