import { NavLink, Outlet } from 'react-router-dom'
import BackendBadge from './BackendBadge.jsx'

const links = [
  ['/room', 'Room setup'],
  ['/preferences', 'Preferences'],
  ['/results', 'Ranked layouts'],
  ['/editor', 'Editor'],
  ['/designs', 'My designs'],
  ['/status', 'Status'],
]

// Header and menu shared by every screen except Login.
export default function Layout() {
  return (
    <>
      <header className="header">
        <strong className="logo">SpacePlan</strong>
        <nav>
          {links.map(([to, label]) => (
            <NavLink key={to} to={to}>{label}</NavLink>
          ))}
        </nav>
        <BackendBadge />
      </header>
      <main className="page">
        <Outlet />
      </main>
    </>
  )
}
