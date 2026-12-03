const name = p => p.split('/').pop().replace(/\.[^.]+$/, '')

function save(href, filename) {
  const a = document.createElement('a')
  a.href = href
  a.download = filename
  a.click()
}

// SVG: tải thẳng file gốc
export const downloadSvg = svg => save(svg, name(svg) + '.svg')

// PNG: dùng file png có sẵn (logo.png) hoặc vẽ từ SVG ra canvas
export async function downloadPng(logo, size = 1024) {
  if (logo.png) return save(logo.png, name(logo.png) + '.png')
  const text = await (await fetch(logo.svg)).text()
  const url = URL.createObjectURL(new Blob([text], { type: 'image/svg+xml' }))
  try {
    const img = new Image()
    img.src = url
    await img.decode()
    const canvas = document.createElement('canvas')
    canvas.width = canvas.height = size
    canvas.getContext('2d').drawImage(img, 0, 0, size, size)
    const png = await new Promise(r => canvas.toBlob(r, 'image/png'))
    const pngUrl = URL.createObjectURL(png)
    save(pngUrl, `${name(logo.svg)}.png`)
    setTimeout(() => URL.revokeObjectURL(pngUrl), 1000)
  } finally {
    URL.revokeObjectURL(url)
  }
}
