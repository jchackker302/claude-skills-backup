---
name: whatsapp-outreach
description: Use when Jayson wants to contact local Dubai businesses (e.g. Al Rigga, Deira) via WhatsApp for freelance design/video clients. Scrapes business name + phone + IG from Google Maps (free, via Chrome MCP), then generates wa.me click-to-send links with a pre-filled pitch. No API, no ban risk — Jayson clicks each link and hits send.
---

# WhatsApp Outreach — Local Dubai Businesses

Goal: turn a Google Maps area+category search into a ready-to-send WhatsApp outreach list.

## Method (FREE — no WhatsApp API, no ban risk)

1. **Scrape Google Maps via Chrome MCP** (Jayson's logged-in browser):
   - Navigate: `https://www.google.com/maps/search/<CATEGORY>+<AREA>+Dubai`
   - Example: `https://www.google.com/maps/search/restaurants+Al+Rigga+Dubai`
   - Scroll the results panel to load more (Maps lazy-loads ~20 at a time).
   - JS-scrape each result card: name, phone, website, rating, address.
   - Phone extraction: Maps shows phone in the card detail or sidebar. If missing in list, the place detail panel has it.

2. **Build wa.me links**:
   - Normalize phone to E.164 digits only (UAE: `971XXXXXXXXX`, drop leading 0).
   - Link format: `https://wa.me/971XXXXXXXXX?text=<URL-encoded pitch>`
   - Clicking opens WhatsApp (web or app) with the message pre-typed → Jayson hits send.

3. **Output**: a table (Business | Phone | wa.me link | IG/website) + the pitch text.
   Save to `C:\Users\jayso\OneDrive\Desktop\BOILER-ROOM\state\whatsapp-outreach-<area>-<date>.md`

## Pitch templates (Taglish/English, short, reel-first)

**Content/freelance pitch (design + video):**
```
Hi! I'm Jayson, a Dubai-based graphic designer & videographer (nearly 10 yrs). I help local businesses with social media reels, menus, posters and branding. I'm based near you in Deira. Would you be open to upgrading your content? Here's my work: [portfolio]. Happy to do one free sample for you.
```

**Restaurant-specific:**
```
Hi! I'm Jayson, a designer/videographer here in Deira. I make food reels, menu designs and social content for restaurants. Your place looks great — I'd love to help your social media stand out. Sample of my work: [link]. Can I send you one free trial reel?
```

## Rules
- **Manual send only.** Never automate WhatsApp message sending (ban + against ToS). Generate links; Jayson clicks + sends. This keeps it human and safe.
- Dedupe against any already-contacted list.
- Skip listings with no phone.
- Batch 20-30 at a time so Jayson can send in one sitting.
- UAE mobile = starts 05x → wa.me uses 9715xxxxxxxx.

## Reusable — categories that BUY content in Al Rigga/Deira
restaurants, cafes, salons, barbershops, beauty/aesthetic clinics, travel agencies,
real estate, electronics shops, gyms, jewellery, clothing boutiques, dental clinics.
