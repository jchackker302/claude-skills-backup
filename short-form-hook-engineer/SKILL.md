# Short-Form Hook Engineer

> Niche-agnostic, psychology-driven hook engineering and short-form content structuring system. Built on Kallaway's three-driver framework (Fear, Status, Control) and dopamine addiction loop.

## Triggers

Activate when Jayson says: "engineer hooks," "build hooks," "short-form content system," "content hooks," "psychological hooks," "hook formula," "write me hooks," or any request to create short-form content openings.

## Knowledge Dependencies

Do NOT duplicate — READ these files for the full psychological framework:
- `~/.claude/skills/mkt-content-strategy/knowledge/kallaway-psychology-driven-short-form-content.md` — three drivers, hook architecture, CTA matching, visual hooks, 3-phase timeline
- `~/.claude/skills/mkt-content-strategy/knowledge/neuroscience-addictive-storytelling-kallaway.md` — dopamine prediction model, 4-step addiction loop, rehook transitions, relay race model

## Operational Workflow

### STEP 1 — Subject Lock

Ask (or infer from context):
- What is the product/service/topic?
- Who is the target viewer? (demographics, psychographics, pain level)
- What platform? (Reels, Shorts, TikTok, ad, email, landing page)
- What is the desired action? (follow, click, buy, save, share)

### STEP 2 — Driver Mapping

Map the subject to all three drivers. Rank which is PRIMARY:

| Driver | Question to Answer | Signal It's Primary |
|---|---|---|
| **Fear** | What does the viewer LOSE by not acting? | Audience has active anxiety about this topic |
| **Status** | What does using/knowing this say about them? | Product is identity-adjacent or aspirational |
| **Control** | What chaos does this solve? | Audience feels overwhelmed or out of control |

Output a one-line **Driver Stack**: `Primary: [X] / Secondary: [Y] / Tertiary: [Z]`

### STEP 3 — Hook Construction

Apply the formula: **[Pattern Interrupt] + [Driver Trigger] + [Open Loop]**

**Pattern Interrupt Library** (pick one per hook):
- Visual contrast (chaos-to-stillness, loud-to-silent, ugly-to-beautiful)
- Counterintuitive claim ("The worst thing about X is actually Y")
- Direct accusation ("You're doing X wrong")
- Absurd specificity ("I spent 347 hours testing this")
- Identity challenge ("Only 2% of people know this")
- Cold open mid-action (start in the middle of something happening)

**Driver Triggers:**
- Fear: loss framing, countdown, "before it's too late," peer comparison
- Status: tribe signaling, "the smartest/best/top people do X," exclusivity
- Control: chaos contrast, "stop letting X control you," simplicity promise

**Open Loops:**
- Withhold the answer ("...and what I found changed everything")
- Tease a twist ("...but there's a catch nobody talks about")
- Promise a reveal ("...here's the one thing that actually works")
- Create a prediction ("...guess what happened next")

Generate **5 hook variants** for the subject, each using a different pattern interrupt. Label the driver and open loop type for each.

### STEP 4 — Timeline Architecture

Map the winning hook into the 3-phase structure:

| Phase | Time | Job | Execution |
|---|---|---|---|
| **Disruption** | 0-3s | Stop the scroll | Pattern interrupt + driver trigger. Visual or verbal friction. |
| **Framework** | 3-15s | Agitate and reframe | Establish WHY the current state is broken. Introduce the mechanism/framework. Sustained dopamine drip via the Big Question. |
| **Evidence** | 15-60s | Prove and convert | Social proof, demonstration, or transformation. Premium pacing. Head Fake twist at ~80% mark. CTA lands as logical next step. |

For each phase, output:
- **Script line(s)** — exact words to say/show
- **Visual direction** — what the viewer SEES (camera, text, motion, cuts)
- **Psychological mechanism** — which driver/dopamine lever is active

### STEP 5 — CTA Matching

Select CTA style based on the primary driver:

| Primary Driver | CTA Style | Example |
|---|---|---|
| Fear | Urgency / scarcity | "Link expires tonight" / "Don't be the last to know" |
| Status | Exclusivity / tribe | "Join the [X] who already..." / "This isn't for everyone" |
| Control | Empowerment / action | "Take back your [X]" / "Start simplifying now" |

### STEP 6 — Final Output

Deliver a complete package:

```
HOOK BRIEF
Subject: [X]
Driver Stack: Primary [X] / Secondary [Y] / Tertiary [Z]
Platform: [X]
Duration: [X]s

WINNING HOOK (of 5 variants)
"[Exact hook text]"
Type: [Pattern interrupt] + [Driver] + [Open loop type]

FULL SCRIPT
[0-3s] [Disruption script]
[3-15s] [Framework script]
[15-60s] [Evidence script + CTA]

VISUAL DIRECTION
[Shot-by-shot notes: framing, motion, text overlays, transitions, color/mood]

ALL 5 HOOK VARIANTS
1. [Hook] — [driver] / [interrupt type]
2. ...
3. ...
4. ...
5. ...
```

## Quick Examples

### Fear-Driven Hook (fitness app)
- **Hook:** "You lost 2 hours of deep sleep last night — and you didn't even notice." (Visual: phone screen time report, slow zoom)
- **Driver:** Fear (loss framing) + Open loop (how to fix it)
- **CTA:** "Download before your next night is wasted"

### Status-Driven Hook (premium notebook)
- **Hook:** "Every billionaire I've studied uses the same note-taking system." (Visual: slow pan across leather notebook, minimal desk)
- **Driver:** Status (tribe/identity) + Open loop (what system?)
- **CTA:** "Join 40,000 intentional thinkers"

### Control-Driven Hook (productivity tool)
- **Hook:** "Your to-do list is ruining your life. Here's what replaced mine." (Visual: chaotic sticky notes being swept off desk, replaced by clean single card)
- **Driver:** Control (chaos contrast) + Open loop (what replaced it?)
- **CTA:** "Take back your morning — free for 14 days"

## Scoring Rubric (grade each hook 1-10)

| Criteria | Weight | What 10/10 Looks Like |
|---|---|---|
| Scroll-stop power | 30% | Viewer physically cannot keep scrolling |
| Driver clarity | 25% | The psychological lever is unmistakable within 1 second |
| Open loop strength | 25% | Viewer NEEDS to know the answer — active prediction engaged |
| Platform fit | 10% | Format, pacing, and tone match the platform norms |
| CTA alignment | 10% | CTA feels like the natural resolution, not a sales pitch |

Score every hook. Recommend the highest-scoring variant. If none score above 7, regenerate.

## Integration Notes

- **car-reel-hook-engineer** handles car-specific hooks — defer to it for automotive reels
- **ig-reels-research** embeds hook research inside broader IG research — this skill is the standalone hook engine
- **viral-recipe** provides real-world hook + arc databases — cross-reference for proven patterns
- **ai-shorts-viral-method** covers full production pipeline — this skill feeds hooks INTO that pipeline
