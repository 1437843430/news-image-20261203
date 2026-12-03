// The World in One Day — Thursday, 3 December 2026.
// Node 22, standard library only. The entry is the PNG beside this file:
// a dense newspaper front page drawn by build_image.py from news_data.json
// (44 stories, 10 regions). This program copies it to the output folder
// the grader reads, then prints the picture's size so a local run shows
// the gate limits are met before anyone submits.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

const bytes = statSync(target).size;
const head = readFileSync(target).subarray(0, 24);
const isPng =
  head[0] === 0x89 && head[1] === 0x50 && head[2] === 0x4e && head[3] === 0x47;
const width = isPng ? head.readUInt32BE(16) : 0;
const height = isPng ? head.readUInt32BE(20) : 0;
console.log(`copied entry.png: ${bytes} bytes, ${width}x${height} pixels`);
if (!isPng || bytes > 1048576 || width > 1024 || height > 1024) {
  console.error("entry.png is outside the gate limits (PNG, 1 MiB, 1024x1024)");
  process.exit(1);
}
