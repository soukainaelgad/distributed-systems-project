import { useEffect, useState } from "react";
import { LineChart, Line, XAxis, YAxis, Tooltip, CartesianGrid, Legend, ResponsiveContainer } from "recharts";

const API = import.meta.env.VITE_API_URL || "http://100.114.67.33:8000";
const PARCELLES = [
  { id: "A", nom: "Parcelle A" },
  { id: "B", nom: "Parcelle B" },
  { id: "C", nom: "Parcelle C" },
];

async function get(path) {
  const r = await fetch(API + path);
  if (!r.ok) throw new Error(r.status);
  return r.json();
}

const rnd = (a, b) => +(a + Math.random() * (b - a)).toFixed(2);
const mockLatest = id => ({
  gateway_id: id,
  timestamp: new Date().toISOString(),
  sensors: { soil_humidity: rnd(20, 70), temperature: rnd(15, 38), air_humidity: rnd(30, 80) },
});
const mockHistory = () => Array.from({ length: 20 }, (_, i) => ({
  t: `${i}`, sol: rnd(20, 70), temperature: rnd(15, 38), air: rnd(30, 80),
}));
const mockAlertes = () => [{
  id: 1, gateway_id: "B", alert_type: "HIGH_TEMPERATURE", value: 41.2,
  threshold: 35, message: "High temperature detected", created_at: new Date().toISOString(),
}];

const toPoint = m => ({
  t: new Date(m.timestamp).toLocaleTimeString(),
  sol: m.soil_humidity,
  temperature: m.temperature,
  air: m.air_humidity,
});

export default function App() {
  const [latest, setLatest] = useState({});
  const [history, setHistory] = useState([]);
  const [alertes, setAlertes] = useState([]);
  const [sel, setSel] = useState("A");
  const [live, setLive] = useState(false);

  useEffect(() => {
    const load = async () => {
      try {
        const l = {};
        for (const p of PARCELLES) l[p.id] = await get(`/api/gateways/${p.id}/latest`);
        const h = await get(`/api/gateways/${sel}/history`);
        const a = await get("/api/alerts");
        setLatest(l);
        setHistory([...h.measurements].reverse().slice(-30).map(toPoint));
        setAlertes(a.alerts.slice(0, 10));
        setLive(true);
      } catch {
        const l = {};
        for (const p of PARCELLES) l[p.id] = mockLatest(p.id);
        setLatest(l);
        setHistory(mockHistory());
        setAlertes(mockAlertes());
        setLive(false);
      }
    };
    load();
    const t = setInterval(load, 3000);
    return () => clearInterval(t);
  }, [sel]);

  return (
    <div style={{ fontFamily: "sans-serif", padding: 20, maxWidth: 1100, margin: "auto" }}>
      <h1>🌱 Supervision IoT agricole</h1>
      <p style={{ color: live ? "#2e7d32" : "#ef6c00" }}>
        {live ? "● Données réelles (API)" : "● Données simulées (API indisponible)"}
      </p>

      <h2>Parcelles (valeurs en direct)</h2>
      <table border="1" cellPadding="8" style={{ borderCollapse: "collapse", width: "100%" }}>
        <thead><tr><th>Parcelle</th><th>Sol %</th><th>Temp °C</th><th>Air %</th><th></th></tr></thead>
        <tbody>
          {PARCELLES.map(p => (
            <tr key={p.id} style={{ background: sel === p.id ? "#e8f5e9" : "" }}>
              <td>{p.nom}</td>
              <td>{latest[p.id]?.sensors?.soil_humidity}</td>
              <td>{latest[p.id]?.sensors?.temperature}</td>
              <td>{latest[p.id]?.sensors?.air_humidity}</td>
              <td><button onClick={() => setSel(p.id)}>Historique</button></td>
            </tr>
          ))}
        </tbody>
      </table>

      <h2>Historique – parcelle {sel}</h2>
      <ResponsiveContainer width="100%" height={300}>
        <LineChart data={history}>
          <CartesianGrid strokeDasharray="3 3" /><XAxis dataKey="t" /><YAxis /><Tooltip /><Legend />
          <Line dataKey="sol" stroke="#2e7d32" dot={false} />
          <Line dataKey="temperature" stroke="#e53935" dot={false} />
          <Line dataKey="air" stroke="#1e88e5" dot={false} />
        </LineChart>
      </ResponsiveContainer>

      <h2>🚨 Alertes (10 dernières)</h2>
      <ul>
        {alertes.map(a => (
          <li key={a.id} style={{ color: "#c62828" }}>
            Parcelle {a.gateway_id} – {a.message} ({a.alert_type}) : {a.value}, seuil {a.threshold} – {new Date(a.created_at).toLocaleTimeString()}
          </li>
        ))}
      </ul>
    </div>
  );
}