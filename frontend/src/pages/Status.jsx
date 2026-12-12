import { useEffect, useState } from 'react'
import { API_URL, getHealth } from '../api.js'

// Calls GET /health on the backend and shows the answer.
export default function Status() {
  const [result, setResult] = useState(null)
  const [error, setError] = useState(null)

  function check() {
    setResult(null)
    setError(null)
    getHealth().then(setResult).catch((e) => setError(e.message))
  }

  useEffect(check, [])

  return (
    <section>
      <h1>Backend status</h1>
      <p>Checking <code>{API_URL}/health</code></p>
      {!result && !error && <p>Checking…</p>}
      {result && (
        <p className="ok-text" id="health-result">
          Connected: status {result.status}, database {result.database}, {result.tables} tables.
        </p>
      )}
      {error && (
        <p className="bad-text">
          Could not reach the backend ({error}). Is <code>uvicorn app.main:app --reload</code> running?
        </p>
      )}
      <button onClick={check}>Check again</button>
    </section>
  )
}
