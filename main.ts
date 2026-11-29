/**
 * Hand the finished front page to the grader.
 *
 * The deliverable is `entry.png`: a 1024x1024 front page for Saturday 28
 * November 2026. This program does one job — copy that image to the output
 * directory — and one more that matters before a submission is spent: read the
 * bytes it is about to copy and refuse, loudly, when the gate would refuse them.
 *
 *   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
 *
 * Node 22, standard library only. The grading container has no network and
 * installs nothing.
 */
import { closeSync, copyFileSync, openSync, readSync, statSync } from 'node:fs';
import { join } from 'node:path';

/** The kit's gate, in the one place this program needs it. */
const CAP_BYTES = 1_048_576;
const CAP_EDGE = 1024;

/** `import.meta.url` is resolved by the loader, so any working directory works. */
const SOURCE = new URL('./entry.png', import.meta.url);
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

/** The PNG signature: eight fixed bytes, the last four a line ending. */
const SIGNATURE = [137, 80, 78, 71, 13, 10, 26, 10];

/**
 * The first `count` bytes of a file.
 *
 * A gate asks about the header and the size, and the image can be a megabyte;
 * pulling all of it to learn two numbers is waste.
 */
function head(file: URL, count: number): Uint8Array {
  const fd = openSync(file, 'r');
  try {
    const buf = new Uint8Array(count);
    const got = readSync(fd, buf, 0, count, 0);
    return buf.subarray(0, got);
  } finally {
    closeSync(fd);
  }
}

/** Big-endian unsigned 32-bit, the only width a PNG header field uses. */
function be32(bytes: Uint8Array, at: number): number {
  return ((bytes[at]! << 24) | (bytes[at + 1]! << 16) | (bytes[at + 2]! << 8) | bytes[at + 3]!) >>> 0;
}

/** Width and height from the IHDR chunk, or null when this is not a PNG. */
function pngSize(bytes: Uint8Array): { w: number; h: number } | null {
  if (bytes.length < 24) return null;
  const magic = SIGNATURE.every((want, at) => bytes[at] === want);
  if (!magic) return null;
  const chunk = String.fromCharCode(bytes[12]!, bytes[13]!, bytes[14]!, bytes[15]!);
  if (chunk !== 'IHDR') return null;
  return { w: be32(bytes, 16), h: be32(bytes, 20) };
}

/** Everything about this image the gate would turn away, in fixing order. */
function refusals(size: number, dims: { w: number; h: number } | null): string[] {
  const out: string[] = [];
  if (size > CAP_BYTES) out.push(`${size} bytes over the ${CAP_BYTES}-byte cap`);
  if (dims === null) {
    out.push('not a PNG: no signature and IHDR');
    return out;
  }
  if (dims.w > CAP_EDGE || dims.h > CAP_EDGE) {
    out.push(`${dims.w}x${dims.h} over ${CAP_EDGE}x${CAP_EDGE}`);
  } else if (dims.w < 1 || dims.h < 1) {
    out.push(`${dims.w}x${dims.h} holds no pixel`);
  }
  return out;
}

const byteCount = statSync(SOURCE).size;
const dims = pngSize(head(SOURCE, 65_536));

// Gather every breach before refusing, so a run reports them all at once
// rather than surfacing a second one only after the first is fixed.
const problems = refusals(byteCount, dims);

if (problems.length > 0) {
  // Refuse rather than copy. The site spends the day's quota either way, and
  // shipping bytes known to fail spends it for nothing.
  console.error(`entry.png would be refused: ${problems.join('; ')}`);
  process.exitCode = 1;
} else {
  copyFileSync(SOURCE, join(OUT_DIR, 'entry.png'));
  if (process.env.MAKEFUN_OUTPUT_DIR) {
    console.error(`entry.png copied: ${byteCount} bytes, ${dims!.w}x${dims!.h}`);
  }
}
