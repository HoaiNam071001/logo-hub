const logoPath = p => p.replace(/^\//, '')

export default function LogoCard({ app }) {
  const logo = logoPath(app.logo)
  return (
    <div className="card">
      <a className="open" href={app.repo} target="_blank" rel="noopener noreferrer">
        <img src={logo} alt={app.name} loading="lazy" />
        <h2>{app.name}</h2>
        <p>{app.description}</p>
      </a>
      <a className="dl" href={logo} download={logo.split('/').pop()} title="Tải logo" aria-label={`Tải logo ${app.name}`}>⬇</a>
    </div>
  )
}
