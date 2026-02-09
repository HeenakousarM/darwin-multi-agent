# 🧬 Darwin - Implementation Progress Tracker

> **Track your progress through each implementation phase**  
> Mark items with `[x]` as you complete them

**Started:** February 5, 2026  
**Target Completion:** February 8, 2026  
**Team:** heenakousarm-cloud, anands@wekancode.com

---

## 📊 Overall Progress

| Phase | Status | Progress | Time Spent |
|-------|--------|----------|------------|
| Phase 0: Environment Setup | ✅ Complete | 100% | ~20 min |
| Phase 1: Project Structure | ✅ Complete | 100% | ~25 min |
| Phase 2: Data Models | ✅ Complete | 100% | ~15 min |
| Phase 3: CrewAI Tools | ✅ Complete | 100% | ~20 min |
| Phase 4: CrewAI Agents | ✅ Complete | 100% | ~10 min |
| Phase 5: Tasks & Crew | ✅ Complete | 100% | ~15 min |
| Phase 5.5: Darwin REST API | ✅ Complete | 100% | ~3 hrs |
| Phase 6: NitroStack MCP Server | ✅ Complete | 100% | ~12 hrs |
| Phase 7: Integration Testing | 🟡 In Progress | 90% | ~5 hrs |
| Phase 8: Demo Polish | ⬜ Not Started | 0% | - |

**Status Legend:**
- ⬜ Not Started
- 🟡 In Progress
- ✅ Complete
- ⏸️ Blocked
- ❌ Skipped

---

## Phase 0: Environment Setup
**Estimated Time:** 30 minutes  
**Actual Time:** ~20 minutes  
**Status:** ✅ Complete

### Prerequisites Check
- [x] Python 3.11+ installed → Version: 3.11.14
- [x] Node.js 18+ installed → Version: v24.10.0
- [x] MongoDB Compass installed
- [x] Git installed → Version: 2.51.1

### MongoDB Setup
- [x] MongoDB Compass opened
- [x] Connected to `localhost:27017` (later migrated to Atlas)
- [x] Created database: `darwin`
- [x] Created collection: `signals`
- [x] Created collection: `ux_issues`
- [x] Created collection: `tasks`
- [x] Created collection: `pull_requests`
- [x] Created collection: `agent_logs`
- [x] Created collection: `code_fixes`
- [x] Created collection: `product_metrics`
- [x] Created collection: `insights`
- [x] **Migrated to MongoDB Atlas** (cloud) for team collaboration

### API Keys Verification
- [x] PostHog Personal API Key (`phx_*`) - ✅ Connected to "Luxora" project
- [x] GitHub Personal Access Token (`ghp_*`) - ✅ Authenticated as heenakousarm-cloud
- [x] Gemini API Key (`AIza*`) - ✅ Working
- [x] Darwin API Key (`darwin_sk_*`) - ✅ Generated for NitroStack

**Phase 0 Notes:**
```
- Installed Python 3.11.14 via Homebrew
- Created 8 MongoDB collections in darwin database
- PostHog: Connected to Luxora project (ID: 289987)
- GitHub: Authenticated as heenakousarm-cloud
- Gemini: Key working after quota reset
- MongoDB: Migrated from local to Atlas for team access
- Darwin API Key: Generated for secure NitroStack integration
```

---

## Phase 1: Project Structure & Config
**Estimated Time:** 1.5 hours  
**Actual Time:** ~25 minutes  
**Status:** ✅ Complete

### 1.1 Create GitHub Repositories
- [x] Created `darwin-multi-agent` repository → https://github.com/heenakousarm-cloud/darwin-multi-agent
- [x] Created `darwin-acceleration-engine` repository → https://github.com/heenakousarm-cloud/darwin-acceleration-engine
- [x] Added collaborator: anand-shirahatti (anands@wekancode.com) - Invitation sent

### 1.2 darwin-multi-agent Folder Structure
- [x] Created `darwin-multi-agent/` folder
- [x] Created `src/` directory
- [x] Created `src/__init__.py`
- [x] Created `src/config/` directory
- [x] Created `src/config/__init__.py`
- [x] Created `src/models/` directory
- [x] Created `src/models/__init__.py`
- [x] Created `src/db/` directory
- [x] Created `src/db/__init__.py`
- [x] Created `src/tools/` directory
- [x] Created `src/tools/__init__.py`
- [x] Created `src/agents/` directory
- [x] Created `src/agents/__init__.py`
- [x] Created `src/tasks/` directory
- [x] Created `src/tasks/__init__.py`
- [x] Created `src/crew/` directory
- [x] Created `src/crew/__init__.py`
- [x] Created `scripts/` directory
- [x] Created `data/mock/` directory
- [x] Created `api/` directory (for Darwin REST API)
- [x] Created `docs/` directory (for documentation)

### 1.3 Python Environment
- [x] Created virtual environment: `python3.11 -m venv venv`
- [x] Activated venv: `source venv/bin/activate`
- [x] Created `requirements.txt`
- [x] Installed dependencies: `pip install -r requirements.txt`
- [x] Verified CrewAI: v1.9.3 ✅
- [x] Added FastAPI and Uvicorn for REST API

### 1.4 Configuration Files
- [x] Created `src/config/settings.py`
- [x] Created `.env.example`
- [x] Created `.env` (with actual keys)
- [x] Created `.gitignore`
- [x] Created `README.md`

### 1.5 Test Connections Script
- [x] Created `scripts/test_connections.py`
- [x] Tested MongoDB connection ✅ (8 collections)
- [x] Tested PostHog connection ✅ (Luxora project)
- [x] Tested GitHub connection ✅ (heenakousarm-cloud)
- [x] Tested Gemini connection ✅

**Phase 1 Notes:**
```
- Created GitHub repos: darwin-multi-agent, darwin-acceleration-engine
- Collaborator anand-shirahatti invited to both repos
- Python 3.11 venv with CrewAI 1.9.3 installed
- All configurations verified via test_connections.py
- MongoDB: 8 collections ready (now on Atlas)
- PostHog: Connected to Luxora (ID: 289987)
- GitHub: Access to Luxora_ReactNative repo
- Added api/ folder for Darwin REST API
- Added docs/ folder for all documentation
```

---

## Phase 2: Data Models & MongoDB
**Estimated Time:** 1 hour  
**Actual Time:** ~15 minutes  
**Status:** ✅ Complete

### 2.1 Enums
- [x] Created `src/models/enums.py`
- [x] Defined `SignalType` enum (7 types)
- [x] Defined `Severity` enum (4 levels)
- [x] Defined `SignalStatus` enum (5 states)
- [x] Defined `UXIssueStatus` enum (10 states)
- [x] Defined `TaskPriority` enum (4 levels)
- [x] Defined `AgentType` enum (3 agents)
- [x] Added `TaskStatus`, `PRStatus`, `LogLevel` enums
- [x] Added severity thresholds constants

### 2.2 Pydantic Models
- [x] Created `src/models/signal.py` (Signal model)
- [x] Created `src/models/ux_issue.py` (UXIssue + RecommendedFix models)
- [x] Created `src/models/task.py` (Task model)
- [x] Created `src/models/pull_request.py` (PullRequest + FileChange models)
- [x] Updated `src/models/__init__.py` with all exports

### 2.3 MongoDB Client
- [x] Created `src/db/mongodb.py`
- [x] Implemented `get_database()` function
- [x] Implemented `get_collection()` function
- [x] Implemented CRUD helpers (insert_one, find_one, update_one, etc.)
- [x] Implemented specialized queries (get_unprocessed_signals, etc.)
- [x] Tested connection with models ✅
- [x] Added logging functions (log_agent_action, log_insight, etc.)

**Phase 2 Notes:**
```
- Created 9 enums for type safety
- Created 6 Pydantic models (Signal, UXIssue, Task, PullRequest, etc.)
- MongoDB client with full CRUD operations
- Specialized queries for agent pipeline
- All models tested with MongoDB serialization
- Added logging functions for comprehensive data tracking
```

---

## Phase 3: CrewAI Custom Tools
**Estimated Time:** 2 hours  
**Actual Time:** ~20 minutes  
**Status:** ✅ Complete

### 3.1 PostHog Tools
- [x] Created `src/tools/posthog_tools.py`
- [x] Implemented `PostHogQueryTool`
  - [x] Rage clicks query (with fallback to rapid clicks)
  - [x] Drop-offs query (funnel analysis)
  - [x] Events query
  - [x] Persons query
- [x] Implemented `PostHogRecordingsTool`
  - [x] Session recordings fetch
- [x] Tested PostHog tools instantiation ✅

### 3.2 GitHub Tools
- [x] Created `src/tools/github_tools.py`
- [x] Implemented `GitHubReadTool`
  - [x] File read with line numbers
- [x] Implemented `GitHubPRTool`
  - [x] Branch creation
  - [x] File update/create
  - [x] PR creation with labels
  - [x] **Patch-based approach** (original_code + suggested_code)
- [x] Implemented `GitHubCheckBranchTool`
- [x] Implemented `GitHubListFilesTool`
- [x] Tested GitHub tools ✅ (listed Luxora app directory)

### 3.3 MongoDB Tools
- [x] Created `src/tools/mongodb_tools.py`
- [x] Implemented `MongoDBReadTool` (query with JSON)
- [x] Implemented `MongoDBWriteTool` (insert with robust JSON parsing)
- [x] Implemented `MongoDBUpdateTool` (update by ID)
- [x] Implemented `MongoDBFindByIdTool`
- [x] Implemented `MongoDBCountTool`
- [x] Implemented `GetUnprocessedSignalsTool` (Watcher→Analyst)
- [x] Implemented `GetPendingTasksTool` (Engineer)
- [x] Tested MongoDB tools ✅ (write/read cycle working)

### 3.4 Tools Index
- [x] Updated `src/tools/__init__.py` with all exports
- [x] Created WATCHER_TOOLS, ANALYST_TOOLS, ENGINEER_TOOLS groups

**Phase 3 Notes:**
```
- Created 13 custom CrewAI tools total
- PostHog: 2 tools (query + recordings)
- GitHub: 4 tools (read, PR, check branch, list files)
- MongoDB: 7 tools (read, write, update, find, count + 2 convenience)
- All tools use Pydantic schemas for input validation
- Created tool groups for each agent type
- GitHub PR tool uses patch-based approach for LLM token efficiency
- MongoDB write tool has robust JSON parsing for LLM output
```

---

## Phase 4: CrewAI Agents
**Estimated Time:** 2 hours  
**Actual Time:** ~10 minutes  
**Status:** ✅ Complete

### 4.1 Watcher Agent (🕵️ Eyes)
- [x] Created `src/agents/watcher.py`
- [x] Defined role: "UX Friction Detector"
- [x] Defined goal (detect rage clicks, drop-offs, errors)
- [x] Defined backstory
- [x] Attached tools: PostHogQueryTool, PostHogRecordingsTool, MongoDBWriteTool, MongoDBReadTool
- [x] Set LLM: Gemini 2.0 Flash
- [x] Tested agent standalone ✅

### 4.2 Analyst Agent (🧠 Brain)
- [x] Created `src/agents/analyst.py`
- [x] Defined role: "UX Root Cause Analyst"
- [x] Defined goal (diagnose root cause, recommend fixes)
- [x] Defined backstory (React Native/UX expert)
- [x] Attached tools: GitHubReadTool, GitHubListFilesTool, MongoDBReadTool, MongoDBWriteTool, MongoDBUpdateTool, GetUnprocessedSignalsTool
- [x] Set LLM: Gemini 2.0 Flash
- [x] Tested agent standalone ✅
- [x] Added stricter guidelines for smaller, focused patches

### 4.3 Engineer Agent (👩‍💻 Hands)
- [x] Created `src/agents/engineer.py`
- [x] Defined role: "Autonomous Code Fixer"
- [x] Defined goal (implement fixes, create PRs)
- [x] Defined backstory (senior React Native engineer)
- [x] Attached tools: GitHubReadTool, GitHubPRTool, GitHubListFilesTool, MongoDBReadTool, MongoDBWriteTool, MongoDBUpdateTool, GetPendingTasksTool
- [x] Set LLM: Gemini 2.0 Flash
- [x] Tested agent standalone ✅
- [x] Uses patch-based PR creation approach

### 4.4 Agents Index
- [x] Updated `src/agents/__init__.py` with all exports
- [x] Created ALL_AGENTS_METADATA for easy access

**Phase 4 Notes:**
```
- Created 3 specialized agents with Gemini 2.0 Flash LLM
- Watcher: 4 tools for PostHog monitoring
- Analyst: 6 tools for root cause analysis (with stricter patch guidelines)
- Engineer: 7 tools for code fixes and PRs (patch-based approach)
- All agents have detailed goals and backstories
- Agents index created with metadata for logging
```

---

## Phase 5: CrewAI Tasks & Crew
**Estimated Time:** 1.5 hours  
**Actual Time:** ~15 minutes  
**Status:** ✅ Complete

### 5.1 Task Definitions
- [x] Created `src/tasks/all_tasks.py`
- [x] Defined `detect_signals_task`
  - [x] Description complete (7 detailed steps)
  - [x] Expected output defined
  - [x] Assigned to Watcher
- [x] Defined `analyze_issues_task`
  - [x] Description complete (4 detailed steps)
  - [x] Expected output defined
  - [x] Assigned to Analyst
  - [x] Context linked to detect_signals_task
  - [x] Stricter guidelines for patch generation
- [x] Defined `fix_and_pr_task`
  - [x] Description complete (5 detailed steps)
  - [x] Expected output defined
  - [x] Assigned to Engineer
  - [x] Context linked to analyze_issues_task
  - [x] Uses patch-based PR creation
- [x] Created TASK_METADATA for logging
- [x] Tested task creation ✅

### 5.2 Darwin Crew
- [x] Created `src/crew/darwin_crew.py`
- [x] Implemented `create_darwin_crew()` function
- [x] Implemented `run_darwin()` function
- [x] Supported modes: full, analyze, engineer, review
- [x] Added convenience functions (run_full_pipeline, run_analysis_only, run_engineer_only)
- [x] Tested all modes ✅

### 5.3 Main Entry Script
- [x] Created `scripts/run_darwin.py`
- [x] Added ASCII banner (beautiful Darwin logo)
- [x] Added config display (table format)
- [x] Added mode parsing (full, analyze, engineer, review)
- [x] Added error handling
- [x] Added --seed flag for demo data
- [x] Added --quiet flag for reduced output
- [x] Added human-in-the-loop approval for review mode
- [x] Added MongoDB logging functions
- [x] Tested help, config, and seed modes ✅

### 5.4 Full Pipeline Test
- [x] Script runs without errors
- [x] Config display works
- [x] Seed data works
- [x] Full pipeline tested ✅
- [x] PRs created successfully on GitHub

**Phase 5 Notes:**
```
- Created 3 detailed task definitions with clear descriptions
- Darwin Crew supports 4 modes: full, analyze, engineer, review
- Main entry script with beautiful ASCII banner
- Config display in table format
- Review mode has human-in-the-loop approval
- Full pipeline tested and working
- PRs successfully created on Luxora_ReactNative repo
```

---

## Phase 5.5: Darwin REST API (NEW)
**Estimated Time:** 3 hours  
**Actual Time:** ~3 hours  
**Status:** ✅ Complete

### 5.5.1 API Setup
- [x] Created `api/` directory structure
- [x] Created `api/__init__.py`
- [x] Created `api/main.py` (FastAPI app)
- [x] Added CORS middleware
- [x] Created `scripts/run_api.py` (API runner)

### 5.5.2 Authentication Middleware
- [x] Created `api/middleware/__init__.py`
- [x] Created `api/middleware/auth.py`
- [x] Implemented Bearer token authentication
- [x] Added `DARWIN_API_KEY` to settings
- [x] Protected all `/api/*` endpoints

### 5.5.3 API Routes
- [x] Created `api/routes/__init__.py`
- [x] Created `api/routes/signals.py`
  - [x] `GET /api/signals/` - List signals
  - [x] `GET /api/signals/{id}` - Get signal by ID
  - [x] `GET /api/signals/summary/by-severity` - Severity breakdown
- [x] Created `api/routes/ux_issues.py`
  - [x] `GET /api/ux-issues/` - List UX issues
  - [x] `GET /api/ux-issues/pending-review` - Pending issues
  - [x] `GET /api/ux-issues/{id}` - Get issue by ID
  - [x] `POST /api/ux-issues/{id}/approve` - Approve fix
  - [x] `POST /api/ux-issues/{id}/reject` - Reject fix
  - [x] `GET /api/ux-issues/summary/by-status` - Status breakdown
- [x] Created `api/routes/pull_requests.py`
  - [x] `GET /api/pull-requests/` - List PRs
  - [x] `GET /api/pull-requests/{id}` - Get PR by ID
  - [x] `GET /api/pull-requests/summary/stats` - PR statistics
- [x] Created `api/routes/darwin.py`
  - [x] `POST /api/darwin/run` - Trigger pipeline
  - [x] `GET /api/darwin/status` - Pipeline status
- [x] Created `api/routes/stats.py`
  - [x] `GET /api/stats/` - Dashboard statistics
  - [x] `GET /api/stats/insights` - AI insights
  - [x] `GET /api/stats/agent-logs` - Agent activity
  - [x] `GET /api/stats/product-metrics` - Product metrics

### 5.5.4 Testing
- [x] API starts correctly on http://localhost:8000
- [x] Swagger docs available at http://localhost:8000/docs
- [x] Health check works: `GET /health`
- [x] All public endpoints work without auth
- [x] All protected endpoints require Bearer token
- [x] All 15+ endpoints verified working ✅

**Phase 5.5 Notes:**
```
- Created FastAPI REST API for NitroStack integration
- API runs on http://localhost:8000
- Bearer token authentication with DARWIN_API_KEY
- 15+ endpoints covering signals, issues, PRs, stats
- Swagger UI at /docs for easy testing
- NitroStack will connect to this API (not direct MongoDB)
- This provides secure, centralized data access
```

---

## Phase 6: NitroStack MCP Server (darwin-acceleration-engine)
**Estimated Time:** 12-15 hours  
**Actual Time:** ~12 hrs  
**Status:** ✅ Complete

> **Reference:** See `docs/NITROSTACK_IMPLEMENTATION_PLAN.md` for detailed code examples

### 6.1 Project Setup (30 min) ✅ COMPLETE
- [x] Navigate to Hackathon folder: `cd /Users/heena/Desktop/Hackathon`
- [x] Initialize NitroStack: `npx @nitrostack/cli init darwin-acceleration-engine`
- [x] Selected "Advanced" template (typescript-pizzaz with widgets)
- [x] Review generated template structure
- [x] Create `.env` file with:
  - [x] `DARWIN_API_URL=http://localhost:8000`
  - [x] `DARWIN_API_KEY=darwin_sk_6hhy8503b6m96nmuv5w84pu5ey5ex8hp`
  - [x] `NITROSTACK_PORT=3000`
- [x] Dependencies installed (zod already included in template)
- [x] Created `.gitignore` for NitroStack project
- [x] Updated `package.json` with Darwin description & keywords
- [x] Updated `README.md` with Darwin documentation
- [x] Initialized git and connected to GitHub remote
- [x] Tested server starts successfully (`npm run dev`)

### 6.2 Darwin API Client (15 min) ✅ COMPLETE
- [x] Create `src/lib/darwin-api.ts`
- [x] Implement `DarwinApiClient` class
  - [x] `get(path)` method
  - [x] `post(path, body)` method
  - [x] `put(path, body)` method
  - [x] `delete(path)` method
  - [x] Bearer token authentication
- [x] Added convenience methods for all Darwin endpoints:
  - [x] `healthCheck()`, `getSignals()`, `getUxIssues()`
  - [x] `approveIssue()`, `rejectIssue()`, `getPullRequests()`
  - [x] `triggerDarwin()`, `getStats()`, `getInsights()`
- [x] Export `darwinApi` singleton instance
- [x] Test API connection ✅ (NitroStudio connected, pizza tools working)

### 6.3 Tools - Core MCP Feature #1 (2 hours) ✅ COMPLETE
- [x] Created `src/modules/darwin/darwin.tools.ts` with 7 tools:
  - [x] `darwin_ears` - @Tool + @Widget('signals-dashboard')
  - [x] `darwin_brain` - @Tool + @Widget('decision-center')
  - [x] `darwin_thumbs` - @Tool with issue_id, create_pr_immediately
  - [x] `darwin_thumbs_down` - @Tool with issue_id, reason
  - [x] `darwin_muscle` - @Tool + @Widget('pr-viewer')
  - [x] `darwin_eye` - @Tool with mode (analyze/engineer/full)
  - [x] `darwin_dna` - @Tool for dashboard statistics
- [x] Created `src/modules/darwin/darwin.service.ts`
  - [x] Connects to Darwin REST API via darwinApi client
  - [x] Error handling for all endpoints
- [x] Created `src/modules/darwin/darwin.module.ts`
- [x] Updated `src/app.module.ts` to include DarwinModule
- [x] Updated `src/index.ts` with Darwin branding
- [x] ~~Create `src/tools/get-stats.ts`~~ (Implemented in `darwin.tools.ts`)
  - [x] Calls `GET /api/stats/` via `darwinService.getStats()`

> **Note:** All 7 tools are implemented in a single file `src/modules/darwin/darwin.tools.ts` following NitroStack's module pattern, rather than separate files.

### 6.4 Resources - Core MCP Feature #2 (1 hour) ✅ COMPLETE
- [x] Create `src/resources/signals.resource.ts`
  - [x] `@Resource` decorator for `darwin://signals`
  - [x] `@Resource` decorator for `darwin://signals/critical`
- [x] Create `src/resources/issues.resource.ts`
  - [x] `@Resource` decorator for `darwin://issues`
  - [x] `@Resource` decorator for `darwin://issues/pending`
- [x] Create `src/resources/prs.resource.ts`
  - [x] `@Resource` decorator for `darwin://pull-requests`
- [x] Create `src/modules/resources/resources.module.ts`
- [x] Updated `src/app.module.ts` to include ResourcesModule

### 6.5 Prompts - Core MCP Feature #3 (30 min) ✅ COMPLETE
- [x] Create `src/prompts/analyze-friction.prompt.ts`
  - [x] `@Prompt` decorator
  - [x] Template with signal argument for friction analysis
- [x] Create `src/prompts/diagnose-issue.prompt.ts`
  - [x] `@Prompt` decorator
  - [x] Template with signal, file_path, code arguments
- [x] Create `src/prompts/generate-fix.prompt.ts`
  - [x] `@Prompt` decorator
  - [x] Template with issue_title, root_cause, file_path, original_code arguments
- [x] Create `src/modules/prompts/prompts.module.ts`
- [x] Updated `src/app.module.ts` to include PromptsModule

### 6.6 Middleware - Core MCP Features #4-7 (1 hour) ✅ COMPLETE
- [x] Create `src/middleware/auth.middleware.ts`
  - [x] `@Middleware` decorator
  - [x] API key validation
  - [x] Skip auth for public tools (darwin_dna)
  - [x] AuthenticationError class
- [x] Create `src/middleware/logging.middleware.ts`
  - [x] `@Middleware` decorator
  - [x] Request/response logging
  - [x] Duration tracking
  - [x] In-memory log store with getRecentLogs()
- [x] Create `src/middleware/rate-limit.middleware.ts`
  - [x] `@Middleware` decorator
  - [x] Rate limit tracking per client
  - [x] 100 requests per minute (configurable)
  - [x] RateLimitError class
- [x] Create `src/lib/cache.ts`
  - [x] Cache class with TTL
  - [x] `cachedFetch` helper
  - [x] `invalidateCache` helper
  - [x] Cache statistics
- [x] Create `src/middleware/index.ts` - exports all middleware
- [x] Create `src/modules/middleware/middleware.module.ts`
- [x] Updated `src/app.module.ts` to include MiddlewareModule
- [x] Applied `@UseMiddleware` to all Darwin tools

### 6.7 Widgets - Core MCP Feature #8 (4 hours) ✅ COMPLETE

**✅ ALL ISSUES RESOLVED:**
- Widgets verified and tested against NitroStack SDK patterns
- All widgets use direct fetch() for mutations (no callTool/sendFollowUpMessage for actions)
- Correct isDark theme detection (`theme !== 'light'`)
- Body-themed tool names applied across all tools and widgets
- 3-dot menu (Refresh, Export JSON, Save as Image) added to all 5 widgets
- Enhanced chart styling with gradients and glow effects

#### 6.7.1 Signals Dashboard Widget (1.5 hours) ✅
- [x] Create `src/widgets/app/signals-dashboard/page.tsx`
- [x] Implement Widget SDK features:
  - [x] `useTheme` - Light/dark mode
  - [x] `useWidgetState` - Persist selected signal
  - [x] `callTool` - Chain to darwin_brain
  - [x] `sendFollowUpMessage` - Send analysis results
  - [x] `openExternal` - Link to PostHog
- [x] Implement UI components:
  - [x] Header with signal count
  - [x] View mode toggle (list/chart)
  - [x] Severity badges (critical/high/medium/low)
  - [x] Pie chart for severity distribution (Recharts)
  - [x] Area chart for signals over time
  - [x] Signal list with expand/collapse
  - [x] Analyze and PostHog buttons
- [x] Add animations with Framer Motion
- [x] Add loading and error states

#### 6.7.2 Decision Center Widget - MOST IMPORTANT (2 hours) ✅
- [x] Create `src/widgets/app/decision-center/page.tsx`
- [x] Implement Widget SDK features:
  - [x] `useTheme` - Light/dark mode
  - [x] `useWidgetState` - Current index, approved IDs
  - [x] `callTool` - darwin_thumbs, darwin_eye
  - [x] `sendFollowUpMessage` - Approval confirmation
  - [x] `openExternal` - Link to GitHub
- [x] Implement UI components:
  - [x] Progress bar (current/total issues)
  - [x] Issue header with priority badge
  - [x] Confidence score display
  - [x] Root cause panel
  - [x] User impact panel
  - [x] Code diff view (BEFORE/AFTER)
  - [x] Approve Fix button
  - [x] Approve & Create PR button
  - [x] Skip button
  - [x] Previous/Next navigation
- [x] Integrated code diff with split/unified view toggle
- [x] Add animations with Framer Motion
- [x] Add loading and error states

#### 6.7.3 PR Viewer Widget (1 hour) ✅
- [x] Create `src/widgets/app/pr-viewer/page.tsx`
- [x] Implement Widget SDK features:
  - [x] `useTheme` - Light/dark mode
  - [x] `useWidgetState` - Expanded PR
  - [x] `openExternal` - Link to GitHub PR
  - [x] `sendFollowUpMessage` - PR opened notification
- [x] Implement UI components:
  - [x] Stats cards (open/merged/closed)
  - [x] PR list with status icons
  - [x] Expandable PR details
  - [x] Files changed list
  - [x] Open in GitHub button
- [x] Add animations with Framer Motion

#### 6.7.4 Stats Dashboard Widget (30 min) ✅
- [x] Create `src/widgets/app/stats-dashboard/page.tsx`
- [x] Implement Widget SDK features:
  - [x] `useTheme` - Light/dark mode
  - [x] `useWidgetState` - Active tab
  - [x] `callTool` - Refresh stats
  - [x] `sendFollowUpMessage` - Refresh notification
- [x] Implement UI components:
  - [x] Overview cards (signals, issues, approved, PRs)
  - [x] Signals by severity pie chart
  - [x] PR status pie chart
  - [x] Issues pipeline bar chart
  - [x] AI Insights panel
- [x] Add animations with Framer Motion

#### 6.7.5 Pipeline Status Widget (30 min) ✅
- [x] Create `src/widgets/app/pipeline-status/page.tsx`
- [x] Implement Widget SDK features:
  - [x] `useTheme` - Light/dark mode
  - [x] `useWidgetState` - Selected mode, running state, dry run toggle
  - [x] `callTool` - darwin_eye
  - [x] `sendFollowUpMessage` - Pipeline trigger notification
- [x] Implement UI components:
  - [x] Mode selection (analyze/engineer/full)
  - [x] Dry run toggle switch
  - [x] Trigger button with loading state
  - [x] Last run result display
  - [x] Stats (signals/issues/PRs from run)
  - [x] Error display
- [x] Add animations with Framer Motion

#### Widget Infrastructure ✅
- [x] Created `src/widgets/package.json` with Next.js + Framer Motion + Recharts
- [x] Created `src/widgets/tsconfig.json`
- [x] Created `src/widgets/next.config.js`
- [x] Created `src/widgets/app/layout.tsx` with Inter + JetBrains Mono fonts
- [x] Created `src/widgets/widget-manifest.json` with 5 widgets
- [x] Linked widgets to tools with `@Widget()` decorator:
  - [x] `darwin_ears` → `signals-dashboard`
  - [x] `darwin_brain` → `decision-center`
  - [x] `darwin_muscle` → `pr-viewer`
  - [x] `darwin_dna` → `stats-dashboard`
  - [x] `darwin_eye` → `pipeline-status`
- [x] Build successful: 5 widgets bundled

### 6.8 Main Entry Point (30 min) ✅ COMPLETE
- [x] Update `src/index.ts`
- [x] Import all tools (7) via DarwinModule
- [x] Import all resources (5) via ResourcesModule
- [x] Import all prompts (4) via PromptsModule
- [x] Import all middleware (3) via MiddlewareModule
- [x] Import all widgets (5) via @Widget decorators
- [x] Registration handled by NitroStack's Module system
- [x] Add startup banner with feature counts
- [x] Display Darwin API connection status
- [x] Use stderr for logging (STDIO-safe)

### 6.9 Testing in NitroStudio (1 hour) ✅ COMPLETE
- [x] Start Darwin API: `python scripts/run_api.py`
- [x] Start NitroStack: `npm run dev`
- [x] Open NitroStudio: http://localhost:3000/studio
- [x] Test `darwin_ears` tool ✅ (signals load, severity filter works, null type handled)
- [x] Test `darwin_brain` tool ✅ (issues load, approve/reject/create PR flow works)
- [x] Test `darwin_thumbs` tool ✅ (approve via direct API, single call per action)
- [x] Test `darwin_eye` tool ✅ (analyze mode, non-blocking, parameter-less)
- [x] Test `darwin_muscle` tool ✅ (PRs load, status display works)
- [x] Test `darwin_dna` tool ✅ (stats load, charts render)
- [x] Test signals-dashboard widget renders ✅ (list + chart views, 3-dot menu)
- [x] Test decision-center widget renders ✅ (approve, reject, re-approve, create PR, PR URL link)
- [x] Test pr-viewer widget renders ✅ (PR list, expandable details, 3-dot menu)
- [x] Test stats-dashboard widget renders ✅ (overview, charts, insight range, 3-dot menu)
- [x] Test pipeline-status widget renders ✅ (analyze mode, 3-dot menu)
- [x] Test direct API calls from widget ✅ (single API call per action, no AI chaining)
- [x] Test `openExternal` from widget ✅ (clipboard workaround for SDK limitation)
- [x] Test dark mode ✅ (all widgets correctly detect `isDark = theme !== 'light'`)
- [ ] Test light mode
- [ ] Test fullscreen mode

### 6.10 NitroStack Feature Coverage Checklist (22 Features)

#### Core MCP Features (8)
- [x] #1: @Tool Decorators (7 tools) ✅ All 7 tools tested and working
- [x] #2: @Widget Decorators (5 widgets) ✅ All 5 widgets tested and working
- [ ] #3: Resources (5 resources) — Need to test
- [x] #4: Prompts (1 user-facing prompt) ✅ darwin-system tested, 3 technical removed from library
- [x] #5: Authentication (middleware) ✅ Bearer token auth working
- [x] #6: Middleware (logging) ✅ Request/response logging working
- [x] #7: Caching (cache.ts) ✅ Implemented
- [x] #8: Rate Limiting (middleware) ✅ Implemented

#### Widget SDK Features (8)
- [x] #9: useTheme ✅ All widgets detect dark/light mode correctly
- [x] #10: callTool ✅ Used for read-only data fetching (via tool executor)
- [x] #11: sendFollowUpMessage ✅ Removed from mutation actions to prevent AI chaining
- [x] #12: openExternal ✅ Working with clipboard fallback
- [x] #13: useWidgetState ✅ All widgets persist state correctly
- [ ] #14: Display Modes (fullscreen) — Need to test
- [x] #15: Error Handling ✅ Error banners, null safety, graceful degradation
- [x] #16: Loading States ✅ Spinners, disabled buttons during API calls

#### Visual/UX Features (6)
- [x] #17: Code Diff View ✅ Split + Unified views in Decision Center
- [x] #18: Severity Badges ✅ Color-coded (critical/high/medium/low)
- [x] #19: Interactive Buttons ✅ Approve, Reject, Re-approve, Create PR, dynamic states
- [x] #20: Charts/Graphs (Recharts) ✅ Pie, Area, Bar charts with gradients
- [x] #21: Animations (Framer Motion) ✅ All widgets use motion components

**Phase 6 Notes:**
```
Phase 6.1 Complete (Feb 7, 2026):
- Used @nitrostack/cli v1.0.6 to initialize project
- Selected "Advanced" template (typescript-pizzaz) for widget examples
- Template includes: tools, widgets, services, modules pattern
- .env configured with Darwin API URL and key
- Server tested and starts successfully
- Git repo connected to GitHub: darwin-acceleration-engine
- Next: Phase 6.2 - Create Darwin API client to replace pizza service
```

---

## Phase 7: Integration Testing
**Estimated Time:** 1 hour  
**Actual Time:** ~3 hrs  
**Status:** 🟡 In Progress (Tools, Widgets, Chat & Prompts done — Resources & final round pending)

### 7.1 End-to-End Flow Test
- [x] Clear MongoDB collections for fresh test
- [x] Generate test data via darwin_eye (analyze mode) from NitroStudio
- [x] Start Darwin API: `python scripts/run_api.py`
- [x] Start NitroStack: `npm run dev`
- [x] Run Darwin analyze via darwin_eye tool in NitroStudio ✅
- [x] Verify signals in MongoDB ✅
- [x] Verify UX issues in MongoDB ✅
- [x] Open NitroStudio ✅
- [x] View signals in signals-dashboard widget ✅
- [x] Review issue in decision-center widget ✅
- [x] Click "Approve Fix" → status changes to approved ✅
- [x] Click "Create PR" → PR created on GitHub ✅
- [x] PR URL link displayed below action buttons ✅
- [x] Click "Reject" → optional reason input → status changes to rejected ✅
- [x] Click "Re-approve Fix" → status changes back to approved ✅
- [x] Verify PR created on GitHub ✅
- [x] Check PR in pr-viewer widget ✅

### 7.2 API Integration Test
- [x] Test all Darwin API endpoints from NitroStack ✅
- [x] Verify authentication works (Bearer token) ✅
- [x] Verify data flows correctly (direct fetch from widgets) ✅
- [x] Test error handling (banners for success/failure/rejection) ✅
- [x] Verify single API call per action (no AI chaining) ✅

### 7.3 Widget Integration Test
- [x] Test darwin_ears → signals-dashboard renders ✅
- [x] Test darwin_brain → decision-center renders ✅
- [x] Test darwin_muscle → pr-viewer renders ✅
- [x] Test darwin_dna → stats-dashboard renders ✅
- [x] Test darwin_eye → pipeline-status renders ✅
- [x] Test openExternal links ✅
- [x] Test 3-dot menu (Refresh, Export JSON, Save as Image) on all widgets ✅

### 7.4 Resource & Prompt Testing
**Resources (pending):**
- [ ] Test `darwin://signals` resource
- [ ] Test `darwin://signals/critical` resource
- [ ] Test `darwin://issues` resource
- [ ] Test `darwin://issues/pending` resource
- [ ] Test `darwin://pull-requests` resource

**Prompts (done):**
- [x] Test `darwin-system` prompt ✅ (Beautiful "Meet Darwin" intro card with Option A emoji list)
- [x] Removed 3 technical prompts from library (analyze-friction, diagnose-issue, generate-fix) — files kept in codebase, not exposed to users
- [x] Landing page now shows "Available Prompts (1)" — clean and user-friendly

### 7.5 Chat Integration Test
- [x] Test NitroStudio chat with new tool names ✅
- [x] Verify AI correctly maps natural language to body-themed tool names ✅
- [x] Verify explicit phrase mappings in system prompt work ✅
- [x] Test Darwin greeting on "Hi" — AI introduces itself as Darwin ✅
- [x] Test tool results — AI summarizes and suggests next actions (not re-introducing) ✅
- [x] Test reject flow — AI mentions re-approve option ✅
- [x] Test "create PR" in chat — AI correctly redirects to Decision Center widget ✅
- [x] Test off-topic — AI politely redirects ✅
- [x] Test approve flow — AI confirms approval and suggests Create PR ✅

**Phase 7 Notes:**
```
- All 7 tools tested and working via Tool Executor and AI Chat in NitroStudio
- All 5 widgets tested and rendering correctly in dark mode
- Full approve → create PR → PR URL flow tested end-to-end
- Full reject → re-approve flow tested end-to-end
- Direct fetch() approach confirmed: single API call per action, no AI chaining
- 3-dot menu working on all widgets (after fixing signals-dashboard portal issue)
- signal.type null safety fix verified
- pr_created status button state fix verified
- Darwin identity in AI chat working (greets as Darwin on hi/hello)
- darwin-system prompt transformed into beautiful "Meet Darwin" card
- 3 technical prompts removed from library (cleaner landing page)
- Reject flow now mentions re-approve option
- NaN% confidence fixed (shows N/A when confidence data missing)
- AI correctly redirects "create PR" to Decision Center widget (safety first)
- Resources still need testing, one final round of testing before demo
```

---

## Phase 8: Demo Polish
**Estimated Time:** 1 hour  
**Actual Time:** _______________  
**Status:** ⬜ Not Started

### 8.1 Demo Preparation
- [ ] Reviewed demo script (see HACKATHON_STATUS.md)
- [ ] Prepared slides (if needed)
- [ ] Set up terminal with correct directory
- [ ] Cleared old data from MongoDB
- [ ] Generated fresh test data

### 8.2 Demo Script (5 minutes)

**0:00 - 0:30 INTRO**
- [ ] Explain Darwin concept
- [ ] "AI Growth Engineer that detects UX friction and creates PRs"

**0:30 - 1:30 SHOW THE PROBLEM**
- [ ] Open Luxora app in simulator
- [ ] Show the "Add to Cart" button
- [ ] Demonstrate rage clicking (no feedback)
- [ ] Show PostHog dashboard with rage click data

**1:30 - 3:00 DARWIN IN ACTION**
- [ ] Open NitroStudio with Darwin MCP
- [ ] Say: "Show me UX issues in Luxora"
- [ ] Decision-center widget renders
- [ ] Show the diagnosed issue and recommended fix
- [ ] Click "Approve" button in widget

**3:00 - 4:00 PR CREATED**
- [ ] Show GitHub PR created by Darwin
- [ ] Review the code changes
- [ ] Merge the PR (optional)

**4:00 - 5:00 RESULT**
- [ ] Show the fixed app (button now has loading state)
- [ ] Recap: "From friction detected to PR merged in minutes"

### 8.3 Demo Run-Through
- [ ] Practice Run 1 completed
  - [ ] Timing: _____ minutes
  - [ ] Issues found: _______________
- [ ] Practice Run 2 completed
  - [ ] Timing: _____ minutes
  - [ ] Issues found: _______________
- [ ] Practice Run 3 completed
  - [ ] Timing: _____ minutes
  - [ ] All smooth ✅

### 8.4 Backup Plan
- [ ] Recorded backup video (optional)
- [ ] Screenshots of key moments saved
- [ ] Fallback demo data prepared

### 8.5 Final Checklist
- [ ] MongoDB Atlas connected
- [ ] All API keys working
- [ ] Darwin API running (port 8000)
- [ ] NitroStack running (port 3000)
- [ ] Terminal ready
- [ ] GitHub logged in
- [ ] NitroStudio open
- [ ] Luxora app ready to show

**Phase 8 Notes:**
```
(Add notes as you prepare)


```

---

## 🎯 Success Criteria Checklist

### Core Functionality
- [x] Watcher detects rage clicks from PostHog
- [x] Analyst generates root cause analysis with Gemini
- [x] Analyst produces specific code fix recommendation
- [x] Engineer creates GitHub PR automatically
- [x] PR has proper Darwin branding (🧬)
- [x] MongoDB stores all data correctly
- [x] Darwin REST API provides secure data access

### NitroStack Integration
- [x] NitroStack connects to Darwin API ✅
- [x] All 7 tools working ✅ (darwin_ears, darwin_brain, darwin_thumbs, darwin_thumbs_down, darwin_muscle, darwin_eye, darwin_dna)
- [x] All 5 widgets rendering ✅ (signals-dashboard, decision-center, pr-viewer, stats-dashboard, pipeline-status)
- [x] Human-in-the-loop approval via widget ✅ (approve, reject, re-approve, create PR)
- [ ] 22/22 NitroStack features demonstrated (20/22 verified — resources & fullscreen pending)

### Demo Quality
- [ ] Single command runs full pipeline
- [ ] Terminal output is beautiful (rich library)
- [ ] Demo completes in under 5 minutes
- [ ] No errors during demo
- [ ] PR appears on GitHub as expected
- [ ] NitroStack widgets look professional

---

## 🐛 Issues & Blockers Log

| # | Issue | Status | Resolution |
|---|-------|--------|------------|
| 1 | Gemini rate limits | ✅ Resolved | Wait for quota reset / use new key |
| 2 | Engineer LLM token limit | ✅ Resolved | Implemented patch-based PR approach |
| 3 | Analyst generating large patches | ✅ Resolved | Added stricter guidelines |
| 4 | MongoDB local access for team | ✅ Resolved | Migrated to MongoDB Atlas |
| 5 | | | |

---

## 📝 Daily Notes

### Day 1 - February 5, 2026
**Hours Worked:** ~2 hours  
**Phases Completed:** 0-5  
**Notes:**
```
- Set up Python environment and CrewAI
- Created all agents, tools, and tasks
- Tested basic pipeline
- Hit Gemini rate limits
```

### Day 2 - February 6, 2026
**Hours Worked:** ~4 hours  
**Phases Completed:** 5 (refinements)  
**Notes:**
```
- Fixed Engineer agent token limit issue
- Implemented patch-based PR approach
- Added human-in-the-loop review mode
- Migrated MongoDB to Atlas
- Created comprehensive documentation
```

### Day 3 - February 7, 2026
**Hours Worked:** ~3 hours  
**Phases Completed:** 5.5 (Darwin REST API)  
**Notes:**
```
- Created Darwin REST API with FastAPI
- Implemented API key authentication
- Created 15+ endpoints
- Updated all documentation
- Ready for NitroStack implementation
```

### Day 4 - February 8, 2026
**Hours Worked:** ~8 hours  
**Phases Completed:** 6 (complete), 7 (70%)  
**Notes:**
```
- Completed all NitroStack widget implementations
- Fixed multiple API call issue (callTool → direct fetch)
- Simplified button logic: single action per button
- Added reject/re-approve flow with color-coded banners
- Removed dry_run option, simplified pipeline-status to analyze-only
- Made trigger_darwin non-blocking
- Renamed all tools to body-themed names (darwin_eye, darwin_dna, darwin_ears, darwin_brain, darwin_thumbs, darwin_thumbs_down, darwin_muscle)
- Updated system prompts with explicit phrase mappings
- Fixed NitroStudio chat breaking due to emojis in tool names
- Removed obsolete create_pr_immediately parameter
- Added PR URL link display after PR creation
- Added branded banner messages with Darwin branding
```

### Day 5 - February 9, 2026
**Hours Worked:** ~8 hours  
**Phases Completed:** 6 (finalized), 7 (90%)  
**Notes:**
```
- Integrated Anand's stash: 3-dot menu, html2canvas export, chart gradients, insight range
- Fixed pr_created status showing Re-approve button (now shows ✓ Approved disabled)
- Fixed signals-dashboard 3-dot menu (ReactDOM.createPortal → inline render)
- Fixed signals-dashboard menu position (position:relative on correct parent)
- Fixed signals-dashboard Refresh button (mousedown handler was blocking onClick)
- Fixed signal.type undefined crash (added null safety fallback)
- All 7 tools and 5 widgets tested and working in NitroStudio
- PR #12 raised, approved by Anand, and merged to main
- Added Darwin identity to darwin_dna tool description (AI responds as Darwin on greeting)
- Transformed darwin-system prompt into beautiful "Meet Darwin" intro card
- Removed 3 technical prompts from library (cleaner UX, only darwin-system visible)
- Updated darwin_thumbs_down to mention re-approve option after rejection
- Fixed NaN% confidence in Decision Center (robust isNaN check, shows N/A)
- Full AI chat testing: greeting, tool results, reject, approve, off-topic, create PR
- PR #13 raised, approved by Anand, and merged to main
- Remaining: Resources testing + one final round before demo
```

---

## 🏁 Final Summary

**Total Time Spent:** ~28 hours (across 5 days)  
**Phases Completed:** 7.5 / 9 (Phase 7 at 90%)  
**Demo Ready:** 🟡 Almost (resources testing + one final round + demo polish remaining)  

**What Worked Well:**
```
- CrewAI agents work smoothly
- Patch-based PR approach solved token limit
- MongoDB Atlas enables team collaboration
- Darwin REST API provides clean interface for NitroStack
- Direct fetch() from widgets prevents AI chaining — single API call per action
- Body-themed tool names (darwin_eye, darwin_brain, etc.) improve branding
- 3-dot menu and html2canvas export add polish to widgets
- Comprehensive testing caught and fixed multiple edge cases
```

**What Could Be Improved:**
```
- Start NitroStack earlier
- callTool/sendFollowUpMessage can cause AI to chain actions — use direct fetch for mutations
- Emojis in tool name field break NitroStudio AI routing — keep emojis in descriptions only
- NitroStack doesn't support auto-injecting system prompts (instructions field) — used tool descriptions as workaround
- Need to test resources before demo
```

**Key Learnings:**
```
- LLM token limits require creative solutions
- API layer between systems improves security
- Documentation is crucial for team work
- NitroStudio AI takes full control when callTool is invoked — direct fetch is safer for mutations
- Emojis in @Tool name property break AI tool routing (model strips them)
- ReactDOM.createPortal breaks CSS positioning for absolute-positioned dropdowns in widgets
- mousedown document listeners can intercept button onClick events
- Tool descriptions are the ONLY reliable way to inject AI personality (no system prompt injection in NitroStack)
- MCP Prompts are user-invocable templates, NOT automatic system instructions
- PR creation kept widget-only for safety (human-in-the-loop, progressive autonomy)
```

---

## 📚 Related Documentation

- [NITROSTACK_IMPLEMENTATION_PLAN.md](./NITROSTACK_IMPLEMENTATION_PLAN.md) - Detailed NitroStack code
- [HACKATHON_STATUS.md](./HACKATHON_STATUS.md) - Overall hackathon status
- [API_KEY_AUTHENTICATION.md](./API_KEY_AUTHENTICATION.md) - API security docs
- [DARWIN_AGENTS_EXPLAINED.md](./DARWIN_AGENTS_EXPLAINED.md) - Agent documentation

---

*Last Updated: February 10, 2026*
