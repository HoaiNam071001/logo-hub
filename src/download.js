const name = p => p.split('/').pop().replace(/\.[^.]+$/, '')

// Ảnh hiển thị của một logo: SVG nếu có, không thì PNG
export const srcOf = logo => logo.svg || logo.png

function save(href, filename) {
  const a = document.createElement('a')
  a.href = href
  a.download = filename
  a.click()
}

// SVG: tải thẳng file gốc
export const downloadSvg = logo => save(logo.svg, name(logo.svg) + '.svg')

// PNG: vẽ ra canvas ở kích thước chọn (từ SVG, hoặc từ PNG gốc nếu logo chỉ có PNG)
export async function downloadPng(logo, size = 1024) {
  const src = srcOf(logo)
  const img = new Image()
  img.src = src
  await img.decode()
  const canvas = document.createElement('canvas')
  canvas.width = canvas.height = size
  canvas.getContext('2d').drawImage(img, 0, 0, size, size)
  const png = await new Promise(r => canvas.toBlob(r, 'image/png'))
  const url = URL.createObjectURL(png)
  save(url, `${name(src)}-${size}.png`)
  setTimeout(() => URL.revokeObjectURL(url), 1000)
}
