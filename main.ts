import * as fs from "node:fs";
import * as path from "node:path";

// Entrypoint: copy POST.json from this repository to the output directory.
// That is all it has to do: the house reads the post itself from X.
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const repoRoot = path.dirname(new URL(import.meta.url).pathname);
const src = path.join(repoRoot, "POST.json");

fs.mkdirSync(outDir, { recursive: true });

// Validate the post link before copying: the gate refuses an entry whose
// POST.json does not name a real X post address.
const raw = fs.readFileSync(src, "utf-8");
const post = JSON.parse(raw);
if (typeof post !== "object" || post === null || typeof post.url !== "string") {
  throw new Error("POST.json must be an object with a url string");
}
if (!/^https?:\/\/(www\.|mobile\.)?(x\.com|twitter\.com)\/.+\/status\/\d+/.test(post.url)) {
  throw new Error("POST.json url is not an X post address: " + post.url);
}

fs.copyFileSync(src, path.join(outDir, "POST.json"));
console.log("copied POST.json to " + outDir);
