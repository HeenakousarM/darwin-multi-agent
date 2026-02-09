## Darwin Hackathon — 5‑Minute Demo Runbook (Nitro Studio + GitHub)

Goal: Deliver a “judge story” in 5 minutes: **Hook → Evidence → Decision → PR → Outcome**.

### Pre-demo setup (do this before the call)
- Open/pin these tabs:
  - Nitro Studio: **Stats Dashboard**
  - Nitro Studio: **Signals Dashboard**
  - Nitro Studio: **Decision Center**
  - GitHub PR: **Files changed** view (SS5‑B)
- Ensure at least **1 issue** is visible in Decision Center.
- Have SS screenshots ready as backup if any live step glitches.

---

## Minute-by-minute script (5:00 total)

### 0:00–1:10 — Slides (3 slides)
- **Slide 1 (0:00–0:25)**: Darwin intro + 1-liner
- **Slide 2 (0:25–0:55)**: Market problem
- **Slide 3 (0:55–1:10)**: Architecture one-liner

Transition line:
“Now I’ll show this live in Nitro Studio.”

---

### 1:10–1:30 — Stats Dashboard (Darwin DNA)
Show: KPIs + Pending Actions.

Say:
“This is Darwin DNA: total signals, issues pending review, and PRs we’ve created — with pending actions surfaced.”

---

### 1:30–2:05 — Signals Dashboard (Darwin Ears)
Show: list view and call out one high/critical signal.

Say:
“Darwin Ears surfaces the highest severity friction signals — where they happen and how often.”

---

### 2:05–3:20 — Decision Center (Darwin Brain)
Show: root cause + user impact + diff.

Say:
“Darwin Brain diagnoses the root cause in code and proposes a minimal patch. This is the trust boundary: approve or reject.”

Action:
- Click **Approve Fix** (and PR creation trigger if that’s your flow).

---

### 3:20–3:55 — PR created in Studio
Show: “PR CREATED” state + PR link.

Say:
“Once approved, Darwin generates a PR and shows the link right inside Studio.”

---

### 3:55–4:40 — GitHub PR (Files changed)
Show: the +1/-1 diff (minimal patch).

Say:
“This is the actual PR — minimal, reviewable, and ready to merge.”

---

### 4:40–5:00 — Close (back to Stats or just speak)
Say:
“In minutes: signal → diagnosis → approved fix → PR. That’s Darwin.”

---

## If something fails live (fallback lines)
- If widgets don’t load: “Here are screenshots from the same flows (signals → diff → PR).”
- If PR creation is slow: open an already-created PR and say “This is the end artifact Darwin produces after approval.”

