#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
  "id": "491",
  "slug": "pro-youtube-creator-channel-system",
  "title": "Repeatable YouTube Packaging, Title/Thumbnail, and Production Workflows",
  "description": "Builds a repeatable YouTube creator operating system covering ideation, title-and-thumbnail-first packaging, high-retention scripting, batch filming, and post-publish iteration.",
  "category": "Career, Productivity & Creator",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Channel Niche & Viewer Avatar",
      "detail": "Core topic area, target audience skill level, and channel goal (ads, sponsorships, product funnel)."
    },
    {
      "field": "Publishing Cadence & Hours",
      "detail": "Realistic upload frequency (e.g., 1x/week or 2x/month) and weekly production hours."
    },
    {
      "field": "Current Bottlenecks & Metrics",
      "detail": "Biggest slowdowns (scripting, editing, thumbnails) and current CTR / Average View Duration if available."
    },
    {
      "field": "Gear & Team Setup",
      "detail": "Solo creator vs. outsourced editor/thumbnail designer."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Establish Idea Validation & Packaging Gate",
      "actions": [
        "Generate 10-15 title/thumbnail pairs per concept before writing a single word of script.",
        "Score ideas on Search Intent vs. Browse/Suggested appeal and verify clear visual contrast for mobile thumbnails (<=3-4 words)."
      ]
    },
    {
      "stepTitle": "Structure High-Retention Video Scripts",
      "actions": [
        "Write a 15-to-30-second Hook confirming the title/thumbnail promise and stating what changes by watching.",
        "Break the body into 3-5 escalating 're-hooks' or chapters so pacing stays tight and fluff-free."
      ]
    },
    {
      "stepTitle": "Design a Weekly/Bi-Weekly Production Pipeline",
      "actions": [
        "Separate creative modes into distinct days/blocks: Ideation/Packaging -> Scripting -> Batch Filming -> Editing/QC -> Upload.",
        "Build a repeatable Notion/Kanban status board with checklists for B-roll, audio levels, and end-screen CTAs."
      ]
    },
    {
      "stepTitle": "Execute Launch & 48-Hour Packaging A/B Check",
      "actions": [
        "Prepare 2-3 backup thumbnails and titles before publish in case initial 24-hour CTR underperforms channel baseline.",
        "Pin a conversation-starting comment and link a relevant next video via end screen."
      ]
    },
    {
      "stepTitle": "Run Monthly Outlier & Retention Retrospectives",
      "actions": [
        "Inspect retention graphs at 0:30, mid-roll dips, and spikes to refine future pacing and topics.",
        "Log top-performing title/thumbnail patterns into a swipe file to guide next month's ideation."
      ]
    }
  ],
  "rules": [
    "Title + Thumbnail Rule: They must complement each other, never repeat the exact same 4 words.",
    "Hook Formula: [Validate Click] + [Stakes/Curiosity Gap] + [Immediate First Payoff] in <=30 seconds.",
    "3-Element Thumbnail Cap: Maximum 3 visual focal points (e.g., face/subject + object + 2-3 word text)."
  ],
  "pitfalls": [
    "Spending 20 hours editing a video with a weak, vague title that nobody clicks.",
    "Starting videos with 'Hey guys, welcome back, before we start hit subscribe...' causing 30% drop-off.",
    "Using tiny, cluttered text on thumbnails that is unreadable on a phone screen.",
    "Trying to upload 3 times a week solo and burning out by month two."
  ],
  "checklist": [
    "Title & Thumbnail Packaging scorecard and pre-flight checklist.",
    "High-retention video script template (Hook, Re-hooks, Payoff, CTA).",
    "End-to-end production pipeline stages and batching schedule.",
    "Post-publish 48-hour diagnostic and monthly outlier review sheet."
  ]
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
