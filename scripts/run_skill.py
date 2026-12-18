#!/usr/bin/env python3
"""Python runner and input validator for pro-youtube-creator-channel-system."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
