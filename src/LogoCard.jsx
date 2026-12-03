const fileName = p => p.split('/').pop()

function Download({ href, label, children }) {
  return <a className="dl" href={href} download={fileName(href)} title={label} aria-label={label}>{children}</a>
}

// logo = bản cho nền sáng, logoDark (tuỳ chọn) = bản cho nền tối
export default function LogoCard({ app }) {
  const { logo, logoDark } = app
  return (
    <div className="card">
      <a className="open" href={app.repo} target="_blank" rel="noopener noreferrer">
        <picture>
          {logoDark && <source srcSet={logoDark} media="(prefers-color-scheme: dark)" />}
          <img src={logo} alt={app.name} loading="lazy" />
        </picture>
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
