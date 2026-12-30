
import { useState } from 'react'

const orderTimeline = [
  { status: 'Order Placed', date: '12 Dec 2026, 10:30 AM', completed: true },
  { status: 'Payment Confirmed', date: '12 Dec 2026, 10:35 AM', completed: true },
  { status: 'Shipped', date: '13 Dec 2026, 04:15 PM', completed: true },
  { status: 'Out for Delivery', date: 'Expected next step', completed: false },
  { status: 'Delivered', date: 'Awaiting delivery', completed: false },
]

function AgentConsole() {
  const [question, setQuestion] = useState(
    'My order has not arrived yet. The tracking information has not changed for two days. Can you please check?'
  )

  const [answer, setAnswer] = useState('')
  const [sources, setSources] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const [approved, setApproved] = useState(false)
  const generateReply = async () => {
    if (!question.trim()) {
      setError('Please enter a customer question.')
      return
    }

    setLoading(true)
    setError('')
    setAnswer('')
    setSources([])

    try {
      const response = await fetch('http://127.0.0.1:8000/api/ask', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ question }),
      })

      const data = await response.json()

      if (!response.ok || data.status !== 'success') {
        throw new Error(data.message || 'Unable to generate AI response.')
      }

      setAnswer(data.answer)
      setSources(data.sources || [])
      setApproved(false)

    } catch (err) {
      setError(err.message || 'Unable to connect to the backend.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="agent-console-page">
      <header className="page-header">
        <div>
          <h1>Agent Console</h1>
          <p>Review customer issues and assist with resolution.</p>
        </div>
      </header>

      <div className="agent-console-grid">
        <section className="dashboard-section ticket-details">
          <h2>Ticket Details</h2>

          <div className="detail-item">
            <span>Ticket ID</span>
            <strong>#TKT-1024</strong>
          </div>

          <div className="detail-item">
            <span>Customer</span>
            <strong>Rahul Sharma</strong>
          </div>

          <div className="detail-item">
            <span>Category</span>
            <strong>Where-is-my-order</strong>
          </div>

          <div className="detail-item">
            <span>Order ID</span>
            <strong>ORD-100245</strong>
          </div>

          <div className="detail-item">
            <span>Priority</span>
            <strong className="priority-high">High</strong>
          </div>

          <div className="customer-message">
            <h3>Customer Message</h3>
            <p>{question}</p>
          </div>
        </section>

        <section className="dashboard-section order-timeline">
          <h2>Order Timeline</h2>

          <div className="timeline">
            {orderTimeline.map((item) => (
              <div className="timeline-item" key={item.status}>
                <div className={`timeline-dot ${item.completed ? 'completed' : ''}`} />
                <div>
                  <strong>{item.status}</strong>
                  <p>{item.date}</p>
                </div>
              </div>
            ))}
          </div>
        </section>

        <section className="dashboard-section suggested-reply">
          <h2>AI-Suggested Reply</h2>

          <div className="ai-label">
            AI draft · Requires agent review
          </div>

          <label htmlFor="customer-question">
            Customer Question
          </label>

          <textarea
            id="customer-question"
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            rows={4}
            style={{
              width: '100%',
              padding: '12px',
              marginTop: '8px',
              marginBottom: '15px',
              borderRadius: '8px',
              border: '1px solid #ccc',
              font: 'inherit',
              resize: 'vertical',
            }}
          />

          <div className="reply-actions">
            <button
              className="primary-button"
              onClick={generateReply}
              disabled={loading}
            >
              {loading ? 'Generating...' : 'Generate AI Reply'}
            </button>
          </div>

          {error && (
            <p style={{ color: 'red', marginTop: '12px' }}>
              {error}
            </p>
          )}

          {answer && (
  <>
    <h3 style={{ marginTop: '20px' }}>
      Review and Edit AI Response
    </h3>

    <textarea
      value={answer}
      onChange={(e) => {
        setAnswer(e.target.value)
        setApproved(false)
      }}
      rows={12}
      style={{
        width: '100%',
        padding: '12px',
        marginTop: '10px',
        borderRadius: '8px',
        border: '1px solid #ccc',
        font: 'inherit',
        resize: 'vertical',
      }}
    />

    <h3 style={{ marginTop: '20px' }}>
      Retrieved Policy Sources
    </h3>

    <ul>
      {sources.map((source, index) => (
        <li key={`${source.policy_id}-${source.section_title}-${index}`}>
          <strong>{source.policy_id}</strong>
          {' | '}
          {source.section_title}
          {' | Similarity: '}
          {source.similarity_score}
        </li>
      ))}
    </ul>

    <div className="reply-actions">
      <button
        className="primary-button"
        onClick={() => setApproved(true)}
        disabled={approved || !answer.trim()}
      >
        {approved ? 'Reply Approved' : 'Approve Reply'}
      </button>
    </div>

    {approved && (
      <p style={{ color: 'green', marginTop: '12px' }}>
        Reply approved successfully. It is ready for the next step.
      </p>
    )}
  </>
)}
        </section>
      </div>
    </div>
  )
}

export default AgentConsole
