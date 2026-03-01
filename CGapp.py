"""
CGapp.py — CarlosCommand Personal Productivity App
====================================================
A Streamlit web app with:
  - To-Do List with due dates
  - Daily Focus (top 3 priorities)
  - Quick Notes scratch pad
  - Goals Tracker
  - Weather widget (auto-detects your location, no API key needed)
  - Motivational quote of the day

To run:  streamlit run CGapp.py
"""

import streamlit as st
import json
import os
import requests
from datetime import date, datetime
import random

# ============================================================
# PAGE CONFIGURATION  (must be the very first Streamlit call)
# ============================================================
st.set_page_config(
    page_title="CarlosCommand",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ============================================================
# DATA PERSISTENCE
# Saves everything to a local JSON file so your data sticks
# around every time you close and reopen the app.
# ============================================================
DATA_FILE = "carloscommand_data.json"


def load_data() -> dict:
    """Load saved data from disk, or return fresh defaults."""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            pass  # If the file is corrupted, start fresh
    return {
        "todos": [],          # list of {text, due_date, done, created}
        "focus": ["", "", ""],  # top 3 daily priorities
        "notes": "",          # free-form notes text
        "goals": [],          # list of {text, notes, created, completed, completed_date}
    }


def save_data() -> None:
    """Write current session data to disk."""
    payload = {
        "todos": st.session_state.todos,
        "focus": st.session_state.focus,
        "notes": st.session_state.notes,
        "goals": st.session_state.goals,
    }
    with open(DATA_FILE, "w") as f:
        json.dump(payload, f, indent=2)


# ── Initialize session state once per browser session ──────────────────────
# Streamlit reruns the whole script on every user interaction.
# We use st.session_state to hold our data so it isn't reset each time.
if "data_loaded" not in st.session_state:
    _d = load_data()
    st.session_state.todos = _d["todos"]
    st.session_state.focus = _d.get("focus", ["", "", ""])
    st.session_state.notes = _d.get("notes", "")
    st.session_state.goals = _d.get("goals", [])
    st.session_state.data_loaded = True


# ============================================================
# WEATHER WIDGET
# Uses your IP address to detect your city, then fetches the
# current weather from Open-Meteo (free, no API key needed).
# Results are cached for 30 minutes so we don't spam the API.
# ============================================================
@st.cache_data(ttl=1800)
def get_weather() -> dict | None:
    """Return current weather dict, or None on failure."""
    try:
        loc = requests.get("https://ipapi.co/json/", timeout=5).json()
        lat = loc.get("latitude")
        lon = loc.get("longitude")
        city = loc.get("city", "Your City")
        if not lat or not lon:
            return None

        url = (
            f"https://api.open-meteo.com/v1/forecast"
            f"?latitude={lat}&longitude={lon}"
            f"&current_weather=true"
            f"&temperature_unit=fahrenheit"
            f"&windspeed_unit=mph"
        )
        cw = requests.get(url, timeout=5).json().get("current_weather", {})

        # WMO weather interpretation codes → human-readable description + emoji
        CODE_MAP = {
            0: ("Clear Sky", "☀️"),     1: ("Mainly Clear", "🌤️"),
            2: ("Partly Cloudy", "⛅"), 3: ("Overcast", "☁️"),
            45: ("Foggy", "🌫️"),        48: ("Icy Fog", "🌫️"),
            51: ("Light Drizzle", "🌦️"), 53: ("Drizzle", "🌦️"), 55: ("Heavy Drizzle", "🌧️"),
            61: ("Light Rain", "🌧️"),   63: ("Rain", "🌧️"),     65: ("Heavy Rain", "🌧️"),
            71: ("Light Snow", "🌨️"),   73: ("Snow", "❄️"),      75: ("Heavy Snow", "❄️"),
            77: ("Snow Grains", "❄️"),
            80: ("Showers", "🌦️"),      81: ("Showers", "🌧️"),   82: ("Heavy Showers", "⛈️"),
            85: ("Snow Showers", "🌨️"), 86: ("Heavy Snow Showers", "❄️"),
            95: ("Thunderstorm", "⛈️"), 96: ("Thunderstorm+Hail", "⛈️"),
            99: ("Thunderstorm+Hail", "⛈️"),
        }
        code = cw.get("weathercode", 0)
        desc, emoji = CODE_MAP.get(code, ("Unknown", "🌡️"))

        return {
            "city": city,
            "temp": cw.get("temperature", "N/A"),
            "description": desc,
            "emoji": emoji,
            "windspeed": cw.get("windspeed", "N/A"),
        }
    except Exception:
        return None


# ============================================================
# MOTIVATIONAL QUOTES
# One is picked each day using today's date as a random seed,
# so the quote stays the same all day but changes tomorrow.
# ============================================================
QUOTES = [
    ("The secret of getting ahead is getting started.", "Mark Twain"),
    ("It always seems impossible until it's done.", "Nelson Mandela"),
    ("Don't watch the clock; do what it does. Keep going.", "Sam Levenson"),
    ("Success is not final, failure is not fatal: it is the courage to continue that counts.", "Winston Churchill"),
    ("Believe you can and you're halfway there.", "Theodore Roosevelt"),
    ("You are never too old to set another goal or to dream a new dream.", "C.S. Lewis"),
    ("The future belongs to those who believe in the beauty of their dreams.", "Eleanor Roosevelt"),
    ("Start where you are. Use what you have. Do what you can.", "Arthur Ashe"),
    ("Act as if what you do makes a difference. It does.", "William James"),
    ("The only way to do great work is to love what you do.", "Steve Jobs"),
    ("In the middle of every difficulty lies opportunity.", "Albert Einstein"),
    ("Hardships often prepare ordinary people for an extraordinary destiny.", "C.S. Lewis"),
    ("The best time to plant a tree was 20 years ago. The second best time is now.", "Chinese Proverb"),
    ("You don't have to be great to start, but you have to start to be great.", "Zig Ziglar"),
    ("A year from now you may wish you had started today.", "Karen Lamb"),
    ("Dream big and dare to fail.", "Norman Vaughan"),
    ("Push yourself, because no one else is going to do it for you.", "Anonymous"),
    ("Great things never come from comfort zones.", "Anonymous"),
    ("The key to success is to focus on goals, not obstacles.", "Anonymous"),
    ("Don't stop when you're tired. Stop when you're done.", "Anonymous"),
    ("Wake up with determination. Go to bed with satisfaction.", "Anonymous"),
    ("What you get by achieving your goals is not as important as what you become.", "Henry David Thoreau"),
    ("Small daily improvements are the key to staggering long-term results.", "Anonymous"),
    ("Discipline is choosing between what you want now and what you want most.", "Augusta F. Kantra"),
    ("One day or day one. You decide.", "Anonymous"),
    ("You are capable of more than you know.", "Anonymous"),
    ("Every accomplishment starts with the decision to try.", "John F. Kennedy"),
    ("Consistency is what transforms average into excellence.", "Anonymous"),
    ("Fall seven times, stand up eight.", "Japanese Proverb"),
    ("Your only limit is your mind.", "Anonymous"),
]


def get_quote_of_day() -> tuple[str, str]:
    """Return (quote, author) — consistent for the full calendar day."""
    random.seed(date.today().toordinal())
    return random.choice(QUOTES)


# ============================================================
# SIDEBAR  — navigation, weather, and quote always visible
# ============================================================
with st.sidebar:
    st.markdown("# ⚡ CarlosCommand")
    st.caption("Your personal command center")
    st.divider()

    section = st.radio(
        "Go to",
        ["🏠 Dashboard", "✅ To-Do List", "🎯 Daily Focus", "📝 Quick Notes", "🌟 Goals Tracker"],
        label_visibility="collapsed",
    )

    st.divider()

    # ── Weather ─────────────────────────────────────────────
    st.markdown("### 🌤️ Weather")
    weather = get_weather()
    if weather:
        st.markdown(
            f"**{weather['emoji']} {weather['city']}**  \n"
            f"🌡️ **{weather['temp']}°F** — {weather['description']}  \n"
            f"💨 Wind: {weather['windspeed']} mph"
        )
    else:
        st.info("Weather unavailable — check your internet connection.")

    st.divider()

    # ── Quote of the Day ────────────────────────────────────
    st.markdown("### 💡 Quote of the Day")
    _quote, _author = get_quote_of_day()
    st.markdown(f'*\u201c{_quote}\u201d*')
    st.markdown(f"— **{_author}**")

    st.divider()
    st.caption(f"📅 {date.today().strftime('%A, %B %d, %Y')}")


# ============================================================
# MAIN CONTENT AREA
# ============================================================

# ── DASHBOARD ───────────────────────────────────────────────
if section == "🏠 Dashboard":
    st.title("⚡ CarlosCommand")
    st.markdown("Welcome back, Carlos! Here's your overview for today.")
    st.divider()

    col_left, col_right = st.columns(2, gap="large")

    with col_left:
        # Metrics row
        total_todos = len(st.session_state.todos)
        done_count  = sum(1 for t in st.session_state.todos if t.get("done"))
        active_count = total_todos - done_count

        st.markdown("#### 📊 At a Glance")
        m1, m2, m3 = st.columns(3)
        m1.metric("Active Tasks", active_count)
        m2.metric("Done Today",   done_count)
        m3.metric("Goals",        len(st.session_state.goals))

        # Daily Focus preview
        st.markdown("#### 🎯 Today's Priorities")
        has_focus = any(f.strip() for f in st.session_state.focus)
        if has_focus:
            icons = ["🥇", "🥈", "🥉"]
            for i, p in enumerate(st.session_state.focus):
                if p.strip():
                    st.markdown(f"{icons[i]} {p}")
        else:
            st.info("No priorities set yet — go to **Daily Focus** to add them.")

    with col_right:
        # Upcoming tasks
        st.markdown("#### ✅ Upcoming Tasks")
        active_tasks = [t for t in st.session_state.todos if not t.get("done")]
        if active_tasks:
            by_date = sorted(active_tasks, key=lambda x: x.get("due_date") or "9999-12-31")
            for task in by_date[:5]:
                due_str = f" · 📅 {task['due_date']}" if task.get("due_date") else ""
                st.markdown(f"- {task['text']}{due_str}")
            if len(active_tasks) > 5:
                st.caption(f"…and {len(active_tasks) - 5} more tasks")
        else:
            st.success("🎉 All caught up — no pending tasks!")

        # Goals preview
        st.markdown("#### 🌟 Goals in Progress")
        active_goals = [g for g in st.session_state.goals if not g.get("completed")]
        if active_goals:
            for g in active_goals[:3]:
                st.markdown(f"- {g['text']}")
            if len(active_goals) > 3:
                st.caption(f"…and {len(active_goals) - 3} more goals")
        else:
            st.info("No active goals — head to **Goals Tracker** to add some!")


# ── TO-DO LIST ──────────────────────────────────────────────
elif section == "✅ To-Do List":
    st.title("✅ To-Do List")
    st.markdown("Add tasks, assign due dates, and check them off as you go.")
    st.divider()

    # ─ Add new task form ─────────────────────────────────────
    with st.form("form_add_todo", clear_on_submit=True):
        c1, c2, c3 = st.columns([4, 2, 1])
        with c1:
            new_task_text = st.text_input("Task", placeholder="What needs to get done?", label_visibility="collapsed")
        with c2:
            new_task_due = st.date_input("Due date", value=None, label_visibility="collapsed")
        with c3:
            submitted = st.form_submit_button("➕ Add", use_container_width=True)

        if submitted:
            if new_task_text.strip():
                st.session_state.todos.append({
                    "text": new_task_text.strip(),
                    "due_date": str(new_task_due) if new_task_due else "",
                    "done": False,
                    "created": str(date.today()),
                })
                save_data()
                st.success(f"Added: **{new_task_text.strip()}**")
                st.rerun()
            else:
                st.warning("Please type a task before adding.")

    st.divider()

    # ─ Filter ────────────────────────────────────────────────
    view = st.radio("Show:", ["All", "Active", "Completed"], horizontal=True)

    all_todos = st.session_state.todos
    if view == "Active":
        indexed = [(i, t) for i, t in enumerate(all_todos) if not t.get("done")]
    elif view == "Completed":
        indexed = [(i, t) for i, t in enumerate(all_todos) if t.get("done")]
    else:
        indexed = list(enumerate(all_todos))

    if not indexed:
        msgs = {
            "Active":    "🎉 All tasks complete — nothing left to do!",
            "Completed": "No completed tasks yet. Keep working!",
            "All":       "No tasks yet. Add one above to get started!",
        }
        st.info(msgs[view])

    today = date.today()

    for idx, task in indexed:
        c_chk, c_txt, c_due, c_del = st.columns([0.5, 4, 2, 0.6])

        with c_chk:
            checked = st.checkbox("", value=task.get("done", False), key=f"chk_{idx}")
            if checked != task.get("done", False):
                st.session_state.todos[idx]["done"] = checked
                save_data()
                st.rerun()

        with c_txt:
            if task.get("done"):
                st.markdown(f"~~{task['text']}~~")
            else:
                st.markdown(task["text"])

        with c_due:
            due = task.get("due_date", "")
            if due and not task.get("done"):
                d_obj = datetime.strptime(due, "%Y-%m-%d").date()
                if d_obj < today:
                    st.markdown(f"🔴 ~~{due}~~ overdue")
                elif d_obj == today:
                    st.markdown(f"🟡 **Due today**")
                else:
                    st.markdown(f"📅 {due}")
            elif due:
                st.markdown(f"📅 {due}")
            else:
                st.caption("No due date")

        with c_del:
            if st.button("🗑️", key=f"del_{idx}", help="Delete task"):
                st.session_state.todos.pop(idx)
                save_data()
                st.rerun()

    # ─ Progress bar ──────────────────────────────────────────
    if all_todos:
        done_n = sum(1 for t in all_todos if t.get("done"))
        total_n = len(all_todos)
        st.divider()
        pct = done_n / total_n
        st.progress(pct, text=f"Progress: {done_n} / {total_n} tasks complete ({int(pct*100)}%)")


# ── DAILY FOCUS ─────────────────────────────────────────────
elif section == "🎯 Daily Focus":
    st.title("🎯 Daily Focus")
    st.markdown(
        "Each morning, write down your **top 3 priorities**. "
        "These are the most important things you'll accomplish today — everything else is secondary."
    )
    st.divider()

    labels = [
        "🥇 Priority 1 — Your single most important task",
        "🥈 Priority 2",
        "🥉 Priority 3",
    ]
    placeholders = [
        "The #1 thing I must do today…",
        "Second most important task…",
        "Third priority…",
    ]

    new_focus = []
    for i in range(3):
        val = st.text_input(
            labels[i],
            value=st.session_state.focus[i] if i < len(st.session_state.focus) else "",
            placeholder=placeholders[i],
            key=f"focus_input_{i}",
        )
        new_focus.append(val)

    st.markdown("")
    if st.button("💾 Save Priorities", type="primary"):
        st.session_state.focus = new_focus
        save_data()
        st.success("Priorities saved! Now go crush it. 💪")

    # Preview the saved focus
    saved_any = any(f.strip() for f in st.session_state.focus)
    if saved_any:
        st.divider()
        st.markdown("### ✨ Your Focus for Today")
        icons = ["🥇", "🥈", "🥉"]
        for i, p in enumerate(st.session_state.focus):
            if p.strip():
                st.markdown(
                    f"<div style='background:#1e293b;border-left:4px solid #10b981;"
                    f"padding:12px 16px;border-radius:0 8px 8px 0;margin:6px 0;'>"
                    f"{icons[i]} <strong>Priority {i+1}:</strong> {p}</div>",
                    unsafe_allow_html=True,
                )


# ── QUICK NOTES ─────────────────────────────────────────────
elif section == "📝 Quick Notes":
    st.title("📝 Quick Notes")
    st.markdown("Your personal scratch pad — type anything here. Ideas, reminders, brainstorms, lists…")
    st.divider()

    notes_val = st.text_area(
        "notes_area",
        value=st.session_state.notes,
        height=420,
        placeholder=(
            "Type anything here…\n\n"
            "• Ideas\n"
            "• Reminders\n"
            "• Random thoughts\n"
            "• Shopping lists\n"
            "• Meeting notes\n\n"
            "This is your space."
        ),
        label_visibility="collapsed",
    )

    col_btn, col_stats = st.columns([1, 3])
    with col_btn:
        if st.button("💾 Save Notes", type="primary", use_container_width=True):
            st.session_state.notes = notes_val
            save_data()
            st.success("Saved!")

    with col_stats:
        words = len(notes_val.split()) if notes_val.strip() else 0
        chars = len(notes_val)
        st.caption(f"📊 {words:,} words · {chars:,} characters")


# ── GOALS TRACKER ────────────────────────────────────────────
elif section == "🌟 Goals Tracker":
    st.title("🌟 Goals Tracker")
    st.markdown(
        "Think big. Add the larger goals you're working toward — "
        "career, fitness, learning, relationships, whatever matters to you."
    )
    st.divider()

    # ─ Add new goal form ─────────────────────────────────────
    with st.form("form_add_goal", clear_on_submit=True):
        new_goal_text = st.text_input("Goal", placeholder="What big goal are you working toward?")
        new_goal_notes = st.text_area(
            "Notes / Plan (optional)",
            placeholder="Why is this goal important? What steps will you take? Any deadline?",
            height=80,
        )
        if st.form_submit_button("🌟 Add Goal"):
            if new_goal_text.strip():
                st.session_state.goals.append({
                    "text": new_goal_text.strip(),
                    "notes": new_goal_notes.strip(),
                    "created": str(date.today()),
                    "completed": False,
                    "completed_date": "",
                })
                save_data()
                st.success(f"Goal added: **{new_goal_text.strip()}**")
                st.rerun()
            else:
                st.warning("Please write a goal before adding.")

    st.divider()

    goals = st.session_state.goals
    active_goals = [(i, g) for i, g in enumerate(goals) if not g.get("completed")]
    done_goals   = [(i, g) for i, g in enumerate(goals) if g.get("completed")]

    if not goals:
        st.info("No goals yet. Add your first one above — dream big! 🚀")

    # ─ Active goals ──────────────────────────────────────────
    if active_goals:
        st.markdown(f"### 🚀 Active Goals ({len(active_goals)})")
        for idx, goal in active_goals:
            with st.expander(f"🌟 {goal['text']}", expanded=True):
                if goal.get("notes"):
                    st.markdown(f"*{goal['notes']}*")
                st.caption(f"Added: {goal.get('created', 'Unknown')}")

                btn1, btn2, _ = st.columns([1.5, 1, 3])
                with btn1:
                    if st.button("✅ Mark Achieved!", key=f"complete_{idx}", type="primary"):
                        st.session_state.goals[idx]["completed"] = True
                        st.session_state.goals[idx]["completed_date"] = str(date.today())
                        save_data()
                        st.balloons()
                        st.rerun()
                with btn2:
                    if st.button("🗑️ Delete", key=f"del_goal_{idx}"):
                        st.session_state.goals.pop(idx)
                        save_data()
                        st.rerun()

    # ─ Achieved goals ────────────────────────────────────────
    if done_goals:
        st.markdown(f"### 🏆 Achieved Goals ({len(done_goals)})")
        for idx, goal in done_goals:
            with st.expander(f"✅ {goal['text']}"):
                if goal.get("notes"):
                    st.markdown(f"*{goal['notes']}*")
                completed = goal.get("completed_date") or "Unknown"
                st.caption(f"Achieved on: {completed}")
                if st.button("🗑️ Delete", key=f"del_done_{idx}"):
                    st.session_state.goals.pop(idx)
                    save_data()
                    st.rerun()
