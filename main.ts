// Doppio poster entry for make.fun (Node 22, standard library only).
//
// The entry itself is the X post: the poster image is posted natively on X
// from a public account, POST.json names that post, and the house reads the
// post's counts from X. This program only copies POST.json from the
// repository root to /output/POST.json, where the gate reads it.
//
// POST.json currently holds a placeholder: the post goes up from the user's
// phone first, then POST.json is filled with its real address before submit.
//
// Local run: mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const BOT_DIR = process.env.MAKEFUN_BOT_DIR ?? "/bot";
const OUTPUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

mkdirSync(OUTPUT_DIR, { recursive: true });
try {
  copyFileSync(join(BOT_DIR, "POST.json"), join(OUTPUT_DIR, "POST.json"));
  console.log("POST.json copied to", join(OUTPUT_DIR, "POST.json"));
} catch (err) {
  console.error(`could not copy POST.json from ${BOT_DIR}: ${(err as Error).message}`);
  process.exit(1);
}
