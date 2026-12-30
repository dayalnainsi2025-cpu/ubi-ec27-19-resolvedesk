
import { useEffect, useState } from 'react'

function Tickets() {
  const [tickets, setTickets] = useState([])
  const [search, setSearch] = useState('')
  const [category, setCategory] = useState('All')
  const [status, setStatus] = useState('All')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  const [showForm, setShowForm] = useState(false)
  const [saving, setSaving] = useState(false)
  const [success, setSuccess] = useState('')

  const [formData, setFormData] = useState({
    customer_id: '',
    order_id: '',
    category: 'Where-is-my-order',
    subject: '',
    description: '',
    priority: 'Medium'
  })

  // Fetch tickets from FastAPI
  const fetchTickets = async () => {
    try {
      setError('')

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

  useEffect(() => {
    fetchTickets()
  }, [])

  // Handle form inputs
  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    })
  }

  // Create new ticket
  const handleCreateTicket = async (e) => {
    e.preventDefault()
    setSaving(true)
    setError('')
    setSuccess('')

    try {
      const response = await fetch(
        'http://127.0.0.1:8000/api/tickets',
        {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json'
          },
          body: JSON.stringify({
            ...formData,
            order_id: formData.order_id.trim() || null
          })
        }
      )

      const result = await response.json()

      if (!response.ok) {
        throw new Error(
          result.detail || 'Unable to create ticket.'
        )
      }

      setSuccess(
        `Ticket created successfully! Ticket ID: ${result.ticket_id}`
      )

      setFormData({
        customer_id: '',
        order_id: '',
        category: 'Where-is-my-order',
        subject: '',
        description: '',
        priority: 'Medium'
      })

      setShowForm(false)
      await fetchTickets()

    } catch (err) {
      setError(err.message)
    } finally {
      setSaving(false)
    }
  }

  // Search and filter tickets
  const filteredTickets = tickets.filter((ticket) => {
    const matchesSearch =
      (ticket.ticket_id || '').toLowerCase().includes(search.toLowerCase()) ||
      (ticket.customer_id || '').toLowerCase().includes(search.toLowerCase()) ||
      (ticket.order_id || '').toLowerCase().includes(search.toLowerCase())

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

        <button
          className="primary-button"
          onClick={() => {
            setShowForm(!showForm)
            setError('')
            setSuccess('')
          }}
        >
          {showForm ? 'Cancel' : '+ Create Ticket'}
        </button>
      </header>

      {success && (
        <p className="success-message">{success}</p>
      )}

      {error && (
        <p className="error-message">{error}</p>
      )}

      {showForm && (
        <section className="dashboard-section">
          <h2>Create New Ticket</h2>

          <form onSubmit={handleCreateTicket}>
            <div className="ticket-filters">
              <input
                name="customer_id"
                placeholder="Customer ID (required)"
                value={formData.customer_id}
                onChange={handleChange}
                required
              />

              <input
                name="order_id"
                placeholder="Order ID (optional)"
                value={formData.order_id}
                onChange={handleChange}
              />

              <select
                name="category"
                value={formData.category}
                onChange={handleChange}
              >
                <option value="Where-is-my-order">Where-is-my-order</option>
                <option value="Damaged item">Damaged item</option>
                <option value="Refund">Refund</option>
                <option value="Other">Other</option>
              </select>

              <select
                name="priority"
                value={formData.priority}
                onChange={handleChange}
              >
                <option value="Low">Low</option>
                <option value="Medium">Medium</option>
                <option value="High">High</option>
                <option value="Critical">Critical</option>
              </select>
            </div>

            <input
              name="subject"
              placeholder="Ticket subject"
              value={formData.subject}
              onChange={handleChange}
              required
            />

            <textarea
              name="description"
              placeholder="Describe the customer's issue..."
              value={formData.description}
              onChange={handleChange}
              rows="4"
              required
            />

            <button
              type="submit"
              className="primary-button"
              disabled={saving}
            >
              {saving ? 'Creating...' : 'Submit Ticket'}
            </button>
          </form>
        </section>
      )}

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
        ) : error && tickets.length === 0 ? (
          <p className="empty-state">Error: {error}</p>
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
                        <span className={`priority-${(ticket.priority || 'medium').toLowerCase()}`}>
                          {ticket.priority}
                        </span>
                      </td>

                      <td>
                        <span className={`ticket-status status-${(ticket.status || 'open').toLowerCase().replace(/\s+/g, '-')}`}>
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
