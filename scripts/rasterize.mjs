// node scripts/rasterize.mjs <in.svg> <out.png> <size>  – xuất PNG vuông từ SVG
import sharp from 'sharp'
const [, , input, output, size] = process.argv
const n = Number(size)
await sharp(input, { density: Math.max(72, Math.ceil((72 * n) / 160) * 2) })
  .resize(n, n)
  .png()
  .toFile(output)
