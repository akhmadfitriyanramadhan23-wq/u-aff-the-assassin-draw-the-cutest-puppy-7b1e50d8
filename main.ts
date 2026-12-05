// Draw the Cutest Puppy — entrypoint (Node 22 stdlib only, no network).
//
// The puppy image is drawn procedurally by tools/make-image.py
// (Python + Pillow, fixed seed, deterministic) into entry.png at the
// repository root. This program copies that image to /output/entry.png.
import { copyFileSync, mkdirSync, existsSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = dirname(fileURLToPath(import.meta.url));
const src = join(root, "entry.png");
const outDir = "/output";
const dest = join(outDir, "entry.png");

if (!existsSync(src)) {
  throw new Error(`entry.png not found at ${src} — run tools/make-image.py first`);
}
mkdirSync(outDir, { recursive: true });
copyFileSync(src, dest);
console.log(`wrote ${dest}`);
