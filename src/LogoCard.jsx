const fileName = p => p.split('/').pop()

// Trả về các bản logo cần hiển thị theo công tắc chung
export function variants({ logo, logoDark }, mode) {
  const light = { key: 'light', src: logo, bg: 'light' }
  if (!logoDark) return [light] // app chỉ có 1 bản
  const dark = { key: 'dark', src: logoDark, bg: 'dark' }
  if (mode === 'light') return [light]
  if (mode === 'dark') return [dark]
  return [light, dark]
}

export default function LogoCard({ app, mode, onPreview }) {
  const list = variants(app, mode)
  return (
    <div className="card">
      <button className="previews" onClick={() => onPreview(app)} title="Xem logo lớn" aria-label={`Xem logo ${app.name} lớn`}>
        {list.map(v => (
          <div key={v.key} className={`preview ${v.bg}`}>
            <img src={v.src} alt={`${app.name} ${v.key}`} />
          </div>
        ))}
      </button>
      <a className="open" href={app.repo} target="_blank" rel="noopener noreferrer">
        <h2>{app.name}</h2>
        <p>{app.description}</p>
      </a>
      <div className="dls">
        {list.map(v => (
          <a key={v.key} className="dl" href={v.src} download={fileName(v.src)}
             title={`Tải logo ${v.key}`} aria-label={`Tải logo ${v.key} ${app.name}`}>⬇</a>
        ))}
      </div>
    </div>
  )
}
