const fileName = p => p.split('/').pop()

function Download({ href, label, children }) {
  return <a className="dl" href={href} download={fileName(href)} title={label} aria-label={label}>{children}</a>
}

// logo = bản cho nền sáng, logoDark (tuỳ chọn) = bản cho nền tối
export default function LogoCard({ app, theme }) {
  const { logo, logoDark } = app
  const shown = theme === 'dark' && logoDark ? logoDark : logo
  return (
    <div className="card">
      <a className="open" href={app.repo} target="_blank" rel="noopener noreferrer">
        <img src={shown} alt={app.name} />
        <h2>{app.name}</h2>
        <p>{app.description}</p>
      </a>
      <div className="dls">
        <Download href={logo} label={`Tải logo ${logoDark ? 'light' : ''} ${app.name}`}>{logoDark ? '☀' : '⬇'}</Download>
        {logoDark && <Download href={logoDark} label={`Tải logo dark ${app.name}`}>☾</Download>}
      </div>
    </div>
  )
}
