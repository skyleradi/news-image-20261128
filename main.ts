// Copies entry.png beside this program into the output directory.
// Node 22, standard library only: the grader gives no network and no installs.
// stdout must stay silent; any refusal note goes to stderr so a local run shows it.

import { copyFileSync, readFileSync, statSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, 'entry.png');
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const target = join(outDir, 'entry.png');

copyFileSync(source, target);

// ---- limit report -------------------------------------------------------
// The gate refuses an image past 1 MiB or 1024x1024; it never refuses this
// copy. Naming each breach on stderr surfaces it before submitting.
const CAP_BYTES = 1048576;
const CAP_W = 1024;
const CAP_H = 1024;

const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];

function pngSize(buf) {
  if (buf.length < 24) return null;
  const magicOk = pngMagic.every((v, i) => buf[i] === v);
  const chunk = buf.subarray(12, 16).toString('ascii');
  if (!magicOk || chunk !== 'IHDR') return null;
  return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20) };
}

function jpegSize(buf) {
  if (buf.length < 3 || buf[0] !== 0xff || buf[1] !== 0xd8 || buf[2] !== 0xff) return null;
  let i = 2;
  while (i + 9 <= buf.length && buf[i] === 0xff) {
    const marker = buf[i + 1];
    if (marker === 0xff) { i += 1; continue; }
    if (marker === 0x01 || (marker >= 0xd0 && marker <= 0xd8)) { i += 2; continue; }
    const isFrame = marker >= 0xc0 && marker <= 0xcf
      && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc;
    if (isFrame) return { width: buf.readUInt16BE(i + 7), height: buf.readUInt16BE(i + 5) };
    if (marker === 0xd9 || marker === 0xda) return null;
    i += 2 + buf.readUInt16BE(i + 2);
  }
  return null;
}

const bytes = statSync(source).size;
const head = readFileSync(source).subarray(0, 4 * 1024 * 1024);
const size = pngSize(head) ?? jpegSize(head);
const problems = [];

if (bytes > CAP_BYTES) problems.push(`${bytes} bytes exceeds ${CAP_BYTES}`);
if (!size) {
  problems.push('not a readable PNG or JPEG');
} else if (size.width > CAP_W || size.height > CAP_H) {
  problems.push(`${size.width}x${size.height} exceeds ${CAP_W}x${CAP_H}`);
} else if (size.width < 1 || size.height < 1) {
  problems.push(`${size.width}x${size.height} is below 1x1`);
}

if (problems.length > 0) {
  console.error(`entry.png fails the gate: ${problems.join('; ')}`);
} else if (process.env.MAKEFUN_OUTPUT_DIR) {
  // Local runs want the confirmation; the grader's log stays clean.
  console.error(`entry.png ok: ${bytes} bytes, ${size.width}x${size.height}`);
}
