#!/usr/bin/env node
/**
 * build-corsa-deck.js — PREMIUM HTML deck for Corsa Media "45-Day Pilot Partnership" proposal.
 * Leave-behind sales deck. Dark drenched theme, OKLCH palette, Space Grotesk + Inter,
 * diagonal "race mark" motif (Corsa = "run/race"), modular scale 1.5.
 */
const fs = require('fs');
const path = require('path');
const { inlineIcon } = require('./fetch-icon');

const OUT = 'C:/Users/jayso/Desktop/_corsa-pilot-deck/corsa-pilot-deck.html';
fs.mkdirSync(path.dirname(OUT), { recursive: true });

const logoB64 = fs.readFileSync('C:/Users/jayso/Downloads/CORSA LOGO-01.png').toString('base64');
const logoTag = `<img class="brandmark" src="data:image/png;base64,${logoB64}" alt="Corsa Media"/>`;

async function I(spec, size = 28, stroke = 1.75, color = '#F5EEE0') {
  try { return await inlineIcon(spec, { color, stroke, size }); }
  catch (e) { console.error('icon fail', spec, e.message); return ''; }
}
async function Ia(spec, size = 28, stroke = 1.75) {
  return I(spec, size, stroke, '#D9A94E');
}

(async () => {
  const ic = {
    handshake: await I('handshake', 34),
    clapper:   await I('clapperboard', 30),
    aperture:  await I('aperture', 30),
    settings:  await I('settings-2', 30),
    barchart:  await I('bar-chart-3', 30),
    calendar:  await I('calendar-plus', 30),
    percent:   await I('percent', 30),
    quote:     await I('quote', 40),
    arrow:     await I('arrow-up-right', 22, 2),
    ig:        await I('simple-icons:instagram', 26),
    dot:       await Ia('circle', 10, 0),
    check:     await Ia('check', 20, 2.5),
  };

  const race = (w, h, color) =>
    `<svg width="${w}" height="${h}" viewBox="0 0 100 60" preserveAspectRatio="none"><polygon points="0,60 35,0 55,0 20,60" fill="${color}"/><polygon points="45,60 68,0 80,0 57,60" fill="${color}"/></svg>`;

  const css = `
:root{
  --bg: oklch(0.14 0.016 55);
  --bg2: oklch(0.19 0.02 55);
  --bg3: oklch(0.24 0.022 55);
  --ink: oklch(0.97 0.008 75);
  --muted: oklch(0.82 0.018 70);
  --faint: oklch(0.62 0.018 62);
  --idx: oklch(0.40 0.024 58);
  --accent: oklch(0.78 0.13 85);
  --accent-bright: oklch(0.85 0.13 88);
  --accent-deep: oklch(0.30 0.045 50);
  --line: oklch(0.32 0.02 55);
  --s-cap: 13px;
  --s-small: 16px;
  --s-body: 19px;
  --s-h3: 27px;
  --s-h2: 42px;
  --s-h1: 60px;
  --s-disp: 118px;
  --s-mega: 152px;
}
*{margin:0;padding:0;box-sizing:border-box}
html,body{background:#0a0908}
.slide{
  width:1280px;height:720px;position:relative;overflow:hidden;
  background:var(--bg);color:var(--ink);
  font-family:'Inter',sans-serif;
  display:flex;flex-direction:column;
}
.slide::before{
  content:'';position:absolute;inset:0;pointer-events:none;z-index:1;
  background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='120' height='120'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='2'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)' opacity='0.04'/%3E%3C/svg%3E");
  mix-blend-mode:overlay;
}
.glow{position:absolute;border-radius:50%;filter:blur(100px);opacity:.5;z-index:0;pointer-events:none}
.content{position:relative;z-index:2;width:100%;height:100%;padding:60px 72px;display:flex;flex-direction:column}
.kicker{font-family:'Space Grotesk',sans-serif;font-size:var(--s-cap);font-weight:700;letter-spacing:.22em;text-transform:uppercase;color:var(--accent-bright)}
.kicker.muted{color:var(--faint)}
.disp{font-family:'Space Grotesk',sans-serif;font-weight:700;line-height:.94;letter-spacing:-0.02em}
.h1{font-family:'Space Grotesk',sans-serif;font-size:var(--s-h1);font-weight:700;line-height:1.02;letter-spacing:-0.015em}
.h2{font-family:'Space Grotesk',sans-serif;font-size:var(--s-h2);font-weight:700;line-height:1.04;letter-spacing:-0.01em}
.h3{font-family:'Space Grotesk',sans-serif;font-weight:600;font-size:var(--s-h3);line-height:1.15;letter-spacing:-0.005em}
.body{font-size:var(--s-body);line-height:1.55;color:var(--muted);max-width:56ch;font-weight:400}
.small{font-size:var(--s-small);line-height:1.5;color:var(--faint)}
.num{font-family:'Space Grotesk',sans-serif;color:var(--accent-bright);font-weight:700}
.foot{position:absolute;left:72px;right:72px;bottom:28px;display:flex;justify-content:space-between;align-items:center;
  font-family:'Space Grotesk',sans-serif;font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--faint);z-index:3}
.foot .fdot{color:var(--accent);margin:0 8px}
.racebar{position:absolute;top:0;left:0;height:6px;width:100%;background:linear-gradient(90deg,var(--accent-deep),var(--accent));z-index:3}
.race-mark{position:absolute;z-index:0;opacity:.9}
.divider{height:1px;background:var(--line);width:100%}
.rowline{display:flex;align-items:flex-start;gap:18px;padding:16px 0;border-bottom:1px solid var(--line)}
.rowline:last-child{border-bottom:none}
.ghost-idx{font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:34px;color:var(--idx);width:56px;flex-shrink:0;line-height:1}
.icon-chip{width:44px;height:44px;border-radius:10px;background:var(--bg3);display:flex;align-items:center;justify-content:center;flex-shrink:0}
.tag{display:inline-flex;align-items:center;gap:8px;background:var(--bg3);border:1px solid var(--line);border-radius:999px;padding:8px 18px;font-family:'Space Grotesk',sans-serif;font-size:13px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:var(--accent-bright)}
.strike{position:relative;display:inline-block}
.strike::after{content:'';position:absolute;left:-4%;right:-4%;top:50%;height:3px;background:var(--faint);transform:translateY(-50%);border-radius:2px}
.strike-thick::after{height:7px;background:var(--accent-deep)}
.watermark-num{position:absolute;font-family:'Space Grotesk',sans-serif;font-weight:700;color:var(--bg3);z-index:0;line-height:1;pointer-events:none}
.brandmark{position:absolute;top:41px;left:72px;height:54px;width:auto;z-index:5;opacity:.92}
.beside-logo{margin-left:129px}
`;

  const foot = (label, idx) => `
    <div class="foot">
      <span>CORSA MEDIA<span class="fdot">/</span>45-DAY PILOT PARTNERSHIP</span>
      <span>${label}<span class="fdot">/</span>${idx}</span>
    </div>`;

  const slides = [];

  // ---------- SLIDE 1: COVER ----------
  slides.push(`
  <div class="slide">
    ${logoTag}
    <div class="racebar"></div>
    <div class="glow" style="width:640px;height:640px;background:var(--accent-deep);top:-220px;right:-180px;"></div>
    <div class="race-mark" style="top:0;right:120px;">${race(70,720,'oklch(0.23 0.024 55)')}</div>
    <div class="content" style="justify-content:space-between">
      <div style="display:flex;justify-content:space-between;align-items:flex-start">
        <div class="kicker beside-logo">Corsa Media &nbsp;·&nbsp; Proposal</div>
        <div class="tag">${ic.ig}&nbsp; Instagram Growth Partner</div>
      </div>
      <div>
        <div class="kicker" style="margin-bottom:20px">45-Day Pilot Partnership</div>
        <div class="disp" style="font-size:104px;max-width:1000px;">Experience our work<br>before you <span style="color:var(--accent-bright)">commit long-term.</span></div>
      </div>
      <div style="display:flex;justify-content:space-between;align-items:flex-end">
        <div class="body" style="max-width:520px;font-size:18px">A structured 45-day trial period built to prove the partnership — not just pitch it.</div>
        <div class="small" style="text-align:right">Prepared for your brand<br>Corsa Media — Creating. Managing. Measuring. Growing.</div>
      </div>
    </div>
  </div>`);

  // ---------- SLIDE 2: THE WHY (trust framing) ----------
  slides.push(`
  <div class="slide">
    ${logoTag}
    <div class="glow" style="width:520px;height:520px;background:var(--accent-deep);bottom:-260px;left:-160px;"></div>
    <div class="content">
      <div class="kicker beside-logo">Why A Pilot</div>
      <div class="h1" style="max-width:820px;margin-top:14px">Trust is earned through results — not promises.</div>
      <div style="display:flex;gap:60px;margin-top:56px">
        <div style="flex:1">
          <div class="icon-chip" style="margin-bottom:18px">${ic.handshake}</div>
          <div class="body">Choosing a creative and social media partner is an important decision. Rather than asking for a long-term commitment based on a proposal alone, we built a 45-day pilot exclusively for your brand.</div>
        </div>
        <div style="flex:1;border-left:1px solid var(--line);padding-left:60px">
          <div class="body">The purpose: let both teams work together, evaluate the creative process, measure audience response, and build real confidence — before either side commits further.</div>
        </div>
      </div>
    </div>
    ${foot('THE WHY', '02/10')}
  </div>`);

  // ---------- SLIDE 3: REELS ----------
  const reelItems = [
    'Creative concept development and content planning',
    'Professional on-location filming and creative direction',
    'Professional video editing and post-production',
    'Captions, music, and visual enhancements — Instagram-optimized',
  ];
  slides.push(`
  <div class="slide">
    ${logoTag}
    <div class="watermark-num" style="font-size:340px;right:-40px;bottom:-110px;opacity:.55">08</div>
    <div class="content">
      <div style="display:flex;justify-content:space-between;align-items:flex-start">
        <div>
          <div class="kicker beside-logo">45-Day Pilot Includes</div>
          <div class="h1" style="margin-top:10px">8 professional Instagram Reels, fully produced end-to-end.</div>
        </div>
        <div class="icon-chip" style="width:60px;height:60px;border-radius:14px">${ic.clapper}</div>
      </div>
      <div style="margin-top:32px;max-width:880px">
        ${reelItems.map((t,i)=>`<div class="rowline" style="padding:16px 0"><div class="ghost-idx">${String(i+1).padStart(2,'0')}</div><div class="body" style="padding-top:4px;font-size:19px">${t}</div></div>`).join('')}
      </div>
      <div class="tag" style="margin-top:20px">${ic.clapper}&nbsp; 8 Reels — Instagram-Optimized</div>
    </div>
    ${foot('DELIVERABLES — REELS', '03/10')}
  </div>`);

  // ---------- SLIDE 4: POSTS ----------
  const postItems = [
    'Creative design and/or professional photography',
    'Brand-focused visual direction',
    'Professional copywriting, engagement-focused captions',
    'Consistent visual identity across the account',
  ];
  slides.push(`
  <div class="slide">
    ${logoTag}
    <div class="glow" style="width:520px;height:520px;background:var(--accent-deep);bottom:-280px;right:-180px;"></div>
    <div class="content" style="flex-direction:row;align-items:center;gap:70px">
      <div style="flex:0 0 340px">
        <div class="watermark-num" style="font-size:260px;position:static;color:var(--bg3);opacity:1">04</div>
        <div class="icon-chip" style="width:60px;height:60px;border-radius:14px;margin-top:-18px">${ic.aperture}</div>
      </div>
      <div style="flex:1;border-left:1px solid var(--line);padding-left:60px">
        <div class="kicker">45-Day Pilot Includes</div>
        <div class="h2" style="margin-top:12px;max-width:640px">4 professional Instagram Posts, brand-directed and copywritten.</div>
        <div style="margin-top:36px;display:flex;flex-direction:column;gap:20px">
          ${postItems.map(t=>`<div style="display:flex;gap:14px;align-items:flex-start"><div style="margin-top:3px">${ic.check}</div><div class="body" style="font-size:19px">${t}</div></div>`).join('')}
        </div>
      </div>
    </div>
    ${foot('DELIVERABLES — POSTS', '04/10')}
  </div>`);

  // ---------- SLIDE 5: ACCOUNT MANAGEMENT ----------
  const mgmtItems = ['Content scheduling & publishing','Caption writing & hashtag strategy','Community engagement & monitoring','Performance tracking & strategic recommendations'];
  slides.push(`
  <div class="slide">
    ${logoTag}
    <div class="glow" style="width:520px;height:520px;background:var(--accent-deep);top:-240px;right:-160px;"></div>
    <div class="content">
      <div class="kicker beside-logo">Complimentary — Included At No Extra Cost</div>
      <div class="h1" style="margin-top:18px;max-width:820px">45 days of complete Instagram account management, included free.</div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:20px 60px;margin-top:48px;max-width:920px">
        ${mgmtItems.map(t=>`<div style="display:flex;gap:14px;align-items:flex-start"><div style="margin-top:3px">${ic.check}</div><div class="body" style="font-size:18px">${t}</div></div>`).join('')}
      </div>
      <div class="small" style="margin-top:32px">This lets you experience our complete approach to managing and developing your social presence — not just content, the whole system.</div>
    </div>
    ${foot('ACCOUNT MANAGEMENT', '05/10')}
  </div>`);

  // ---------- SLIDE 6: REPORTING TIMELINE ----------
  const reportSteps = [
    {d:'Day 15', t:'Initial Report', b:'Reach, engagement, content performance, audience response, early insights.'},
    {d:'Day 30', t:'Progress Report', b:'Performance trends, strongest content identified, strategic adjustments.'},
    {d:'Day 45', t:'Final Report', b:'Full review — reach, growth, best content, key learnings, next-phase recommendations.'},
  ];
  slides.push(`
  <div class="slide">
    ${logoTag}
    <div class="content">
      <div class="kicker beside-logo">Complete Transparency</div>
      <div class="h1" style="margin-top:10px">Three performance reports keep you informed — day 15, 30, and 45.</div>
      <div style="display:flex;margin-top:40px;position:relative">
        <div style="position:absolute;top:28px;left:0;right:0;height:2px;background:var(--line)"></div>
        ${reportSteps.map((s,i)=>`
          <div style="flex:1;position:relative;padding-right:32px">
            <div style="width:52px;height:52px;border-radius:50%;background:var(--bg2);border:2px solid var(--accent);display:flex;align-items:center;justify-content:center;position:relative;z-index:2">${ic.barchart}</div>
            <div class="kicker" style="margin-top:18px;color:var(--accent-bright)">${s.d}</div>
            <div class="h3" style="margin-top:6px">${s.t}</div>
            <div class="body" style="font-size:16px;margin-top:10px;max-width:32ch">${s.b}</div>
          </div>`).join('')}
      </div>
      <div class="divider" style="margin-top:28px"></div>
      <div style="display:flex;justify-content:space-between;align-items:center;margin-top:20px">
        <div class="tag">${ic.barchart}&nbsp; 3 Checkpoints Across 45 Days</div>
        <div class="body" style="font-size:16px;max-width:44ch;text-align:right;margin:0">No surprises at the end — you see the pilot working in real time, at every stage.</div>
      </div>
    </div>
    ${foot('PERFORMANCE REPORTING', '06/10')}
  </div>`);

  // ---------- SLIDE 7: 45 vs 30 DAYS (stat) ----------
  slides.push(`
  <div class="slide">
    ${logoTag}
    <div class="glow" style="width:600px;height:600px;background:var(--accent-deep);bottom:-260px;right:-200px;"></div>
    <div class="kicker" style="position:absolute;top:60px;left:201px;z-index:4">A Special Commitment To Your Brand</div>
    <div class="content" style="justify-content:center">
      <div style="display:flex;align-items:baseline;gap:36px;margin-top:28px">
        <div class="disp strike strike-thick" style="font-size:var(--s-mega);color:var(--faint)">30</div>
        <div style="width:44px">${ic.arrow}</div>
        <div class="disp" style="font-size:var(--s-mega);color:var(--accent-bright)">45</div>
        <div class="h2" style="max-width:280px;font-weight:600">days of service, same investment.</div>
      </div>
      <div class="body" style="margin-top:36px;font-size:20px;max-width:60ch">Our standard package runs one month. For this partnership, you receive an additional <strong style="color:var(--ink)">15 days at no extra charge</strong> — more time to create, test, optimize, and evaluate together.</div>
    </div>
    ${foot('EXTENDED TERM', '07/10')}
  </div>`);

  // ---------- SLIDE 8: PRICING (stat hero) ----------
  slides.push(`
  <div class="slide">
    ${logoTag}
    <div class="glow" style="width:700px;height:700px;background:var(--accent-deep);top:50%;left:50%;transform:translate(-50%,-50%);opacity:.35"></div>
    <div class="content" style="justify-content:center;align-items:center;text-align:center">
      <div class="kicker">Pilot Investment</div>
      <div style="display:flex;align-items:baseline;gap:22px;margin-top:22px">
        <div class="small strike" style="font-size:22px;color:var(--faint)">AED 45,000</div>
        <div class="tag">${ic.percent}&nbsp; 5% Partnership Discount</div>
      </div>
      <div class="disp" style="font-size:158px;margin-top:18px;color:var(--ink)">AED 42,750</div>
      <div class="body" style="margin-top:20px;max-width:56ch">A special one-time investment created specifically for this partnership — reflecting our commitment to giving your brand our highest professional standard, risk-free.</div>
    </div>
    ${foot('PILOT INVESTMENT', '08/10')}
  </div>`);

  // ---------- SLIDE 9: COMMITMENT (quote hero) ----------
  const commits = ['Our creativity.','Our professionalism.','Our responsiveness.','Our strategy.','Our commitment to your brand.'];
  slides.push(`
  <div class="slide">
    ${logoTag}
    <div class="glow" style="width:560px;height:560px;background:var(--accent-deep);top:-220px;left:-200px;"></div>
    <div class="watermark-num" style="font-size:420px;right:-60px;bottom:-160px;opacity:.4">&#x201D;</div>
    <div class="kicker" style="position:absolute;top:60px;left:201px;z-index:4">Our Commitment</div>
    <div class="content" style="justify-content:center">
      <div class="h1" style="margin-top:12px;max-width:760px">Our objective isn&#x2019;t simply to create content.</div>
      <div style="margin-top:28px;display:flex;flex-wrap:wrap;gap:14px 22px;max-width:840px">
        ${commits.map(c=>`<div class="h3" style="font-weight:500;color:var(--muted)">${c}</div>`).join('')}
      </div>
      <div class="h2" style="margin-top:20px;color:var(--accent-bright);max-width:760px">And, most importantly &#x2014; the results we can achieve together.</div>
      <div class="divider" style="margin-top:32px;max-width:840px"></div>
      <div class="body" style="margin-top:18px;font-size:17px;max-width:60ch">This is what the 45-day pilot is built to prove — not with words, but with a body of work you can measure.</div>
    </div>
    ${foot('OUR COMMITMENT', '09/10')}
  </div>`);

  // ---------- SLIDE 10: CLOSE / CTA ----------
  slides.push(`
  <div class="slide">
    ${logoTag}
    <div class="racebar"></div>
    <div class="content" style="justify-content:space-between">
      <div class="kicker beside-logo">Let&#x2019;s Begin</div>
      <div>
        ${ic.quote}
        <div class="h1" style="margin-top:18px;max-width:880px">We don&#x2019;t expect you to take our word for it. We&#x2019;d rather show you.</div>
        <div class="body" style="margin-top:22px;font-size:20px;max-width:60ch">At the end of the 45-day pilot, we review the results together and discuss the next stage based on your objectives and our recommendations.</div>
      </div>
      <div style="display:flex;justify-content:space-between;align-items:flex-end">
        <div class="disp" style="font-size:40px">Corsa Media</div>
        <div class="small" style="text-align:right">Creating. Managing. Measuring. Growing.</div>
      </div>
    </div>
  </div>`);

  const html = `<!doctype html><html><head><meta charset="utf-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>${css}</style></head><body>
${slides.join('\n')}
</body></html>`;

  fs.writeFileSync(OUT, html, 'utf8');
  console.log('Wrote', OUT, '—', slides.length, 'slides');
})();
