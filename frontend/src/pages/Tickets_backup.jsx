
import { useEffect, useState } from 'react'

function Tickets() {
  const [tickets, setTickets] = useState([])
  const [search, setSearch] = useState('')
  const [category, setCategory] = useState('All')
  const [status, setStatus] = useState('All')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  // Fetch real tickets from FastAPI
  useEffect(() => {
    const fetchTickets = async () => {
      try {
        const response = await fetch(
          'http://127.0.0.1:8000/api/tickets'
        )

        if (!response.ok) {
          throw new Error('Failed to fetch tickets.')
        }

        const data = await response.json()
        setTickets(data)
      } catch (err) {
        setError(err.message)
      } finally {
        setLoading(false)
      }
    }

    fetchTickets()
  }, [])

  // Search and filter tickets
  const filteredTickets = tickets.filter((ticket) => {
    const matchesSearch =
      ticket.ticket_id.toLowerCase().includes(search.toLowerCase()) ||
      ticket.customer_id.toLowerCase().includes(search.toLowerCase()) ||
      ticket.order_id.toLowerCase().includes(search.toLowerCase())

    const matchesCategory =
      category === 'All' || ticket.category === category

    const matchesStatus =
      status === 'All' || ticket.status === status

    return matchesSearch && matchesCategory && matchesStatus
  })

  return (
    <div className="tickets-page">
      <header className="page-header">
        <div>
          <h1>Support Tickets</h1>
          <p>Manage and track customer support requests.</p>
        </div>

        <button className="primary-button">
          + Create Ticket
        </button>
      </header>

      <section className="ticket-filters">
        <input
          type="text"
          placeholder="Search by ticket ID, customer ID or order ID..."
          value={search}
          onChange={(e) => setSearch(e.target.value)}
        />

        <select
          value={category}
          onChange={(e) => setCategory(e.target.value)}
        >
          <option value="All">All Categories</option>
          <option value="Where-is-my-order">Where-is-my-order</option>
          <option value="Damaged item">Damaged item</option>
          <option value="Refund">Refund</option>
          <option value="Other">Other</option>
        </select>

        <select
          value={status}
          onChange={(e) => setStatus(e.target.value)}
        >
          <option value="All">All Statuses</option>
          <option value="Open">Open</option>
          <option value="In Progress">In Progress</option>
          <option value="Resolved">Resolved</option>
        </select>
      </section>

      <section className="dashboard-section">
        <div className="ticket-table-header">
          <h2>All Tickets</h2>
          <span>
            {loading
              ? 'Loading tickets...'
              : `${filteredTickets.length} tickets found`}
          </span>
        </div>

        {loading ? (
          <p>Loading support tickets from database...</p>
        ) : error ? (
          <p className="empty-state">
            Error: {error}
          </p>
        ) : (
          <div className="ticket-table-wrapper">
            <table className="ticket-table">
              <thead>
                <tr>
                  <th>Ticket ID</th>
                  <th>Customer ID</th>
                  <th>Category</th>
                  <th>Priority</th>
                  <th>Status</th>
                  <th>Action</th>
                </tr>
              </thead>

              <tbody>
                {filteredTickets.length > 0 ? (
                  filteredTickets.map((ticket) => (
                    <tr key={ticket.ticket_id}>
                      <td>#{ticket.ticket_id}</td>
                      <td>{ticket.customer_id}</td>
                      <td>{ticket.category}</td>

                      <td>
                        <span
                          className={`priority-${ticket.priority.toLowerCase()}`}
                        >
                          {ticket.priority}
                        </span>
                      </td>

                      <td>
                        <span
                          className={`ticket-status status-${ticket.status.toLowerCase().replace(/\s+/g, '-')}`}
                        >
                          {ticket.status}
                        </span>
                      </td>

                      <td>
                        <button className="view-button">
                          View
                        </button>
                      </td>
                    </tr>
                  ))
                ) : (
                  <tr>
                    <td colSpan="6" className="empty-state">
                      No tickets match your search.
                    </td>
                  </tr>
                )}
              </tbody>
            </table>
          </div>
        )}
      </section>
    </div>
  )
}

export default Tickets
