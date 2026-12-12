import { useEffect, useState } from 'react'
import { getHealth } from '../api.js'

// Small badge in the header: green if the backend /health answers, red if not.
export default function BackendBadge() {
  const [ok, setOk] = useState(null)

  useEffect(() => {
    getHealth().then(() => setOk(true)).catch(() => setOk(false))
  }, [])

  const text = ok === null ? 'Checking backend…' : ok ? 'Backend connected' : 'Backend offline'
  return <span className={`badge ${ok ? 'ok' : ok === false ? 'bad' : ''}`}>{text}</span>
}
