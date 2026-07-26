import React from 'react';
import { ResponsiveContainer, BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, LineChart, Line, Cell } from 'recharts';
import {
  LayoutDashboard, History, Settings, LogOut, Search, Bell, ChevronRight,
  Mail, ShieldAlert, ShieldCheck, Gauge, Sparkles, 
} from 'lucide-react';

// ---- Config ----------------------------------------------------------
const API_URL = 'http://127.0.0.1:5000/predict'; // point this at your Flask backend

const SAMPLE_EMAILS = [
  { label: 'Phishing', text: "URGENT: Your account has been compromised! Click here immediately to verify your identity and claim your $1000 reward. Limited time offer - act NOW before your account is suspended! Free prize winner selected!" },
  { label: 'Newsletter', text: "Hi Sarah, thanks for subscribing to our monthly newsletter. This month we're covering the latest trends in sustainable gardening, recipe ideas for the season, and an interview with local artist Maria Chen. Unsubscribe anytime." },
  { label: 'Invoice Scam', text: "Dear Customer, Congratulations! You have been selected as our lucky winner. Send us your bank details to claim your FREE prize money of $50,000 dollars. No credit card needed. 100% guaranteed cash prize!!!" },
  { label: 'Work Email', text: "Hi team, just a reminder that our quarterly review meeting is scheduled for Thursday at 2pm in Conference Room B. Please bring your project updates and any blockers you'd like to discuss. Let me know if you have conflicts." },
];

function detectSpamSignals(email) {
  const signals = [];
  if (/urgent|immediately|act now|limited time/i.test(email)) signals.push({ label: 'Urgency Language', type: 'danger' });
  if (/click here|click now|click below/i.test(email)) signals.push({ label: 'Suspicious Links', type: 'danger' });
  if (/free|prize|winner|won|reward|cash|guaranteed/i.test(email)) signals.push({ label: 'Prize / Reward Bait', type: 'danger' });
  if (/\$[\d,]+|dollars?|bank details|credit card/i.test(email)) signals.push({ label: 'Financial Hook', type: 'danger' });
  if (/!!+|\?\?+/i.test(email)) signals.push({ label: 'Excessive Punctuation', type: 'warn' });
  if (/\b[A-Z]{4,}\b/.test(email)) signals.push({ label: 'Excessive Caps', type: 'warn' });
  if (/dear (team|sir|madam|customer)/i.test(email)) signals.push({ label: 'Generic Salutation', type: 'warn' });
  if (email.length < 300) signals.push({ label: 'Short Message', type: 'warn' });
  if (/unsubscribe|opt.?out/i.test(email)) signals.push({ label: 'Unsubscribe Option', type: 'safe' });
  if (/hi [a-z]+,|hello [a-z]+,/i.test(email)) signals.push({ label: 'Personalized Greeting', type: 'safe' });
  return signals;
}

function getRuleReasons(email, isSpam) {
  const reasons = [];
  if (isSpam) {
    if (/urgent|immediately|act now/i.test(email)) reasons.push('Uses high-pressure urgency tactics');
    if (/free|prize|winner|reward/i.test(email)) reasons.push('Promises unrealistic free rewards');
    if (/click here/i.test(email)) reasons.push('Contains suspicious call-to-action links');
    if (/\$[\d,]+|bank details/i.test(email)) reasons.push('Requests financial information');
    if (/!!+/.test(email)) reasons.push('Excessive exclamation marks detected');
    if (/\b[A-Z]{4,}\b/.test(email)) reasons.push('Unusual amount of capitalized words');
    if (reasons.length === 0) reasons.push('Pattern matches known spam signatures');
  } else {
    if (/unsubscribe/i.test(email)) reasons.push('Contains a legitimate unsubscribe option');
    if (/hi [a-z]+,/i.test(email)) reasons.push('Uses a personalized greeting');
    if (!/click here|act now|urgent/i.test(email)) reasons.push('No high-pressure language detected');
    if (!/free prize|winner|reward/i.test(email)) reasons.push('No unrealistic reward claims');
    if (reasons.length === 0) reasons.push('No spam indicators detected');
  }
  return reasons;
}

// ---- Palette (Material-Dashboard inspired) -------------------------------
const C = {
  bg: '#F0F2F7',
  ink: '#1A1F37',
  inkSoft: '#67748E',
  inkFaint: '#A9B4C6',
  card: '#FFFFFF',
  border: 'rgba(20,20,50,0.07)',
  sidebarFrom: '#1A1F37',
  sidebarTo: '#131729',
  blue: '#1E88E5', blueTo: '#42A5F5',
  green: '#43A047', greenTo: '#66BB6A',
  dark: '#20233B', darkTo: '#2C3050',
  pink: '#EC407A', pinkTo: '#F06292',
  black: '#151826',
  red: '#E53935', redTo: '#EF5350',
  gridLine: 'rgba(20,20,50,0.06)',
};

// ---- Small pieces ---------------------------------------------------------
function NavItem({ icon: Icon, label, active, onClick, disabled }) {
  const [hover, setHover] = React.useState(false);
  return (
    <button
      onClick={onClick}
      disabled={disabled}
      onMouseEnter={() => setHover(true)}
      onMouseLeave={() => setHover(false)}
      style={{
        width: '100%', display: 'flex', alignItems: 'center', gap: 12, padding: '11px 14px', borderRadius: 10,
        border: 'none', cursor: disabled ? 'default' : 'pointer', marginBottom: 4, textAlign: 'left',
        background: active ? 'linear-gradient(135deg,#1E88E5,#42A5F5)' : hover && !disabled ? 'rgba(255,255,255,0.06)' : 'transparent',
        color: active ? '#fff' : disabled ? 'rgba(255,255,255,0.28)' : 'rgba(255,255,255,0.75)',
        boxShadow: active ? '0 8px 20px rgba(30,136,229,0.35)' : 'none', transition: 'all 0.15s',
      }}
    >
      <Icon size={17} strokeWidth={2.1} />
      <span style={{ fontSize: 13.5, fontWeight: 600 }}>{label}</span>
    </button>
  );
}

function StatCard({ icon: Icon, iconBg, label, value, delta, deltaLabel }) {
  return (
    <div style={{
      background: C.card, borderRadius: 16, boxShadow: '0 6px 24px rgba(20,20,60,0.06)', padding: '20px 20px 18px',
      display: 'flex', flexDirection: 'column', gap: 4, position: 'relative',
    }}>
      <div style={{
        position: 'absolute', top: -18, left: 18, width: 54, height: 54, borderRadius: 14, background: iconBg,
        display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: '0 8px 18px rgba(20,20,60,0.22)',
      }}>
        <Icon size={22} color="#fff" strokeWidth={2} />
      </div>
      <div style={{ textAlign: 'right', color: C.inkSoft, fontSize: 12.5, fontWeight: 600 }}>{label}</div>
      <div style={{ textAlign: 'right', color: C.ink, fontSize: 26, fontWeight: 800, fontFamily: "'Poppins', sans-serif" }}>{value}</div>
      <div style={{ borderTop: `1px solid ${C.border}`, marginTop: 8, paddingTop: 8, fontSize: 12 }}>
        {delta != null ? <><span style={{ color: C.green, fontWeight: 700 }}>{delta}</span> <span style={{ color: C.inkFaint }}>{deltaLabel}</span></> : <span style={{ color: C.inkFaint }}>{deltaLabel}</span>}
      </div>
    </div>
  );
}

function ChartCard({ gradient, title, subtitle, children }) {
  return (
    <div style={{ background: C.card, borderRadius: 18, boxShadow: '0 6px 24px rgba(20,20,60,0.06)', padding: 16 }}>
      <div style={{ background: gradient, borderRadius: 14, padding: '14px 10px 4px', minHeight: 150 }}>
        {children}
      </div>
      <div style={{ padding: '14px 6px 4px' }}>
        <div style={{ fontSize: 15, fontWeight: 700, color: C.ink }}>{title}</div>
        <div style={{ fontSize: 12.5, color: C.inkFaint, marginTop: 3 }}>{subtitle}</div>
      </div>
    </div>
  );
}

// ---- Main app ---------------------------------------------------------
export default function App() {
  const [email, setEmail] = React.useState('');
  const [result, setResult] = React.useState(null);
  const [loading, setLoading] = React.useState(false);
  const [toast, setToast] = React.useState(null);
  const [history, setHistory] = React.useState([]);
  const resultRef = React.useRef(null);

  const wordCount = React.useMemo(() => (email.trim() ? email.trim().split(/\s+/).length : 0), [email]);
  const signals = React.useMemo(() => (email.trim() ? detectSpamSignals(email) : []), [email]);

  const signalCounts = React.useMemo(() => {
    const c = { danger: 0, warn: 0, safe: 0 };
    signals.forEach(s => { c[s.type] += 1; });
    return [
      { name: 'Risk', value: c.danger, fill: '#fff' },
      { name: 'Caution', value: c.warn, fill: 'rgba(255,255,255,0.75)' },
      { name: 'Trust', value: c.safe, fill: 'rgba(255,255,255,0.5)' },
    ];
  }, [signals]);

  const spamCount = history.filter(h => h.label === 'Spam').length;
  const safeCount = history.filter(h => h.label === 'Safe').length;
  const safeRate = history.length ? Math.round((safeCount / history.length) * 100) : 0;

  const showToast = (message, type = 'error') => {
    setToast({ message, type });
    setTimeout(() => setToast(null), 4000);
  };

  const classify = async () => {
    if (!email.trim()) return showToast('Please enter an email to classify.', 'error');
    if (email.trim().length < 10) return showToast('Email is too short for accurate analysis.', 'warn');
    setLoading(true);
    setResult(null);
    try {
      const res = await fetch(API_URL, {
        method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ email }),
      });
      const data = await res.json();
      setResult(data);
      const isSpamRes = data.prediction === 'Spam' || data.prediction === 'spam';
      setHistory(h => [...h.slice(-9), { id: h.length + 1, label: isSpamRes ? 'Spam' : 'Safe' }]);
      setTimeout(() => resultRef.current && resultRef.current.scrollIntoView({ behavior: 'smooth', block: 'start' }), 100);
    } catch (err) {
      showToast('Could not reach the classifier backend. Confirm it is running at ' + API_URL, 'error');
    } finally {
      setLoading(false);
    }
  };

  const isSpam = result && (result.prediction === 'Spam' || result.prediction === 'spam');
  const reasons = result ? getRuleReasons(result.email || email, isSpam) : [];
  const verdictColor = isSpam ? C.red : C.green;
  const verdictGradient = isSpam ? `linear-gradient(135deg, ${C.red}, ${C.redTo})` : `linear-gradient(135deg, ${C.green}, ${C.greenTo})`;

  const trendData = history.map(h => ({ id: h.id, val: h.label === 'Spam' ? 1 : 0 }));

  return (
    <div style={{ minHeight: '100vh', background: C.bg, fontFamily: "'Inter', sans-serif", display: 'flex' }}>
      <style>{`
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Poppins:wght@600;700;800&display=swap');
        * { box-sizing: border-box; }
        textarea:focus { outline: none; }
        button { font-family: inherit; }
        @keyframes fadeUp { 0%{opacity:0; transform:translateY(14px)} 100%{opacity:1; transform:translateY(0)} }
        @keyframes spin { to{transform:rotate(360deg)} }
        ::-webkit-scrollbar { width: 6px; }
        ::-webkit-scrollbar-thumb { background: rgba(20,20,60,0.15); border-radius: 3px; }
        .sidebar-scroll::-webkit-scrollbar-thumb { background: rgba(255,255,255,0.15); }

        .side { width: 260px; flex-shrink: 0; background: linear-gradient(180deg, ${C.sidebarFrom}, ${C.sidebarTo}); padding: 20px 16px; position: sticky; top: 0; height: 100vh; overflow-y: auto; }
        .main { flex: 1; min-width: 0; padding: 26px 30px 60px; }
        .stat-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 20px; margin-top: 24px; }
        .chart-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 20px; margin-top: 20px; }

        @media (max-width: 900px) {
          body { }
          .side { position: static; width: 100%; height: auto; }
          div[data-shell] { flex-direction: column; }
          .main { padding: 20px 16px 50px; }
        }
      `}</style>

      <div data-shell style={{ display: 'flex', width: '100%' }}>

        {/* ===== Sidebar ===== */}
        <aside className="side sidebar-scroll">
          <div style={{ display: 'flex', alignItems: 'center', gap: 10, padding: '4px 8px 22px', borderBottom: '1px solid rgba(255,255,255,0.08)', marginBottom: 18 }}>
            <div style={{ width: 34, height: 34, borderRadius: 10, background: 'linear-gradient(135deg,#1E88E5,#42A5F5)', display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0, overflow: 'hidden' }}>
              <img src="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTr02OL9oVzCK12ZeoNXh3T8vv0fW69EJz7OC8ETWtjkA&s=10" alt="logo" style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
            </div>
            <div>
              <div style={{ color: '#fff', fontWeight: 800, fontSize: 14.5, fontFamily: "'Poppins', sans-serif" }}>Spam Console</div>
              <div style={{ color: 'rgba(255,255,255,0.4)', fontSize: 10.5, fontWeight: 600, letterSpacing: 1 }}>MAIL SECURITY</div>
            </div>
          </div>

          <div style={{ color: 'rgba(255,255,255,0.35)', fontSize: 10.5, fontWeight: 700, letterSpacing: 1.5, padding: '0 10px', marginBottom: 8 }}>MAIN</div>
          <NavItem icon={LayoutDashboard} label="Dashboard" active />
          <NavItem icon={History} label="Scan History" disabled />
          <NavItem icon={Settings} label="Settings" disabled />

          <div style={{ color: 'rgba(255,255,255,0.35)', fontSize: 10.5, fontWeight: 700, letterSpacing: 1.5, padding: '18px 10px 8px' }}>SAMPLES</div>
          {SAMPLE_EMAILS.map((s, i) => (
            <NavItem key={i} icon={Mail} label={s.label} onClick={() => { setEmail(s.text); setResult(null); }} />
          ))}

          <div style={{ marginTop: 24, padding: 16, borderRadius: 14, background: 'rgba(255,255,255,0.06)', border: '1px solid rgba(255,255,255,0.08)' }}>
            <Sparkles size={18} color="#42A5F5" />
            <div style={{ color: '#fff', fontSize: 12.5, fontWeight: 700, marginTop: 8 }}>Session snapshot</div>
            <div style={{ color: 'rgba(255,255,255,0.55)', fontSize: 11.5, marginTop: 4, lineHeight: 1.5 }}>{history.length} scans · {safeRate}% marked safe</div>
          </div>

          <div style={{ marginTop: 18 }}>
            <NavItem icon={LogOut} label="Sign out" disabled />
          </div>

          <div style={{ marginTop: 20, paddingTop: 16, borderTop: '1px solid rgba(255,255,255,0.08)', display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10 }}>
            <a
              href="https://github.com/MHAMZA293" target="_blank" rel="noopener noreferrer"
              style={{
                width: 34, height: 34, borderRadius: 10, background: 'rgba(255,255,255,0.06)', border: '1px solid rgba(255,255,255,0.1)',
                display: 'flex', alignItems: 'center', justifyContent: 'center', color: '#fff', transition: 'background 0.15s',
              }}
              onMouseEnter={e => e.currentTarget.style.background = 'rgba(255,255,255,0.14)'}
              onMouseLeave={e => e.currentTarget.style.background = 'rgba(255,255,255,0.06)'}
            >
            
            </a>
           
            <div style={{ color: 'rgba(255,255,255,0.35)', fontSize: 11, fontWeight: 600 }}>
              Developed by{' '}
              <a href="https://github.com/MHAMZA293" target="_blank" rel="noopener noreferrer" style={{ color: '#42A5F5', textDecoration: 'none', fontWeight: 700 }}>
                Hamza
              </a>
            </div>
          </div>
        </aside>

        {/* ===== Main ===== */}
        <main className="main">

          {/* Top bar */}
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', flexWrap: 'wrap', gap: 14, marginBottom: 6 }}>
            <div>
              <div style={{ display: 'flex', alignItems: 'center', gap: 4, color: C.inkFaint, fontSize: 12, fontWeight: 600 }}>
                <span>Console</span><ChevronRight size={13} /><span style={{ color: C.inkSoft }}>Dashboard</span>
              </div>
              <div style={{ fontSize: 22, fontWeight: 800, color: C.ink, fontFamily: "'Poppins', sans-serif", marginTop: 2 }}>Dashboard</div>
            </div>
            <div style={{ display: 'flex', alignItems: 'center', gap: 14 }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: 8, background: '#fff', borderRadius: 10, padding: '9px 14px', boxShadow: '0 4px 14px rgba(20,20,60,0.05)', border: `1px solid ${C.border}` }}>
                <Search size={15} color={C.inkFaint} />
                <span style={{ fontSize: 12.5, color: C.inkFaint }}>Search here</span>
              </div>
              <div style={{ width: 38, height: 38, borderRadius: 10, background: '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: '0 4px 14px rgba(20,20,60,0.05)', border: `1px solid ${C.border}` }}>
                <Bell size={16} color={C.inkSoft} />
              </div>
            </div>
          </div>

          {/* Stat cards */}
          <div className="stat-grid">
            <StatCard icon={Mail} iconBg={C.black} label="Emails Scanned" value={history.length} deltaLabel="this session" />
            <StatCard icon={ShieldAlert} iconBg={C.blue} label="Flagged Spam" value={spamCount} deltaLabel="of total scans" />
            <StatCard icon={ShieldCheck} iconBg={C.green} label="Marked Safe" value={safeCount} deltaLabel="of total scans" />
            <StatCard icon={Gauge} iconBg={C.pink} label="Safe Rate" value={`${safeRate}%`} deltaLabel="this session" />
          </div>

          {/* Input panel */}
          <div style={{ background: C.card, borderRadius: 18, boxShadow: '0 6px 24px rgba(20,20,60,0.06)', marginTop: 26, overflow: 'hidden' }}>
            <div style={{ padding: '16px 22px', borderBottom: `1px solid ${C.border}`, display: 'flex', alignItems: 'center', justifyContent: 'space-between', flexWrap: 'wrap', gap: 8 }}>
              <div style={{ fontWeight: 700, color: C.ink, fontSize: 15 }}>Scan an email</div>
              <div style={{ fontSize: 12, color: C.inkFaint }}>{wordCount} words</div>
            </div>
            <textarea
              value={email}
              onChange={e => { setEmail(e.target.value); setResult(null); }}
              placeholder="Paste the email content here..."
              style={{ width: '100%', minHeight: 140, padding: 22, border: 'none', resize: 'vertical', color: C.ink, fontSize: 14.5, lineHeight: 1.7, background: 'transparent' }}
            />
            {signals.length > 0 && (
              <div style={{ padding: '0 22px 16px', display: 'flex', gap: 7, flexWrap: 'wrap' }}>
                {signals.map((s, i) => {
                  const c = s.type === 'danger' ? C.red : s.type === 'warn' ? '#F5A623' : C.green;
                  return <span key={i} style={{ padding: '3px 11px', borderRadius: 100, fontSize: 11, fontWeight: 700, color: c, background: `${c}14`, border: `1px solid ${c}33` }}>{s.label}</span>;
                })}
              </div>
            )}
            <div style={{ padding: '16px 22px', borderTop: `1px solid ${C.border}` }}>
              <button onClick={classify} disabled={loading} style={{
                padding: '13px 30px', borderRadius: 10, border: 'none', cursor: loading ? 'not-allowed' : 'pointer',
                background: loading ? C.inkFaint : 'linear-gradient(135deg,#1E88E5,#42A5F5)', color: '#fff', fontSize: 13.5, fontWeight: 700,
                display: 'inline-flex', alignItems: 'center', gap: 9, boxShadow: loading ? 'none' : '0 10px 24px rgba(30,136,229,0.35)',
              }}>
                {loading ? <><span style={{ width: 15, height: 15, border: '2.5px solid rgba(255,255,255,0.4)', borderTop: '2.5px solid #fff', borderRadius: '50%', display: 'inline-block', animation: 'spin 0.7s linear infinite' }} /> Scanning…</> : 'Run Scan'}
              </button>
            </div>
          </div>

          {toast && (
            <div style={{ marginTop: 16, padding: '12px 16px', borderRadius: 10, background: toast.type === 'error' ? '#FDECEA' : '#FFF6E5', border: `1px solid ${toast.type === 'error' ? '#F5C2C0' : '#F5DFA3'}`, color: toast.type === 'error' ? '#B3261E' : '#8A6116', fontSize: 13, fontWeight: 600, animation: 'fadeUp 0.25s ease' }}>
              {toast.message}
            </div>
          )}

          {/* Results */}
          {result && (
            <div ref={resultRef} style={{ animation: 'fadeUp 0.4s ease' }}>

              {/* Verdict card */}
              <div style={{ marginTop: 26, borderRadius: 18, overflow: 'hidden', boxShadow: `0 16px 40px ${verdictColor}33` }}>
                <div style={{ background: verdictGradient, padding: '26px 26px 22px', display: 'flex', alignItems: 'center', gap: 16, flexWrap: 'wrap' }}>
                  <div style={{ width: 54, height: 54, borderRadius: 14, background: 'rgba(255,255,255,0.18)', display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0 }}>
                    {isSpam ? <ShieldAlert size={26} color="#fff" /> : <ShieldCheck size={26} color="#fff" />}
                  </div>
                  <div>
                    <div style={{ color: 'rgba(255,255,255,0.75)', fontSize: 11.5, fontWeight: 700, letterSpacing: 2, textTransform: 'uppercase' }}>Verdict</div>
                    <div style={{ color: '#fff', fontSize: 30, fontWeight: 800, fontFamily: "'Poppins', sans-serif" }}>{isSpam ? 'Likely spam' : 'Looks safe'}</div>
                  </div>
                </div>
                <div style={{ background: C.card, padding: '18px 26px' }}>
                  <div style={{ fontSize: 13, fontWeight: 700, color: C.ink, marginBottom: 4 }}>What we found</div>
                  <div style={{ fontSize: 12.5, color: C.inkFaint }}>{reasons[0]}</div>
                </div>
              </div>

              {/* Chart cards */}
              <div className="chart-grid">
                <ChartCard gradient={`linear-gradient(135deg, ${C.blue}, ${C.blueTo})`} title="Signal Breakdown" subtitle="Risk, caution and trust markers found in this email">
                  <ResponsiveContainer width="100%" height={140}>
                    <BarChart data={signalCounts} margin={{ top: 4, right: 4, left: -24, bottom: 0 }}>
                      <CartesianGrid stroke="rgba(255,255,255,0.15)" vertical={false} />
                      <XAxis dataKey="name" tick={{ fill: 'rgba(255,255,255,0.85)', fontSize: 11 }} axisLine={false} tickLine={false} />
                      <YAxis allowDecimals={false} tick={{ fill: 'rgba(255,255,255,0.6)', fontSize: 10 }} axisLine={false} tickLine={false} />
                      <Tooltip contentStyle={{ background: '#132039', border: 'none', borderRadius: 8, fontSize: 12 }} labelStyle={{ color: '#fff' }} cursor={{ fill: 'rgba(255,255,255,0.08)' }} />
                      <Bar dataKey="value" radius={[6, 6, 0, 0]}>
                        {signalCounts.map((entry, i) => <Cell key={i} fill={entry.fill} />)}
                      </Bar>
                    </BarChart>
                  </ResponsiveContainer>
                </ChartCard>

                <ChartCard gradient={`linear-gradient(135deg, ${C.dark}, ${C.darkTo})`} title="Session Trend" subtitle="Spam (1) vs safe (0) across this session's scans">
                  {trendData.length > 1 ? (
                    <ResponsiveContainer width="100%" height={140}>
                      <LineChart data={trendData} margin={{ top: 4, right: 8, left: -24, bottom: 0 }}>
                        <CartesianGrid stroke="rgba(255,255,255,0.12)" vertical={false} />
                        <XAxis dataKey="id" tick={{ fill: 'rgba(255,255,255,0.6)', fontSize: 10 }} axisLine={false} tickLine={false} />
                        <YAxis domain={[0, 1]} ticks={[0, 1]} tick={{ fill: 'rgba(255,255,255,0.6)', fontSize: 10 }} axisLine={false} tickLine={false} />
                        <Tooltip contentStyle={{ background: '#132039', border: 'none', borderRadius: 8, fontSize: 12 }}
                          formatter={v => [v === 1 ? 'Spam' : 'Safe', 'Verdict']} labelFormatter={l => `Scan #${l}`} />
                        <Line type="stepAfter" dataKey="val" stroke="#42A5F5" strokeWidth={2.5} dot={{ r: 3, fill: '#42A5F5' }} />
                      </LineChart>
                    </ResponsiveContainer>
                  ) : (
                    <div style={{ height: 140, display: 'flex', alignItems: 'center', justifyContent: 'center', color: 'rgba(255,255,255,0.5)', fontSize: 12.5, textAlign: 'center', padding: 12 }}>
                      Run a few more scans to see a trend here
                    </div>
                  )}
                </ChartCard>

                <ChartCard gradient={`linear-gradient(135deg, ${C.pink}, ${C.pinkTo})`} title="Why this verdict" subtitle="Top reasons behind the classification">
                  <div style={{ padding: '4px 6px 10px', display: 'flex', flexDirection: 'column', gap: 8 }}>
                    {reasons.slice(0, 4).map((r, i) => (
                      <div key={i} style={{ display: 'flex', gap: 8, alignItems: 'flex-start' }}>
                        <div style={{ width: 6, height: 6, borderRadius: '50%', background: '#fff', marginTop: 6, flexShrink: 0, opacity: 0.85 }} />
                        <span style={{ fontSize: 12.5, color: 'rgba(255,255,255,0.92)', lineHeight: 1.5 }}>{r}</span>
                      </div>
                    ))}
                  </div>
                </ChartCard>
              </div>

              {/* Email preview */}
              <div style={{ marginTop: 20, background: C.card, borderRadius: 16, boxShadow: '0 6px 24px rgba(20,20,60,0.06)', padding: 22 }}>
                <div style={{ fontSize: 13.5, fontWeight: 700, color: C.ink, marginBottom: 12 }}>Email preview</div>
                <div style={{ background: C.bg, borderRadius: 10, padding: 14, color: C.inkSoft, fontSize: 13, lineHeight: 1.6, maxHeight: 170, overflow: 'auto', whiteSpace: 'pre-wrap', wordBreak: 'break-word' }}>
                  {(result.email || email).substring(0, 400)}{(result.email || email).length > 400 ? '…' : ''}
                </div>
              </div>
            </div>
          )}
        </main>
      </div>
    </div>
  );
}