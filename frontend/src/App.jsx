
import { BrowserRouter, Routes, Route } from 'react-router-dom'

import MainLayout from './components/MainLayout'
import Dashboard from './pages/Dashboard'
import Tickets from './pages/Tickets'
import AgentConsole from './pages/AgentConsole'
import RefundApprovals from './pages/RefundApprovals'
function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route element={<MainLayout />}>
          <Route path="/" element={<Dashboard />} />
          <Route path="/tickets" element={<Tickets />} />
          <Route path="/agent" element={<AgentConsole />} />
          <Route path="/approvals" element={<RefundApprovals />} />
        </Route>
      </Routes>
    </BrowserRouter>
  )
}

export default App
