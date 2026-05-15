const { useState } = React;

// ── Tokens ────────────────────────────────────────────────────────────────────
const C = {
  navy950: '#060D20',
  navy900: '#091535',
  navy:    '#0D1C4A',
  navy700: '#162966',
  navy600: '#1E3680',
  navy500: '#2D4D9E',
  navy400: '#4F6BB5',
  navy300: '#7A93C9',
  navy200: '#B0BDE0',
  navy100: '#D5DCEF',
  navy50:  '#EDF0F8',
  teal:    '#00D4BC',
  tealDk:  '#003730',
  tealLt:  '#CCFAF6',
  tealMid: '#00B5A0',
  white:   '#FFFFFF',
  subtle:  '#F4F6FB',
};

const F = {
  display: "'Figtree', 'Inter', sans-serif",
  body:    "'Inter', 'Helvetica', sans-serif",
};

// ── Shared helpers ────────────────────────────────────────────────────────────
function SlideLabel({ left, right, dark = false }) {
  const c = dark ? 'rgba(255,255,255,0.40)' : C.navy300;
  return (
    <div style={{
      display: 'flex', justifyContent: 'space-between',
      padding: '14px 48px',
      borderBottom: `1px solid ${dark ? 'rgba(255,255,255,0.07)' : 'rgba(13,28,74,0.07)'}`,
    }}>
      <span style={{ fontFamily: F.body, fontSize: 11, fontWeight: 600, color: c, letterSpacing: '0.05em', textTransform: 'uppercase' }}>{left}</span>
      <span style={{ fontFamily: F.body, fontSize: 11, fontWeight: 600, color: c, letterSpacing: '0.05em', textTransform: 'uppercase' }}>{right}</span>
    </div>
  );
}

function SlideNav({ dark = false }) {
  const logo = dark ? '#FFFFFF' : C.navy;
  const links = dark ? 'rgba(255,255,255,0.50)' : 'rgba(13,28,74,0.45)';
  return (
    <div style={{
      display: 'flex', justifyContent: 'space-between', alignItems: 'center',
      padding: '18px 48px',
    }}>
      <span style={{ fontFamily: F.display, fontWeight: 900, fontSize: 15, color: logo, letterSpacing: '-0.02em', fontFeatureSettings: '"calt" 1' }}>Wowzi</span>
      <div style={{ display: 'flex', gap: 28, fontFamily: F.body, fontSize: 12, fontWeight: 600, color: links, letterSpacing: '0.02em' }}>
        <span>Home</span><span>About</span><span>Contact</span><span>2026</span>
      </div>
    </div>
  );
}

function Pill({ label, teal = false }) {
  return (
    <span style={{
      display: 'inline-block',
      background: teal ? C.teal : C.navy,
      color: teal ? C.tealDk : '#fff',
      fontFamily: F.body, fontSize: 12, fontWeight: 700,
      padding: '4px 12px', borderRadius: 9999,
      letterSpacing: '0.01em',
    }}>{label}</span>
  );
}

function Btn({ label, variant = 'solid', dark = false }) {
  const styles = {
    solid:  { bg: C.navy,   color: '#fff',    border: 'none' },
    teal:   { bg: C.teal,   color: C.tealDk,  border: 'none' },
    ghost:  { bg: 'transparent', color: C.navy, border: `1.5px solid ${C.navy}` },
    ghostDk:{ bg: 'transparent', color: '#fff',  border: '1.5px solid rgba(255,255,255,0.35)' },
  };
  const s = styles[variant] || styles.solid;
  return (
    <button style={{
      background: s.bg, color: s.color,
      border: s.border || 'none',
      borderRadius: 9999, padding: '10px 22px',
      fontFamily: F.body, fontWeight: 600, fontSize: 13,
    }}>{label}</button>
  );
}

// ── Section 1 · Hero Metrics ──────────────────────────────────────────────────
function HeroMetrics() {
  const retentionBars = [30, 42, 52, 61, 70, 79, 90];
  const engageBars    = [42, 58, 48, 68, 95, 60, 74, 52];

  return (
    <section style={{ background: C.navy950, minHeight: '100vh', display: 'flex', flexDirection: 'column' }}>
      <SlideNav dark />

      <div style={{
        flex: 1, display: 'grid', gridTemplateColumns: '1fr 1fr 1fr',
        gap: 20, padding: '40px 48px 60px', alignContent: 'center',
        maxWidth: 1100, margin: '0 auto', width: '100%',
      }}>

        {/* Card 1 – Creator Retention */}
        <div style={{ background: C.navy700, borderRadius: 24, padding: '28px 24px 24px', display: 'flex', flexDirection: 'column', gap: 0 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: 4 }}>
            <span style={{ fontFamily: F.display, fontWeight: 900, fontSize: 48, color: '#fff', letterSpacing: '-0.04em', lineHeight: 0.9, fontFeatureSettings: '"calt" 1' }}>4.6k</span>
            <Pill label="38%" teal />
          </div>

          {/* Bar chart */}
          <svg width="100%" height="90" viewBox="0 0 220 90" style={{ marginTop: 20, marginBottom: 10 }}>
            {retentionBars.map((h, i) => (
              <g key={i}>
                <rect
                  x={i * 30 + 6} y={90 - h * 0.88} width={22} height={h * 0.88}
                  rx={4}
                  fill={i === retentionBars.length - 1 ? C.teal : 'rgba(255,255,255,0.18)'}
                />
              </g>
            ))}
            <text x={retentionBars.length * 30 - 9} y={90 - retentionBars[retentionBars.length-1] * 0.88 - 7}
              textAnchor="middle" fontFamily="Inter" fontWeight="700" fontSize="10" fill={C.teal}>38%</text>
          </svg>

          <p style={{ fontFamily: F.body, fontSize: 12, fontWeight: 600, color: 'rgba(255,255,255,0.55)', textAlign: 'center', marginTop: 4 }}>
            Creator Retention Increase
          </p>
        </div>

        {/* Card 2 – Campaign Engagement (teal-light bg) */}
        <div style={{ background: C.tealLt, borderRadius: 24, padding: '28px 24px 24px', display: 'flex', flexDirection: 'column' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: 4 }}>
            <span style={{ fontFamily: F.display, fontWeight: 900, fontSize: 48, color: C.navy, letterSpacing: '-0.04em', lineHeight: 0.9, fontFeatureSettings: '"calt" 1' }}>3.4k</span>
            <Pill label="24%" teal />
          </div>

          {/* Column chart */}
          <div style={{ display: 'flex', alignItems: 'flex-end', gap: 6, height: 90, marginTop: 20, marginBottom: 10 }}>
            {engageBars.map((h, i) => {
              const isHigh = i === 4;
              return (
                <div key={i} style={{ flex: 1, position: 'relative', display: 'flex', flexDirection: 'column', alignItems: 'center', height: '100%', justifyContent: 'flex-end' }}>
                  {isHigh && (
                    <div style={{ position: 'absolute', top: 0, left: '50%', transform: 'translateX(-50%)', background: C.navy, color: '#fff', fontSize: 8, fontWeight: 700, padding: '2px 5px', borderRadius: 4, whiteSpace: 'nowrap', fontFamily: 'Inter' }}>
                      Peak
                    </div>
                  )}
                  <div style={{ width: '100%', height: `${h}%`, background: isHigh ? C.navy : 'rgba(13,28,74,0.22)', borderRadius: 4 }} />
                </div>
              );
            })}
          </div>

          <p style={{ fontFamily: F.body, fontSize: 12, fontWeight: 600, color: C.tealDk, textAlign: 'center', marginTop: 4 }}>
            Campaign Engagement Increase
          </p>
        </div>

        {/* Card 3 – Revenue */}
        <div style={{ background: '#111827', borderRadius: 24, padding: '28px 24px 24px', display: 'flex', flexDirection: 'column' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: 4 }}>
            <span style={{ fontFamily: F.display, fontWeight: 900, fontSize: 48, color: '#fff', letterSpacing: '-0.04em', lineHeight: 0.9, fontFeatureSettings: '"calt" 1' }}>17M</span>
            <span style={{ background: C.teal, color: C.tealDk, fontFamily: F.body, fontSize: 11, fontWeight: 700, padding: '4px 10px', borderRadius: 4 }}>2026</span>
          </div>

          {/* Area chart */}
          <svg width="100%" height="80" viewBox="0 0 220 80" preserveAspectRatio="none" style={{ marginTop: 20, marginBottom: 4 }}>
            <path d="M0,78 L0,56 C40,50 80,36 110,24 C140,14 175,8 220,4 L220,78 Z" fill="rgba(0,212,188,0.12)" />
            <path d="M0,56 C40,50 80,36 110,24 C140,14 175,8 220,4" fill="none" stroke={C.teal} strokeWidth="2" />
            <line x1="110" y1="0" x2="110" y2="80" stroke="rgba(255,255,255,0.12)" strokeWidth="1" strokeDasharray="3,3" />
            <circle cx="110" cy="24" r="5" fill={C.teal} />
          </svg>

          <div style={{ display: 'flex', justifyContent: 'space-between', fontFamily: F.body, fontSize: 10, color: 'rgba(255,255,255,0.35)', fontWeight: 600, marginBottom: 10 }}>
            <span>Jan 2025</span><span>Dec 2025</span>
          </div>

          <p style={{ fontFamily: F.body, fontSize: 12, fontWeight: 600, color: 'rgba(255,255,255,0.55)', textAlign: 'center' }}>
            Revenue Generated
          </p>
        </div>
      </div>
    </section>
  );
}

// ── Section 2 · Summary of Business ──────────────────────────────────────────
function SummaryBusiness() {
  return (
    <section style={{ background: C.subtle, minHeight: '100vh', display: 'flex', flexDirection: 'column' }}>
      <SlideNav />

      <div style={{ flex: 1, display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 64, padding: '48px 48px 64px', alignItems: 'center' }}>

        {/* Left – phone mockup */}
        <div style={{ display: 'flex', justifyContent: 'center' }}>
          <div style={{
            background: C.navy950, borderRadius: 36, padding: '28px 24px',
            width: 280, boxShadow: `0 32px 80px rgba(6,13,32,0.55)`,
          }}>
            {/* Window dots */}
            <div style={{ display: 'flex', gap: 6, marginBottom: 18 }}>
              {['#D03238','#F59E0B','#00875A'].map((bg, i) => <div key={i} style={{ width: 9, height: 9, borderRadius: '50%', background: bg }} />)}
            </div>

            {/* Metric card */}
            <div style={{ background: C.navy700, borderRadius: 16, padding: '20px 18px', marginBottom: 14 }}>
              <div style={{ fontFamily: F.display, fontWeight: 900, fontSize: 40, color: C.teal, letterSpacing: '-0.04em', lineHeight: 0.88, fontFeatureSettings: '"calt" 1' }}>568%</div>
              <div style={{ fontFamily: F.body, fontSize: 9, fontWeight: 700, color: C.teal, letterSpacing: '0.08em', textTransform: 'uppercase', marginTop: 6 }}>Creator Growth</div>
              <p style={{ fontFamily: F.body, fontSize: 11, color: 'rgba(255,255,255,0.50)', marginTop: 10, lineHeight: 1.55 }}>
                Connecting brands with Africa's most influential creators through data-driven matching.
              </p>
            </div>

            {/* Two small tiles */}
            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 10 }}>
              <div style={{ background: 'rgba(255,255,255,0.06)', borderRadius: 12, padding: '14px', textAlign: 'center' }}>
                <div style={{ fontFamily: F.display, fontWeight: 900, fontSize: 22, color: '#fff', fontFeatureSettings: '"calt" 1' }}>4.6k</div>
                <div style={{ fontFamily: F.body, fontSize: 9, color: 'rgba(255,255,255,0.40)', marginTop: 4 }}>Creators</div>
              </div>
              <div style={{ background: C.teal, borderRadius: 12, padding: '14px', textAlign: 'center' }}>
                <div style={{ fontFamily: F.display, fontWeight: 900, fontSize: 22, color: C.tealDk, fontFeatureSettings: '"calt" 1' }}>17M</div>
                <div style={{ fontFamily: F.body, fontSize: 9, color: C.tealDk, opacity: 0.65, marginTop: 4 }}>Revenue</div>
              </div>
            </div>
          </div>
        </div>

        {/* Right – text */}
        <div>
          <h2 style={{ fontFamily: F.display, fontWeight: 900, fontSize: 'clamp(36px, 4vw, 58px)', color: C.navy, letterSpacing: '-0.03em', lineHeight: 0.90, fontFeatureSettings: '"calt" 1', marginBottom: 24 }}>
            Summary<br />of Business
          </h2>
          <p style={{ fontFamily: F.body, fontWeight: 400, fontSize: 15, color: C.navy400, lineHeight: 1.65, maxWidth: 400, marginBottom: 36 }}>
            Wowzi Pro connects brands with Africa's top creators, delivering measurable campaign results through our proprietary data-driven influencer marketplace and analytics engine.
          </p>
          <div style={{ display: 'flex', gap: 12 }}>
            <Btn label="Wowzi" variant="solid" />
            <Btn label="Overview" variant="ghost" />
          </div>
        </div>
      </div>
    </section>
  );
}

// ── Section 3 · Understanding Our Customers ───────────────────────────────────
function UnderstandingCustomers() {
  return (
    <section style={{ background: C.white, minHeight: '100vh', display: 'flex', flexDirection: 'column' }}>
      <SlideNav />

      <div style={{ flex: 1, display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 64, padding: '40px 48px 64px', alignItems: 'center' }}>

        {/* Left */}
        <div>
          <h2 style={{ fontFamily: F.display, fontWeight: 900, fontSize: 'clamp(32px, 4vw, 52px)', color: C.navy, letterSpacing: '-0.03em', lineHeight: 0.90, fontFeatureSettings: '"calt" 1', marginBottom: 18 }}>
            Understanding<br />Our Customers
          </h2>
          <p style={{ fontFamily: F.body, fontSize: 14, color: C.navy400, lineHeight: 1.65, maxWidth: 360, marginBottom: 44 }}>
            Empowering businesses with smart and sustainable creator marketing solutions for maximum ROI and authentic audience connection.
          </p>

          {/* Stats */}
          <div style={{ display: 'flex', gap: 28, alignItems: 'flex-start', marginBottom: 40 }}>
            <div>
              <div style={{ fontFamily: F.display, fontWeight: 900, fontSize: 56, color: C.navy, letterSpacing: '-0.04em', lineHeight: 0.88, fontFeatureSettings: '"calt" 1' }}>85%</div>
              <div style={{ fontFamily: F.body, fontSize: 10, fontWeight: 700, color: C.navy300, letterSpacing: '0.06em', textTransform: 'uppercase', marginTop: 8 }}>Medium Businesses</div>
            </div>
            <div style={{ width: 1, background: C.navy100, alignSelf: 'stretch', margin: '4px 0' }} />
            <div>
              <div style={{ fontFamily: F.display, fontWeight: 900, fontSize: 56, color: C.navy, letterSpacing: '-0.04em', lineHeight: 0.88, fontFeatureSettings: '"calt" 1' }}>45%</div>
              <div style={{ fontFamily: F.body, fontSize: 10, fontWeight: 700, color: C.navy300, letterSpacing: '0.06em', textTransform: 'uppercase', marginTop: 8 }}>Large Enterprises</div>
            </div>
          </div>

          <div style={{ display: 'flex', gap: 12 }}>
            <Btn label="Target" variant="teal" />
            <Btn label="Market" variant="ghost" />
          </div>
        </div>

        {/* Right – arc visual */}
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
          <svg width="300" height="300" viewBox="0 0 300 300">
            <circle cx="150" cy="150" r="140" fill="none" stroke={C.navy50} strokeWidth="1.5" />
            <circle cx="150" cy="150" r="100" fill="none" stroke={C.navy50} strokeWidth="1.5" />
            <circle cx="150" cy="150" r="60"  fill="none" stroke={C.navy50} strokeWidth="1.5" />
            {/* Teal arcs */}
            <path d="M150,10 A140,140 0 0,1 290,150" fill="none" stroke={C.teal} strokeWidth="3" strokeLinecap="round" />
            <path d="M150,50 A100,100 0 0,1 250,150" fill="none" stroke={C.teal} strokeWidth="3" strokeLinecap="round" />
            <path d="M150,90  A60,60  0 0,1 210,150" fill="none" stroke={C.teal} strokeWidth="3" strokeLinecap="round" />
            {/* Center */}
            <circle cx="150" cy="150" r="14" fill={C.teal} />
            <circle cx="150" cy="150" r="7"  fill={C.tealDk} />
            {/* Labels on arcs */}
            <text x="232" y="108" fontFamily="Inter" fontWeight="700" fontSize="11" fill={C.navy400}>85%</text>
            <text x="205" y="122" fontFamily="Inter" fontWeight="700" fontSize="11" fill={C.navy400}>45%</text>
            <text x="185" y="138" fontFamily="Inter" fontWeight="700" fontSize="11" fill={C.navy400}>20%</text>
          </svg>
        </div>
      </div>

      <div style={{ padding: '0 48px 32px', fontFamily: F.body, fontSize: 12, color: C.navy200, lineHeight: 1.6 }}>
        Data sourced from Wowzi Pro platform analytics, Q1 2026. Figures represent active brand partner distribution across segments.
      </div>
    </section>
  );
}

// ── Section 4 · Sales Strategy ────────────────────────────────────────────────
function SalesStrategy() {
  const strategies = [
    { n: '01', title: 'Creator Marketplace', body: 'A curated platform where brands discover and partner with authentic African creators. Built for precision targeting and scale across all content categories.' },
    { n: '02', title: 'Campaign Studio', body: 'End-to-end campaign management with AI-powered briefing, execution workflows, and multi-channel performance monitoring from one unified dashboard.' },
    { n: '03', title: 'Analytics Hub', body: 'Real-time performance dashboards delivering actionable insights on reach, engagement, conversion attribution, and creator ROI scoring.' },
  ];

  return (
    <section style={{ minHeight: '100vh', display: 'flex', flexDirection: 'column' }}>

      {/* Dark header */}
      <div style={{ background: C.navy950 }}>
        <SlideNav dark />
        <div style={{
          height: 200, position: 'relative', overflow: 'hidden',
          background: `linear-gradient(135deg, ${C.navy900} 0%, ${C.navy700} 55%, ${C.tealDk} 100%)`,
        }}>
          <div style={{ position: 'absolute', inset: 0, background: 'rgba(0,0,0,0.25)' }} />
          {/* Subtle teal glow */}
          <div style={{ position: 'absolute', top: -80, right: -80, width: 400, height: 400, borderRadius: '50%', background: 'radial-gradient(circle, rgba(0,212,188,0.14) 0%, transparent 70%)', pointerEvents: 'none' }} />
          <div style={{ position: 'relative', zIndex: 1, padding: '32px 48px' }}>
            <span style={{ fontFamily: F.body, fontSize: 11, fontWeight: 700, color: C.teal, letterSpacing: '0.08em', textTransform: 'uppercase' }}>Growth Strategy</span>
          </div>
        </div>
      </div>

      {/* Columns */}
      <div style={{ flex: 1, background: C.white, padding: '56px 48px 64px' }}>
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr 1fr', gap: 48 }}>
          {strategies.map((s) => (
            <div key={s.n}>
              <div style={{ fontFamily: F.display, fontWeight: 900, fontSize: 40, color: C.teal, letterSpacing: '-0.03em', marginBottom: 14, fontFeatureSettings: '"calt" 1', lineHeight: 0.9 }}>{s.n}</div>
              <h3 style={{ fontFamily: F.display, fontWeight: 900, fontSize: 20, color: C.navy, letterSpacing: '-0.02em', marginBottom: 14, fontFeatureSettings: '"calt" 1', lineHeight: 1.2 }}>{s.title}</h3>
              <p style={{ fontFamily: F.body, fontSize: 14, color: C.navy400, lineHeight: 1.65 }}>{s.body}</p>
            </div>
          ))}
        </div>

        {/* Dots + label */}
        <div style={{ marginTop: 64, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 12 }}>
          <div style={{ display: 'flex', gap: 8 }}>
            {[0,1,2].map(i => <div key={i} style={{ width: i===0 ? 28 : 8, height: 8, borderRadius: 9999, background: i===0 ? C.navy : C.navy100 }} />)}
          </div>
          <p style={{ fontFamily: F.body, fontWeight: 600, fontSize: 11, color: C.navy300, letterSpacing: '0.06em', textTransform: 'uppercase' }}>Sales Strategy</p>
        </div>
      </div>
    </section>
  );
}

// ── Section 5 · Funding Requirements ─────────────────────────────────────────
function FundingRequirements() {
  const items = [
    { label: 'Creator Acquisition', pct: 96 },
    { label: 'Technology Infrastructure', pct: 56 },
    { label: 'Market Expansion', pct: 78 },
    { label: 'Operations', pct: 35 },
  ];

  return (
    <section style={{ background: C.white, minHeight: '100vh', display: 'flex', flexDirection: 'column' }}>
      <SlideNav />

      <div style={{ flex: 1, padding: '40px 48px 64px' }}>

        {/* Heading + arrow */}
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: 56 }}>
          <h2 style={{ fontFamily: F.display, fontWeight: 900, fontSize: 'clamp(32px, 4vw, 50px)', color: C.navy, letterSpacing: '-0.03em', lineHeight: 0.90, fontFeatureSettings: '"calt" 1' }}>
            Funding<br />Requirements
          </h2>
          <span style={{ fontSize: 28, color: C.navy300, lineHeight: 1 }}>↗</span>
        </div>

        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 80, alignItems: 'center' }}>

          {/* Progress bars */}
          <div>
            <div style={{ fontFamily: F.body, fontSize: 10, fontWeight: 700, color: C.navy200, letterSpacing: '0.08em', textTransform: 'uppercase', marginBottom: 24 }}>Infographic</div>
            {items.map((item) => (
              <div key={item.label} style={{ marginBottom: 22 }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: 8 }}>
                  <span style={{ fontFamily: F.body, fontSize: 13, fontWeight: 600, color: C.navy }}>{item.label}</span>
                  <span style={{ fontFamily: F.body, fontSize: 13, fontWeight: 600, color: C.navy400 }}>{item.pct}%</span>
                </div>
                <div style={{ height: 7, background: C.navy50, borderRadius: 9999, overflow: 'hidden' }}>
                  <div style={{ height: '100%', width: `${item.pct}%`, background: C.teal, borderRadius: 9999 }} />
                </div>
              </div>
            ))}
          </div>

          {/* Big stat */}
          <div>
            <div style={{ fontFamily: F.display, fontWeight: 900, fontSize: 'clamp(40px, 5.5vw, 76px)', color: C.teal, letterSpacing: '-0.04em', lineHeight: 0.88, fontFeatureSettings: '"calt" 1', marginBottom: 10 }}>$678M</div>
            <div style={{ fontFamily: F.body, fontSize: 11, fontWeight: 700, color: C.navy300, letterSpacing: '0.06em', textTransform: 'uppercase', marginBottom: 24 }}>Revenue Last Year</div>
            <p style={{ fontFamily: F.body, fontSize: 14, color: C.navy400, lineHeight: 1.65, maxWidth: 320 }}>
              The new language will be more simple and regular than existing frameworks. As simple as possible, as powerful as needed to drive real creator economy growth at continental scale.
            </p>
          </div>
        </div>
      </div>
    </section>
  );
}

// ── Section 6 · Roadmap ───────────────────────────────────────────────────────
function Roadmap() {
  const cols  = ['Q1 2025','Q2 2025','Q3 2025','Q4 2025','Q1 2026','Q2 2026'];
  const rows  = [
    { label: 'Platform Launch',       events: { 0: { text: 'LAUNCHED',    sub: 'Marketplace v1' } } },
    { label: 'Creator Network Growth',events: { 2: { text: 'UPDATE',       sub: '10k creators'   } } },
    { label: 'Enterprise Integrations',events: { 1: { text: 'API v2',       sub: 'Integrations'  }, 3: { text: 'UPDATE',   sub: 'Enterprise'    } } },
    { label: 'Wowzi Pro Launch',       events: { 4: { text: 'PRO VERSION', sub: 'Launching'      } } },
  ];

  return (
    <section style={{ background: C.white, minHeight: '100vh', display: 'flex', flexDirection: 'column' }}>
      <SlideNav />

      <div style={{ flex: 1, padding: '32px 48px 48px', overflow: 'auto' }}>
        {/* Col headers */}
        <div style={{ display: 'grid', gridTemplateColumns: '190px repeat(6, 1fr)', gap: 8, marginBottom: 14 }}>
          <div />
          {cols.map(c => (
            <div key={c} style={{ fontFamily: F.body, fontSize: 10, fontWeight: 700, color: C.navy300, letterSpacing: '0.04em', textTransform: 'uppercase', textAlign: 'center' }}>{c}</div>
          ))}
        </div>

        {rows.map((row, ri) => (
          <div key={ri} style={{ display: 'grid', gridTemplateColumns: '190px repeat(6, 1fr)', gap: 8, marginBottom: 12 }}>
            <div style={{ fontFamily: F.body, fontSize: 13, fontWeight: 600, color: C.navy400, display: 'flex', alignItems: 'center', paddingRight: 16, lineHeight: 1.4 }}>
              {row.label}
            </div>
            {Array.from({ length: 6 }, (_, ci) => {
              const ev = row.events[ci];
              return (
                <div key={ci} style={{
                  height: 52, borderRadius: 10,
                  background: ev ? C.teal : C.navy50,
                  display: 'flex', alignItems: 'center', justifyContent: 'center',
                }}>
                  {ev && (
                    <div style={{ textAlign: 'center', lineHeight: 1.3 }}>
                      <div style={{ fontFamily: F.body, fontSize: 9, fontWeight: 700, color: C.tealDk, letterSpacing: '0.05em', textTransform: 'uppercase' }}>{ev.text}</div>
                      <div style={{ fontFamily: F.body, fontSize: 9, color: C.tealDk, opacity: 0.65 }}>{ev.sub}</div>
                    </div>
                  )}
                </div>
              );
            })}
          </div>
        ))}
      </div>

      <div style={{ padding: '20px 48px 32px', display: 'flex', justifyContent: 'space-between', alignItems: 'center', borderTop: `1px solid ${C.navy50}` }}>
        <Btn label="Business Plan" variant="solid" />
        <span style={{ fontFamily: F.display, fontWeight: 900, fontSize: 38, color: C.navy, letterSpacing: '-0.03em', fontFeatureSettings: '"calt" 1' }}>Roadmap</span>
      </div>
    </section>
  );
}

// ── Section 7 · Planning ──────────────────────────────────────────────────────
function Planning() {
  const pillars = [
    {
      title: 'Creator Management',
      body:  'Streamlined onboarding, vetting, and relationship management for Africa\'s top creators across all content verticals and audience sizes.',
      teal:  false,
    },
    {
      title: 'Campaign Planning',
      body:  'Strategic campaign architecture with AI-powered creator matching, brief generation, and timeline management tools built for speed.',
      teal:  true,
    },
    {
      title: 'Analytics & Reporting',
      body:  'Comprehensive performance dashboards delivering real-time insights on impressions, engagement rate, conversion and creator ROI.',
      teal:  false,
    },
  ];

  return (
    <section style={{ background: C.white, minHeight: '100vh', display: 'flex', flexDirection: 'column' }}>
      <SlideNav />

      <div style={{ flex: 1, display: 'grid', gridTemplateColumns: '1fr 1fr 1fr' }}>
        {pillars.map((p) => (
          <div key={p.title} style={{
            background: p.teal ? C.teal : C.white,
            padding: '56px 36px',
            borderRight: `1px solid ${p.teal ? 'transparent' : C.navy50}`,
          }}>
            <h3 style={{
              fontFamily: F.display, fontWeight: 900, fontSize: 22,
              color: p.teal ? C.tealDk : C.navy,
              letterSpacing: '-0.02em', lineHeight: 1.20,
              fontFeatureSettings: '"calt" 1', marginBottom: 18,
            }}>{p.title}</h3>
            <p style={{
              fontFamily: F.body, fontSize: 14,
              color: p.teal ? C.tealDk : C.navy400,
              lineHeight: 1.65, opacity: p.teal ? 0.88 : 1,
            }}>{p.body}</p>
          </div>
        ))}
      </div>

      <div style={{ padding: '22px 48px', borderTop: `1px solid ${C.navy50}`, display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <Btn label="Business Plan" variant="solid" />
        <span style={{ fontFamily: F.display, fontWeight: 900, fontSize: 38, color: C.navy, letterSpacing: '-0.03em', fontFeatureSettings: '"calt" 1' }}>Planning</span>
      </div>
    </section>
  );
}

// ── Section 8 · Estimated Revenue ────────────────────────────────────────────
function EstimatedRevenue() {
  const rows = [
    { stat: '$5M',  year: '2025', usd: 'USD 1,542', bg: C.navy,    text: '#fff'    },
    { stat: '+30%', year: '2026', usd: 'USD 1,752', bg: C.teal,    text: C.tealDk  },
    { stat: '97%',  year: '2027', usd: 'USD 2,072', bg: C.navy500, text: '#fff'    },
  ];

  return (
    <section style={{ background: C.white, minHeight: '100vh', display: 'flex', flexDirection: 'column' }}>
      <SlideLabel left="The Revenue" right="Investor Deck · 08" />

      <div style={{ flex: 1, display: 'grid', gridTemplateColumns: '1fr 1fr' }}>

        {/* Left – large text */}
        <div style={{
          padding: '56px 48px', display: 'flex', flexDirection: 'column',
          justifyContent: 'center', borderRight: `1px solid ${C.navy50}`,
        }}>
          <h2 style={{
            fontFamily: F.display, fontWeight: 900,
            fontSize: 'clamp(28px, 3.5vw, 48px)', color: C.navy,
            letterSpacing: '-0.03em', lineHeight: 0.90,
            fontFeatureSettings: '"calt" 1', textTransform: 'uppercase', marginBottom: 52,
          }}>
            Estimated<br />Revenue<br />in 2024
          </h2>

          <div style={{ display: 'flex', alignItems: 'flex-start', gap: 10 }}>
            <span style={{
              fontFamily: F.display, fontWeight: 900,
              fontSize: 'clamp(52px, 7vw, 88px)', color: C.navy,
              letterSpacing: '-0.05em', lineHeight: 0.88,
              fontFeatureSettings: '"calt" 1',
            }}>24.9K</span>
            <div style={{
              background: C.teal, borderRadius: '50%',
              width: 30, height: 30, flexShrink: 0,
              display: 'flex', alignItems: 'center', justifyContent: 'center',
              marginTop: 10,
            }}>
              <span style={{ color: C.tealDk, fontSize: 15, fontWeight: 700, lineHeight: 1 }}>↗</span>
            </div>
          </div>
          <p style={{ fontFamily: F.body, fontSize: 13, color: C.navy300, marginTop: 12 }}>Compare to 32K last month</p>
        </div>

        {/* Right – rows */}
        <div style={{ padding: '40px 48px', display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: 16 }}>
          {rows.map((r) => (
            <div key={r.year} style={{
              background: r.bg, borderRadius: 16, padding: '26px 28px',
              display: 'flex', justifyContent: 'space-between', alignItems: 'center',
            }}>
              <span style={{ fontFamily: F.display, fontWeight: 900, fontSize: 40, color: r.text, letterSpacing: '-0.04em', lineHeight: 0.9, fontFeatureSettings: '"calt" 1' }}>{r.stat}</span>
              <div style={{ textAlign: 'right' }}>
                <div style={{ fontFamily: F.body, fontSize: 13, fontWeight: 700, color: r.text, opacity: 0.75 }}>{r.year}</div>
                <div style={{ fontFamily: F.body, fontSize: 12, fontWeight: 600, color: r.text, opacity: 0.50, marginTop: 2 }}>{r.usd}</div>
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}

// ── Section 9 · Market Opportunity ───────────────────────────────────────────
function MarketOpportunity() {
  const circles = [
    { r: 136, fill: 'rgba(0,212,188,0.07)', label: '$50K', labelY: 34 },
    { r: 100,  fill: 'rgba(0,212,188,0.13)', label: '$35K', labelY: 68 },
    { r: 66,   fill: 'rgba(0,212,188,0.22)', label: '$25K', labelY: 100 },
    { r: 36,   fill: C.teal,                 label: '$19K', labelY: 128 },
  ];

  return (
    <section style={{ background: C.subtle, minHeight: '100vh', display: 'flex', flexDirection: 'column' }}>
      <SlideLabel left="The Opportunity" right="Investor Deck · 09" />

      <div style={{ flex: 1, display: 'grid', gridTemplateColumns: '1fr 1fr', alignItems: 'center', padding: '56px 48px' }}>

        {/* Left */}
        <div>
          <h2 style={{ fontFamily: F.display, fontWeight: 900, fontSize: 'clamp(32px, 4vw, 52px)', color: C.navy, letterSpacing: '-0.03em', lineHeight: 0.90, fontFeatureSettings: '"calt" 1', marginBottom: 44 }}>
            Market<br />Opportunity
          </h2>
          <div style={{ display: 'flex', alignItems: 'flex-start', gap: 10 }}>
            <span style={{ fontFamily: F.display, fontWeight: 900, fontSize: 'clamp(64px, 9vw, 104px)', color: C.navy, letterSpacing: '-0.05em', lineHeight: 0.88, fontFeatureSettings: '"calt" 1' }}>3B</span>
            <div style={{ background: C.teal, borderRadius: '50%', width: 34, height: 34, flexShrink: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', marginTop: 14 }}>
              <span style={{ color: C.tealDk, fontSize: 16, fontWeight: 700 }}>↗</span>
            </div>
          </div>
        </div>

        {/* Right – concentric circles */}
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
          <svg width="320" height="320" viewBox="0 0 320 320">
            {circles.map((c, i) => (
              <g key={i}>
                <circle cx="160" cy="160" r={c.r} fill={c.fill} />
                <text
                  x="160" y={c.labelY + 8}
                  textAnchor="middle"
                  fontFamily="Inter" fontWeight="700" fontSize="12"
                  fill={i === circles.length - 1 ? C.tealDk : C.navy400}
                >
                  {c.label}
                </text>
              </g>
            ))}
          </svg>
        </div>
      </div>
    </section>
  );
}

// ── Section 10 · Campaign Performance ────────────────────────────────────────
function CampaignPerformance() {
  const days   = ['S','S','M','T','W','T','F'];
  const values = [38, 58, 88, 46, 64, 42, 72];
  const peak   = 2; // Monday
  const maxV   = Math.max(...values);
  const chartH = 180;

  return (
    <section style={{ background: C.white, minHeight: '100vh', display: 'flex', flexDirection: 'column' }}>
      <SlideLabel left="The Performance" right="Investor Deck · 10" />

      <div style={{ flex: 1, display: 'grid', gridTemplateColumns: '1fr 1fr', alignItems: 'center', padding: '56px 48px', gap: 72 }}>

        {/* Left – lollipop chart */}
        <div>
          <svg width="100%" height={chartH + 70} viewBox={`0 0 300 ${chartH + 70}`}>
            {days.map((d, i) => {
              const x   = 30 + i * 36;
              const bH  = (values[i] / maxV) * chartH;
              const y1  = chartH - bH + 20;
              const y2  = chartH + 20;
              const hi  = i === peak;
              return (
                <g key={i}>
                  {/* Tooltip */}
                  {hi && (
                    <g>
                      <rect x={x - 24} y={y1 - 28} width={48} height={22} rx={6} fill={C.teal} />
                      <text x={x} y={y1 - 13} textAnchor="middle" fontFamily="Inter" fontWeight="700" fontSize="10" fill={C.tealDk}>+7.2%</text>
                    </g>
                  )}
                  {/* Stem */}
                  <line x1={x} y1={y1} x2={x} y2={y2} stroke={hi ? C.teal : C.navy100} strokeWidth={hi ? 2 : 1.5} />
                  {/* Dot */}
                  <circle cx={x} cy={y1} r={hi ? 11 : 7} fill={hi ? C.teal : C.navy100} />
                  {hi && <circle cx={x} cy={y1} r={5} fill={C.tealDk} />}
                  {/* Day label */}
                  <text x={x} y={y2 + 20} textAnchor="middle" fontFamily="Inter" fontWeight={hi ? '700' : '600'} fontSize="12" fill={hi ? C.navy : C.navy300}>{d}</text>
                </g>
              );
            })}
          </svg>
        </div>

        {/* Right – text + stats */}
        <div>
          <h2 style={{ fontFamily: F.display, fontWeight: 900, fontSize: 'clamp(26px, 3.2vw, 42px)', color: C.navy, letterSpacing: '-0.03em', lineHeight: 0.92, fontFeatureSettings: '"calt" 1', marginBottom: 18 }}>
            Drive campaign<br />performance with<br /><span style={{ color: C.teal }}>Wowzi Pro</span>
          </h2>
          <p style={{ fontFamily: F.body, fontSize: 13, fontWeight: 600, color: C.navy400, marginBottom: 6 }}>Built for brands that demand results</p>
          <p style={{ fontFamily: F.body, fontSize: 14, color: C.navy300, lineHeight: 1.65, marginBottom: 44, maxWidth: 340 }}>
            We are an award-winning creator platform with an elite network and years of experience. With rigorous brand-matching and real-time analytics, we deliver campaigns that move the needle.
          </p>

          {/* Stats */}
          <div style={{ display: 'flex', gap: 36, alignItems: 'flex-start' }}>
            <div>
              <div style={{ fontFamily: F.display, fontWeight: 900, fontSize: 44, color: C.navy, letterSpacing: '-0.04em', lineHeight: 0.88, fontFeatureSettings: '"calt" 1' }}>2M</div>
              <div style={{ fontFamily: F.body, fontSize: 10, fontWeight: 700, color: C.navy300, letterSpacing: '0.06em', textTransform: 'uppercase', marginTop: 8 }}>Creator Network</div>
            </div>
            <div style={{ width: 1, background: C.navy100, alignSelf: 'stretch' }} />
            <div>
              <div style={{ fontFamily: F.display, fontWeight: 900, fontSize: 44, color: C.teal, letterSpacing: '-0.04em', lineHeight: 0.88, fontFeatureSettings: '"calt" 1' }}>45%</div>
              <div style={{ fontFamily: F.body, fontSize: 10, fontWeight: 700, color: C.navy300, letterSpacing: '0.06em', textTransform: 'uppercase', marginTop: 8 }}>Conversion Uplift</div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}

// ── App ───────────────────────────────────────────────────────────────────────
function App() {
  return (
    <div>
      <HeroMetrics />
      <SummaryBusiness />
      <UnderstandingCustomers />
      <SalesStrategy />
      <FundingRequirements />
      <Roadmap />
      <Planning />
      <EstimatedRevenue />
      <MarketOpportunity />
      <CampaignPerformance />
    </div>
  );
}

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(<App />);
