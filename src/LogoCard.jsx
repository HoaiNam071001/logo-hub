import { srcOf } from './download.js'

// Chọn logo đại diện cho thẻ theo công tắc chung Light/Dark/Cả hai
export function cover(app, mode) {
  const light = app.logos.find(l => l.theme !== 'dark')
  const dark = app.logos.find(l => l.theme === 'dark')
  const L = { key: 'light', src: srcOf(light), bg: 'light' }
  if (!dark) return [L]
  const D = { key: 'dark', src: srcOf(dark), bg: 'dark' }
  return mode === 'light' ? [L] : mode === 'dark' ? [D] : [L, D]
}

export default function LogoCard({ app, mode, onOpen }) {
  return (
    <button className="card" onClick={() => onOpen(app)} aria-label={`Xem logo ${app.name}`}>
      <div className="previews">
        {cover(app, mode).map(v => (
          <div key={v.key} className={`preview ${v.bg}`}>
            <img src={v.src} alt="" />
          </div>
        ))}
      </div>
      <h2>{app.name}</h2>
      <p>{app.description}</p>
      <small>{app.logos.length} logo</small>
    </button>
  )
}
