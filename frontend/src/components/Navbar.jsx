import { NavLink } from 'react-router-dom'

const links = [
  { to: '/', label: 'Recipes' },
  { to: '/pantry', label: 'Pantry' },
  { to: '/shopping', label: 'Shopping List' },
]

export default function Navbar() {
  return (
    <nav style={{
      background: '#3b7a57', color: '#fff', padding: '0 24px',
      display: 'flex', alignItems: 'center', gap: 32, height: 56,
    }}>
      <span style={{ fontWeight: 700, fontSize: '1.2rem', letterSpacing: '-0.02em' }}>
        🥦 Pantry Pal
      </span>
      {links.map(({ to, label }) => (
        <NavLink
          key={to}
          to={to}
          end={to === '/'}
          style={({ isActive }) => ({
            color: isActive ? '#fff' : 'rgba(255,255,255,0.75)',
            fontWeight: isActive ? 600 : 400,
            fontSize: '0.95rem',
            borderBottom: isActive ? '2px solid #fff' : '2px solid transparent',
            paddingBottom: 2,
          })}
        >
          {label}
        </NavLink>
      ))}
    </nav>
  )
}
