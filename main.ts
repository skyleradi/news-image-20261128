// Emits entry.png into the output directory, then reports whether it would pass
// the grader's limits. Node 22 standard library only: the grader gives no network
// and installs nothing, so this file must not import a package.
//
// Two rules shape everything below:
//   * stdout stays silent. A grader that reads stdout as a result channel must not
//     receive a status line, so the human-readable report goes to stderr instead.
//   * a failure must be loud. A silent pass on a 2 MiB image would cost the entry,
//     so every breached limit is named before the copy is trusted.

import { copyFileSync, readFileSync, statSync } from 'node:fs';
import { basename, dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const LIMITS = {
  bytes: 1024 * 1024, // 1 MiB
  width: 1024,
  height: 1024,
};

const PNG_SIGNATURE = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];

// Read the dimensions out of the file's own header rather than trusting a
// filename or a sidecar. A PNG states its size in the IHDR chunk, always the
// first chunk, at a fixed offset; a JPEG states it in the first frame header,
// which has to be walked for because the segment order is not fixed.
//
// A header can be forged or truncated, so a header that parses is only a claim
// that the file is the size it says. That is enough here: the copy is local and
// the grader measures the file itself. It would not be enough to decide whether
// an untrusted upload is safe to hand to a decoder.
function pngDimensions(buf) {
  if (buf.length < 24) return null;
  const signed = PNG_SIGNATURE.every((byte, index) => buf[index] === byte);
  const firstChunk = buf.subarray(12, 16).toString('ascii');
  if (!signed || firstChunk !== 'IHDR') return null;
  return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20) };
}

function jpegDimensions(buf) {
  if (buf.length < 3 || buf[0] !== 0xff || buf[1] !== 0xd8 || buf[2] !== 0xff) return null;
  let at = 2;
  while (at + 9 <= buf.length && buf[at] === 0xff) {
    const marker = buf[at + 1];
    if (marker === 0xff) { at += 1; continue; } // fill byte, not a marker
    if (marker === 0x01 || (marker >= 0xd0 && marker <= 0xd8)) { at += 2; continue; }
    const isFrameHeader = marker >= 0xc0 && marker <= 0xcf
      && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc; // Huffman/arithmetic/JPG
    if (isFrameHeader) {
      return { width: buf.readUInt16BE(at + 7), height: buf.readUInt16BE(at + 5) };
    }
    if (marker === 0xd9 || marker === 0xda) return null; // end of image, or scan data
    at += 2 + buf.readUInt16BE(at + 2);
  }
  return null;
}

// Walk the entry from its own module URL so the program does not depend on the
// directory it happens to be invoked from.
const entryDir = dirname(fileURLToPath(import.meta.url));
const sourcePath = join(entryDir, 'entry.png');
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const targetPath = join(outDir, 'entry.png');

const bytes = statSync(sourcePath).size;
const header = readFileSync(sourcePath).subarray(0, 4 * 1024 * 1024);
const dimensions = pngDimensions(header) ?? jpegDimensions(header);

const breaches = [];
if (bytes > LIMITS.bytes) {
  breaches.push(`${bytes} bytes is over the ${LIMITS.bytes}-byte cap`);
}
if (!dimensions) {
  breaches.push('the header is neither a readable PNG nor a readable JPEG');
} else {
  const { width, height } = dimensions;
  if (width > LIMITS.width || height > LIMITS.height) {
    breaches.push(`${width}x${height} is over ${LIMITS.width}x${LIMITS.height}`);
  }
  if (width < 1 || height < 1) {
    breaches.push(`${width}x${height} has no pixels`);
  }
}

if (breaches.length > 0) {
  console.error(`refusing ${basename(sourcePath)}: ${breaches.join('; ')}`);
  process.exitCode = 1;
} else {
  copyFileSync(sourcePath, targetPath);
  if (process.env.MAKEFUN_OUTPUT_DIR) {
    // Only a local run wants the confirmation, and only on stderr.
    console.error(`wrote ${basename(targetPath)}: ${bytes} bytes, `
      + `${dimensions.width}x${dimensions.height}`);
  }
}
