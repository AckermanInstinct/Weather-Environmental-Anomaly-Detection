import { useEffect, useState } from 'react'

type Anomaly = { city: string; day: string; value: number; score: number; severity: string }

const CITIES = ['Delhi', 'Mumbai', 'Bengaluru', 'Chennai', 'Kolkata']
const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
const kind = (a: Anomaly) => (a.score > 0 ? 'warm' : 'cool')
const position = (day: string) => ((Date.parse(day) - Date.parse('2025-01-01')) / 86400000 / 365) * 100

export default function App() {
  const [city, setCity] = useState('Mumbai')
  const [result, setResult] = useState<{ city: string; items?: Anomaly[] }>()

  useEffect(() => {
    const controller = new AbortController()
    fetch(`/api/v1/anomalies?city=${city}`, { signal: controller.signal })
      .then((response) => {
        if (!response.ok) throw new Error('Request failed')
        return response.json()
      })
      .then((items) => setResult({ city, items }))
      .catch(() => {
        if (!controller.signal.aborted) setResult({ city })
      })
    return () => controller.abort()
  }, [city])

  const loading = result?.city !== city
  const items = loading ? undefined : result?.items
  const warm = items?.filter((a) => a.score > 0).length ?? 0
  const high = items?.filter((a) => a.severity === 'high').length ?? 0

  return (
    <main>
      <h1>Environmental Intelligence</h1>
      <p>Days in 2025 with unusual temperatures, compared with 2016–2024.</p>

      <label>
        City{' '}
        <select value={city} onChange={(e) => setCity(e.target.value)}>
          {CITIES.map((name) => <option key={name}>{name}</option>)}
        </select>
      </label>

      {loading && <p role="status">Loading…</p>}
      {!loading && !items && <p role="alert">Couldn’t load data. Check that the backend is running and WARP is on.</p>}

      {items && (
        <>
          <h2>
            {items.length} unusual days: {warm} warmer, {items.length - warm} cooler, {high} high severity
          </h2>

          <div className="year" aria-hidden="true">
            {items.map((a) => (
              <span key={a.day} className={`mark ${kind(a)} ${a.severity}`}
                style={{ left: `${position(a.day)}%` }} title={`${a.day}: ${a.value} °C`} />
            ))}
          </div>
          <div className="months">{MONTHS.map((m) => <span key={m}>{m}</span>)}</div>

          {items.length > 0 && (
            <table>
              <thead>
                <tr><th>Date</th><th>Mean temperature</th><th>Compared with normal</th><th>Severity</th><th>Score</th></tr>
              </thead>
              <tbody>
                {items.map((a) => (
                  <tr key={a.day}>
                    <td>{a.day}</td>
                    <td>{a.value} °C</td>
                    <td className={kind(a)}>{a.score > 0 ? 'Warmer' : 'Cooler'}</td>
                    <td>{a.severity}</td>
                    <td>{a.score}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          )}
        </>
      )}

      <footer>Modelled data from Open-Meteo (CC BY 4.0). Severity shows how rare a day is, not how dangerous.</footer>
    </main>
  )
}