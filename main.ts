/**
 * news-image-20261128 — entrypoint.
 *
 * The deliverable is `entry.png`: a 1024x1024 front page for Saturday 28
 * November 2026, drawn by `build.sh` from the four Python modules beside this
 * file. This program's only job is to hand that image to the grader, and to say
 * so plainly on stderr when the image it was given would be refused.
 *
 *   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
 *
 * Node 22, standard library only: the grading container has no network and
 * installs nothing, so an import from `node_modules` would fail there.
 */
import { closeSync, copyFileSync, openSync, readSync, statSync } from 'node:fs';
import { join } from 'node:path';

/** The gate's limits, from the competition's reference/gate.json. */
const GATE = { bytes: 1_048_576, edge: 1024 } as const;

/**
 * Copy `entry.png` beside this module to the output directory.
 *
 * `import.meta.url` is resolved by the module loader, not the shell, so the
 * program works from any working directory — the grader does not promise one.
 */
const image = new URL('./entry.png', import.meta.url);
const destination = join(process.env.MAKEFUN_OUTPUT_DIR ?? '/output', 'entry.png');

// Read only the head: a gate cares about the header and the byte count, and the
// file can be large enough that reading all of it to learn two numbers is waste.
function headBytes(url: URL, limit: number): Uint8Array {
  const handle = openSync(url, 'r');
  try {
    const buffer = new Uint8Array(limit);
    const read = readSync(handle, buffer, 0, limit, 0);
    return buffer.subarray(0, read);
  } finally {
    closeSync(handle);
  }
}

/** Width and height from a PNG's IHDR or a JPEG's first frame header; null otherwise. */
function dimensionsOf(bytes: Uint8Array): { width: number; height: number } | null {
  const be16 = (at: number): number => (bytes[at]! << 8) | bytes[at + 1]!;
  const be32 = (at: number): number =>
    ((bytes[at]! << 24) | (bytes[at + 1]! << 16) | (bytes[at + 2]! << 8) | bytes[at + 3]!) >>> 0;

  const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  const isPng = bytes.length >= 24
    && pngMagic.every((byte, index) => bytes[index] === byte)
    && String.fromCharCode(bytes[12]!, bytes[13]!, bytes[14]!, bytes[15]!) === 'IHDR';
  if (isPng) return { width: be32(16), height: be32(20) };

  if (bytes.length < 3 || bytes[0] !== 0xff || bytes[1] !== 0xd8 || bytes[2] !== 0xff) return null;
  // Walk the JPEG's segments to the frame header. SOF0..SOF15 carry the size,
  // except the three markers that reuse those numbers for tables.
  let at = 2;
  while (at + 9 <= bytes.length && bytes[at] === 0xff) {
    const marker = bytes[at + 1]!;
    if (marker === 0xff) { at += 1; continue; }
    if (marker === 0x01 || (marker >= 0xd0 && marker <= 0xd8)) { at += 2; continue; }
    const isFrame = marker >= 0xc0 && marker <= 0xcf
      && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc;
    if (isFrame) return { width: be16(at + 7), height: be16(at + 5) };
    if (marker === 0xd9 || marker === 0xda) return null;
    at += 2 + be16(at + 2);
  }
  return null;
}

const byteCount = statSync(image).size;
const dimensions = dimensionsOf(headBytes(image, 4 * 1024 * 1024));

// Collect every breach before refusing, so one run reports all of them instead
// of revealing a second problem only after the first is fixed.
const refusals: string[] = [];
if (byteCount > GATE.bytes) {
  refusals.push(`${byteCount} bytes, over the ${GATE.bytes}-byte cap`);
}
if (dimensions === null) {
  refusals.push('no readable PNG or JPEG header');
} else if (dimensions.width > GATE.edge || dimensions.height > GATE.edge) {
  refusals.push(`${dimensions.width}x${dimensions.height}, over ${GATE.edge}x${GATE.edge}`);
} else if (dimensions.width < 1 || dimensions.height < 1) {
  refusals.push(`${dimensions.width}x${dimensions.height}, which holds no pixel`);
}

if (refusals.length > 0) {
  // Refuse rather than copy: a refused entry costs the day's quota either way,
  // and shipping a known-bad image spends it for nothing.
  console.error(`entry.png would be refused by the gate: ${refusals.join('; ')}`);
  process.exitCode = 1;
} else {
  copyFileSync(image, destination);
  if (process.env.MAKEFUN_OUTPUT_DIR) {
    console.error(`entry.png copied: ${byteCount} bytes, ${dimensions!.width}x${dimensions!.height}`);
  }
}
