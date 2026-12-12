import { Navigate, Route, Routes } from 'react-router-dom'
import Layout from './components/Layout.jsx'
import Login from './pages/Login.jsx'
import RoomSetup from './pages/RoomSetup.jsx'
import Preferences from './pages/Preferences.jsx'
import Results from './pages/Results.jsx'
import Editor from './pages/Editor.jsx'
import Designs from './pages/Designs.jsx'
import Status from './pages/Status.jsx'

// The 6 screens from the design canvas, plus a Status page that checks the backend.
export default function App() {
  return (
    <Routes>
      <Route path="/login" element={<Login />} />
      <Route element={<Layout />}>
        <Route path="/room" element={<RoomSetup />} />
        <Route path="/preferences" element={<Preferences />} />
        <Route path="/results" element={<Results />} />
        <Route path="/editor" element={<Editor />} />
        <Route path="/designs" element={<Designs />} />
        <Route path="/status" element={<Status />} />
      </Route>
      <Route path="*" element={<Navigate to="/login" replace />} />
    </Routes>
  )
}
