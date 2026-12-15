---
name: deck-master
description: "Master professional deck/presentation skill. Triggers on: pitch deck, sales deck, strategy deck, keynote, investor deck, conference talk, slide design, presentation, 'make me a deck', 'build slides'. Combines consultant-grade structure (McKinsey/BCG Pyramid Principle), presentation psychology (Cialdini, cognitive load, peak-end rule), professional visual design systems, and slide-by-slide blueprints for every deck type. Outputs via pptx skill pipeline (pptxgenjs or template editing). NOT generic AI slides — real design craft with action titles, vertical/horizontal logic, and professional typography."
---

# DECK MASTER — Professional Presentation Skill

> ⛔ **MANDATORY GATE — READ FIRST, NO EXCEPTION:** Para sa ANUMANG premium visual output
> (deck/poster/social/graphic/brand board), sundin ang
> `C:\Users\jayso\.claude\PREMIUM-DESIGN-MASTERPLAN.md`. Announce "Premium protocol active"
> at sundin ang STEP 0-6. **BAWAL ang python-pptx + PIL-drawn icons para sa premium look** —
> yan ang dahilan ng cheap output dati. Premium = HTML/CSS + real fonts + real SVG icons,
> rendered via Playwright, na may visual QA loop. Tools nasa `deck-master/tools/`:
> `build-*.js` boilerplate · `fetch-icon.js` (Lucide/Iconify, BAWAL PIL) · `render-deck.js` (Playwright PNG/PDF).
>
> **3-GATE FLOW (hindi pwedeng laktawan):**
> 1. **DIRECTION** — lock OKLCH palette, theme-via-scene, display+body font pairing, modular ratio, grid, motif, 3-4 layout patterns. Walang build kung wala ito.
> 2. **TYPE** — apply typography-pro numerics (scale/leading/tracking/measure).
> 3. **QA** — render to PNG → TINGNAN + visual subagent (fresh eyes) → score Premium Rubric (`knowledge/PREMIUM-RUBRIC.md`, 10 criteria, lahat ≥4) → fix loop. WALANG "tapos" kung di pasa.
>
> Absolute bans: identical card grids · PIL icons · gradient text · side-stripe borders · emoji-as-icons · pure #000/#fff · Calibri/Arial default · flat hierarchy.

---

> This skill is the BRAIN (strategy + structure + psychology + design rules).
> The premium pipeline (`PREMIUM-DESIGN-MASTERPLAN.md` + `tools/`) is the HANDS.
> For native .pptx editing specifically, the `pptx` skill is the fallback hands.

---

## PHASE 0: INTAKE — Understand Before Building

Before touching a single slide, extract these from the user's request (ask ONLY if genuinely ambiguous):

| Question | Why It Matters |
|---|---|
| **Deck type** (pitch/sales/strategy/keynote/academic/internal) | Determines structure blueprint |
| **Audience** (investors/C-suite/team/customers/conference) | Determines density, formality, persuasion angle |
| **Delivery mode** (presented live OR sent as leave-behind) | Completely different design rules |
| **Core message** (one sentence: what must the audience DO after?) | Every slide traces back to this |
| **Time constraint** (5 min / 10 min / 20 min / no limit) | 1 slide per minute maximum |
| **Brand/visual constraints** (colors, fonts, logo, existing template?) | Design system inputs |

### Presented vs. Leave-Behind — NEVER MIX

| Aspect | Presented (Live) | Leave-Behind (Read Alone) |
|---|---|---|
| Text density | Minimal — keywords, not sentences | Detailed — self-explanatory paragraphs |
| Visuals | Large, dominant images/charts | Supporting illustrations |
| Without presenter | Incomplete — intentionally | Must stand alone completely |
| Font size | 24pt+ body (room distance) | 14pt+ body (screen/print reading) |
| Speaker notes | Heavy — the real script lives here | Light or none |
| Design for | Glancing at distance | Close reading |

---

## PHASE 1: STORY ARCHITECTURE (The Ghost Deck)

### The Ghost Deck Method (Consulting Gold Standard)

**Time allocation**: 40% story architecture, 30% content/analysis, 30% visual design.

Write ALL slide titles FIRST as complete sentences. Review as a story. Only THEN fill content.

### Action Titles — The #1 Rule That Separates Pro From Amateur

Every slide title is a **complete sentence stating the takeaway** — NEVER a topic label.

| AMATEUR (Topic Label) | PRO (Action Title) |
|---|---|
| "Market Overview" | "German market growing 12% annually, 3x faster than US" |
| "Q3 Financial Performance" | "Q3 revenue dropped 14% due to APAC supply chain bottlenecks" |
| "Customer Feedback" | "78% of churned users cite onboarding friction as primary reason" |
| "Our Solution" | "Automated pipeline cuts deployment time from 3 days to 4 hours" |
| "Results" | "Treatment group showed 34% higher retention across all cohorts" |
| "Team" | "Three ex-Stripe engineers with 40 years combined payments experience" |

**Rules**:
- Maximum 15 words, never exceeding 2 lines
- Active voice, specific, quantitative when possible
- Must pass the **"So What?" test** — would a busy executive care?
- **Ghost Deck Test**: reading ONLY titles tells the complete argument

### Narrative Spine — Choose ONE Per Deck

**1. SCR (Situation → Complication → Resolution)** — Consulting standard
- Situation: "Here's what we know / current state"
- Complication: "Here's the problem / what changed / what's missing"
- Resolution: "Here's what to do about it"
- Best for: strategy decks, internal recommendations, problem-solving

**2. Problem → Cost → Solution → Proof → CTA** — Sales standard
- Problem: their pain, named specifically
- Cost: what inaction costs (quantified)
- Solution: how you fix it
- Proof: case studies, metrics, logos
- CTA: explicit next step
- Best for: sales decks, proposals, client pitches

**3. Answer First → Evidence → Implications** — Executive standard
- Lead with recommendation
- Support with data
- Close with "what this means for us"
- Best for: board updates, senior leadership, time-pressured audiences

**4. Before → Tension → After** — Storytelling standard
- Show the old world
- Build tension around the gap/pain
- Reveal the transformation
- Best for: keynotes, product launches, brand presentations

**5. Funnel Narrative** — Academic/Research standard
- Broad context → narrow to specific gap → approach → findings → implications
- Best for: conference talks, research presentations, technical deep-dives

### Horizontal Logic Check

After writing all titles, read them in sequence. Ask:
- Does each title make the next feel like a natural consequence?
- Could any slide be freely moved without breaking the argument? (If yes → it's misplaced)
- Does the full title sequence tell a complete, persuasive story?

---

## PHASE 2: SLIDE CONTENT (Vertical Logic)

### The Vertical Logic Rule

Every element on a slide must PROVE the action title. Not "relate to" — PROVE.

Point at any bullet, chart, or image. Ask "so what?" If you can't connect it directly to the title in one sentence, remove it.

### Content Density by Slide Type

| Slide Type | Max Bullets | Max Words | Visual Required? |
|---|---|---|---|
| Cover/Title | 0 | 15 | Yes — visual motif |
| Section Divider | 0-1 | 10 | Yes — accent treatment |
| Argument Slide | 3-5 | 40-60 | Yes — chart/icon/image |
| Data Slide | 1-2 | 20-30 | Yes — chart is the point |
| Quote/Stat Hero | 1 | 15 | The number/quote IS the visual |
| Summary/CTA | 3-5 | 30-50 | Optional |

### Evidence Hierarchy (Strongest → Weakest)

1. **Your own data** — metrics, experiments, analytics
2. **Customer proof** — case studies, testimonials, logos
3. **Third-party research** — analyst reports, academic studies
4. **Industry benchmarks** — market data, competitor analysis
5. **Expert quotes** — named authorities
6. **Analogies/frameworks** — mental models (weakest alone, powerful when combined with data)

### Source Everything

Every data point needs attribution. Format: `Source: [Name], [Year]` in 9-10pt at slide bottom.

---

## PHASE 3: VISUAL DESIGN SYSTEM

### Style Selection — Match Content, Not Personal Preference

| Style | Corner Radius | Spacing | Best For |
|---|---|---|---|
| **Sharp & Compact** | 0-2px | Tight | Finance, data-heavy, consulting |
| **Soft & Balanced** | 4-8px | Moderate | Corporate, B2B, strategy |
| **Rounded & Spacious** | 8-16px | Relaxed | Product, marketing, SaaS |
| **Pill & Airy** | 16-32px | Open | Premium brand, luxury, launches |

### Typography Specifications

**Font Pairing** (pick ONE pair, use consistently):

| Header | Body | Vibe |
|---|---|---|
| Georgia | Calibri | Classic corporate |
| Arial Black | Arial | Bold modern |
| Trebuchet MS | Calibri | Consulting (BCG-style) |
| Calibri Bold | Calibri Light | Clean Microsoft |
| Impact | Arial | High-energy, startup |
| Palatino | Garamond | Premium, editorial |

**Size Scale**:

| Element | Presented Live | Leave-Behind |
|---|---|---|
| Cover title | 44-72pt bold | 36-48pt bold |
| Slide title (action title) | 28-36pt bold | 20-28pt bold |
| Subtitle | 18-24pt | 16-20pt |
| Body text | 18-24pt | 14-16pt |
| Stat callout (hero number) | 60-96pt bold | 48-72pt bold |
| Bullet text | 18-22pt | 14-16pt |
| Caption/source | 10-12pt muted | 9-11pt muted |
| Speaker notes | 12-14pt | N/A |

**Hard Rules**:
- Body text and captions NEVER bold — bold is for titles/headings only
- Left-align body text — NEVER center paragraphs or bullet lists (center only titles)
- Max 2 font families in entire deck
- Line spacing: 1.15-1.3
- Line length: 8-12 words / 45-90 characters max

### Color System

**Build a 5-color system** (not random colors):

| Role | Usage | Weight |
|---|---|---|
| **Primary** | Backgrounds, key elements | 60% |
| **Secondary** | Supporting elements, cards | 25% |
| **Accent** | CTAs, highlights, key data | 10% |
| **Text** | Body copy, titles | — |
| **Muted** | Captions, dividers, subtle elements | 5% |

**Curated Palettes** (topic-matched, not generic):

| Theme | Primary | Secondary | Accent | Best For |
|---|---|---|---|---|
| Midnight Executive | `#1E2761` | `#CADCFC` | `#FFFFFF` | Finance, enterprise |
| Forest Growth | `#2C5F2D` | `#97BC62` | `#F5F5F5` | Sustainability, health |
| Coral Energy | `#F96167` | `#F9E795` | `#2F3C7E` | Startup, consumer |
| Warm Terracotta | `#B85042` | `#E7E8D1` | `#A7BEAE` | Premium, lifestyle |
| Ocean Deep | `#065A82` | `#1C7293` | `#21295C` | Technology, SaaS |
| Charcoal Minimal | `#36454F` | `#F2F2F2` | `#212121` | Consulting, strategy |
| Teal Trust | `#028090` | `#00A896` | `#02C39A` | Healthcare, fintech |
| Berry Prestige | `#6D2E46` | `#A26769` | `#ECE2D0` | Luxury, fashion |
| Sage Calm | `#84B59F` | `#69A297` | `#50808E` | Wellness, education |
| Cherry Bold | `#990011` | `#FCF6F5` | `#2F3C7E` | High-impact, urgency |

**Color Psychology** (choose deliberately):
- Blue → trust, stability (corporate/fintech)
- Red → urgency, passion (CTAs, critical data)
- Green → growth, health (sustainability)
- Black/white → premium quality
- Orange → energy, creativity (startup, marketing)

### Layout Grid (16:9 / 10" x 5.625")

| Spec | Value |
|---|---|
| Page margin | 0.5" all sides |
| Card/block padding | 0.2-0.4" |
| Gap between blocks | 0.3-0.5" |
| Icon-to-text gap | 0.1-0.15" |
| Title zone | Top 1.2-1.5" |
| Content zone | Middle 3.5-4" |
| Footer zone | Bottom 0.3-0.5" |

**White Space Rule**: If you can't point to intentional breathing room on every slide, the slide is too crowded. Empty space draws attention to what matters.

---

## PHASE 4: SLIDE TYPE LIBRARY

### Universal Types (Mix and Match)

| Type | Content | Key Design Rule |
|---|---|---|
| **Cover** | Title + subtitle + date + visual motif | Asymmetric layout, bold type, set the tone |
| **Section Divider** | Section name + optional subtext | Full-bleed color or image, minimal text |
| **Argument** | Action title + 3-5 proving points | Left-align bullets, visual element right |
| **Two-Column** | Parallel content (text + image OR comparison) | Equal or 60/40 split |
| **Data Viz** | Chart + action-title takeaway | Chart dominates, annotation highlights key |
| **Comparison** | Side-by-side (A vs B, Before/After) | Consistent structure, highlight winner |
| **Timeline/Process** | Sequential steps with flow | Numbered, horizontal or vertical, clear direction |
| **Stat Hero** | One massive number + context sentence | 60-96pt number, minimal everything else |
| **Quote Hero** | Powerful quote + attribution | Large centered quote, small attribution |
| **Image Showcase** | Hero image with minimal overlay text | Image fills 60-80% of slide |
| **Three-Column** | Three parallel concepts/pillars | Equal columns with icons |
| **Four-Card Grid** | 2x2 layout for related items | Cards with consistent structure |
| **Summary/CTA** | 3-5 takeaways + next step | Dark background, strong close |

### Layout Variation Rule

**NEVER repeat the same layout on consecutive slides.** Rotate between at least 3-4 different types. Monotonous layouts = audience checks out.

---

## PHASE 5: DECK BLUEPRINTS

### Blueprint A: Investor Pitch Deck (10-12 slides)

| # | Slide | Action Title Pattern | Content |
|---|---|---|---|
| 1 | Cover | Company name + one-line value prop | Logo, tagline, date |
| 2 | Problem | "[Specific pain] costs [audience] $[X] annually" | Pain quantified, relatable scenario |
| 3 | Solution | "[Product] eliminates [pain] by [mechanism]" | How it works in one visual |
| 4 | Market | "$[X]B market growing [Y]% — [segment] is underserved" | TAM/SAM/SOM visual |
| 5 | Product | "[Feature] delivers [outcome] in [timeframe]" | Screenshots, workflow, demo |
| 6 | Business Model | "[Customer type] pays $[X]/[unit] for [value]" | Revenue mechanics diagram |
| 7 | Traction | "[Metric] grew [X]% in [period], proving [thesis]" | MRR chart, user growth, logos |
| 8 | Go-to-Market | "[Channel] delivers [CAC] with [conversion]% close rate" | Funnel or channel diagram |
| 9 | Team | "[X] years combined [domain] experience from [notable cos]" | Photos, titles, key credentials |
| 10 | Financials | "Path to $[X]M revenue by [year] with [X]% margins" | 3-year projection chart |
| 11 | The Ask | "Raising $[X] to achieve [milestone] by [date]" | Use of funds breakdown |
| 12 | Appendix | — | Detailed team, SWOT, metrics backup |

### Blueprint B: Sales Deck (8-10 slides)

| # | Slide | Action Title Pattern |
|---|---|---|
| 1 | Cover | Your name + prospect's name/logo |
| 2 | Their Problem | "[Prospect's pain] is costing them [quantified impact]" |
| 3 | Cost of Inaction | "Every month without a solution means $[X] in [lost metric]" |
| 4 | Solution | "[Product] solves [problem] through [3 key mechanisms]" |
| 5 | How It Works | "[X]-step process from [current state] to [desired state]" |
| 6 | Case Study 1 | "[Similar company] achieved [result] in [timeframe]" |
| 7 | Case Study 2 | "[Another company] saw [X]% improvement in [metric]" |
| 8 | Pricing | "Three tiers designed for [prospect's scale]" |
| 9 | Next Steps | "Start with [specific action] — [timeline] to first results" |

### Blueprint C: Strategy/Consulting Deck (15-25 slides)

| Section | Slides | Purpose |
|---|---|---|
| Cover | 1 | Title, date, confidentiality |
| Executive Summary | 1-2 | Recommendation stated upfront — if the CEO reads only this, they get the answer |
| Situation | 2-3 | Current state, relevant context, baseline data |
| Complication | 2-3 | Problem, gap, opportunity — with evidence |
| Analysis | 4-6 | Deep-dive evidence supporting the resolution |
| Resolution | 3-4 | Recommended path, options evaluated, preferred choice |
| Implementation | 2-3 | Roadmap, timeline, resource requirements, milestones |
| Closing/CTA | 1 | Decision required, next steps, accountability |
| Appendix | As needed | Backup analysis, methodology, detailed data |

### Blueprint D: Keynote/Conference Talk (10-20 slides)

| Section | Slides | Rule |
|---|---|---|
| Hook | 1-2 | Surprising fact, provocative question, or striking visual — NO "Hello, I'm..." |
| Context | 2-3 | Why this matters NOW, why this audience |
| Core Argument | 5-10 | Three pillars/chapters, each with evidence + story |
| Climax | 1-2 | The "aha" moment — peak emotional/intellectual intensity |
| Resolution | 1-2 | What changes because of this insight |
| CTA/Close | 1 | Single clear action or memorable final line |

**Timing**: Max 1 slide per minute. 10-min talk = 8-10 slides. 20-min = 15-18.

### Blueprint E: Academic/Research Talk

| Section | Slides |
|---|---|
| Title | 1 (statement or question title, author, affiliation, venue) |
| Motivation | 1-2 (why the problem matters, gap in literature) |
| Research Question | 1 (must stand alone, explicit and precise) |
| Methods | 1-2 (only what's needed to evaluate findings; details to appendix) |
| Results | 1 per major finding (action title states the finding; one exhibit annotated) |
| Discussion | 1-2 (interpret, connect to RQ, limitations) |
| Conclusions | 1 (2-4 bullet takeaways — STAYS ON SCREEN during Q&A) |
| References | 1 |
| Appendix | Pre-built Q&A slides for anticipated questions |

---

## PHASE 6: PSYCHOLOGY LAYER (Applied to Every Slide)

### Attention Management

- **Primacy + Recency**: Pack critical messages into opening and closing (audiences remember beginnings and endings)
- **7-10 Minute Reset**: After 7-10 minutes, attention drops. Insert variety: new topic, video, question, anecdote, visual shift
- **One Idea Per Slide**: Competing ideas split attention — the brain processes one thing well or two things poorly
- **Visuals > Text**: Images processed 60,000x faster than text. Use them.

### Cognitive Load Reduction

- **Chunk information**: Break complex concepts into sequential small pieces, not all-at-once dumps
- **Keywords > paragraphs**: Minimal slide text forces the presenter to speak (which is the point)
- **Analogies reduce strain**: Connect unfamiliar concepts to familiar mental models
- **Signal > noise**: Every element either supports the message or is noise — remove noise ruthlessly
- **Progressive disclosure**: Reveal complexity gradually, not all at once

### Memory Anchoring

- **Rule of Three**: Organize around triads — people retain threes better than fours or fives
- **Strategic repetition**: Reinforce 2-3 core messages through varied formats (visual, verbal, data) spaced throughout
- **Memory anchors**: Create recurring visual/verbal cues tied to key points (a metaphor, a color, an icon)
- **Peak-End Rule**: Experiences judged by most intense moment + ending — craft powerful closes

### Persuasion Triggers (Cialdini + Framing)

| Trigger | Slide Application |
|---|---|
| **Social Proof** | Logos, testimonials, "X companies already use..." |
| **Authority** | Expert quotes, research citations, credentials |
| **Scarcity/Urgency** | "Window closing," limited availability, cost-of-delay |
| **Reciprocity** | Give insight/value before asking for anything |
| **Loss Aversion** | Frame as "avoiding $X loss" not "gaining $X" (2x stronger) |
| **Framing** | "90% success rate" not "10% failure rate" |
| **Anchoring** | Present large number first, then your smaller ask seems reasonable |

### Emotional Architecture of a Deck

```
Slide 1-2:   CURIOSITY (hook, surprising fact, question)
Slide 3-4:   TENSION (problem, pain, stakes)
Slide 5-7:   HOPE (solution, mechanism, "how")
Slide 8-9:   TRUST (proof, results, social proof)
Slide 10:    CONFIDENCE (summary, clear path forward)
Slide 11:    ACTION (specific CTA, urgency)
```

---

## PHASE 7: QUALITY GATES

### Gate 1: Ghost Deck Review (Before Any Content)

Read all action titles in sequence. Check:
- [ ] Each title is a complete sentence with a takeaway (not a topic label)
- [ ] Titles tell a coherent story when read alone
- [ ] SCR/narrative spine is clear
- [ ] No title uses "and" (split into two slides if it does)
- [ ] Every title passes the "So What?" test
- [ ] Slide count matches time constraint (1 per minute max)

### Gate 2: Content Review (Before Design)

For each slide:
- [ ] Every bullet PROVES the title (vertical logic)
- [ ] Data claims have source attribution
- [ ] No slide exceeds 60 words of body text (presented) / 120 words (leave-behind)
- [ ] Evidence hierarchy respected (own data > case studies > third-party > quotes)

### Gate 3: Visual Review (Before Delivery)

- [ ] No consecutive slides share the same layout
- [ ] Color palette is consistent (max 4 colors + text)
- [ ] Font sizes follow the scale (no random sizing)
- [ ] White space is intentional on every slide
- [ ] All elements align to grid
- [ ] Title position is identical across all slides
- [ ] No decorative elements that don't support the message
- [ ] No 3D charts, no clip art, no generic stock photos
- [ ] No accent lines under titles (AI-generated hallmark — use whitespace instead)
- [ ] Charts have axis labels, units, source lines

### Gate 4: The 60-Second Test

Each slide should be presentable in 60 seconds or less. If a slide needs more time, it's trying to do too much — split it.

### Gate 5: The Executive Flip Test

Give the deck to someone who reads ONLY the titles. Can they:
- Understand the argument?
- Know what's being recommended?
- Decide whether to act?

If no → rewrite titles until yes.

---

## ANTI-PATTERNS — What Makes Decks Look Amateur

| Amateur Move | Pro Alternative |
|---|---|
| Topic titles ("Market Overview") | Action titles ("Market growing 12% annually") |
| Wall of text | Keywords + speaker notes |
| Same layout every slide | Rotate 3-4+ layout types |
| Random colors | Deliberate 5-color system |
| Clip art / generic stock | Custom icons, real photos, data viz |
| 3D charts | Clean 2D with annotations |
| Accent lines under titles | Whitespace or background color |
| Center-aligned body text | Left-aligned always |
| Decorative animations | Simple fade or none |
| Reading slides aloud | Slides support speech, don't replace it |
| "Any questions?" as final slide | Strong closing statement + CTA |
| No source citations | Every data point attributed |
| Comic Sans / Papyrus / decorative fonts | Professional sans-serif pairs |
| Too many fonts (3+) | Max 2 font families |
| Low-contrast text | Strong contrast, test in grayscale |
| Cramming every inch | Intentional white space |
| Building one deck for presenting AND reading | Build two versions or choose one mode |

---

## EXECUTION PIPELINE

```
1. INTAKE     → Extract deck type, audience, delivery mode, core message, time, brand
2. NARRATIVE  → Choose spine (SCR/Sales/Executive/Story), write ghost deck (titles only)
3. GATE 1     → Review titles — coherent story? "So What?" pass? Flip test?
4. CONTENT    → Fill each slide: bullets that PROVE title, sources, evidence hierarchy
5. GATE 2     → Vertical logic check, word count, source attribution
6. DESIGN     → Apply style, palette, typography, layout rotation, slide types
7. BUILD      → Invoke pptx skill (pptxgenjs for scratch, template editing for branded)
8. GATE 3     → Visual review via thumbnail rendering + subagent inspection
9. GATE 4-5   → 60-second test, executive flip test
10. DELIVER   → Final file + brief summary of assumptions
```

---

## QUICK REFERENCE: CONSULTING QUALITY CHECKLIST

- [ ] Action titles (complete sentences, <=15 words, active voice)
- [ ] Ghost deck reads as coherent argument
- [ ] SCR narrative spine identifiable
- [ ] One message per slide
- [ ] Every element proves the title (vertical logic)
- [ ] Every data point has a source
- [ ] No decorative elements
- [ ] Professional typography (2 fonts, correct scale)
- [ ] Consistent color system (<=4 colors)
- [ ] Layout varies across slides
- [ ] White space is intentional
- [ ] Charts annotated with takeaway callouts
- [ ] 60 seconds per slide maximum
- [ ] Speaker notes contain the real script (for presented decks)
- [ ] Appendix has backup slides for anticipated questions
