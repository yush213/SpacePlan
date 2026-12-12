import { Link } from 'react-router-dom'
import BackendBadge from '../components/BackendBadge.jsx'

// Login screen (design: spaceplan-design/Login.dc.html)
// TODO: real login with email and password, and "Continue as guest".
export default function Login() {
  return (
    <main className="login">
      <h1>SpacePlan</h1>
      <p>Room Layout Designer</p>
      <form onSubmit={(e) => e.preventDefault()}>
        <input type="email" placeholder="Email" />
        <input type="password" placeholder="Password" />
        <button type="submit">Log in</button>
      </form>
      <p><Link to="/room">Continue as guest</Link></p>
      <BackendBadge />
    </main>
  )
}
