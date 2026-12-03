import { useState } from 'react'
import apps from './apps.json'
import LogoCard from './LogoCard.jsx'
import useTheme from './useTheme.js'

export default function App() {
  const [q, setQ] = useState('')
  const [theme, toggleTheme] = useTheme()
  const t = q.trim().toLowerCase()
  const list = apps.filter(a => `${a.name} ${a.description || ''}`.toLowerCase().includes(t))

  return (
    <>
      <header>
        <h1>Logo Hub</h1>
        <div className="tools">
          <input type="search" placeholder="Tìm app..." value={q} onChange={e => setQ(e.target.value)} />
          <button className="theme" onClick={toggleTheme} title="Đổi giao diện sáng/tối" aria-label="Đổi giao diện sáng/tối">
            {theme === 'dark' ? '☀' : '☾'}
          </button>
        </div>
      </header>
      <main id="grid">
        {list.map(a => <LogoCard key={a.name} app={a} theme={theme} />)}
      </main>
      {list.length === 0 && <p id="empty">Không có app nào.</p>}
    </>
  )
}
