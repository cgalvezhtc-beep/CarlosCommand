# CLAUDE.md — CarlosCommand

AI assistant reference for the **CarlosCommand** project. Read this before touching any code.

---

## Project Overview

CarlosCommand is a personal productivity web app built as a learning project by Carlos (no prior coding experience). It serves as a daily command center with task tracking, goal setting, notes, and a weather widget.

**Live deployment:** https://carloscommand.streamlit.app
**Platform:** Streamlit Community Cloud
**Stack:** Python 3.13 + Streamlit (zero-auth, single-user app)

---

## Repository Layout

```
CarlosCommand/
├── CGapp.py                   # Main Streamlit web app (542 lines) — primary file
├── civics_quiz.py             # Standalone CLI quiz — 100 USCIS civics questions
├── run_app.py                 # Windows launcher wrapper for Streamlit
├── carloscommand_data.json    # Runtime data (todos, focus, notes, goals) — gitignored-ish
├── CLAUDE.md                  # This file
├── Claude.md                  # AI workflow orchestration guide
├── README.md                  # User-facing project description
├── .streamlit/
│   └── config.toml            # Dark theme + headless server config
├── .devcontainer/
│   └── devcontainer.json      # VS Code DevContainer (Python 3.11, port 8501)
└── .claude/
    ├── launch.json            # Claude Code IDE launch config (Windows paths)
    └── settings.local.json    # Claude Code allowed-commands allowlist
```

**There are no subdirectories for source, tests, or assets.** Everything lives flat in the root.

---

## Tech Stack

| Layer | Technology | Notes |
|-------|-----------|-------|
| Language | Python 3.13 | No virtual env committed; install deps manually |
| Web framework | Streamlit | Handles routing, state, rendering |
| HTTP client | `requests` | Weather + geolocation API calls |
| Data store | JSON file | `carloscommand_data.json` — no DB |
| External APIs | ipapi.co, Open-Meteo | Free, no auth required |
| Stdlib only | `json`, `datetime`, `random`, `os`, `sys` | No extra packages for civics quiz |

No npm, no Docker image build step, no migrations, no build pipeline.

---

## How to Run

### Web app (primary)
```bash
streamlit run CGapp.py
# Opens at http://localhost:8501
```

### CLI civics quiz (standalone)
```bash
python civics_quiz.py
```

### Windows alternative launcher
```bash
python run_app.py
```

> The DevContainer automatically runs `streamlit run CGapp.py` on attach (port 8501 forwarded).

---

## Data Model

Single JSON file: `carloscommand_data.json`

```json
{
  "todos": [
    {
      "text": "Task description",
      "due_date": "2026-03-15",   // "" if none
      "done": false,
      "created": "2026-03-01"
    }
  ],
  "focus": ["Priority 1", "Priority 2", "Priority 3"],  // always length 3
  "notes": "Free-form scratch pad text",
  "goals": [
    {
      "text": "Goal description",
      "notes": "Additional detail",
      "created": "2026-03-01",
      "completed": false,
      "completed_date": ""        // "" if not completed
    }
  ]
}
```

**Read on every app load. Written after every user action (add/edit/delete/toggle).** No migration system — if you change the schema, handle missing keys with `.get()` defaults in the load function.

---

## CGapp.py — Architecture

The entire web app lives in one file. Key sections:

| Lines (approx) | Content |
|-----------------|---------|
| 1–40 | Imports, constants, `load_data()` / `save_data()` helpers |
| 41–90 | Weather widget (cached 30 min via `@st.cache_data`) |
| 91–120 | Quote of the day (seeded by date, stable per day) |
| 121–200 | Dashboard / Home tab: metrics, priorities preview, upcoming todos |
| 201–300 | To-Do tab: add form, filter (All/Active/Completed), progress bar |
| 301–380 | Daily Focus tab: three priority input fields |
| 381–430 | Quick Notes tab: textarea + save |
| 431–542 | Goals tab: add form, active goals, achieved goals with balloons |

**Navigation:** `st.sidebar.radio()` drives the page; no `st.page_link()` or multi-file routing.

**State:** Streamlit session state is used minimally — the JSON file is the source of truth and is reloaded each render cycle.

---

## civics_quiz.py — Architecture

Standalone CLI script. No Streamlit, no external imports.

| Lines (approx) | Content |
|-----------------|---------|
| 1–840 | Question bank: 96 dicts `{"question", "answers", "display_answer"}` |
| 842–869 | `normalize(text)` — lowercase + strip punctuation for fuzzy matching |
| 870–925 | `check_answer(user_answer, correct_answers)` — tolerant comparison |
| 927–982 | UI helpers: `print_header()`, `print_separator()`, `get_result_message(score)` |
| 985–1081 | `run_quiz()` — selects 10 random questions, interactive loop, score, replay |

Questions Q20, Q23, Q43, Q44 are intentionally omitted (state-specific answers).

---

## External APIs

### Weather (cached 30 minutes)

1. **Geolocation** — `http://ipapi.co/json/` → returns `city`, `latitude`, `longitude`
2. **Weather** — `https://api.open-meteo.com/v1/forecast` with WMO weather codes

Both are free with no API keys. Network failures are caught and show a friendly error message in the widget.

---

## Development Conventions

### Python style
- Follow PEP 8.
- Functions are small and single-purpose; no classes used.
- Streamlit widgets use `key=` parameters to avoid conflicts.
- `st.rerun()` is called after any data mutation to refresh the UI.

### Data safety
- Always use `.get("key", default)` when reading from `carloscommand_data.json` — the file may be missing keys from older versions.
- Never write partial data; build the full dict then call `save_data()`.

### Streamlit idioms used in this project
```python
st.session_state            # Minimal use — prefer JSON file as source of truth
st.cache_data(ttl=1800)     # Cache external API calls (weather)
st.rerun()                  # Refresh after mutations
st.expander()               # Goal cards
st.balloons()               # Goal completion celebration
st.columns(2)               # Two-column layouts throughout
```

### What NOT to do
- Do not add a database — the JSON file is intentional for simplicity.
- Do not split CGapp.py into multiple pages/files without a strong reason; the owner is learning and prefers one file.
- Do not add authentication — this is a single-user personal tool.
- Do not introduce new dependencies without updating the DevContainer and README.
- Do not hardcode dates, times, or data — always derive from `datetime.date.today()`.

---

## Theme & Styling

Defined in `.streamlit/config.toml`:

```toml
primaryColor           = "#3b82f6"         # Blue accent (buttons, highlights)
backgroundColor        = "#0f172a"         # Very dark navy (page background)
secondaryBackgroundColor = "#1e293b"       # Slightly lighter (sidebar, cards)
textColor              = "#e2e8f0"         # Soft white
```

Inline HTML/CSS via `st.markdown(..., unsafe_allow_html=True)` is used sparingly for colored status badges (overdue/due-soon indicators on todos).

---

## Deployment

Hosted on **Streamlit Community Cloud**. Deployment is triggered by pushing to the `main` branch. No CI/CD pipeline; no automated tests.

**Branch strategy:**
- `main` — production-ready, deploys to Streamlit Cloud
- `master` — legacy local branch (pre-GitHub sync)
- `claude/<task>-<id>` — AI feature branches (never merge directly to main without review)

---

## No Tests

There are no automated tests. When making changes:
1. Run `streamlit run CGapp.py` and manually exercise the changed feature.
2. For `civics_quiz.py`, run `python civics_quiz.py` and complete a quiz round.
3. Verify `carloscommand_data.json` is written correctly after mutations.

---

## AI Workflow Conventions

### Planning
- Enter plan mode for any non-trivial task (3+ steps or architectural decisions).
- Write plan to `tasks/todo.md` with checkable items; confirm before implementing.
- If something goes sideways, **stop and re-plan** — don't keep pushing.

### Subagents
- Use subagents to keep the main context window clean.
- Offload research, file exploration, and parallel analysis to subagents.
- One focused task per subagent.

### Execution
- Never mark a task complete without proving it works.
- For bugs: just fix them — no hand-holding needed from the user.
- Minimal code impact: only touch what is necessary.

### Self-improvement
- After any user correction, update `tasks/lessons.md` with the pattern learned.
- Review `tasks/lessons.md` at session start for context.

### Code quality bar
- **Simplicity first** — smallest change that solves the problem.
- **No temporary fixes** — find root causes.
- **Elegance check** — for non-trivial changes, ask "is there a cleaner way?"
- Skip over-engineering for simple, obvious fixes.

---

## Quick Reference

| Task | Command |
|------|---------|
| Run web app | `streamlit run CGapp.py` |
| Run CLI quiz | `python civics_quiz.py` |
| Check Python version | `python --version` |
| Check Streamlit version | `streamlit --version` |
| View data | `cat carloscommand_data.json` |
| Reset data | Delete `carloscommand_data.json` (app recreates it on next run) |
