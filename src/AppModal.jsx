import { useEffect, useState } from 'react'
import { downloadPng, downloadSvg, srcOf } from './download.js'

const PRESETS = [64, 128, 256, 512, 1024, 2048]
const clamp = n => Math.min(4096, Math.max(16, Math.round(n) || 1024))

function Item({ logo, size }) {
  const [busy, setBusy] = useState(false)
  const png = async () => {
    setBusy(true)
    try { await downloadPng(logo, size) } catch (e) { alert('Không xuất được PNG: ' + e.message) }
    setBusy(false)
  }
  return (
    <div className="m-item">
      <div className={`preview ${logo.theme === 'dark' ? 'dark' : 'light'}`}>
        <img src={srcOf(logo)} alt={logo.label} />
      </div>
      <div className="m-label">{logo.label}</div>
      <div className="m-btns">
        {logo.svg && <button onClick={() => downloadSvg(logo)}>⬇ SVG</button>}
        <button onClick={png} disabled={busy}>{busy ? '...' : `⬇ PNG ${size}`}</button>
      </div>
    </div>
  )
}

export default function AppModal({ app, onClose }) {
  const [size, setSize] = useState(1024)
  useEffect(() => {
    const onKey = e => e.key === 'Escape' && onClose()
    addEventListener('keydown', onKey)
    return () => removeEventListener('keydown', onKey)
  }, [onClose])

  return (
    <div className="lb" onClick={onClose} role="dialog" aria-modal="true" aria-label={app.name}>
      <div className="lb-box" onClick={e => e.stopPropagation()}>
        <button className="lb-x" onClick={onClose} aria-label="Đóng">✕</button>
        <h2 className="m-title">{app.name}</h2>
        <p className="m-desc">{app.description}</p>
        <div className="m-size">
          <span>Kích thước PNG:</span>
          {PRESETS.map(n => (
            <button key={n} className={size === n ? 'on' : ''} onClick={() => setSize(n)}>{n}</button>
          ))}
          <input type="number" min="16" max="4096" value={size}
                 onChange={e => setSize(Number(e.target.value))}
                 onBlur={() => setSize(clamp(size))} aria-label="Kích thước tuỳ chỉnh (px)" />
          <span>px</span>
        </div>
        <div className="m-grid">
          {app.logos.map(l => <Item key={srcOf(l)} logo={l} size={clamp(size)} />)}
        </div>
        <div className="lb-foot">
          <span>SVG là vector, không phụ thuộc kích thước</span>
          <a href={app.repo} target="_blank" rel="noopener noreferrer">Mở repo GitHub ↗</a>
        </div>
      </div>
    </div>
  )
}
