import { useState } from 'react'
import apps from './apps.json'
import LogoCard from './LogoCard.jsx'

export default function App() {
  const [q, setQ] = useState('')
  const t = q.trim().toLowerCase()
  const list = apps.filter(a => `${a.name} ${a.description || ''}`.toLowerCase().includes(t))

  return (
    <>
      <header>
        <h1>Logo Hub</h1>
        <input type="search" placeholder="Tìm app..." value={q} onChange={e => setQ(e.target.value)} />
      </header>
      <main id="grid">
        {list.map(a => <LogoCard key={a.name} app={a} />)}
      </main>
      {list.length === 0 && <p id="empty">Không có app nào.</p>}
    </>
  )
}
