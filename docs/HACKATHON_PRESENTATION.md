## Darwin Hackathon Presentation (NitroStack)

### Market problem we’re solving (what’s broken today)
- **Analytics-to-action gap**: Teams can measure friction (events, funnels, drop-offs), but converting that into a **specific root cause in code + a safe patch** is still manual work.
- **Slow iteration loop**: Even when analytics show a clear problem, the workflow is usually: dashboard → ticket → engineer investigation → PR → release.
- **Trust/safety**: Fully automated fixes are risky, so teams need an **approval gate** before changes become PRs.

### What the current market typically provides (and where it stops)
- **Product analytics platforms** (example: PostHog; similarly Amplitude/Mixpanel categories):
  - **Event capture + dashboards/funnels/cohorts**
  - Often **feature flags/experimentation workflows**
  - **Important (fact, based on our implementation)**: In Luxora we use PostHog for **event capture** and **feature flags/experiments** (`ecommerce-app/docs/POSTHOG_EXPERIMENTS_GUIDE.md`, `ecommerce-app/context/PostHogProvider.tsx`).
- **Session replay / qualitative tooling** (optional): helps *see* user behavior, but still doesn’t produce repo-specific patches by itself.
- **Error/performance monitoring**: great for crashes and traces, but not an end-to-end “UX signal → PR” loop.

### What’s missing in the market (the gap Darwin fills)
- A standard, end-to-end workflow that:
  - **Detects** UX friction patterns from analytics
  - **Diagnoses** root cause by reading the actual codebase
  - Produces a **minimal patch** (`original_code → suggested_code`)
  - Runs a **human-in-the-loop approval**
  - Then **creates a GitHub PR** and tracks it

### What Darwin adds (what PostHog doesn’t do *by itself* in our system)
- **PostHog’s role in our system**: measurement layer (capture + query).
- **Darwin’s role**: action layer on top of measurement:
  - **Watcher** queries analytics (HogQL via our `posthog_query` tool) and writes `signals` to MongoDB.
  - **Analyst** turns signals into `ux_issues` with a strict `recommended_fix` patch payload.
  - **Decision Center (Studio widget)** provides **approve/reject** (human-in-the-loop).
  - **Engineer** creates PRs via our `github_create_pr` tool (patch-based).

### What Darwin is for (the 1-liner)
- **Darwin is an AI Growth Engineer** that turns **real user-behavior analytics** into **actionable UX fixes** (and PRs), with a **human-in-the-loop** approval step.

### The problem we’re solving
- **Observation gap**: Product teams see analytics, but translating it into *specific code changes* is slow and manual.
- **Feedback loop delay**: By the time friction is diagnosed and fixed, users have already churned.
- **Trust**: Fully autonomous code changes are risky—so we built **approval-first automation**.

### What we built (Hackathon deliverables)
- **Luxora (React Native app)**: Generates realistic test analytics for demos + ongoing validation.
- **Darwin Multi-Agent (Python / CrewAI)**:
  - **Watcher**: queries PostHog and detects friction signals
  - **Analyst**: diagnoses root cause and proposes a precise patch (original → suggested)
  - **Engineer**: creates GitHub PRs using a patch-based approach
- **MongoDB Atlas**: shared team datastore (`signals`, `ux_issues`, `pull_requests`, `agent_logs`, etc.)
- **Darwin REST API (FastAPI)**: secure API layer (Bearer token) for tools + UI
- **Darwin Acceleration Engine (NitroStack MCP + Widgets)**: “Studio face” for dashboards + approvals

---

## Slide-by-slide deck (copy/paste into Google Slides)

### Slide 1 — Title
- **Darwin: AI Growth Engineer**
- **From UX friction → diagnosis → approved PRs**
- Hackathon: NitroStack + PostHog + MongoDB Atlas + FastAPI

**Speaker notes**
- Darwin is not “another chatbot.” It’s a system that **observes real behavior** and **ships fixes** with approval.

---

### Slide 2 — The core idea
- **Input**: user behavior events (PostHog)
- **Output**: prioritized UX issues + recommended code patches + PRs
- **Constraint**: **human-in-the-loop** approval before code is changed

---

### Slide 3 — Architecture (big picture)
**Data/Control plane**
- **PostHog** (analytics source)
- **Darwin Multi-Agent** (Watcher → Analyst → Engineer)
- **MongoDB Atlas** (persistent store)
- **Darwin REST API (FastAPI)** (secure access layer)
- **NitroStack MCP + Widgets (Studio UI)** (dashboards + approvals)

**Diagram**
```text
Luxora (React Native)
  └─ generates events (dev test generator)
      └─► PostHog (events/persons/insights)
             └─► Darwin Watcher (HogQL queries)
                    └─► MongoDB Atlas: signals
                           └─► Darwin Analyst (reads signals + GitHub code)
                                  └─► MongoDB Atlas: ux_issues (recommended_fix)
                                         └─► Human approval (Studio Decision Center or CLI review)
                                                └─► Engineer creates PR (patch-based)
                                                       └─► MongoDB Atlas: pull_requests
                                                              └─► NitroStack widgets render everything
```

---

### Slide 4 — Test data generation (Luxora app)
- **Dev-only UI**: a “🧪 Test Data Generator” button
- **Personas**: rage clicker, cart abandoner, coupon hunter, quantity spammer, etc.
- **Events emitted to PostHog**:
  - core: `product_added_to_cart`, `checkout_initiated`, `coupon_failed`, `purchase_completed`, …
  - session: `$identify`, `$screen`, `session_started`, `session_ended`

**Speaker notes**
- This makes the demo deterministic: we can generate “friction patterns” on demand, then show Darwin detect them.

---

### Slide 5 — PostHog: what we use it for
- **Capture**: Luxora sends events via `posthog-react-native`
- **Query**: Darwin queries PostHog using **HogQL** (`/api/projects/{id}/query/`)
- **Evidence**: Darwin can also fetch **session recording URLs** (where available)

**Key distinction (important term accuracy)**
- **Luxora uses a project API key (`phc_*`)** to *send/capture events*
- **Darwin uses a personal API key (`phx_*`)** to *query analytics via REST*

---

### Slide 6 — From PostHog to DB: the Watcher step
- Watcher task: “Detect UX friction signals from PostHog analytics”
- For each signal, it writes into MongoDB `signals` with:
  - **type** (e.g., `rage_click`, `drop_off`, `error_spike`)
  - **severity** (`critical/high/medium/low`)
  - **page**, **element**, **metric_name/metric_value**
  - **affected_users**
  - **processed: false** (so Analyst can pick it up)

---

### Slide 7 — From DB to “code patch”: the Analyst step
- Analyst reads **unprocessed signals** from MongoDB
- Analyst reads source from GitHub, diagnoses **root_cause**
- Analyst writes MongoDB `ux_issues` with a strict `recommended_fix` payload:
  - `file_path`
  - `original_code` (copied EXACTLY)
  - `suggested_code` (replacement)
  - plus: priority, confidence, user_impact, business_impact
- Analyst marks original `signals.processed = true`

---

### Slide 8 — Human-in-the-loop approval
- Approval is the trust boundary:
  - **Approve**: issue becomes eligible for PR creation
  - **Reject**: skip or require better fix
- Two ways to approve:
  - **CLI**: `python scripts/run_darwin.py --mode review`
  - **Studio UI**: NitroStack **Decision Center** widget (approve/reject buttons)

---

### Slide 9 — Engineer: patch-based PR creation
- Engineer pulls **one approved issue**
- Creates a GitHub PR using a **patch-based** method:
  - find `original_code` in the file
  - replace with `suggested_code`
- Persists PR record in MongoDB `pull_requests`
- Updates `ux_issues.status = pr_created`

---

### Slide 10 — Darwin REST API (FastAPI): why it exists
- NitroStack should **not** talk to MongoDB directly
- We expose a secure API layer:
  - `/api/signals`
  - `/api/ux-issues` (+ approve/reject)
  - `/api/pull-requests`
  - `/api/darwin/run`
  - `/api/stats`
- **Auth**: `Authorization: Bearer DARWIN_API_KEY`

---

### Slide 11 — NitroStack “Studio face”: tools + widgets
**Tools** (MCP)
- `darwin_dna`, `darwin_ears`, `darwin_brain`
- `darwin_thumbs`, `darwin_thumbs_down`
- `darwin_muscle`
- `darwin_eye`

**Widgets** (React)
- **Stats Dashboard**: totals + breakdowns + pending actions
- **Signals Dashboard**: signal list + severity charts + “open in PostHog”
- **Decision Center**: code diff + approve/reject + PR link when created
- **Pipeline Status**: trigger analyze/engineer/full modes (optional dry run)

---

### Slide 12 — End-to-end demo script (5 minutes)
- **Step 1 (30s)**: In Luxora, press **🧪 Generate All Test Data**
- **Step 2 (30s)**: Show PostHog events/persons (proof data exists)
- **Step 3 (60s)**: Run Darwin analyze (Watcher + Analyst)
  - CLI: `python scripts/run_darwin.py --mode analyze`
  - or Studio: `darwin_eye` (runs analysis)
- **Step 4 (90s)**: In Studio, open:
  - **Signals Dashboard** → show critical signals
  - **Decision Center** → review diff
  - **Approve** the fix
- **Step 5 (60s)**: Run Engineer to create PR:
  - CLI: `python scripts/run_darwin.py --mode engineer`
  - or Studio: approve with “create PR immediately” (if enabled)
- **Step 6 (30s)**: Open PR link, show patch, merge (optional)

---

### Slide 13 — Why this matters (impact framing)
- **Speed**: hours → minutes from “signal” to “PR”
- **Quality**: fixes are anchored in **real user behavior**
- **Safety**: approval gate prevents risky automation
- **Scalability**: persistent DB + API + UI = team workflow, not a one-off script

---

### Slide 14 — What’s next
- Stronger friction detection:
  - define canonical event taxonomy for mobile
  - build richer HogQL queries per pattern
- Better evidence:
  - session replay support (when enabled)
  - attach recordings/links directly into `signals`/`ux_issues`
- Tighter Studio experience:
  - one-click “Analyze this signal”
  - better diff rendering, batch approvals, PR status refresh

---

## Appendix — “Exact terms” cheat sheet (use in presentation)
- **PostHog**: product analytics + event capture + HogQL querying
- **HogQL**: SQL-like query language used via PostHog `/query/` endpoint
- **CrewAI**: multi-agent orchestration framework (Watcher/Analyst/Engineer)
- **MongoDB Atlas**: cloud database storing signals/issues/PR records
- **FastAPI**: Darwin REST API server
- **NitroStack MCP Server**: exposes `@Tool` functions to AI chat
- **NitroStack Widgets**: React UI surfaces that render tool outputs in Studio

