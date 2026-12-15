#!/usr/bin/env node
/**
 * build-corsa-proposal-docx.js — Applies the Corsa Media dark/gold brand system
 * (from CORSA.pdf) to the original "Pilot Partnership Proposal.docx" content.
 * Full original content preserved verbatim — only spacing/grammar fixed, design applied.
 */
const fs = require('fs');
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell,
  ImageRun, Header, Footer, AlignmentType, HeadingLevel, BorderStyle,
  WidthType, ShadingType, VerticalAlign, PageNumber, LevelFormat,
  PageBreak, TabStopType, TabStopPosition
} = require('docx');

const OUT = 'C:/Users/jayso/Desktop/Corsa Media - Pilot Partnership Proposal.docx';
const LOGO = fs.readFileSync('C:/Users/jayso/Downloads/CORSA LOGO-01.png');

// ---- brand tokens (from CORSA.pdf) ----
const BG = "1C1511";
const INK = "F5EEE0";
const MUTED = "C9BEB0";
const FAINT = "9C8E7F";
const GOLD = "D9A94E";
const GOLD_BRIGHT = "E8C36E";
const LINE = "4A3C30";
const DISPLAY_FONT = "Space Grotesk";
const BODY_FONT = "Inter";

// ---- helpers ----
function P(opts) { return new Paragraph(opts); }
function R(text, opts = {}) { return new TextRun({ text, font: BODY_FONT, color: INK, size: 22, ...opts }); }
function bodyPara(text, opts = {}) {
  return P({ spacing: { after: 200, line: 320 }, children: [R(text, opts)] });
}
function kicker(text) {
  return P({
    spacing: { before: 100, after: 120 },
    children: [new TextRun({ text: text.toUpperCase(), font: DISPLAY_FONT, color: GOLD_BRIGHT, bold: true, size: 18, characterSpacing: 30 })]
  });
}
function goldRule() {
  return P({ spacing: { before: 120, after: 240 }, border: { bottom: { style: BorderStyle.SINGLE, size: 8, color: GOLD, space: 4 } }, children: [] });
}
function bullet(text) {
  return P({
    numbering: { reference: "corsaBullets", level: 0 },
    spacing: { after: 120, line: 300 },
    children: [R(text)]
  });
}

(async () => {
  const doc = new Document({
    background: { color: BG },
    numbering: {
      config: [{
        reference: "corsaBullets",
        levels: [{
          level: 0, format: LevelFormat.BULLET, text: "\u2013", alignment: AlignmentType.LEFT,
          style: { run: { color: GOLD, font: DISPLAY_FONT }, paragraph: { indent: { left: 540, hanging: 300 } } }
        }]
      }]
    },
    styles: {
      default: { document: { run: { font: BODY_FONT, size: 22, color: INK } } },
      paragraphStyles: [
        {
          id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true,
          run: { font: DISPLAY_FONT, size: 40, bold: true, color: INK },
          paragraph: { spacing: { before: 480, after: 240 }, outlineLevel: 0 }
        },
        {
          id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true,
          run: { font: DISPLAY_FONT, size: 26, bold: true, color: GOLD_BRIGHT },
          paragraph: { spacing: { before: 320, after: 160 }, outlineLevel: 1 }
        },
        {
          id: "Heading3", name: "Heading 3", basedOn: "Normal", next: "Normal", quickFormat: true,
          run: { font: DISPLAY_FONT, size: 22, bold: true, color: GOLD },
          paragraph: { spacing: { before: 200, after: 100 }, outlineLevel: 2 }
        },
      ]
    },
    sections: [{
      properties: {
        page: {
          size: { width: 12240, height: 15840 },
          margin: { top: 1440, right: 1350, bottom: 1440, left: 1350 }
        }
      },
      headers: {
        default: new Header({
          children: [P({
            tabStops: [{ type: TabStopType.RIGHT, position: TabStopPosition.MAX }],
            border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: LINE, space: 6 } },
            children: [
              new TextRun({ text: "CORSA MEDIA", font: DISPLAY_FONT, color: FAINT, size: 15, characterSpacing: 20 }),
              new TextRun({ text: "\t45-DAY PILOT PARTNERSHIP", font: DISPLAY_FONT, color: FAINT, size: 15, characterSpacing: 20 }),
            ]
          })]
        })
      },
      footers: {
        default: new Footer({
          children: [P({
            tabStops: [{ type: TabStopType.RIGHT, position: TabStopPosition.MAX }],
            children: [
              new TextRun({ text: "Creating. Managing. Measuring. Growing.", font: BODY_FONT, color: FAINT, size: 16, italics: true }),
              new TextRun({ text: "\tPage ", font: DISPLAY_FONT, color: FAINT, size: 15 }),
              new TextRun({ children: [PageNumber.CURRENT], font: DISPLAY_FONT, color: FAINT, size: 15 }),
            ]
          })]
        })
      },
      children: [
        // ---------- COVER ----------
        P({ alignment: AlignmentType.LEFT, spacing: { after: 320 }, children: [
          new ImageRun({ type: "png", data: LOGO, transformation: { width: 168, height: 83 }, altText: { title: "Corsa Media", description: "Corsa Media logo", name: "logo" } })
        ]}),
        kicker("Corsa Media  ·  Proposal"),
        P({ spacing: { after: 80 }, children: [new TextRun({ text: "PILOT PARTNERSHIP PROPOSAL", font: DISPLAY_FONT, color: INK, bold: true, size: 60 })] }),
        P({ spacing: { after: 60 }, children: [new TextRun({ text: "45-Day Exclusive Partnership", font: DISPLAY_FONT, color: GOLD_BRIGHT, bold: true, size: 30 })] }),
        P({ spacing: { after: 400 }, children: [new TextRun({ text: "An Opportunity to Experience Our Work Before Making a Long-Term Commitment", font: BODY_FONT, color: MUTED, italics: true, size: 24 })] }),
        goldRule(),

        bodyPara("Following our recent meeting, we understand that choosing the right creative and social media partner is an important decision."),
        bodyPara("Rather than asking you to make a long-term commitment based solely on a proposal, we would like to give you the opportunity to experience our work, our creative approach, and our level of service firsthand."),
        bodyPara("For this reason, we have created a special 45-Day Pilot Partnership exclusively for your brand."),
        bodyPara("The purpose of this pilot is to allow both teams to work together, evaluate the creative process, measure audience response, and build confidence in the potential of a long-term partnership."),

        new Paragraph({ children: [new PageBreak()] }),

        // ---------- 45-DAY PILOT INCLUDES ----------
        P({ heading: HeadingLevel.HEADING_1, children: [new TextRun({ text: "45-Day Pilot Includes", font: DISPLAY_FONT, color: INK, bold: true, size: 40 })] }),

        P({ heading: HeadingLevel.HEADING_2, children: [new TextRun({ text: "8 Professional Instagram Reels", font: DISPLAY_FONT, color: GOLD_BRIGHT, bold: true, size: 26 })] }),
        bodyPara("Each Reel will include:"),
        bullet("Creative concept development and content planning"),
        bullet("Professional on-location filming"),
        bullet("Creative direction"),
        bullet("Professional video editing and post-production"),
        bullet("Captions, music, and visual enhancements"),
        bullet("Instagram-optimized formatting"),
        bullet("Content tailored to your brand identity and objectives"),

        P({ heading: HeadingLevel.HEADING_2, spacing: { before: 360, after: 160 }, children: [new TextRun({ text: "4 Professional Instagram Posts", font: DISPLAY_FONT, color: GOLD_BRIGHT, bold: true, size: 26 })] }),
        bullet("Creative design and/or professional photography"),
        bullet("Brand-focused visual direction"),
        bullet("Professional copywriting"),
        bullet("Engagement-focused captions"),
        bullet("Consistent visual identity across the account"),

        // ---------- ACCOUNT MANAGEMENT ----------
        P({ heading: HeadingLevel.HEADING_1, children: [new TextRun({ text: "Complimentary Instagram Account Management", font: DISPLAY_FONT, color: INK, bold: true, size: 34 })] }),
        bodyPara("As part of this special pilot, we will provide 45 days of Instagram account management at no additional cost."),
        bodyPara("This allows you to experience our complete approach to managing and developing your social media presence."),
        P({ heading: HeadingLevel.HEADING_3, children: [new TextRun({ text: "Management Includes", font: DISPLAY_FONT, color: GOLD, bold: true, size: 22 })] }),
        bullet("Content scheduling and publishing"),
        bullet("Caption writing and optimization"),
        bullet("Hashtag strategy"),
        bullet("Community engagement"),
        bullet("Account monitoring"),
        bullet("Content performance tracking"),
        bullet("Ongoing strategic recommendations"),
        bullet("Optimization based on audience response"),

        new Paragraph({ children: [new PageBreak()] }),

        // ---------- PERFORMANCE REPORTING ----------
        P({ heading: HeadingLevel.HEADING_1, children: [new TextRun({ text: "Performance Reporting", font: DISPLAY_FONT, color: INK, bold: true, size: 34 })] }),
        bodyPara("To ensure complete transparency throughout the pilot, we will provide regular performance reviews."),

        P({ heading: HeadingLevel.HEADING_3, children: [new TextRun({ text: "15-Day Performance Report", font: DISPLAY_FONT, color: GOLD, bold: true, size: 22 })] }),
        bodyPara("Review of reach, engagement, content performance, audience response, and initial insights."),

        P({ heading: HeadingLevel.HEADING_3, children: [new TextRun({ text: "30-Day Performance Report", font: DISPLAY_FONT, color: GOLD, bold: true, size: 22 })] }),
        bodyPara("Analysis of performance trends, identification of the strongest content, and strategic adjustments for the final stage of the pilot."),

        P({ heading: HeadingLevel.HEADING_3, children: [new TextRun({ text: "45-Day Final Report", font: DISPLAY_FONT, color: GOLD, bold: true, size: 22 })] }),
        bodyPara("A comprehensive review of the pilot period, including:"),
        bullet("Overall reach and impressions"),
        bullet("Video views and content performance"),
        bullet("Engagement and audience response"),
        bullet("Profile activity"),
        bullet("Follower growth"),
        bullet("Best-performing content"),
        bullet("Key insights and learnings"),
        bullet("Recommendations for the next phase"),

        // ---------- A SPECIAL COMMITMENT ----------
        P({ heading: HeadingLevel.HEADING_1, children: [new TextRun({ text: "A Special Commitment to Your Brand", font: DISPLAY_FONT, color: INK, bold: true, size: 34 })] }),
        bodyPara("We understand that trust is earned through results \u2014 not promises."),
        bodyPara("That is why we have structured this pilot specifically to give you the opportunity to experience our work before making a long-term commitment."),
        bodyPara("Although our standard package is structured as a one-month engagement at AED 45,000, we are making an additional commitment specifically for this partnership:"),

        P({ heading: HeadingLevel.HEADING_3, children: [new TextRun({ text: "45 Days Instead of 30 Days", font: DISPLAY_FONT, color: GOLD, bold: true, size: 22 })] }),
        bodyPara("You will receive an additional 15 days of service at no additional charge, giving both teams more time to create, test, optimize, and evaluate the strategy."),

        P({ heading: HeadingLevel.HEADING_3, children: [new TextRun({ text: "Complimentary Instagram Account Management", font: DISPLAY_FONT, color: GOLD, bold: true, size: 22 })] }),
        bodyPara("Instagram account management for the entire 45-day period will be provided at no additional cost as part of this pilot."),

        P({ heading: HeadingLevel.HEADING_3, children: [new TextRun({ text: "Exclusive 5% Discount", font: DISPLAY_FONT, color: GOLD, bold: true, size: 22 })] }),
        bodyPara("As a gesture of our commitment to starting this partnership, we are also offering your company a special one-time 5% discount on the AED 45,000 package value."),

        new Paragraph({ children: [new PageBreak()] }),

        // ---------- PILOT INVESTMENT ----------
        P({ heading: HeadingLevel.HEADING_1, children: [new TextRun({ text: "Pilot Investment", font: DISPLAY_FONT, color: INK, bold: true, size: 34 })] }),

        new Table({
          width: { size: 9540, type: WidthType.DXA },
          columnWidths: [6360, 3180],
          rows: [
            row("Standard Package Value", "AED 45,000", false),
            row("Special 5% Partnership Discount", "\u2013 AED 2,250", false),
            row("Final Pilot Investment", "AED 42,750", true),
          ]
        }),

        bodyPara("This special investment has been created specifically for this initial partnership and reflects our commitment to giving your brand the opportunity to experience our work and service at the highest professional standard.", { size: 22 }),

        // ---------- OUR COMMITMENT ----------
        P({ heading: HeadingLevel.HEADING_1, spacing: { before: 480, after: 240 }, children: [new TextRun({ text: "Our Commitment", font: DISPLAY_FONT, color: INK, bold: true, size: 34 })] }),
        bodyPara("Our objective throughout these 45 days is not simply to create content."),
        bodyPara("We want you to experience:"),
        bullet("Our creativity."),
        bullet("Our professionalism."),
        bullet("Our responsiveness."),
        bullet("Our strategy."),
        bullet("Our commitment to your brand."),
        P({ spacing: { after: 240 }, children: [new TextRun({ text: "And, most importantly, the results we can achieve together.", font: DISPLAY_FONT, color: GOLD_BRIGHT, bold: true, size: 24 })] }),

        bodyPara("At the end of the 45-day pilot, we will review the results together and discuss the next stage based on your objectives and our recommendations."),
        bodyPara("We believe the best way to build a long-term partnership is to first earn your trust."),

        goldRule(),
        P({ alignment: AlignmentType.CENTER, spacing: { before: 120, after: 60 }, children: [new TextRun({ text: "We don\u2019t expect you to take our word for it.", font: DISPLAY_FONT, color: INK, bold: true, size: 26 })] }),
        P({ alignment: AlignmentType.CENTER, spacing: { after: 320 }, children: [new TextRun({ text: "We would rather show you.", font: DISPLAY_FONT, color: GOLD_BRIGHT, bold: true, size: 26 })] }),
        P({ alignment: AlignmentType.CENTER, spacing: { before: 200 }, children: [new TextRun({ text: "CORSA MEDIA", font: DISPLAY_FONT, color: INK, bold: true, size: 22, characterSpacing: 30 })] }),
        P({ alignment: AlignmentType.CENTER, children: [new TextRun({ text: "Creating. Managing. Measuring. Growing.", font: BODY_FONT, color: MUTED, italics: true, size: 20 })] }),
      ]
    }]
  });

  function cell(text, opts = {}) {
    const { bold = false, gold = false, align = AlignmentType.LEFT, shade } = opts;
    return new TableCell({
      width: { size: opts.width || 4770, type: WidthType.DXA },
      shading: shade ? { fill: shade, type: ShadingType.CLEAR } : undefined,
      margins: { top: 160, bottom: 160, left: 200, right: 200 },
      verticalAlign: VerticalAlign.CENTER,
      borders: {
        top: { style: BorderStyle.SINGLE, size: 2, color: LINE },
        bottom: { style: BorderStyle.SINGLE, size: 2, color: LINE },
        left: { style: BorderStyle.SINGLE, size: 2, color: LINE },
        right: { style: BorderStyle.SINGLE, size: 2, color: LINE },
      },
      children: [P({ alignment: align, children: [new TextRun({
        text, font: gold ? DISPLAY_FONT : BODY_FONT, bold, color: gold ? GOLD_BRIGHT : INK, size: bold ? 24 : 22
      })] })]
    });
  }
  function row(label, value, isFinal) {
    const shade = isFinal ? "3A2E22" : "241C16";
    return new TableRow({
      children: [
        cell(label, { width: 6360, shade, bold: isFinal, gold: isFinal }),
        cell(value, { width: 3180, shade, bold: true, gold: true, align: AlignmentType.RIGHT }),
      ]
    });
  }

  const buffer = await Packer.toBuffer(doc);
  fs.writeFileSync(OUT, buffer);
  console.log("Wrote", OUT);
})();
