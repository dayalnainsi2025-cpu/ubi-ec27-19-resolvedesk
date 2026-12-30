import { useState } from 'react'
const refundRequests = [
  {
    id: 'REF-001',
    ticketId: 'TKT-1026',
    customer: 'Amit Verma',
    orderId: 'ORD-100246',
    amount: '₹2,500',
    reason: 'Damaged product received',
    status: 'Pending',
  },
  {
    id: 'REF-002',
    ticketId: 'TKT-1030',
    customer: 'Priya Singh',
    orderId: 'ORD-100251',
    amount: '₹4,200',
    reason: 'Order not delivered',
    status: 'Pending',
  },
  {
    id: 'REF-003',
    ticketId: 'TKT-1034',
    customer: 'Rahul Sharma',
    orderId: 'ORD-100259',
    amount: '₹850',
    reason: 'Incorrect item received',
    status: 'Approved',
  },
]

function RefundApprovals() {
  const [requests, setRequests] = useState(refundRequests)
  const [selectedRequest, setSelectedRequest] = useState(null)  
  return (
    <div className="refund-approvals-page">
      <header className="page-header">
        <div>
          <h1>Refund Approvals</h1>
          <p>Review and manage refund requests from support agents.</p>
        </div>
      </header>

      <section className="stats-grid">
        <div className="stat-card">
          <div className="stat-card-top">
            <span>Pending Requests</span>
            <span>⏳</span>
          </div>
          <h2>2</h2>
          <p>Awaiting supervisor review</p>
        </div>

        <div className="stat-card">
          <div className="stat-card-top">
            <span>Approved Requests</span>
            <span>✅</span>
          </div>
          <h2>1</h2>
          <p>Approved refunds</p>
        </div>

        <div className="stat-card">
          <div className="stat-card-top">
            <span>Approval Threshold</span>
            <span>🛡️</span>
          </div>
          <h2>₹2,000</h2>
          <p>Illustrative threshold</p>
        </div>
      </section>

      <section className="dashboard-section">
        <div className="ticket-table-header">
          <h2>Refund Requests</h2>
          <span>{refundRequests.length} requests</span>
        </div>

        <div className="ticket-table-wrapper">
          <table className="ticket-table">
            <thead>
              <tr>
                <th>Request ID</th>
                <th>Ticket ID</th>
                <th>Customer</th>
                <th>Order ID</th>
                <th>Amount</th>
                <th>Reason</th>
                <th>Status</th>
                <th>Action</th>
              </tr>
            </thead>

            <tbody>
              {requests.map((request) => (
                <tr key={request.id}>
                  <td>{request.id}</td>
                  <td>{request.ticketId}</td>
                  <td>{request.customer}</td>
                  <td>{request.orderId}</td>
                  <td>{request.amount}</td>
                  <td>{request.reason}</td>
                  <td>
                    <span className={`ticket-status status-${request.status.toLowerCase()}`}>
                      {request.status}
                    </span>
                  </td>
                  <td>
                    {request.status === 'Pending' ? (
                      <button 
                        className="view-button"
                        onClick={() => setSelectedRequest(request)}
                      >
                        Review
                      </button>
                    ) : (
                      <span>—</span>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>

{selectedRequest && (
  <section className="dashboard-section refund-review">
    <div className="ticket-table-header">
      <h2>Review Refund Request</h2>
      <button
        className="secondary-button"
        onClick={() => setSelectedRequest(null)}
      >
        Close
      </button>
    </div>

    <div className="detail-item">
      <span>Request ID</span>
      <strong>{selectedRequest.id}</strong>
    </div>

    <div className="detail-item">
      <span>Customer</span>
      <strong>{selectedRequest.customer}</strong>
    </div>

    <div className="detail-item">
      <span>Order ID</span>
      <strong>{selectedRequest.orderId}</strong>
    </div>

    <div className="detail-item">
      <span>Refund Amount</span>
      <strong>{selectedRequest.amount}</strong>
    </div>

    <div className="detail-item">
      <span>Reason</span>
      <strong>{selectedRequest.reason}</strong>
    </div>

    <div className="reply-actions">
      <button
        className="secondary-button"
        onClick={() => {
          setRequests((previousRequests) =>
            previousRequests.map((request) =>
              request.id === selectedRequest.id
                ? { ...request, status: 'Rejected' }
                : request
            )
          )
          setSelectedRequest(null)
        }}
      >
        Reject Request
      </button>

      <button
        className="primary-button"
        onClick={() => {
          setRequests((previousRequests) =>
            previousRequests.map((request) =>
              request.id === selectedRequest.id
                ? { ...request, status: 'Approved' }
                : request
            )
          )
          setSelectedRequest(null)
        }}
      >
        Approve Refund
      </button>
    </div>
  </section>
)}
    </div>
  )
}

export default RefundApprovals
