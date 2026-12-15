#!/usr/bin/env node
/**
 * build-gb-deck.js — Generates a PREMIUM HTML deck for Gracie Barra Dubai.
 * Real inlined SVG icons (Lucide + Simple Icons via fetch-icon.js).
 * Drenched dark theme, OKLCH palette, Anton + Inter, modular scale, triangle motif.
 */
const fs = require('fs');
const path = require('path');
const { inlineIcon } = require('./fetch-icon');

const OUT = 'C:/Users/jayso/Desktop/_gb_deck/gb-dubai-a4.html';
fs.mkdirSync(path.dirname(OUT), { recursive: true });

// ---- gather icons (white, crisp) ----
async function I(spec, size = 30, stroke = 1.75) {
  try { return await inlineIcon(spec, { color: '#FFFFFF', stroke, size }); }
  catch (e) { console.error('icon fail', spec, e.message); return ''; }
}
async function Ired(spec, size = 30, stroke = 1.75) {
  try { return await inlineIcon(spec, { color: '#E63A4F', stroke, size }); }
  catch (e) { return ''; }
}

(async () => {
  const ic = {
    // problem
    wifi:    await I('wifi-off', 26),
    cam:     await I('camera-off', 26),
    shuffle: await I('shuffle', 26),
    pin:     await I('map-pin', 26),
    // solution
    video:   await I('video', 28),
    film:    await I('clapperboard', 28),
    grid:    await I('layout-grid', 28),
    cal:     await I('calendar-clock', 28),
    aper:    await I('aperture', 28),
    // platforms (brand logos via simple-icons)
    ig:      await I('simple-icons:instagram', 38),
    tt:      await I('simple-icons:tiktok', 34),
    fb:      await I('simple-icons:facebook', 38),
    // deliverables
    reels:   await Ired('clapperboard', 24),
    carou:   await Ired('images', 24),
    photo:   await Ired('aperture', 24),
    caldot:  await Ired('calendar', 24),
    pen:     await Ired('pen-line', 24),
    chart:   await Ired('line-chart', 24),
    // why me
    award:   await I('award', 26),
    phone:   await I('smartphone', 26),
    globe:   await I('globe', 26),
    zap:     await I('zap', 26),
    // addons
    trophy:  await Ired('trophy', 22),
    medal:   await Ired('medal', 22),
    person:  await Ired('user-round', 22),
    calplus: await Ired('calendar-plus', 22),
    mega:    await Ired('megaphone', 22),
    users:   await Ired('users-round', 22),
    arrow:   await I('arrow-right', 22, 2),
  };

  // small triangle motif (GB) as inline svg
  const tri = (size, color) => `<svg width="${size}" height="${size}" viewBox="0 0 100 100" fill="${color}"><path d="M50 8 L92 86 L8 86 Z"/></svg>`;

  const css = `
:root{
  --red: oklch(0.58 0.20 23);
  --red-bright: oklch(0.64 0.22 25);
  --red-deep: oklch(0.40 0.16 24);
  --bg: oklch(0.17 0.02 25);
  --bg2: oklch(0.21 0.025 25);
  --ink: oklch(0.97 0.006 70);
  --muted: oklch(0.82 0.02 65);
  --faint: oklch(0.64 0.02 55);
  --gold: oklch(0.80 0.13 85);
  --line: oklch(0.34 0.02 30);
  /* modular scale, ratio 1.5, base 20 */
  --s-cap: 13px;
  --s-body: 19px;
  --s-h3: 29px;
  --s-h2: 44px;
  --s-h1: 66px;
  --s-disp: 132px;
  --s-mega: 168px;
}
*{margin:0;padding:0;box-sizing:border-box}
html,body{background:#0a0708}
.slide{
  width:1280px;height:905px;position:relative;overflow:hidden;
  background:var(--bg);color:var(--ink);
  font-family:'Inter',sans-serif;
  display:flex;flex-direction:column;
}
/* grain + glow layers */
.slide::before{
  content:'';position:absolute;inset:0;pointer-events:none;z-index:1;
  background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='120' height='120'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='2'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)' opacity='0.045'/%3E%3C/svg%3E");
  mix-blend-mode:overlay;
}
.glow{position:absolute;border-radius:50%;filter:blur(90px);opacity:.55;z-index:0;pointer-events:none}
.content{position:relative;z-index:2;width:100%;height:100%;padding:80px 80px;display:flex;flex-direction:column}
.kicker{font-size:var(--s-cap);font-weight:700;letter-spacing:.22em;text-transform:uppercase;color:var(--red-bright)}
.kicker.muted{color:var(--faint)}
.disp{font-family:'Anton',sans-serif;font-weight:400;line-height:.92;letter-spacing:-0.01em;text-transform:uppercase}
.h1{font-family:'Anton',sans-serif;font-size:var(--s-h1);line-height:.98;letter-spacing:-0.005em;text-transform:uppercase}
.h2{font-family:'Anton',sans-serif;font-size:var(--s-h2);line-height:1.0;text-transform:uppercase;letter-spacing:.005em}
.h3{font-weight:800;font-size:var(--s-h3);line-height:1.1;letter-spacing:-0.01em}
.body{font-size:var(--s-body);line-height:1.55;color:var(--muted);max-width:62ch;font-weight:400}
.small{font-size:var(--s-cap);line-height:1.5;color:var(--faint)}
.num{font-family:'Anton',sans-serif;color:var(--red-bright)}
.foot{position:absolute;left:72px;right:72px;bottom:30px;display:flex;justify-content:space-between;
  font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--faint);z-index:2}
.redbar{position:absolute;top:0;left:0;height:6px;width:100%;background:var(--red);z-index:3}
.tri-watermark{position:absolute;z-index:0;opacity:.05}
.divider{height:1px;background:var(--line);width:100%}
`;

  // ---------- SLIDE BUILDERS ----------
  const slides = [];

  // 1. COVER — drenched typographic
  slides.push(`
  <section class="slide">
    <div class="redbar"></div>
    <div class="glow" style="width:620px;height:620px;background:var(--red-deep);top:-180px;right:-160px"></div>
    <div class="glow" style="width:420px;height:420px;background:oklch(0.30 0.10 24);bottom:-160px;left:-120px;opacity:.4"></div>
    <div class="tri-watermark" style="bottom:-40px;right:40px">${tri(360,'var(--red)')}</div>
    <div class="content" style="justify-content:center;padding-bottom:96px">
      <div class="kicker">Content Partnership Proposal &nbsp;·&nbsp; 2025</div>
      <h1 class="disp" style="font-size:150px;margin-top:24px">YOUR MATS.<br>THEIR FEED.<br><span style="color:var(--red-bright)">OUR STORY.</span></h1>
      <p class="body" style="margin-top:30px;font-size:21px;max-width:54ch;color:oklch(0.86 0.015 65)">
        A dedicated content creator with real Jiu-Jitsu media experience, proposing a monthly
        retainer to document, grow and position all <b style="color:var(--ink)">10 Gracie Barra Dubai branches</b>
        across Instagram, TikTok and Facebook.
      </p>
      <div style="margin-top:26px;display:flex;align-items:center;gap:14px">
        <div style="width:42px;height:2px;background:var(--red-bright)"></div>
        <span style="font-weight:700;font-size:18px;letter-spacing:.01em">Your coaches teach. I make the world watch.</span>
      </div>
    </div>
    <div class="foot"><span>Gracie Barra Dubai</span><span>Social &amp; Content Proposal</span></div>
  </section>`);

  // 2. PROBLEM — editorial big-number list (NOT cards)
  const probs = [
    [ic.wifi, 'Inconsistent posting', 'Gaps destroy algorithm reach. With 10 branches and busy coaches, content falls through the cracks and accounts go cold.'],
    [ic.cam, 'Low-quality visuals', 'Shaky phone clips don’t reflect the world-class instruction on your mats — or the premium Gracie Barra name.'],
    [ic.shuffle, 'No unified strategy', '10 branches posting separately, no theme, no hooks, no storytelling. The brand reads fragmented instead of powerful.'],
    [ic.pin, 'Dubai market untapped', 'Thousands of expats, athletes and professionals are searching for BJJ right now. Your presence isn’t catching them.'],
  ];
  slides.push(`
  <section class="slide">
    <div class="redbar"></div>
    <div class="glow" style="width:500px;height:500px;background:var(--red-deep);top:-220px;left:40%;opacity:.35"></div>
    <div class="content">
      <div class="kicker">The Problem</div>
      <h2 class="h2" style="margin-top:12px;max-width:26ch">What’s holding Gracie Barra Dubai back online</h2>
      <div style="margin-top:18px;display:flex;flex-direction:column;gap:0;flex:1;justify-content:center">
        ${probs.map(([icon, t, d], i) => `
        <div style="display:grid;grid-template-columns:64px 52px 1fr;gap:22px;align-items:center;padding:15px 0;${i<probs.length-1?'border-bottom:1px solid var(--line)':''}">
          <span class="num" style="font-size:34px">0${i+1}</span>
          <div style="width:52px;height:52px;border:1px solid var(--line);border-radius:12px;display:flex;align-items:center;justify-content:center;background:var(--bg2)">${icon}</div>
          <div style="display:flex;align-items:baseline;gap:20px">
            <div class="h3" style="font-size:22px;flex:0 0 260px">${t}</div>
            <div class="body" style="font-size:15.5px;line-height:1.45;max-width:58ch">${d}</div>
          </div>
        </div>`).join('')}
      </div>
    </div>
    <div class="foot"><span>The Problem</span><span>02</span></div>
  </section>`);

  // 3. SOLUTION — numbered split rows
  const sol = [
    [ic.video, 'Weekend on-site filming', 'I rotate across all 10 branches every weekend — classes, rolling, drilling, belt promotions, open mats, instructor moments. Real energy, captured with intent.'],
    [ic.film, 'Reels & TikToks built to perform', 'Trending audio, hooks and BJJ-specific formats that reach beyond your following. Edited natively for both Reels and TikTok — not repurposed.'],
    [ic.grid, 'Carousels, memes & education', 'Technique breakdowns, beginner guides, BJJ culture, motivation — the shareable content that drives saves, shares and community growth.'],
    [ic.cal, 'Full remote posting & scheduling', 'I run the calendar, write every caption, apply hashtag research and post at optimal times across all three platforms. Set and forget.'],
    [ic.aper, 'Professional photography', 'High-quality stills of training, instructors, atmosphere and belt ceremonies — the imagery that builds trust in an image-driven market.'],
  ];
  slides.push(`
  <section class="slide">
    <div class="redbar"></div>
    <div class="glow" style="width:460px;height:460px;background:var(--red-deep);bottom:-200px;right:-120px;opacity:.4"></div>
    <div class="content">
      <div class="kicker">The Solution</div>
      <h2 class="h2" style="margin-top:12px;max-width:30ch">Everything handled. Every weekend.</h2>
      <div style="margin-top:14px;display:flex;flex-direction:column;flex:1;justify-content:center">
        ${sol.map(([icon, t, d], i) => `
        <div style="display:grid;grid-template-columns:64px 44px 1fr;gap:24px;align-items:center;padding:15px 0;${i<sol.length-1?'border-bottom:1px solid var(--line)':''}">
          <span class="num" style="font-size:30px">0${i+1}</span>
          <span>${icon}</span>
          <div style="display:flex;align-items:baseline;gap:18px">
            <div class="h3" style="font-size:21px;flex:0 0 300px">${t}</div>
            <div class="body" style="font-size:15.5px;line-height:1.5;max-width:60ch">${d}</div>
          </div>
        </div>`).join('')}
      </div>
    </div>
    <div class="foot"><span>The Solution</span><span>03</span></div>
  </section>`);

  // 4. PLATFORMS — 3 bold columns with brand logos
  const plat = [
    [ic.ig, 'Instagram', 'Reels · Carousels · Stories', 'Visual-first brand building and premium member acquisition in Dubai.'],
    [ic.tt, 'TikTok', 'Short-form · Trends · Hooks', 'The discovery engine — reaching people who don’t follow you yet.'],
    [ic.fb, 'Facebook', 'Community · Events · Reach', 'Family-oriented promotion, parent engagement and event reach.'],
  ];
  slides.push(`
  <section class="slide">
    <div class="redbar"></div>
    <div class="glow" style="width:520px;height:520px;background:var(--red-deep);top:-200px;left:-140px;opacity:.4"></div>
    <div class="content">
      <div class="kicker">Platforms</div>
      <h2 class="h2" style="margin-top:14px;max-width:22ch">Three platforms. One consistent brand voice.</h2>
      <p class="body" style="margin-top:14px;font-size:17px">Every piece is tailored to how each platform works, not cross-posted and hoped for.</p>
      <div style="margin-top:30px;display:grid;grid-template-columns:repeat(3,1fr);gap:34px;flex:1;align-content:center">
        ${plat.map(([icon, name, feat, d], i) => `
        <div style="border-top:3px solid var(--red);padding-top:30px;display:flex;flex-direction:column;gap:18px">
          <div style="width:78px;height:78px;border-radius:18px;background:var(--bg2);border:1px solid var(--line);display:flex;align-items:center;justify-content:center">${icon}</div>
          <div class="h3" style="font-size:32px">${name}</div>
          <div class="small" style="color:var(--red-bright);letter-spacing:.04em;font-weight:600;font-size:14px">${feat}</div>
          <div class="body" style="font-size:16.5px;max-width:30ch">${d}</div>
        </div>`).join('')}
      </div>
    </div>
    <div class="foot"><span>Platforms</span><span>04</span></div>
  </section>`);

  // 5. DELIVERABLES — asymmetric big-stat editorial
  const del = [
    ['12–20', ic.reels, 'Reels / TikToks', 'Edited, captioned, platform-optimised short-form'],
    ['8–12', ic.carou, 'Carousels', 'Technique tips, memes, culture & motivation'],
    ['40–80', ic.photo, 'Photos', 'Edited training, lifestyle & instructor stills'],
    ['1', ic.caldot, 'Content calendar', 'Monthly plan: themes, dates, hooks, post types'],
    ['100%', ic.pen, 'Captions & hashtags', 'Researched, Dubai-targeted copy, every post'],
    ['1', ic.chart, 'Analytics report', 'Reach, engagement, growth, top performers'],
  ];
  slides.push(`
  <section class="slide">
    <div class="redbar"></div>
    <div class="glow" style="width:480px;height:480px;background:var(--red-deep);bottom:-220px;left:30%;opacity:.35"></div>
    <div class="content">
      <div style="display:flex;justify-content:space-between;align-items:flex-end">
        <div>
          <div class="kicker">Monthly Deliverables</div>
          <h2 class="h2" style="margin-top:14px">What lands every single month</h2>
        </div>
        <div class="small" style="text-align:right;max-width:24ch">High-volume, high-quality output so your accounts are always active, always growing.</div>
      </div>
      <div style="margin-top:34px;flex:1;align-content:center;display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:var(--line);border:1px solid var(--line);max-height:560px">
        ${del.map(([num, icon, t, d]) => `
        <div style="background:var(--bg);padding:38px 30px;display:flex;flex-direction:column;gap:12px;min-height:260px;justify-content:center">
          <div style="display:flex;justify-content:space-between;align-items:flex-start">
            <span class="num" style="font-size:60px;line-height:.85">${num}</span>
            <span style="opacity:.9">${icon}</span>
          </div>
          <div class="h3" style="font-size:21px;margin-top:6px">${t}</div>
          <div class="small" style="font-size:13.5px;line-height:1.45">${d}</div>
        </div>`).join('')}
      </div>
    </div>
    <div class="foot"><span>Monthly Deliverables</span><span>05</span></div>
  </section>`);

  // 6. WHY ME — split editorial, large left statement + differentiated rows
  const why = [
    [ic.award, 'Real BJJ media experience', 'I’ve filmed and produced for academies and events. I know when to catch a guard pass, a belt ceremony, a quiet drilling moment.'],
    [ic.phone, 'Platform-native content', 'I study what performs in combat sports and build around proven formats, sounds and hooks — not generic templates.'],
    [ic.globe, 'Dubai market fluency', 'I understand Dubai’s multilingual, multicultural audience — expats, locals and athletes — and how to speak to all of them.'],
    [ic.zap, 'Zero effort from your team', 'I show up, shoot, edit and post. Your coaches stay on the mats. No briefs, no chasing, no stress.'],
  ];
  slides.push(`
  <section class="slide">
    <div class="redbar"></div>
    <div class="glow" style="width:520px;height:520px;background:var(--red-deep);top:-180px;right:-160px;opacity:.42"></div>
    <div class="content" style="flex-direction:row;gap:54px">
      <div style="flex:0 0 400px;display:flex;flex-direction:column;justify-content:center">
        <div class="kicker">Why Me</div>
        <h2 class="h1" style="font-size:46px;margin-top:16px;line-height:1.0">SOMEONE WHO KNOWS THE MATS &amp; THE ALGORITHM</h2>
        <p class="body" style="margin-top:24px;font-size:16px">Not a generic SMM who’ll google “what is Jiu-Jitsu.” I’ve been on the mats, filming them.</p>
      </div>
      <div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:22px">
        ${why.map(([icon, t, d]) => `
        <div style="display:grid;grid-template-columns:54px 1fr;gap:20px;align-items:start">
          <div style="width:54px;height:54px;border-radius:50%;background:var(--red);display:flex;align-items:center;justify-content:center">${icon}</div>
          <div>
            <div class="h3" style="font-size:22px">${t}</div>
            <div class="body" style="margin-top:5px;font-size:16px;max-width:54ch">${d}</div>
          </div>
        </div>`).join('')}
      </div>
    </div>
    <div class="foot"><span>Why Me</span><span>06</span></div>
  </section>`);

  // 7. PRICING — 3 tier, middle elevated
  const tiers = [
    ['Starter', 'AED 3,500', '1–2 branches', false, ['1 weekend shoot','6 Reels / TikToks','4 carousels / memes','20 edited photos','Captions & hashtags','Remote scheduling','Monthly report']],
    ['Growth', 'AED 7,000', 'up to 5 branches', true, ['2 weekend shoots','12 Reels / TikToks','8 carousels & memes','40 edited photos','Full content calendar','7-day remote posting','Stories content','Analytics report']],
    ['Elite', 'AED 12,000', 'all 10 branches', false, ['Every weekend, all branches','20 Reels / TikToks','12 carousels & memes','80 edited photos','Instructor spotlight series','Belt promo coverage','Bi-weekly strategy call','48hr priority turnaround']],
  ];
  slides.push(`
  <section class="slide">
    <div class="redbar"></div>
    <div class="content">
      <div style="display:flex;justify-content:space-between;align-items:flex-end">
        <div><div class="kicker">Rate Card · Dubai Market</div>
        <h2 class="h2" style="margin-top:12px">Monthly retainer packages</h2></div>
        <div class="small" style="max-width:30ch;text-align:right">All packages include weekend filming, editing, scheduling and remote posting across all three platforms.</div>
      </div>
      <div style="margin-top:44px;display:grid;grid-template-columns:repeat(3,1fr);gap:22px;flex:1">
        ${tiers.map(([name, price, scope, hot, feats]) => `
        <div style="position:relative;display:flex;flex-direction:column;padding:34px 26px 30px;border-radius:18px;
          background:${hot?'linear-gradient(165deg, var(--red-deep), oklch(0.24 0.05 24))':'var(--bg2)'};
          border:1px solid ${hot?'var(--red-bright)':'var(--line)'};
          box-shadow:${hot?'0 24px 60px -20px oklch(0.40 0.16 24 / .6)':'none'};
          ${hot?'transform:translateY(-12px)':''}">
          ${hot?`<div style="position:absolute;top:-13px;left:50%;transform:translateX(-50%);background:var(--red-bright);color:#fff;font-size:11px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;padding:6px 16px;border-radius:20px;white-space:nowrap;box-shadow:0 6px 16px -4px oklch(0.40 0.16 24 / .7)">Most Popular</div>`:''}
          <div class="small" style="letter-spacing:.16em;text-transform:uppercase;color:${hot?'var(--ink)':'var(--faint)'}">${name}</div>
          <div class="num" style="font-size:50px;margin-top:10px;color:${hot?'#fff':'var(--red-bright)'}">${price}</div>
          <div class="small" style="margin-top:2px">per month · ${scope}</div>
          <div class="divider" style="margin:18px 0;background:${hot?'oklch(0.50 0.10 24)':'var(--line)'}"></div>
          <div style="display:flex;flex-direction:column;gap:11px">
            ${feats.map(f=>`<div style="display:flex;gap:11px;align-items:center"><span style="flex:0 0 6px;width:6px;height:6px;border-radius:50%;background:var(--red-bright)"></span><span style="font-size:14.5px;color:${hot?'var(--ink)':'var(--muted)'}">${f}</span></div>`).join('')}
          </div>
        </div>`).join('')}
      </div>
    </div>
    <div class="foot"><span>Rate Card</span><span>07</span></div>
  </section>`);

  // 8. ADD-ONS — price list (two columns)
  const addons = [
    [ic.trophy, 'Competition & tournament coverage', 'Full-day filming, athlete highlights, results', 'AED 1,000 / event'],
    [ic.medal, 'Belt promotion highlight video', 'Short-form edit with music, text, emotion', 'AED 400 / video'],
    [ic.person, 'Instructor profile reel', 'Personal brand video — interview or action', 'AED 700 / reel'],
    [ic.calplus, 'Extra branch visit (weekday)', 'Additional shoot outside weekend schedule', 'AED 500 / visit'],
    [ic.mega, 'Paid ad creative', 'Asset optimised for paid IG / TikTok / FB', 'AED 600 / asset'],
    [ic.users, 'Kids program spotlight', 'Dedicated GB Kids shoot — high family appeal', 'AED 500 / session'],
  ];
  slides.push(`
  <section class="slide">
    <div class="redbar"></div>
    <div class="glow" style="width:420px;height:420px;background:var(--red-deep);top:-180px;right:30%;opacity:.32"></div>
    <div class="content">
      <div class="kicker">À La Carte</div>
      <h2 class="h2" style="margin-top:12px">Optional add-ons</h2>
      <p class="body" style="margin-top:12px;font-size:17px">Stack onto any package for events, campaigns or specific content needs.</p>
      <div style="margin-top:26px;display:grid;grid-template-columns:1fr 1fr;gap:8px 40px;flex:1;align-content:center">
        ${addons.map(([icon, t, d, price])=>`
        <div style="display:grid;grid-template-columns:46px 1fr 132px;gap:18px;align-items:center;padding:20px 0;border-bottom:1px solid var(--line)">
          <div style="width:46px;height:46px;border-radius:11px;background:var(--bg2);border:1px solid var(--line);display:flex;align-items:center;justify-content:center">${icon}</div>
          <div>
            <div class="h3" style="font-size:18px">${t}</div>
            <div class="small" style="margin-top:4px;font-size:13px">${d}</div>
          </div>
          <div class="num" style="font-size:19px;color:var(--red-bright);white-space:nowrap;text-align:right">${price}</div>
        </div>`).join('')}
      </div>
    </div>
    <div class="foot"><span>Add-Ons</span><span>08</span></div>
  </section>`);

  // 9. CTA — drenched red
  slides.push(`
  <section class="slide" style="background:linear-gradient(150deg, var(--red-deep), oklch(0.34 0.14 24))">
    <div class="glow" style="width:600px;height:600px;background:oklch(0.55 0.20 25);top:-200px;right:-160px;opacity:.5"></div>
    <div class="tri-watermark" style="bottom:-30px;left:30px;opacity:.08">${tri(320,'#fff')}</div>
    <div class="content" style="justify-content:center;align-items:flex-start">
      <div class="kicker" style="color:oklch(0.92 0.04 60)">Let’s begin</div>
      <h1 class="disp" style="font-size:128px;margin-top:18px;color:#fff">LET’S FILL<br>YOUR MATS.</h1>
      <p class="body" style="margin-top:26px;font-size:21px;color:oklch(0.94 0.02 60);max-width:50ch">
        Start with a free discovery call — or a no-commitment trial shoot at one branch,
        so you see the quality before you decide.
      </p>
      <div style="margin-top:34px;display:inline-flex;align-items:center;gap:16px;background:#fff;color:oklch(0.30 0.14 24);
        padding:18px 30px;border-radius:14px;font-weight:800;font-size:18px;letter-spacing:.01em">
        Book a free discovery call ${ic.arrow.replace(/#FFFFFF/g,'oklch(0.30 0.14 24)')}
      </div>
      <div class="small" style="margin-top:30px;color:oklch(0.96 0.02 70);letter-spacing:.04em;font-size:14px">
        Portfolio available on request &nbsp;·&nbsp; Available weekends &nbsp;·&nbsp; Based in Dubai &nbsp;·&nbsp; Ready to start immediately
      </div>
    </div>
    <div class="foot" style="color:oklch(0.88 0.03 60)"><span>Gracie Barra Dubai</span><span>Prepared 2025 · Confidential</span></div>
  </section>`);

  const html = `<!doctype html><html lang="en"><head><meta charset="utf-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>${css}</style></head><body>
${slides.join('\n')}
</body></html>`;

  fs.writeFileSync(OUT, html);
  console.log('Wrote', OUT, '(' + slides.length + ' slides)');
})();
