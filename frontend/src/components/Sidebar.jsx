
import { NavLink } from 'react-router-dom'

const navigationItems = [
  { name: 'Dashboard', path: '/', icon: '📊' },
  { name: 'Tickets', path: '/tickets', icon: '🎫' },
  { name: 'Agent Console', path: '/agent', icon: '🤖' },
  { name: 'Refund Approvals', path: '/approvals', icon: '🛡️' },
]

function Sidebar() {
  return (
    <aside className="sidebar">
      <div className="sidebar-brand">
        <h2>ResolveDesk</h2>
        <span>AI Customer Support</span>
      </div>

      <nav className="sidebar-nav">
        <p className="nav-heading">WORKSPACE</p>

        {navigationItems.map((item) => (
          <NavLink
            key={item.path}
            to={item.path}
            end={item.path === '/'}
            className={({ isActive }) =>
              `nav-link ${isActive ? 'active' : ''}`
            }
          >
            <span>{item.icon}</span>
            {item.name}
          </NavLink>
        ))}
      </nav>

      <div className="sidebar-footer">
        <p>ResolveDesk v1.0</p>
      </div>
    </aside>
  )
}

export default Sidebar
