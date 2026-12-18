# Repeatable YouTube Packaging, Title/Thumbnail, and Production Workflows (Quy trình sản xuất YouTube lặp lại từ đóng gói Title, Thumbnail đến kịch bản)

> **Category / Danh mục:** Career, Productivity & Creator | **Repository:** `vbc-official/pro-youtube-creator-channel-system` | **License:** MIT

- **EN:** Builds a repeatable YouTube creator operating system covering ideation, title-and-thumbnail-first packaging, high-retention scripting, batch filming, and post-publish iteration.
- **VI:** **Quy trình sản xuất YouTube lặp lại từ đóng gói Title, Thumbnail đến kịch bản** - Xây dựng hệ thống vận hành kênh YouTube bài bản từ lên ý tưởng, thiết kế tiêu đề-thumbnail trước, viết kịch bản giữ chân cao, quay hàng loạt đến tối ưu sau xuất bản.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Repeatable YouTube Packaging, Title/Thumbnail, and Production Workflows** (**Quy trình sản xuất YouTube lặp lại từ đóng gói Title, Thumbnail đến kịch bản**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Launching or systemizing a YouTube channel so uploads stay consistent without creator burnout.
- Improving low Click-Through Rate (CTR) or early 30-second audience retention drops.
- Moving from ad-hoc filming to a structured pre-production -> batching -> editing pipeline.
- Validating video concepts before investing 15+ hours in filming and editing.

**Sample Prompts (EN / VI):**
- *"Use `pro-youtube-creator-channel-system` to execute Repeatable YouTube Packaging, Title/Thumbnail, and Production Workflows for my current project."*
- *"Áp dụng skill `pro-youtube-creator-channel-system` (Quy trình sản xuất YouTube lặp lại từ đóng gói Title, Thumbnail đến kịch bản) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Repeatable YouTube Packaging, Title/Thumbnail, and Production Workflows."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Packaging Before Scripting: Never film a video until the Title, Thumbnail concept, and core Curiosity Gap are validated.
- First 30 Seconds Win Retention: Immediately confirm the click's promise, raise stakes, and skip long animated intros.
- One Viewer Avatar: Speak directly to one clearly defined viewer problem and level rather than trying to please everyone.
- Iterate on Outliers: Study your top 20% performing videos and double down on winning formats and topics.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Channel Niche & Viewer Avatar** | Core topic area, target audience skill level, and channel goal (ads, sponsorships, product funnel). |
| **Publishing Cadence & Hours** | Realistic upload frequency (e.g., 1x/week or 2x/month) and weekly production hours. |
| **Current Bottlenecks & Metrics** | Biggest slowdowns (scripting, editing, thumbnails) and current CTR / Average View Duration if available. |
| **Gear & Team Setup** | Solo creator vs. outsourced editor/thumbnail designer. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Channel Niche & Viewer Avatar": "<Core topic area, target audience skill level, an>",
  "Publishing Cadence & Hours": "<Realistic upload frequency (e.g., 1x/week or 2x/>",
  "Current Bottlenecks & Metrics": "<Biggest slowdowns (scripting, editing, thumbnail>",
  "Gear & Team Setup": "<Solo creator vs. outsourced editor/thumbnail des>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Establish Idea Validation & Packaging Gate
  - Generate 10-15 title/thumbnail pairs per concept before writing a single word of script.
  - Score ideas on Search Intent vs. Browse/Suggested appeal and verify clear visual contrast for mobile thumbnails (<=3-4 words).

### Step 2: Structure High-Retention Video Scripts
  - Write a 15-to-30-second Hook confirming the title/thumbnail promise and stating what changes by watching.
  - Break the body into 3-5 escalating 're-hooks' or chapters so pacing stays tight and fluff-free.

### Step 3: Design a Weekly/Bi-Weekly Production Pipeline
  - Separate creative modes into distinct days/blocks: Ideation/Packaging -> Scripting -> Batch Filming -> Editing/QC -> Upload.
  - Build a repeatable Notion/Kanban status board with checklists for B-roll, audio levels, and end-screen CTAs.

### Step 4: Execute Launch & 48-Hour Packaging A/B Check
  - Prepare 2-3 backup thumbnails and titles before publish in case initial 24-hour CTR underperforms channel baseline.
  - Pin a conversation-starting comment and link a relevant next video via end screen.

### Step 5: Run Monthly Outlier & Retention Retrospectives
  - Inspect retention graphs at 0:30, mid-roll dips, and spikes to refine future pacing and topics.
  - Log top-performing title/thumbnail patterns into a swipe file to guide next month's ideation.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Title + Thumbnail Rule: They must complement each other, never repeat the exact same 4 words.
- Hook Formula: [Validate Click] + [Stakes/Curiosity Gap] + [Immediate First Payoff] in <=30 seconds.
- 3-Element Thumbnail Cap: Maximum 3 visual focal points (e.g., face/subject + object + 2-3 word text).

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Spending 20 hours editing a video with a weak, vague title that nobody clicks.
- [!] Starting videos with 'Hey guys, welcome back, before we start hit subscribe...' causing 30% drop-off.
- [!] Using tiny, cluttered text on thumbnails that is unreadable on a phone screen.
- [!] Trying to upload 3 times a week solo and burning out by month two.

### Verification Checklist
- [ ] Title & Thumbnail Packaging scorecard and pre-flight checklist.
- [ ] High-retention video script template (Hook, Re-hooks, Payoff, CTA).
- [ ] End-to-end production pipeline stages and batching schedule.
- [ ] Post-publish 48-hour diagnostic and monthly outlier review sheet.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/pro-youtube-creator-channel-system.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\pro-youtube-creator-channel-system` (Windows) or `~/.gemini/config/plugins/pro-youtube-creator-channel-system` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/pro-youtube-creator-channel-system/` into `.agents/skills/pro-youtube-creator-channel-system` or `.claude/skills/pro-youtube-creator-channel-system`.

### Repository Layout / Cấu trúc tệp
```text
pro-youtube-creator-channel-system/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/pro-youtube-creator-channel-system/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
