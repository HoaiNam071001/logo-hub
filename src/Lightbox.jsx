import { useEffect } from 'react'
import { variants } from './LogoCard.jsx'

export default function Lightbox({ app, mode, onClose }) {
  useEffect(() => {
    const onKey = e => e.key === 'Escape' && onClose()
    addEventListener('keydown', onKey)
    return () => removeEventListener('keydown', onKey)
  }, [onClose])

  const list = variants(app, mode)
  return (
    <div className="lb" onClick={onClose} role="dialog" aria-modal="true" aria-label={app.name}>
      <div className="lb-box" onClick={e => e.stopPropagation()}>
        <button className="lb-x" onClick={onClose} aria-label="Đóng">✕</button>
        <div className="lb-imgs">
          {list.map(v => (
            <div key={v.key} className={`lb-img preview ${v.bg}`}>
              <img src={v.src} alt={`${app.name} ${v.key}`} />
              <a className="lb-dl" href={v.src} download={v.src.split('/').pop()}>⬇ Tải {v.key}</a>
            </div>
          ))}
        </div>
        <div className="lb-foot">
          <strong>{app.name}</strong>
          <a href={app.repo} target="_blank" rel="noopener noreferrer">Mở repo GitHub ↗</a>
        </div>
      </div>
    </div>
  )
}
