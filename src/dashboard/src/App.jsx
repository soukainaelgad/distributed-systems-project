import { useEffect, useState } from "react";
import { LineChart, Line, XAxis, YAxis, Tooltip, CartesianGrid, Legend, ResponsiveContainer } from "recharts";

const API = import.meta.env.VITE_API_URL || "http://localhost:8000";

async function get(path, fallback) {
  try {
    const r = await fetch(API + path);
    if (!r.ok) throw new Error();
    return await r.json();
  } catch { return fallback(); }
}

const rnd = (a, b) => +(a + Math.random() * (b - a)).toFixed(1);
const mockParcelles = () => [1, 2, 3].map(i => ({ id: i, nom: `Parcelle ${i}`, culture: ["Blé", "Tomate", "Maïs"][i - 1] }));
const mockLatest = id => ({ parcelle_id: id, sol: rnd(20, 60), temperature: rnd(15, 38), air: rnd(30, 80), ts: new Date().toISOString() });
const mockHistory = () => Array.from({ length: 20 }, (_, i) => ({ t: `${i}`, sol: rnd(20, 60), temperature: rnd(15, 38), air: rnd(30, 80) }));
const mockAlertes = () => [{ id: 1, parcelle_id: 2, type: "temperature", valeur: 41.2, seuil: 38, ts: new Date().toISOString() }];

export default function App() {
  const [parcelles, setParcelles] = useState([]);
  const [latest, setLatest] = useState({});
  const [history, setHistory] = useState([]);
  const [alertes, setAlertes] = useState([]);
  const [sel, setSel] = useState(1);

  useEffect(() => { get("/parcelles", mockParcelles).then(setParcelles); }, []);

  useEffect(() => {
    const load = async () => {
      const l = {};
      for (const p of parcelles) l[p.id] = await get(`/parcelles/${p.id}/latest`, () => mockLatest(p.id));
      setLatest(l);
      setAlertes(await get("/alertes", mockAlertes));
      setHistory(await get(`/parcelles/${sel}/mesures`, mockHistory));
    };
    load();
    const t = setInterval(load, 3000);
    return () => clearInterval(t);
  }, [parcelles, sel]);

  return (
    <div style={{ fontFamily: "sans-serif", padding: 20, maxWidth: 1100, margin: "auto" }}>
      <h1>🌱 Supervision IoT agricole</h1>

      <h2>Parcelles (valeurs en direct)</h2>
      <table border="1" cellPadding="8" style={{ borderCollapse: "collapse", width: "100%" }}>
        <thead><tr><th>Parcelle</th><th>Culture</th><th>Sol %</th><th>Temp °C</th><th>Air %</th><th></th></tr></thead>
        <tbody>
          {parcelles.map(p => (
            <tr key={p.id} style={{ background: sel === p.id ? "#e8f5e9" : "" }}>
              <td>{p.nom}</td><td>{p.culture}</td>
              <td>{latest[p.id]?.sol}</td><td>{latest[p.id]?.temperature}</td><td>{latest[p.id]?.air}</td>
              <td><button onClick={() => setSel(p.id)}>Historique</button></td>
            </tr>
          ))}
        </tbody>
      </table>

      <h2>Historique – parcelle {sel}</h2>
      <ResponsiveContainer width="100%" height={300}>
        <LineChart data={history}>
          <CartesianGrid strokeDasharray="3 3" /><XAxis dataKey="t" /><YAxis /><Tooltip /><Legend />
          <Line dataKey="sol" stroke="#2e7d32" /><Line dataKey="temperature" stroke="#e53935" /><Line dataKey="air" stroke="#1e88e5" />
        </LineChart>
      </ResponsiveContainer>

      <h2>🚨 Alertes</h2>
      <ul>
        {alertes.map(a => (
          <li key={a.id} style={{ color: "#c62828" }}>
            Parcelle {a.parcelle_id} – {a.type} = {a.valeur} (seuil {a.seuil}) – {new Date(a.ts).toLocaleTimeString()}
          </li>
        ))}
      </ul>
    </div>
  );
}