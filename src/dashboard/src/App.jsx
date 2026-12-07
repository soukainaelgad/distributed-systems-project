import { useEffect, useState } from "react";
import { LineChart, Line, XAxis, YAxis, Tooltip, CartesianGrid, Legend, ResponsiveContainer } from "recharts";

const API = import.meta.env.VITE_API_URL || "http://localhost:8000";
const GRAFANA = import.meta.env.VITE_GRAFANA_URL || "http://localhost:3001";
const PARCELLES = [
  { id: "P1", nom: "Parcelle P1" },
  { id: "P2", nom: "Parcelle P2" },
  { id: "P3", nom: "Parcelle P3" },
];
const TEMP_MAX = 35;
const SOL_MIN = 30;

async function get(path) {
  const r = await fetch(API + path);
  if (!r.ok) throw new Error(r.status);
  return r.json();
}

// Le serveur envoie des dates UTC sans "Z" : on l'ajoute, puis on convertit en heure de Paris.
const toDate = s => new Date(/Z$|[+-]\d\d:?\d\d$/.test(s) ? s : s + "Z");
const heure = s => toDate(s).toLocaleTimeString("fr-FR", { timeZone: "Europe/Paris" });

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
  id: 1, gateway_id: "P2", alert_type: "HIGH_TEMPERATURE", value: 41.2,
  threshold: 35, message: "High temperature detected", created_at: new Date().toISOString(),
}];

const toPoint = m => ({
  t: heure(m.timestamp),
  sol: m.soil_humidity,
  temperature: m.temperature,
  air: m.air_humidity,
});

const tempLevel = v => (v == null ? "" : v > TEMP_MAX ? "bad" : v > TEMP_MAX - 3 ? "warn" : "ok");
const solLevel = v => (v == null ? "" : v < SOL_MIN ? "bad" : v < SOL_MIN + 5 ? "warn" : "ok");
const worst = (...l) => (l.includes("bad") ? "bad" : l.includes("warn") ? "warn" : "ok");
const LABEL = { ok: "Normal", warn: "Vigilance", bad: "Alerte" };

export default function App() {
  const [latest, setLatest] = useState({});
  const [history, setHistory] = useState([]);
  const [alertes, setAlertes] = useState([]);
  const [total, setTotal] = useState(0);
  const [sel, setSel] = useState("P1");
  const [live, setLive] = useState(false);
  const [tab, setTab] = useState("overview");

  useEffect(() => {
    const load = async () => {
      try {
        const l = {};
        for (const p of PARCELLES) l[p.id] = await get(`/api/gateways/${p.id}/latest`);
        const h = await get(`/api/gateways/${sel}/history`);
        const a = await get("/api/alerts");
        setLatest(l);
        setHistory([...h.measurements].reverse().slice(-30).map(toPoint));
        setAlertes(a.alerts);
        setTotal(a.count ?? a.alerts.length);
        setLive(true);
      } catch {
        const l = {};
        for (const p of PARCELLES) l[p.id] = mockLatest(p.id);
        setLatest(l);
        setHistory(mockHistory());
        setAlertes(mockAlertes());
        setTotal(1);
        setLive(false);
      }
    };
    load();
    const t = setInterval(load, 3000);
    return () => clearInterval(t);
  }, [sel]);

  const AlertList = ({ items }) => (
    <>
      {items.map(a => (
        <div key={a.id} className={`alert-row ${a.alert_type === "LOW_SOIL_HUMIDITY" ? "humid" : ""}`}>
          <span>
            <b>Parcelle {a.parcel_id || a.gateway_id}</b> – {a.alert_type === "HIGH_TEMPERATURE" ? "Température élevée" : "Humidité du sol faible"} :{" "}
            {a.value} {a.alert_type === "HIGH_TEMPERATURE" ? "°C" : "%"} (seuil {a.threshold})
          </span>
          <small>{heure(a.created_at)}</small>
        </div>
      ))}
    </>
  );

  return (
    <div className="app">
      <header>
        <h1>🌱 Supervision IoT agricole</h1>
        <span className="status" style={{ color: live ? "var(--ok)" : "var(--warn)" }}>
          {live ? "● Données réelles (API)" : "● Données simulées (API indisponible)"}
        </span>
      </header>

      <nav className="tabs">
        <button className={`tab ${tab === "overview" ? "active" : ""}`} onClick={() => setTab("overview")}>Vue d'ensemble</button>
        <button className={`tab ${tab === "alerts" ? "active" : ""}`} onClick={() => setTab("alerts")}>
          Alertes<span className="badge">{total}</span>
        </button>
        <button className={`tab ${tab === "supervision" ? "active" : ""}`} onClick={() => setTab("supervision")}>Supervision</button>
      </nav>

      {tab === "overview" && (
        <>
          <div className="grid">
            {PARCELLES.map(p => {
              const s = latest[p.id]?.sensors;
              const tl = tempLevel(s?.temperature);
              const sl = solLevel(s?.soil_humidity);
              const lvl = worst(tl, sl);
              return (
                <div key={p.id} className={`card ${sel === p.id ? "selected" : ""}`}>
                  <h3>{p.nom} <span className={`pill ${lvl}`}>{LABEL[lvl]}</span></h3>
                  <div className="metric"><span>🌡️ Température</span><b className={tl}>{s?.temperature ?? "–"} °C</b></div>
                  <div className="metric"><span>🌱 Humidité du sol</span><b className={sl}>{s?.soil_humidity ?? "–"} %</b></div>
                  <div className="metric"><span>💨 Humidité de l'air</span><b>{s?.air_humidity ?? "–"} %</b></div>
                  <button className="btn" onClick={() => setSel(p.id)}>Voir l'historique</button>
                </div>
              );
            })}
          </div>

          <div className="card section">
            <h2>Historique – parcelle {sel}</h2>
            <ResponsiveContainer width="100%" height={320}>
              <LineChart data={history}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="t" minTickGap={30} />
                <YAxis yAxisId="left" unit=" °C" />
                <YAxis yAxisId="right" orientation="right" unit=" %" domain={[0, 100]} />
                <Tooltip />
                <Legend />
                <Line yAxisId="left" name="Température (°C)" dataKey="temperature" stroke="#e53935" dot={false} />
                <Line yAxisId="right" name="Humidité du sol (%)" dataKey="sol" stroke="#2e7d32" dot={false} />
                <Line yAxisId="right" name="Humidité de l'air (%)" dataKey="air" stroke="#1e88e5" dot={false} />
              </LineChart>
            </ResponsiveContainer>
          </div>

          <div className="section">
            <h2>🚨 Dernières alertes</h2>
            <AlertList items={alertes.slice(0, 5)} />
          </div>
        </>
      )}

      {tab === "alerts" && (
        <div className="section">
          <h2>🚨 Alertes ({total} dans l'historique récent)</h2>
          <AlertList items={alertes.slice(0, 30)} />
        </div>
      )}

      {tab === "supervision" && (
        <div className="card section">
          <h2>Supervision de l'infrastructure</h2>
          <p>Débit de messages RabbitMQ et état des services (Prometheus + Grafana).</p>
          <p><a className="link" href={GRAFANA} target="_blank" rel="noreferrer">Ouvrir le dashboard Grafana ↗</a></p>
          <p>Seuils d'alerte : température &gt; {TEMP_MAX} °C, humidité du sol &lt; {SOL_MIN} %.</p>
        </div>
      )}
    </div>
  );
}