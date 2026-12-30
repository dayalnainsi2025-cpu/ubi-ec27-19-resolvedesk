
import { useEffect, useState } from 'react'

function Dashboard() {
  const [dashboardData, setDashboardData] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    async function fetchDashboardData() {
      try {
        const response = await fetch(
          'http://127.0.0.1:8000/api/dashboard'
        )

        if (!response.ok) {
          throw new Error('Failed to fetch dashboard data')
        }

        const data = await response.json()
        setDashboardData(data)
      } catch (err) {
        setError(err.message)
      } finally {
        setLoading(false)
      }
    }

    fetchDashboardData()
  }, [])

  const stats = dashboardData
    ? [
        {
          title: 'Total Tickets',
          value: dashboardData.total_tickets.toLocaleString(),
          change: 'All support tickets',
          icon: '🎫',
        },
        {
          title: 'Open Tickets',
          value: dashboardData.open_tickets.toLocaleString(),
          change: 'Awaiting resolution',
          icon: '📬',
        },
        {
          title: 'Resolved Tickets',
          value: dashboardData.resolved_tickets.toLocaleString(),
          change: 'Successfully resolved',
          icon: '✅',
        },
        {
          title: 'Pending Approvals',
          value: dashboardData.pending_approvals.toLocaleString(),
          change: 'Require supervisor review',
          icon: '🛡️',
        },
      ]
    : []

  return (
    <div className="dashboard-page">
      <header className="page-header">
        <div>
          <h1>Dashboard</h1>
          <p>Welcome to ResolveDesk Support Operations.</p>
        </div>

        <button className="primary-button">
          + Create Ticket
        </button>
      </header>

      {loading && <p>Loading dashboard data...</p>}

      {error && <p style={{ color: 'red' }}>Error: {error}</p>}

      {!loading && !error && (
        <section className="stats-grid">
          {stats.map((stat) => (
            <div className="stat-card" key={stat.title}>
              <div className="stat-card-top">
                <span>{stat.title}</span>
                <span>{stat.icon}</span>
              </div>

              <h2>{stat.value}</h2>
              <p>{stat.change}</p>
            </div>
          ))}
        </section>
      )}

      <section className="dashboard-section">
        <h2>Recent Support Activity</h2>

        <div className="activity-table">
          <div className="activity-row activity-heading">
            <span>Ticket ID</span>
            <span>Category</span>
            <span>Priority</span>
            <span>Status</span>
          </div>

          <div className="activity-row">
            <span>#TKT-1024</span>
            <span>Where-is-my-order</span>
            <span className="priority-high">High</span>
            <span className="status-open">Open</span>
          </div>

          <div className="activity-row">
            <span>#TKT-1025</span>
            <span>Damaged item</span>
            <span className="priority-medium">Medium</span>
            <span className="status-pending">Pending</span>
          </div>

          <div className="activity-row">
            <span>#TKT-1026</span>
            <span>Refund</span>
            <span className="priority-high">High</span>
            <span className="status-open">Open</span>
          </div>
        </div>
      </section>
    </div>
  )
}

export default Dashboard
