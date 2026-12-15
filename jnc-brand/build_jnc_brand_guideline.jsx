#target illustrator
// JNC Brand Guideline — 8-page brand book. Locks fonts/colors/layout from existing SVGs.
// Output: C:/Users/jayso/OneDrive/Documents/GitHub/JNC_BRAND_GUIDELINE.ai
//         C:/Users/jayso/OneDrive/Documents/GitHub/JNC_BRAND_GUIDELINE.pdf

var AB_W = 1920, AB_H = 1080, COL_GAP = 60, ROW_GAP = 100;
var OUT_AI  = "C:/Users/jayso/OneDrive/Documents/GitHub/JNC_BRAND_GUIDELINE.ai";
var OUT_PDF = "C:/Users/jayso/OneDrive/Documents/GitHub/JNC_BRAND_GUIDELINE.pdf";

var doc = app.documents.add(DocumentColorSpace.RGB, AB_W, AB_H);

// ===== Colors (locked from SVG analysis) =====
function rgb(r,g,b){ var c = new RGBColor(); c.red=r; c.green=g; c.blue=b; return c; }
var BG        = rgb(10,10,12);     // #0A0A0C
var PANEL     = rgb(20,20,24);     // panel dark
var TEXT      = rgb(248,248,248);  // #F8F8F8 white
var TEXT_PURE = rgb(255,255,255);  // #FFF
var TEXT_F5   = rgb(245,246,247);  // #F5F6F7
var GRAY_B4   = rgb(180,180,185);  // #B4B4B9
var GRAY_BE   = rgb(190,190,195);  // #BEBEC3
var GRAY_99   = rgb(153,153,153);  // #999
var GRAY_82   = rgb(130,130,138);  // #82828A
var ACCENT    = rgb(255,75,30);    // #FF4B1E
var BORDER    = rgb(48,48,54);     // #303036
var BORDER_2  = rgb(72,72,80);     // #484850

// ===== Fonts (locked) =====
function ftn(n, fb){ for (var i=0;i<app.textFonts.length;i++) if (app.textFonts[i].name===n) return app.textFonts[i]; if(fb) for (var f=0; f<fb.length; f++) for (var j=0;j<app.textFonts.length;j++) if (app.textFonts[j].name===fb[f]) return app.textFonts[j]; return app.textFonts[0]; }
var F_BEBAS    = ftn("BebasNeueBold",          ["BebasNeue-Bold","BebasNeue","Inter28pt-Black"]);
var F_BLACK28  = ftn("Inter28pt-Black",        ["Inter18pt-Black","Inter-Bold"]);
var F_BOLD     = ftn("Inter18pt-Bold",         ["Inter-Bold"]);
var F_SEMI     = ftn("Inter18pt-SemiBold",     ["Inter-Bold"]);
var F_MED      = ftn("Inter18pt-Medium",       ["Inter-Regular"]);
var F_REG      = ftn("Inter18pt-Regular",      ["Inter-Regular"]);
var F_LIGHT    = ftn("Inter18pt-Light",        ["Inter-Regular"]);
var F_ITALIC   = ftn("Inter18pt-Italic",       ["Inter18pt-MediumItalic","Inter-Italic"]);
var F_MEDITAL  = ftn("Inter18pt-MediumItalic", ["Inter18pt-Italic","Inter-Italic"]);

// ===== Helpers =====
function fixT(t){
  try { t.textRange.paragraphAttributes.digitSet = DigitSet.ARABICDIGITS; } catch(e){}
  try { t.textRange.characterAttributes.language = LanguageType.ENGLISH; } catch(e){}
  try { t.textRange.paragraphAttributes.justification = Justification.LEFT; } catch(e){}
  try { t.textRange.characterAttributes.ligature = false; } catch(e){}
  try { t.textRange.characterAttributes.contextualLigature = false; } catch(e){}
  try { t.textRange.characterAttributes.discretionaryLigature = false; } catch(e){}
}
function abTL(idx){ var r=doc.artboards[idx].artboardRect; return {x:r[0], y:r[1]}; }
function rect(i, x, y, w, h, fillC, strokeC, strokeW){
  var tl = abTL(i);
  var r = doc.pathItems.rectangle(tl.y - y, tl.x + x, w, h);
  if (fillC){ r.filled = true; r.fillColor = fillC; } else r.filled = false;
  if (strokeC){ r.stroked = true; r.strokeColor = strokeC; r.strokeWidth = strokeW||1; } else r.stroked = false;
  return r;
}
function text(i, x, y, str, font, size, fill, tracking, leading){
  var tl = abTL(i);
  var t = doc.textFrames.add();
  t.contents = (str == null) ? "" : String(str);
  t.position = [tl.x + x, tl.y - y];
  var ca = t.textRange.characterAttributes;
  if (font) { try { ca.textFont = font; } catch(e){} }
  if (size) { try { ca.size = size; } catch(e){} }
  if (fill) { try { ca.fillColor = fill; } catch(e){} }
  if (tracking != null) { try { ca.tracking = tracking; } catch(e){} }
  if (leading) { try { ca.leading = leading; } catch(e){} }
  fixT(t);
  return t;
}
function area(i, x, y, w, h, str, font, size, fill, leading, tracking){
  var tl = abTL(i);
  var r = doc.pathItems.rectangle(tl.y - y, tl.x + x, w, h);
  var t = doc.textFrames.areaText(r);
  t.contents = (str == null) ? "" : String(str);
  var ca = t.textRange.characterAttributes;
  if (font) { try { ca.textFont = font; } catch(e){} }
  if (size) { try { ca.size = size; } catch(e){} }
  if (fill) { try { ca.fillColor = fill; } catch(e){} }
  if (leading) { try { ca.leading = leading; } catch(e){} }
  if (tracking != null) { try { ca.tracking = tracking; } catch(e){} }
  fixT(t);
  return t;
}

// ===== Artboard grid: 4 cols × 2 rows = 8 pages =====
var names = ["P1-COVER","P2-ESSENCE","P3-COLORS","P4-TYPOGRAPHY","P5-LOGO","P6-GRID","P7-ELEMENTS","P8-VOICE"];
function addAB(name, c, r){
  var x = c * (AB_W + COL_GAP);
  var topY = -r * (AB_H + ROW_GAP);
  var rect2 = [x, topY, x + AB_W, topY - AB_H];
  if (doc.artboards.length === 1 && c === 0 && r === 0){
    doc.artboards[0].artboardRect = rect2;
    doc.artboards[0].name = name;
    return doc.artboards[0];
  }
  var ab = doc.artboards.add(rect2);
  ab.name = name;
  return ab;
}
addAB(names[0], 0, 0); addAB(names[1], 1, 0); addAB(names[2], 2, 0); addAB(names[3], 3, 0);
addAB(names[4], 0, 1); addAB(names[5], 1, 1); addAB(names[6], 2, 1); addAB(names[7], 3, 1);

// ===== BG fills =====
for (var i=0; i<doc.artboards.length; i++) rect(i, 0, 0, AB_W, AB_H, BG);

// ===== Eyebrow + Footer helpers =====
var M = 72;
function eyebrow(i, sectionTag){
  text(i, M, 60, "BRAND GUIDELINE", F_BOLD, 11, ACCENT, 280);
  text(i, M + 170, 60, "JAYSON CADIZ", F_MED, 11, GRAY_B4, 280);
  text(i, M + 310, 60, "DUBAI, UAE", F_MED, 11, GRAY_B4, 280);
  text(i, AB_W - M - 260, 60, sectionTag, F_MED, 11, ACCENT, 280);
  rect(i, M, 80, AB_W - M*2, 0.5, BORDER);
}
function footer(i, n){
  rect(i, M, AB_H - 56, AB_W - M*2, 0.5, BORDER_2);
  text(i, M, AB_H - 32, "JAYSON CADIZ", F_BOLD, 11, GRAY_B4, 280);
  text(i, M + 130, AB_H - 32, "BRAND GUIDELINE 2026", F_MED, 11, GRAY_82, 280);
  text(i, M + 320, AB_H - 32, "DUBAI, UAE", F_MED, 11, GRAY_82, 280);
  text(i, AB_W - M - 110, AB_H - 32, "PAGE " + ("0"+n).slice(-2) + " OF 08", F_MED, 11, ACCENT, 280);
}
function sectionLabel(i, num, label){
  text(i, M, 130, num, F_BOLD, 13, ACCENT, 0);
  text(i, M + 40, 130, label, F_MED, 13, GRAY_B4, 200);
  rect(i, M, 146, 280, 1.5, ACCENT);
}

// =====================================================================
// PAGE 1 — COVER
// =====================================================================
function p1(){
  var i = 0;
  eyebrow(i, "OFFICIAL 2026");

  // Hero — sized so "GUIDELINE." clears the side panel
  text(i, M, 320, "BRAND",      F_BEBAS, 200, TEXT,   -25, 200);
  text(i, M, 470, "GUIDELINE.", F_BEBAS, 200, ACCENT, -25, 200);

  rect(i, M, 510, 240, 4, ACCENT);

  text(i, M, 560, "ONE LOCKED SYSTEM. EVERY ASSET MATCHES.", F_BEBAS, 36, TEXT, -8);

  area(i, M, 600, 1200, 130,
    "Logos. Letterheads. Posts. Decks. Reels. Pitch pages. Every touchpoint follows the same rules — colors, type, grid, voice — so the brand looks established and trusted from one square inch to the next.",
    F_LIGHT, 18, GRAY_B4, 28);

  // Side ID block
  var sx = AB_W - M - 460, sy = 200, sw = 460, sh = 540;
  rect(i, sx, sy, sw, sh, PANEL, BORDER, 0.5);
  text(i, sx + 28, sy + 36, "BRAND OWNER", F_BOLD, 11, ACCENT, 280);
  rect(i, sx + 28, sy + 56, 40, 1, ACCENT);
  text(i, sx + 28, sy + 110, "JAYSON CADIZ.", F_BEBAS, 56, TEXT, -10);
  text(i, sx + 28, sy + 152, "Solo full-stack creative", F_LIGHT, 18, GRAY_BE, 0);
  rect(i, sx + 28, sy + 190, sw - 56, 0.5, BORDER);

  text(i, sx + 28, sy + 220, "DOC VERSION",   F_BOLD, 10, GRAY_82, 200);
  text(i, sx + 28, sy + 240, "v1.0 — May 2026", F_MED, 13, TEXT, 0);

  text(i, sx + 28, sy + 280, "FORMAT",        F_BOLD, 10, GRAY_82, 200);
  text(i, sx + 28, sy + 300, "8-page master, 1920×1080 landscape", F_MED, 13, TEXT, 0);

  text(i, sx + 28, sy + 340, "USE",           F_BOLD, 10, GRAY_82, 200);
  text(i, sx + 28, sy + 360, "Portfolio, decks, applications, social, print", F_MED, 13, TEXT, 0);

  text(i, sx + 28, sy + 400, "CONTACT",       F_BOLD, 10, GRAY_82, 200);
  text(i, sx + 28, sy + 420, "jaysoncadiz1030@gmail.com", F_MED, 13, ACCENT, 0);

  footer(i, 1);
}

// =====================================================================
// PAGE 2 — ESSENCE
// =====================================================================
function p2(){
  var i = 1;
  eyebrow(i, "01  ·  BRAND ESSENCE");
  sectionLabel(i, "01", "BRAND ESSENCE");

  text(i, M, 250, "WHO THIS BRAND", F_BEBAS, 130, TEXT, -25, 130);
  text(i, M, 365, "BELONGS TO.",     F_BEBAS, 130, ACCENT, -25, 130);

  rect(i, M, 410, 220, 4, ACCENT);

  // Promise block
  var cw1 = 880;
  text(i, M, 470, "THE PROMISE", F_BOLD, 11, ACCENT, 280);
  rect(i, M, 488, 40, 1, ACCENT);
  area(i, M, 510, cw1, 130,
    "One person. Whole creative pipeline. Brand, motion, social, photo, three-dimensional, research, AI — handled end-to-end under one signature. The cost of a single designer. The output of a full in-house team.",
    F_REG, 17, GRAY_B4, 26);

  text(i, M, 690, "THE VOICE", F_BOLD, 11, ACCENT, 280);
  rect(i, M, 708, 40, 1, ACCENT);
  area(i, M, 730, cw1, 130,
    "Direct. Confident. Plain English. A 5-year-old understands the words; a CEO respects the substance. Specificity beats hype. Numbers beat adjectives. Conviction beats buzzwords.",
    F_REG, 17, GRAY_B4, 26);

  // Right: 4 brand values stack
  var rx = M + cw1 + 60, ry = 470, rw = AB_W - M - rx;
  text(i, rx, ry, "FOUR PILLARS", F_BOLD, 11, ACCENT, 280);
  rect(i, rx, ry + 18, 40, 1, ACCENT);

  var pillars = [
    ["DIRECT",  "No buzzwords. No hedging. No filler."],
    ["FAST",    "Studio output without studio overhead."],
    ["LOCKED",  "One system. Templates. Repeatable."],
    ["PROVEN",  "10 years across in-house + agency, Dubai."]
  ];
  for (var p=0; p<pillars.length; p++){
    var py = ry + 50 + p * 96;
    text(i, rx, py, ("0"+(p+1)).slice(-2), F_BEBAS, 40, ACCENT, -5);
    text(i, rx + 64, py - 4, pillars[p][0], F_BEBAS, 28, TEXT, -2);
    text(i, rx + 64, py + 22, pillars[p][1], F_REG, 13, GRAY_BE, 0);
    rect(i, rx, py + 50, rw, 0.5, BORDER);
  }

  footer(i, 2);
}

// =====================================================================
// PAGE 3 — COLORS
// =====================================================================
function p3(){
  var i = 2;
  eyebrow(i, "02  ·  COLOR SYSTEM");
  sectionLabel(i, "02", "COLOR SYSTEM");

  text(i, M, 240, "COLOR PALETTE.",  F_BEBAS, 110, TEXT, -22, 110);
  rect(i, M, 290, 220, 4, ACCENT);
  text(i, M, 330, "Two primaries. Six neutrals. Nothing else.", F_LIGHT, 19, GRAY_B4, 0);

  // Color tile builder
  function swatch(x, y, w, h, color, name, hex, rgbStr, role, fillTextColor){
    rect(i, x, y, w, h, color);
    var tc = fillTextColor || TEXT;
    text(i, x + 20, y + 36, name, F_BOLD, 14, tc, 200);
    text(i, x + 20, y + h - 70, hex,   F_BEBAS, 32, tc, -3);
    text(i, x + 20, y + h - 42, rgbStr, F_MED, 11, tc, 0);
    text(i, x + 20, y + h - 22, role,   F_REG, 10, tc, 200);
  }

  // PRIMARIES — big
  var py = 400;
  swatch(M,        py, 540, 280, BG,     "BG-DARK",    "#0A0A0C", "RGB 10·10·12",  "Primary background", TEXT);
  swatch(M + 560,  py, 540, 280, ACCENT, "ACCENT",     "#FF4B1E", "RGB 255·75·30", "Primary accent — action, emphasis", BG);

  // White
  swatch(M + 1120, py, 540, 280, TEXT_PURE, "TEXT-WHITE", "#F8F8F8", "RGB 248·248·248", "Primary text on dark", BG);

  // NEUTRALS — small row
  var ny = 700;
  var nW = 240;
  var nH = 160;
  var neutrals = [
    [GRAY_B4,  "GRAY-B4", "#B4B4B9", "Eyebrow info"],
    [GRAY_BE,  "GRAY-BE", "#BEBEC3", "Body dim"],
    [GRAY_99,  "GRAY-99", "#999999",  "Inline body"],
    [GRAY_82,  "GRAY-82", "#82828A", "Footer meta"],
    [BORDER,   "BORDER-1","#303036", "Hairlines"],
    [BORDER_2, "BORDER-2","#484850", "Footer rule"]
  ];
  for (var n=0; n<neutrals.length; n++){
    var nx = M + n * (nW + 20);
    rect(i, nx, ny, nW, nH, neutrals[n][0]);
    text(i, nx + 14, ny + 28, neutrals[n][1], F_BOLD, 11, BG, 200);
    text(i, nx + 14, ny + nH - 38, neutrals[n][2], F_BEBAS, 20, BG, -2);
    text(i, nx + 14, ny + nH - 18, neutrals[n][3], F_MED, 9, BG, 200);
  }

  // Usage rules
  text(i, M, 900, "USAGE RULES", F_BOLD, 11, ACCENT, 280);
  rect(i, M, 918, 40, 1, ACCENT);
  area(i, M, 935, AB_W - M*2, 60,
    "BG-DARK is the only background. ACCENT is reserved for emphasis, eyebrows, numbers, conviction phrases — never for body. White is the only body text color on dark. Grays carry meta information and rules. Never invent new colors.",
    F_REG, 13, GRAY_BE, 20);

  footer(i, 3);
}

// =====================================================================
// PAGE 4 — TYPOGRAPHY
// =====================================================================
function p4(){
  var i = 3;
  eyebrow(i, "03  ·  TYPOGRAPHY");
  sectionLabel(i, "03", "TYPOGRAPHY");

  text(i, M, 240, "TWO FAMILIES.",  F_BEBAS, 110, TEXT, -22, 110);
  rect(i, M, 290, 220, 4, ACCENT);
  text(i, M, 330, "One for display. One for everything else.", F_LIGHT, 19, GRAY_B4, 0);

  // Bebas block
  text(i, M, 410, "DISPLAY", F_BOLD, 11, ACCENT, 280);
  rect(i, M, 428, 40, 1, ACCENT);
  text(i, M, 500, "BEBAS NEUE BOLD.", F_BEBAS, 96, TEXT, -8);
  area(i, M, 530, 1000, 60,
    "Used at 36pt · 60pt · 80pt · 130.6pt for headlines, hero stacks, section labels, and big numbers. Tight tracking. Never for body. Never below 28pt.",
    F_REG, 14, GRAY_BE, 21);

  // Sample sizes
  text(i, M, 620, "130.6 / HERO", F_BEBAS, 96, ACCENT, -10);
  text(i, M + 800, 620, "80 / SECTION HEAD", F_BEBAS, 64, TEXT, -8);
  text(i, M, 720, "60 / PILLAR HEAD", F_BEBAS, 48, TEXT, -6);
  text(i, M + 800, 720, "36 / SUBHEAD", F_BEBAS, 30, TEXT, -4);

  rect(i, M, 760, AB_W - M*2, 0.5, BORDER);

  // Inter block
  text(i, M, 780, "BODY + INFO", F_BOLD, 11, ACCENT, 280);
  rect(i, M, 798, 40, 1, ACCENT);
  text(i, M, 838, "Inter 18pt — Bold, Medium, Regular, Light, Italic.", F_BOLD, 22, TEXT, 0);

  // Sample weights
  var sy = 870;
  var samples = [
    ["BOLD 11 / EYEBROW",     F_BOLD,   11, ACCENT,  "PORTFOLIO  ·  JAYSON CADIZ  ·  DUBAI, UAE"],
    ["MEDIUM 11 / META",      F_MED,    11, GRAY_B4, "PORTFOLIO 2026  ·  PAGE 04 OF 08"],
    ["REGULAR 15 / BODY",     F_REG,    15, GRAY_BE, "I build identity systems that win the first second. No second-guessing."],
    ["LIGHT 22 / STAND-FIRST",F_LIGHT,  22, TEXT,    "You might ask what I do exactly?"],
    ["ITALIC 15 / CONVICTION",F_ITALIC, 15, ACCENT,  "Hiring a full marketing team folded into one."]
  ];
  for (var s=0; s<samples.length; s++){
    var y = sy + s * 28;
    text(i, M, y, samples[s][0], F_BOLD, 9, GRAY_82, 200);
    text(i, M + 220, y, samples[s][4], samples[s][1], samples[s][2], samples[s][3], 0);
  }

  footer(i, 4);
}

// =====================================================================
// PAGE 5 — LOGO / WORDMARK
// =====================================================================
function p5(){
  var i = 4;
  eyebrow(i, "04  ·  WORDMARK");
  sectionLabel(i, "04", "WORDMARK & SIGNATURE");

  text(i, M, 240, "JNC.",  F_BEBAS, 110, TEXT, -22, 110);
  rect(i, M, 290, 220, 4, ACCENT);
  text(i, M, 330, "Wordmark, signature line, and lockups.", F_LIGHT, 19, GRAY_B4, 0);

  // Main lockup
  rect(i, M, 380, 820, 360, PANEL, BORDER, 0.5);
  text(i, M + 30, 380 + 200, "JAYSON CADIZ.", F_BEBAS, 130, TEXT, -22);
  text(i, M + 30, 380 + 260, "ONE-PERSON CREATIVE DEPARTMENT.", F_BEBAS, 30, ACCENT, -4);
  rect(i, M + 30, 380 + 290, 200, 3, ACCENT);
  text(i, M + 30, 380 + 330, "Signature lockup — primary use.", F_MED, 12, GRAY_82, 100);

  // Short mark
  rect(i, M + 850, 380, 380, 360, PANEL, BORDER, 0.5);
  text(i, M + 850 + 60, 380 + 200, "JNC.", F_BEBAS, 180, ACCENT, -25);
  text(i, M + 850 + 30, 380 + 330, "Short mark — small spaces.", F_MED, 12, GRAY_82, 100);

  // Wordmark only
  rect(i, M + 1250, 380, 420, 360, PANEL, BORDER, 0.5);
  text(i, M + 1250 + 30, 380 + 220, "JAYSON", F_BEBAS, 72, TEXT, -10);
  text(i, M + 1250 + 30, 380 + 270, "CADIZ.", F_BEBAS, 72, TEXT, -10);
  text(i, M + 1250 + 30, 380 + 330, "Wordmark — body type.", F_MED, 12, GRAY_82, 100);

  // Clear space + min size rules
  text(i, M, 790, "CLEAR SPACE & MIN SIZE", F_BOLD, 11, ACCENT, 280);
  rect(i, M, 808, 40, 1, ACCENT);

  area(i, M, 830, 1200, 130,
    "Clear space around any lockup equals the cap-height of the letter 'J' on all sides. Minimum print width 60mm. Minimum digital width 240px. Never rotate, recolor, outline, drop-shadow, or stretch. Wordmark stays white on dark backgrounds. Accent JNC mark may appear on white panels (rare).",
    F_REG, 14, GRAY_BE, 21);

  footer(i, 5);
}

// =====================================================================
// PAGE 6 — LAYOUT GRID
// =====================================================================
function p6(){
  var i = 5;
  eyebrow(i, "05  ·  LAYOUT GRID");
  sectionLabel(i, "05", "LAYOUT GRID");

  text(i, M, 240, "GRID & SPACING.", F_BEBAS, 110, TEXT, -22, 110);
  rect(i, M, 290, 220, 4, ACCENT);
  text(i, M, 330, "1920×1080 master. 72-80pt outer margin. 12-column grid.", F_LIGHT, 19, GRAY_B4, 0);

  // Grid visualization
  var gx = M, gy = 380, gw = AB_W - M*2, gh = 460;
  rect(i, gx, gy, gw, gh, PANEL, BORDER, 0.5);

  // Columns (12)
  var GUTTER = 24;
  var COL_W = (gw - GUTTER*11 - 40) / 12;
  for (var c=0; c<12; c++){
    var cx = gx + 20 + c * (COL_W + GUTTER);
    rect(i, cx, gy + 30, COL_W, gh - 60, BORDER, null, 0);
    text(i, cx + 4, gy + 50, ("0"+(c+1)).slice(-2), F_BOLD, 9, ACCENT, 200);
  }

  // Margin annotations
  text(i, gx + 6, gy + gh - 14, "OUTER MARGIN 72pt", F_BOLD, 9, ACCENT, 200);
  text(i, gx + gw - 220, gy + gh - 14, "GUTTER 24pt", F_BOLD, 9, ACCENT, 200);

  // Spec list
  var sy = 880;
  text(i, M, sy, "SPECS", F_BOLD, 11, ACCENT, 280);
  rect(i, M, sy + 18, 40, 1, ACCENT);

  var specs = [
    ["CANVAS",       "1920 × 1080 px (landscape master)"],
    ["OUTER MARGIN", "72 pt (cover) · 80 pt (deep-dive pages)"],
    ["COLUMNS",      "12 grid columns · 24 pt gutter"],
    ["EYEBROW Y",    "60 pt baseline · rule at y=80 (0.5 pt #303036)"],
    ["FOOTER Y",     "1024 pt rule · 1056 pt text baseline"],
    ["ACCENT RULE",  "220 × 4 pt under hero · 40 × 1.5 pt under section labels"],
    ["BASELINE",     "18 pt vertical rhythm"]
  ];
  for (var s=0; s<specs.length; s++){
    var y = sy + 40 + Math.floor(s/4) * 30;
    var x = M + (s % 4) * 440;
    text(i, x, y, specs[s][0], F_BOLD, 10, GRAY_82, 200);
    text(i, x + 110, y, specs[s][1], F_MED, 11, TEXT, 0);
  }

  footer(i, 6);
}

// =====================================================================
// PAGE 7 — ELEMENTS
// =====================================================================
function p7(){
  var i = 6;
  eyebrow(i, "06  ·  ELEMENTS");
  sectionLabel(i, "06", "PAGE ELEMENTS");

  text(i, M, 240, "REUSABLE PARTS.", F_BEBAS, 110, TEXT, -22, 110);
  rect(i, M, 290, 220, 4, ACCENT);
  text(i, M, 330, "Eyebrow, section label, hero stack, pillar tile, footer.", F_LIGHT, 19, GRAY_B4, 0);

  // 1. Eyebrow demo
  text(i, M, 400, "EYEBROW ROW", F_BOLD, 11, ACCENT, 280);
  rect(i, M, 418, 40, 1, ACCENT);
  rect(i, M, 440, AB_W - M*2, 80, PANEL, BORDER, 0.5);
  text(i, M + 24, 440 + 32, "PORTFOLIO", F_BOLD, 11, ACCENT, 280);
  text(i, M + 24 + 110, 440 + 32, "JAYSON CADIZ", F_MED, 11, GRAY_B4, 280);
  text(i, M + 24 + 250, 440 + 32, "DUBAI, UAE", F_MED, 11, GRAY_B4, 280);
  text(i, M + 24, 440 + 60, "Tracking 280. Accent left. Section name right.", F_REG, 10, GRAY_82, 0);

  // 2. Section label demo
  text(i, M, 550, "SECTION LABEL", F_BOLD, 11, ACCENT, 280);
  rect(i, M, 568, 40, 1, ACCENT);
  rect(i, M, 590, 880, 80, PANEL, BORDER, 0.5);
  text(i, M + 24, 590 + 32, "01", F_BOLD, 13, ACCENT, 0);
  text(i, M + 24 + 36, 590 + 32, "BRAND ESSENCE", F_MED, 13, GRAY_B4, 200);
  rect(i, M + 24, 590 + 50, 280, 1.5, ACCENT);
  text(i, M + 24, 590 + 70, "Number + label + 280pt accent rule.", F_REG, 10, GRAY_82, 0);

  // 3. Pillar tile demo
  text(i, M + 920, 550, "PILLAR TILE", F_BOLD, 11, ACCENT, 280);
  rect(i, M + 920, 568, 40, 1, ACCENT);
  rect(i, M + 920, 590, AB_W - M - (M + 920), 240, PANEL, BORDER, 0.5);
  rect(i, M + 920 + 24, 590 + 24, 44, 3, ACCENT);
  text(i, M + 920 + 24, 590 + 90, "01", F_BEBAS, 70, ACCENT, -10);
  text(i, M + 920 + 110, 590 + 60, "PILLAR TITLE,", F_BEBAS, 28, TEXT, -3);
  text(i, M + 920 + 110, 590 + 90, "TWO LINES.", F_BEBAS, 28, TEXT, -3);
  text(i, M + 920 + 24, 590 + 130, "Body opens in #999, then italic accent conviction phrase closes.", F_REG, 13, GRAY_99, 0);
  text(i, M + 920 + 24, 590 + 160, "That last line earns the click.", F_ITALIC, 13, ACCENT, 0);
  text(i, M + 920 + 24, 590 + 210, "Accent rule + big number + bold caps title + body w/ italic close.", F_REG, 10, GRAY_82, 0);

  // 4. Footer demo
  text(i, M, 720, "FOOTER", F_BOLD, 11, ACCENT, 280);
  rect(i, M, 738, 40, 1, ACCENT);
  rect(i, M, 760, 880, 80, PANEL, BORDER, 0.5);
  rect(i, M + 24, 760 + 24, 880 - 48, 0.5, BORDER_2);
  text(i, M + 24, 760 + 48, "JAYSON CADIZ", F_BOLD, 11, GRAY_B4, 280);
  text(i, M + 24 + 130, 760 + 48, "PORTFOLIO 2026", F_MED, 11, GRAY_82, 280);
  text(i, M + 24 + 320, 760 + 48, "DUBAI, UAE", F_MED, 11, GRAY_82, 280);
  text(i, M + 24, 760 + 68, "Rule + meta + page indicator on right (accent).", F_REG, 9, GRAY_82, 0);

  // 5. Italic conviction
  text(i, M, 870, "CONVICTION EMPHASIS", F_BOLD, 11, ACCENT, 280);
  rect(i, M, 888, 40, 1, ACCENT);
  area(i, M, 905, AB_W - M*2, 70,
    "Default body in #BEBEC3 or #999. Conviction phrase inside the same sentence shifts to Inter18pt-Italic in accent #FF4B1E. The italic-orange phrase is the 'sell' line — never decorate elsewhere.",
    F_REG, 13, GRAY_BE, 19);

  footer(i, 7);
}

// =====================================================================
// PAGE 8 — VOICE & TONE
// =====================================================================
function p8(){
  var i = 7;
  eyebrow(i, "07  ·  VOICE & TONE");
  sectionLabel(i, "07", "VOICE & TONE");

  text(i, M, 240, "HOW IT TALKS.", F_BEBAS, 110, TEXT, -22, 110);
  rect(i, M, 290, 220, 4, ACCENT);
  text(i, M, 330, "Belfort pattern. Specificity beats hype. Numbers beat adjectives.", F_LIGHT, 19, GRAY_B4, 0);

  // Two columns: DO / DON'T
  var cw = (AB_W - M*2 - 40) / 2;

  text(i, M, 400, "DO", F_BOLD, 11, ACCENT, 280);
  rect(i, M, 418, 40, 1, ACCENT);
  var doList = [
    "Start with a peer-tone opener.",
    "Use a concrete number anchor.",
    "Multiplier promise (1 → 5 / 1 → 10).",
    "Project the buyer's pain.",
    "Close with sensory metaphor.",
    "Italic + accent on conviction phrase.",
    "Plain English a 5-year-old gets."
  ];
  for (var d=0; d<doList.length; d++){
    var y = 450 + d * 36;
    text(i, M, y, "+", F_BEBAS, 20, ACCENT, 0);
    text(i, M + 32, y, doList[d], F_REG, 14, TEXT, 0);
    rect(i, M, y + 12, cw, 0.5, BORDER);
  }

  text(i, M + cw + 40, 400, "DON'T", F_BOLD, 11, ACCENT, 280);
  rect(i, M + cw + 40, 418, 40, 1, ACCENT);
  var dontList = [
    "Open with \"We are a passionate team of...\"",
    "Buzzwords: synergy, leverage, world-class.",
    "Vague \"more clients\" without a number.",
    "Brag about wins; invert it.",
    "Center long body paragraphs.",
    "Decorate accent color across body.",
    "Sentences a CEO must re-read twice."
  ];
  for (var x=0; x<dontList.length; x++){
    var y2 = 450 + x * 36;
    text(i, M + cw + 40, y2, "–", F_BEBAS, 20, GRAY_82, 0);
    text(i, M + cw + 40 + 32, y2, dontList[x], F_REG, 14, GRAY_BE, 0);
    rect(i, M + cw + 40, y2 + 12, cw, 0.5, BORDER);
  }

  // Before / after sample
  text(i, M, 770, "REWRITE EXAMPLE", F_BOLD, 11, ACCENT, 280);
  rect(i, M, 788, 40, 1, ACCENT);

  text(i, M, 815, "BEFORE", F_BOLD, 10, GRAY_82, 200);
  area(i, M, 828, AB_W - M*2, 60,
    "We are a passionate team delivering innovative design solutions for ambitious brands looking to elevate their market presence.",
    F_REG, 14, GRAY_99, 20);

  text(i, M, 905, "AFTER", F_BOLD, 10, ACCENT, 200);
  var aft = area(i, M, 918, AB_W - M*2, 60,
    "I help companies solve their design problems — alone, end-to-end, in one signature. The cost of one designer. The output of a full team.",
    F_REG, 14, TEXT, 20);
  // italic emphasis
  var emp = "The output of a full team.";
  var idx = aft.contents.indexOf(emp);
  if (idx >= 0){
    for (var k=idx; k<idx+emp.length && k<aft.characters.length; k++){
      try { aft.characters[k].characterAttributes.textFont = F_ITALIC; } catch(e){}
      try { aft.characters[k].characterAttributes.fillColor = ACCENT; } catch(e){}
    }
  }

  footer(i, 8);
}

// ===== Build =====
p1(); p2(); p3(); p4(); p5(); p6(); p7(); p8();

// ===== Save AI =====
var saveOpts = new IllustratorSaveOptions();
try { saveOpts.compatibility = Compatibility.ILLUSTRATOR17; } catch(e){}
doc.saveAs(new File(OUT_AI), saveOpts);

// ===== Export PDF (multi-artboard) =====
var pdfOpts = new PDFSaveOptions();
try { pdfOpts.compatibility = PDFCompatibility.ACROBAT7; } catch(e){}
try { pdfOpts.preserveEditability = true; } catch(e){}
try { pdfOpts.viewAfterSaving = false; } catch(e){}
try { pdfOpts.artboardRange = "1-8"; } catch(e){}
doc.saveAs(new File(OUT_PDF), pdfOpts);
