// news-image-20261204: copy the day's broadsheet image to /output/entry.png.
// The image path is resolved relative to THIS file, never to the process
// working directory: the grader runs with a different cwd, and a bare
// relative read fails there (that exact bug rejected news-image-20261203).
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const out = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(out, { recursive: true });
// Refuse to hand in a non-PNG: the gate reads the first bytes.
const bytes = readFileSync(join(here, "entry.png"));
if (bytes[0] !== 0x89 || bytes[1] !== 0x50 || bytes[2] !== 0x4e || bytes[3] !== 0x47) {
  throw new Error("entry.png is not a PNG");
}
copyFileSync(join(here, "entry.png"), join(out, "entry.png"));
const written = readFileSync(join(out, "entry.png"));
if (written.length !== bytes.length || written[0] !== 0x89 || written[3] !== 0x47) {
  throw new Error("entry.png output failed verification");
}
if (statSync(join(out, "entry.png")).size !== bytes.length) {
  throw new Error("entry.png copy size mismatch");
}
