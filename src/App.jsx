import { useState } from 'react'
import apps from './apps.json'
import LogoCard from './LogoCard.jsx'
import Lightbox from './Lightbox.jsx'
import useTheme from './useTheme.js'
import useLogoMode, { MODES } from './useLogoMode.js'

export default function App() {
  const [q, setQ] = useState('')
  const [open, setOpen] = useState(null)
  const [theme, toggleTheme] = useTheme()
  const [mode, setMode] = useLogoMode()
  const t = q.trim().toLowerCase()
  const list = apps.filter(a => `${a.name} ${a.description || ''}`.toLowerCase().includes(t))

  return (
    <>
      <header>
        <h1>Logo Hub</h1>
        <div className="tools">
          <div className="seg" role="group" aria-label="Chọn bản logo">
            {MODES.map(m => (
              <button key={m.id} className={mode === m.id ? 'on' : ''} onClick={() => setMode(m.id)}>{m.label}</button>
            ))}
          </div>
          <input type="search" placeholder="Tìm app..." value={q} onChange={e => setQ(e.target.value)} />
          <button className="theme" onClick={toggleTheme} title="Đổi giao diện trang sáng/tối" aria-label="Đổi giao diện trang sáng/tối">
            {theme === 'dark' ? '☀' : '☾'}
          </button>
        </div>
      </header>
      <main id="grid">
        {list.map(a => <LogoCard key={a.name} app={a} mode={mode} onPreview={setOpen} />)}
      </main>
      {open && <Lightbox app={open} mode={mode} onClose={() => setOpen(null)} />}
      {list.length === 0 && <p id="empty">Không có app nào.</p>}
    </>
  )
}
