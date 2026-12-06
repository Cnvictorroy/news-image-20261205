import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

const source = new URL("./entry.png", import.meta.url);
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

const image = readFileSync(source);
const hasPngHeader =
  image.length >= 24 &&
  image.subarray(0, 8).equals(Buffer.from("89504e470d0a1a0a", "hex")) &&
  image.toString("ascii", 12, 16) === "IHDR";
const exceedsDimensions =
  hasPngHeader && (image.readUInt32BE(16) > 1024 || image.readUInt32BE(20) > 1024);

if (image.length > 1_048_576 || exceedsDimensions) {
  console.error("Warning: entry.png exceeds the image limits of 1024 x 1024 pixels or 1048576 bytes.");
}

mkdirSync(outputDir, { recursive: true });
copyFileSync(source, join(outputDir, "entry.png"));
