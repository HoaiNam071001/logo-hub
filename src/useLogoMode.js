import { useState } from 'react'

const KEY = 'logo-hub-logo-mode'
export const MODES = [
  { id: 'light', label: 'Light' },
  { id: 'dark', label: 'Dark' },
  { id: 'both', label: 'Cả hai' },
]

// Công tắc chung cho mọi logo: light | dark | both
export default function useLogoMode() {
  const [mode, setMode] = useState(() => localStorage.getItem(KEY) || 'both')
  const set = m => { localStorage.setItem(KEY, m); setMode(m) }
  return [mode, set]
}
