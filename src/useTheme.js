import { useEffect, useState } from 'react'

const KEY = 'logo-hub-theme'
const system = () => (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light')

// Mặc định theo hệ thống, bấm nút để ghi đè (lưu localStorage)
export default function useTheme() {
  const [theme, setTheme] = useState(() => localStorage.getItem(KEY) || system())

  useEffect(() => {
    document.documentElement.dataset.theme = theme
  }, [theme])

  const toggle = () => {
    const next = theme === 'dark' ? 'light' : 'dark'
    localStorage.setItem(KEY, next)
    setTheme(next)
  }
  return [theme, toggle]
}
