from __future__ import annotations

import hashlib
import hmac
import os
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Optional

import networkx as nx
import plotly.graph_objects as go
import streamlit as st

APP_DIR = Path(__file__).resolve().parent
DB_PATH = APP_DIR / "student_network.db"
PBKDF2_ITERATIONS = 260_000

st.set_page_config(
    page_title="CampusConnect | Student Network",
    page_icon="🤝",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
      .main .block-container {max-width: 1200px; padding-top: 1.3rem;}
      .brand {font-size: 1.7rem; font-weight: 800; color: #1769aa; letter-spacing: -0.5px;}
      .muted {color: #64748b; font-size: .88rem;}
      .profile-name {font-size: 1.12rem; font-weight: 700; margin-bottom: .1rem;}
      .profile-headline {color: #475569; font-size: .9rem;}
      .skill-chip {display:inline-block; background:#e8f1fb; color:#174a7e; border-radius:14px; padding:3px 9px; margin:3px 3px 3px 0; font-size:.78rem;}
      div[data-testid="stMetric"] {background:#f8fafc; border:1px solid #e2e8f0; padding:12px; border-radius:12px;}
      .small-label {font-size:.78rem; color:#64748b; text-transform:uppercase; letter-spacing:.05em;}
      .post-meta {font-size:.82rem; color:#64748b;}
    </style>
    """,
    unsafe_allow_html=True,
)


def get_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH, timeout=20)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def now_text() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M")


def hash_password(password: str, salt: Optional[bytes] = None) -> tuple[str, str]:
    salt = salt or os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, PBKDF2_ITERATIONS)
    return salt.hex(), digest.hex()


def verify_password(password: str, salt_hex: str, expected_hex: str) -> bool:
    salt = bytes.fromhex(salt_hex)
    _, actual = hash_password(password, salt)
    return hmac.compare_digest(actual, expected_hex)


def init_db() -> None:
    with get_conn() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT NOT NULL UNIQUE COLLATE NOCASE,
                password_salt TEXT NOT NULL,
                password_hash TEXT NOT NULL,
                full_name TEXT NOT NULL,
                headline TEXT DEFAULT '',
                department TEXT DEFAULT '',
                year TEXT DEFAULT '',
                college TEXT DEFAULT '',
                location TEXT DEFAULT '',
                bio TEXT DEFAULT '',
                skills TEXT DEFAULT '',
                interests TEXT DEFAULT '',
                created_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS connections (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                requester_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                receiver_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                status TEXT NOT NULL CHECK(status IN ('pending','accepted','rejected')),
                created_at TEXT NOT NULL,
                UNIQUE(requester_id, receiver_id),
                CHECK(requester_id != receiver_id)
            );
            CREATE TABLE IF NOT EXISTS posts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS likes (
                post_id INTEGER NOT NULL REFERENCES posts(id) ON DELETE CASCADE,
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                created_at TEXT NOT NULL,
                PRIMARY KEY(post_id, user_id)
            );
            CREATE TABLE IF NOT EXISTS comments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                post_id INTEGER NOT NULL REFERENCES posts(id) ON DELETE CASCADE,
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS opportunities (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                posted_by INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                title TEXT NOT NULL,
                organisation TEXT NOT NULL,
                opportunity_type TEXT NOT NULL,
                location TEXT DEFAULT '',
                description TEXT NOT NULL,
                skills TEXT DEFAULT '',
                created_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS applications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                opportunity_id INTEGER NOT NULL REFERENCES opportunities(id) ON DELETE CASCADE,
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                note TEXT DEFAULT '',
                created_at TEXT NOT NULL,
                UNIQUE(opportunity_id, user_id)
            );
            """
        )
        count = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
        if count == 0:
            seed_demo_data(conn)


def seed_demo_data(conn: sqlite3.Connection) -> None:
    demo_users = [
        ("aarav.sen@campusconnect.demo", "Aarav Sen", "Electrical Engineering student | Interested in EVs and power systems", "Electrical Engineering", "2nd Year", "Eastern Institute of Technology", "Kolkata", "Curious about electric mobility, renewable energy and embedded systems.", "Python, MATLAB, Circuit Design, Arduino", "EVs, Renewable Energy, Robotics"),
        ("mira.das@campusconnect.demo", "Mira Das", "Computer Science student | Python and data science enthusiast", "Computer Science", "2nd Year", "Eastern Institute of Technology", "Kolkata", "I enjoy building useful applications and exploring data-driven solutions.", "Python, Streamlit, SQL, Data Analysis", "AI, Open Source, Product Design"),
        ("rohan.iyer@campusconnect.demo", "Rohan Iyer", "Electronics student | IoT and robotics learner", "Electronics & Communication", "3rd Year", "Eastern Institute of Technology", "Howrah", "Working on small IoT prototypes and learning about sensors and microcontrollers.", "C, Arduino, Sensors, PCB Design", "IoT, Robotics, Embedded Systems"),
        ("sana.khan@campusconnect.demo", "Sana Khan", "Mechanical Engineering student | Design and sustainability", "Mechanical Engineering", "2nd Year", "Eastern Institute of Technology", "Kolkata", "Interested in sustainable product design and electric vehicle systems.", "CAD, Python, 3D Printing", "EVs, Sustainability, Design"),
        ("dev.mukherjee@campusconnect.demo", "Dev Mukherjee", "Electrical Engineering student | Solar and smart grids", "Electrical Engineering", "3rd Year", "Eastern Institute of Technology", "Durgapur", "Exploring solar PV systems, microgrids and energy storage.", "MATLAB, Power Systems, Python", "Solar Energy, Smart Grids, Batteries"),
        ("priya.nair@campusconnect.demo", "Priya Nair", "Civil Engineering student | GIS and infrastructure", "Civil Engineering", "4th Year", "Eastern Institute of Technology", "Kolkata", "Interested in resilient infrastructure and geospatial tools.", "AutoCAD, GIS, Python", "Smart Cities, GIS, Sustainability"),
        ("kabir.ghosh@campusconnect.demo", "Kabir Ghosh", "Electrical Engineering student | Automation and control", "Electrical Engineering", "2nd Year", "Eastern Institute of Technology", "Siliguri", "Learning control systems and building automation prototypes.", "PLC, Python, Control Systems", "Automation, Robotics, Industrial IoT"),
    ]
    ids: list[int] = []
    for email, name, headline, dept, year, college, location, bio, skills, interests in demo_users:
        salt, pwd_hash = hash_password("student123")
        cur = conn.execute(
            """INSERT INTO users(email,password_salt,password_hash,full_name,headline,department,year,college,location,bio,skills,interests,created_at)
               VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (email, salt, pwd_hash, name, headline, dept, year, college, location, bio, skills, interests, now_text()),
        )
        ids.append(cur.lastrowid)

    accepted_pairs = [(0, 1), (0, 2), (0, 4), (1, 3), (1, 5), (2, 6), (4, 6), (3, 5)]
    for a, b in accepted_pairs:
        conn.execute(
            "INSERT INTO connections(requester_id,receiver_id,status,created_at) VALUES(?,?,?,?)",
            (ids[a], ids[b], "accepted", now_text()),
        )
    conn.execute(
        "INSERT INTO connections(requester_id,receiver_id,status,created_at) VALUES(?,?,?,?)",
        (ids[3], ids[0], "pending", now_text()),
    )

    demo_posts = [
        (0, "Excited to share that I built my first Python-based energy calculator as part of our campus coding workshop. Next goal: add live data! ⚡"),
        (1, "I have been exploring Streamlit this week. It is amazing how quickly a Python script can become an interactive web app. Happy to collaborate on student projects! 🚀"),
        (2, "Our robotics club is looking for teammates interested in sensors, Arduino and embedded programming. Beginners are welcome. 🤖"),
        (4, "Visited a campus solar installation today. It made me curious about battery storage and how microgrids balance supply and demand. ☀️"),
        (3, "Looking for students interested in designing a low-cost prototype for a sustainability challenge. Let's connect! 🌱"),
    ]
    for idx, content in demo_posts:
        conn.execute("INSERT INTO posts(user_id,content,created_at) VALUES(?,?,?)", (ids[idx], content, now_text()))

    demo_opps = [
        (ids[4], "Solar PV Monitoring – Student Project", "Campus Energy Lab", "Project", "Kolkata / Hybrid", "Help build a simple dashboard to analyse solar generation and energy consumption data. Great for students interested in renewable energy.", "Python, Excel, Solar Energy"),
        (ids[2], "IoT Prototype Team Member", "Campus Robotics Club", "Volunteer", "On campus", "Join a student team prototyping a sensor-based monitoring system. Work with microcontrollers, sensors and basic networking.", "Arduino, Sensors, C, IoT"),
        (ids[1], "Python App Development Intern", "TechBridge Student Lab", "Internship", "Remote", "Build small Python and Streamlit utilities with guidance from senior student mentors.", "Python, Streamlit, Git"),
    ]
    for poster, title, org, typ, loc, desc, skills in demo_opps:
        conn.execute(
            """INSERT INTO opportunities(posted_by,title,organisation,opportunity_type,location,description,skills,created_at)
               VALUES(?,?,?,?,?,?,?,?)""",
            (poster, title, org, typ, loc, desc, skills, now_text()),
        )


def fetch_user(user_id: int) -> Optional[sqlite3.Row]:
    with get_conn() as conn:
        return conn.execute("SELECT * FROM users WHERE id=?", (user_id,)).fetchone()


def safe_split(value: str) -> list[str]:
    return [item.strip() for item in (value or "").split(",") if item.strip()]


def create_user(email: str, password: str, full_name: str, department: str, year: str, college: str) -> tuple[bool, str]:
    if not email or "@" not in email:
        return False, "Please enter a valid email address."
    if len(password) < 8:
        return False, "Use a password with at least 8 characters."
    if not full_name.strip():
        return False, "Please enter your name."
    salt, pwd_hash = hash_password(password)
    try:
        with get_conn() as conn:
            conn.execute(
                """INSERT INTO users(email,password_salt,password_hash,full_name,department,year,college,created_at)
                   VALUES(?,?,?,?,?,?,?,?)""",
                (email.strip().lower(), salt, pwd_hash, full_name.strip(), department, year, college.strip(), now_text()),
            )
        return True, "Account created. You can now sign in."
    except sqlite3.IntegrityError:
        return False, "An account with this email already exists."


def accepted_connection_ids(user_id: int) -> list[int]:
    with get_conn() as conn:
        rows = conn.execute(
            """SELECT CASE WHEN requester_id=? THEN receiver_id ELSE requester_id END AS other_id
               FROM connections WHERE status='accepted' AND (requester_id=? OR receiver_id=?)""",
            (user_id, user_id, user_id),
        ).fetchall()
    return [r["other_id"] for r in rows]


def connection_status(user_a: int, user_b: int) -> tuple[Optional[str], Optional[int]]:
    with get_conn() as conn:
        row = conn.execute(
            """SELECT status, requester_id, receiver_id, id FROM connections
               WHERE (requester_id=? AND receiver_id=?) OR (requester_id=? AND receiver_id=?)""",
            (user_a, user_b, user_b, user_a),
        ).fetchone()
    if not row:
        return None, None
    direction = row["requester_id"]
    return row["status"], row["id"] if direction == user_a else -row["id"]


def send_connection_request(from_id: int, to_id: int) -> None:
    if from_id == to_id:
        return
    with get_conn() as conn:
        existing = conn.execute(
            """SELECT id,status FROM connections WHERE (requester_id=? AND receiver_id=?)
               OR (requester_id=? AND receiver_id=?)""",
            (from_id, to_id, to_id, from_id),
        ).fetchone()
        if existing:
            if existing["status"] == "rejected":
                conn.execute("DELETE FROM connections WHERE id=?", (existing["id"],))
            else:
                return
        conn.execute(
            "INSERT INTO connections(requester_id,receiver_id,status,created_at) VALUES(?,?,?,?)",
            (from_id, to_id, "pending", now_text()),
        )


def get_people(search: str = "", department: str = "All departments", year: str = "All years", exclude_id: Optional[int] = None):
    query = "SELECT * FROM users WHERE 1=1"
    params: list[object] = []
    if exclude_id is not None:
        query += " AND id != ?"
        params.append(exclude_id)
    if search:
        query += " AND (full_name LIKE ? OR headline LIKE ? OR skills LIKE ? OR interests LIKE ?)"
        s = f"%{search}%"
        params.extend([s, s, s, s])
    if department != "All departments":
        query += " AND department = ?"
        params.append(department)
    if year != "All years":
        query += " AND year = ?"
        params.append(year)
    query += " ORDER BY full_name COLLATE NOCASE"
    with get_conn() as conn:
        return conn.execute(query, params).fetchall()


def initials(name: str) -> str:
    parts = [p for p in name.split() if p]
    return "".join(p[0].upper() for p in parts[:2]) or "ST"


def render_person_card(person: sqlite3.Row, current_id: int, compact: bool = False) -> None:
    status, direction = connection_status(current_id, person["id"])
    with st.container(border=True):
        c1, c2 = st.columns([1, 5])
        with c1:
            st.markdown(
                f"<div style='width:54px;height:54px;border-radius:50%;background:#dbeafe;color:#1d4ed8;display:flex;align-items:center;justify-content:center;font-size:1.1rem;font-weight:800'>{initials(person['full_name'])}</div>",
                unsafe_allow_html=True,
            )
        with c2:
            st.markdown(f"**{person['full_name']}**")
            st.caption(person["headline"] or f"{person['department']} · {person['year']}")
            st.caption(f"{person['college']} · {person['location']}")
        if not compact:
            skills = safe_split(person["skills"])
            if skills:
                st.markdown(" ".join([f"`{s}`" for s in skills[:5]]))
        if status == "accepted":
            st.button("✓ Connected", key=f"connected_{current_id}_{person['id']}", disabled=True, use_container_width=True)
        elif status == "pending" and direction and direction > 0:
            st.button("Request sent", key=f"sent_{current_id}_{person['id']}", disabled=True, use_container_width=True)
        elif status == "pending" and direction and direction < 0:
            st.info("They sent you a request. Review it in My Network.")
        else:
            if st.button("＋ Connect", key=f"connect_{current_id}_{person['id']}", use_container_width=True):
                send_connection_request(current_id, person["id"])
                st.success("Connection request sent.")
                st.rerun()


def render_auth() -> None:
    st.markdown("<div class='brand'>🤝 CampusConnect</div>", unsafe_allow_html=True)
    st.subheader("Your campus. Your community. Your next opportunity.")
    st.write("A student professional network to showcase your skills, share projects, meet peers and discover opportunities.")
    login_tab, signup_tab = st.tabs(["Sign in", "Create student profile"])
    with login_tab:
        st.markdown("#### Welcome back")
        with st.form("login_form"):
            email = st.text_input("Email", placeholder="you@example.com")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Sign in", type="primary", use_container_width=True)
        if submitted:
            with get_conn() as conn:
                user = conn.execute("SELECT * FROM users WHERE email=? COLLATE NOCASE", (email.strip(),)).fetchone()
            if user and verify_password(password, user["password_salt"], user["password_hash"]):
                st.session_state.user_id = user["id"]
                st.rerun()
            else:
                st.error("Email or password is incorrect.")
        with st.expander("Try the demo accounts"):
            st.caption("All demo accounts use password: student123")
            demo = [
                ("Aarav Sen", "aarav.sen@campusconnect.demo"),
                ("Mira Das", "mira.das@campusconnect.demo"),
                ("Rohan Iyer", "rohan.iyer@campusconnect.demo"),
                ("Sana Khan", "sana.khan@campusconnect.demo"),
                ("Dev Mukherjee", "dev.mukherjee@campusconnect.demo"),
                ("Priya Nair", "priya.nair@campusconnect.demo"),
                ("Kabir Ghosh", "kabir.ghosh@campusconnect.demo"),
            ]
            for name, demo_email in demo:
                c1, c2 = st.columns([3, 1])
                c1.write(name)
                if c2.button("Use", key=f"demo_{demo_email}"):
                    with get_conn() as conn:
                        row = conn.execute("SELECT id FROM users WHERE email=?", (demo_email,)).fetchone()
                    if row:
                        st.session_state.user_id = row["id"]
                        st.rerun()
    with signup_tab:
        st.markdown("#### Join CampusConnect")
        with st.form("signup_form"):
            full_name = st.text_input("Full name")
            new_email = st.text_input("College email or personal email")
            department = st.selectbox("Department", ["Electrical Engineering", "Electronics & Communication", "Computer Science", "Mechanical Engineering", "Civil Engineering", "Other"])
            year = st.selectbox("Year of study", ["1st Year", "2nd Year", "3rd Year", "4th Year", "Other"])
            college = st.text_input("College / University")
            new_password = st.text_input("Create password", type="password", help="At least 8 characters")
            created = st.form_submit_button("Create account", type="primary", use_container_width=True)
        if created:
            ok, message = create_user(new_email, new_password, full_name, department, year, college)
            if ok:
                st.success(message)
            else:
                st.error(message)


def render_post(post: sqlite3.Row, current_id: int) -> None:
    with st.container(border=True):
        c1, c2 = st.columns([1, 12])
        with c1:
            st.markdown(
                f"<div style='width:44px;height:44px;border-radius:50%;background:#dbeafe;color:#1d4ed8;display:flex;align-items:center;justify-content:center;font-weight:800'>{initials(post['full_name'])}</div>",
                unsafe_allow_html=True,
            )
        with c2:
            st.markdown(f"**{post['full_name']}**")
            st.caption(f"{post['headline'] or post['department']} · {post['created_at']}")
        st.write(post["content"])
        with get_conn() as conn:
            likes = conn.execute("SELECT COUNT(*) FROM likes WHERE post_id=?", (post["id"],)).fetchone()[0]
            already_liked = conn.execute("SELECT 1 FROM likes WHERE post_id=? AND user_id=?", (post["id"], current_id)).fetchone() is not None
            comments = conn.execute(
                """SELECT c.content,c.created_at,u.full_name FROM comments c JOIN users u ON u.id=c.user_id
                   WHERE c.post_id=? ORDER BY c.id""",
                (post["id"],),
            ).fetchall()
        left, right = st.columns([1, 5])
        with left:
            label = f"♥ {likes}" if already_liked else f"♡ Like · {likes}"
            if st.button(label, key=f"like_{post['id']}", use_container_width=True):
                with get_conn() as conn:
                    if already_liked:
                        conn.execute("DELETE FROM likes WHERE post_id=? AND user_id=?", (post["id"], current_id))
                    else:
                        conn.execute("INSERT OR IGNORE INTO likes(post_id,user_id,created_at) VALUES(?,?,?)", (post["id"], current_id, now_text()))
                st.rerun()
        with right:
            st.caption(f"{len(comments)} comments")
        if comments:
            with st.expander("View comments"):
                for comment in comments:
                    st.markdown(f"**{comment['full_name']}**  ·  {comment['content']}")
        with st.form(f"comment_form_{post['id']}", clear_on_submit=True):
            comment_text = st.text_input("Add a comment", key=f"comment_input_{post['id']}", label_visibility="collapsed", placeholder="Write a thoughtful comment...")
            submitted = st.form_submit_button("Comment")
        if submitted and comment_text.strip():
            with get_conn() as conn:
                conn.execute("INSERT INTO comments(post_id,user_id,content,created_at) VALUES(?,?,?,?)", (post["id"], current_id, comment_text.strip(), now_text()))
            st.rerun()


def page_home(user: sqlite3.Row) -> None:
    st.title("Home feed")
    st.caption("Share what you're learning, building or exploring with your campus community.")
    with st.container(border=True):
        st.markdown("#### Start a post")
        with st.form("new_post_form", clear_on_submit=True):
            content = st.text_area("What's on your mind?", placeholder="Share a project update, learning milestone, question or opportunity...", height=100, label_visibility="collapsed")
            posted = st.form_submit_button("Post", type="primary")
        if posted:
            if content.strip():
                with get_conn() as conn:
                    conn.execute("INSERT INTO posts(user_id,content,created_at) VALUES(?,?,?)", (user["id"], content.strip(), now_text()))
                st.success("Your post is live on the campus feed.")
                st.rerun()
            else:
                st.warning("Write something before posting.")
    with get_conn() as conn:
        posts = conn.execute(
            """SELECT p.*,u.full_name,u.headline,u.department FROM posts p JOIN users u ON u.id=p.user_id
               ORDER BY p.id DESC LIMIT 50"""
        ).fetchall()
    st.markdown("### Campus community")
    if not posts:
        st.info("No posts yet. Be the first to share an update.")
    for post in posts:
        render_post(post, user["id"])


def page_discover(user: sqlite3.Row) -> None:
    st.title("Discover students")
    st.caption("Find classmates and students with shared interests. Send a connection request to grow your network.")
    with st.container(border=True):
        c1, c2, c3 = st.columns([2, 1, 1])
        search = c1.text_input("Search", placeholder="Name, skill, interest or headline")
        depts = ["All departments", "Electrical Engineering", "Electronics & Communication", "Computer Science", "Mechanical Engineering", "Civil Engineering", "Other"]
        dept = c2.selectbox("Department", depts)
        years = ["All years", "1st Year", "2nd Year", "3rd Year", "4th Year", "Other"]
        year = c3.selectbox("Year", years)
    people = get_people(search, dept, year, user["id"])
    st.caption(f"{len(people)} student(s) found")
    cols = st.columns(2)
    for i, person in enumerate(people):
        with cols[i % 2]:
            render_person_card(person, user["id"])


def page_network(user: sqlite3.Row) -> None:
    st.title("My Network")
    st.caption("Manage connection requests and keep track of your growing student network.")
    with get_conn() as conn:
        received = conn.execute(
            """SELECT c.id AS connection_id,c.created_at,u.* FROM connections c JOIN users u ON u.id=c.requester_id
               WHERE c.receiver_id=? AND c.status='pending' ORDER BY c.id DESC""", (user["id"],)
        ).fetchall()
        sent = conn.execute(
            """SELECT u.* FROM connections c JOIN users u ON u.id=c.receiver_id
               WHERE c.requester_id=? AND c.status='pending' ORDER BY c.id DESC""", (user["id"],)
        ).fetchall()
        connected = conn.execute(
            """SELECT u.* FROM connections c JOIN users u ON u.id=CASE WHEN c.requester_id=? THEN c.receiver_id ELSE c.requester_id END
               WHERE (c.requester_id=? OR c.receiver_id=?) AND c.status='accepted' ORDER BY u.full_name""",
            (user["id"], user["id"], user["id"]),
        ).fetchall()
    m1, m2, m3 = st.columns(3)
    m1.metric("Connections", len(connected))
    m2.metric("Received requests", len(received))
    m3.metric("Sent requests", len(sent))
    st.markdown("### Invitations received")
    if not received:
        st.info("You have no pending invitations.")
    for person in received:
        with st.container(border=True):
            c1, c2, c3 = st.columns([4, 1, 1])
            c1.markdown(f"**{person['full_name']}**  \n{person['headline'] or person['department']}")
            if c2.button("Accept", key=f"accept_{person['id']}", type="primary"):
                with get_conn() as conn:
                    conn.execute("UPDATE connections SET status='accepted' WHERE requester_id=? AND receiver_id=?", (person["id"], user["id"]))
                st.rerun()
            if c3.button("Ignore", key=f"ignore_{person['id']}"):
                with get_conn() as conn:
                    conn.execute("UPDATE connections SET status='rejected' WHERE requester_id=? AND receiver_id=?", (person["id"], user["id"]))
                st.rerun()
    st.markdown("### Your connections")
    if connected:
        cols = st.columns(2)
        for i, person in enumerate(connected):
            with cols[i % 2]:
                render_person_card(person, user["id"], compact=True)
    else:
        st.info("Your network is just getting started. Visit Discover students to connect.")
    if sent:
        with st.expander(f"Sent requests ({len(sent)})"):
            for person in sent:
                st.write(f"• {person['full_name']} — awaiting response")


def page_profile(user: sqlite3.Row) -> None:
    st.title("My profile")
    st.caption("Your profile is your professional introduction. Keep it clear and up to date.")
    c1, c2 = st.columns([1, 2])
    with c1:
        st.markdown(
            f"<div style='background:linear-gradient(135deg,#dbeafe,#eff6ff);border-radius:16px;padding:28px;text-align:center'><div style='font-size:2.3rem;font-weight:800;color:#1d4ed8'>{initials(user['full_name'])}</div><div style='font-weight:700;font-size:1.1rem'>{user['full_name']}</div><div style='color:#475569;font-size:.85rem'>{user['department']} · {user['year']}</div></div>",
            unsafe_allow_html=True,
        )
        st.write("")
        st.markdown("**Skills**")
        for skill in safe_split(user["skills"]):
            st.markdown(f"`{skill}`")
        st.markdown("**Interests**")
        for interest in safe_split(user["interests"]):
            st.markdown(f"`{interest}`")
    with c2:
        with st.form("edit_profile_form"):
            name = st.text_input("Full name", value=user["full_name"])
            headline = st.text_input("Professional headline", value=user["headline"] or "")
            department = st.selectbox(
                "Department",
                ["Electrical Engineering", "Electronics & Communication", "Computer Science", "Mechanical Engineering", "Civil Engineering", "Other"],
                index=["Electrical Engineering", "Electronics & Communication", "Computer Science", "Mechanical Engineering", "Civil Engineering", "Other"].index(user["department"]) if user["department"] in ["Electrical Engineering", "Electronics & Communication", "Computer Science", "Mechanical Engineering", "Civil Engineering", "Other"] else 0,
            )
            year = st.selectbox("Year of study", ["1st Year", "2nd Year", "3rd Year", "4th Year", "Other"], index=["1st Year", "2nd Year", "3rd Year", "4th Year", "Other"].index(user["year"]) if user["year"] in ["1st Year", "2nd Year", "3rd Year", "4th Year", "Other"] else 0)
            college = st.text_input("College / University", value=user["college"] or "")
            location = st.text_input("Location", value=user["location"] or "")
            bio = st.text_area("About", value=user["bio"] or "", height=110)
            skills = st.text_input("Skills (comma separated)", value=user["skills"] or "", help="Example: Python, MATLAB, Arduino")
            interests = st.text_input("Interests (comma separated)", value=user["interests"] or "")
            saved = st.form_submit_button("Save profile", type="primary")
        if saved:
            if not name.strip():
                st.error("Name cannot be empty.")
            else:
                with get_conn() as conn:
                    conn.execute(
                        """UPDATE users SET full_name=?,headline=?,department=?,year=?,college=?,location=?,bio=?,skills=?,interests=? WHERE id=?""",
                        (name.strip(), headline.strip(), department, year, college.strip(), location.strip(), bio.strip(), skills.strip(), interests.strip(), user["id"]),
                    )
                st.success("Profile updated.")
                st.rerun()


def page_opportunities(user: sqlite3.Row) -> None:
    st.title("Opportunities")
    st.caption("Discover student projects, internships and campus activities shared by the community.")
    with st.expander("＋ Share an opportunity"):
        with st.form("new_opportunity_form", clear_on_submit=True):
            title = st.text_input("Opportunity title")
            org = st.text_input("Organisation / team")
            typ = st.selectbox("Type", ["Internship", "Project", "Volunteer", "Competition", "Workshop", "Other"])
            loc = st.text_input("Location", placeholder="Remote, on campus or city")
            desc = st.text_area("Description", height=100)
            skills = st.text_input("Relevant skills (comma separated)")
            submitted = st.form_submit_button("Publish opportunity", type="primary")
        if submitted:
            if not title.strip() or not org.strip() or not desc.strip():
                st.error("Please fill in the title, organisation and description.")
            else:
                with get_conn() as conn:
                    conn.execute(
                        """INSERT INTO opportunities(posted_by,title,organisation,opportunity_type,location,description,skills,created_at)
                           VALUES(?,?,?,?,?,?,?,?)""",
                        (user["id"], title.strip(), org.strip(), typ, loc.strip(), desc.strip(), skills.strip(), now_text()),
                    )
                st.success("Opportunity published.")
                st.rerun()
    with get_conn() as conn:
        opportunities = conn.execute(
            """SELECT o.*,u.full_name,
               EXISTS(SELECT 1 FROM applications a WHERE a.opportunity_id=o.id AND a.user_id=?) AS applied
               FROM opportunities o JOIN users u ON u.id=o.posted_by ORDER BY o.id DESC""",
            (user["id"],),
        ).fetchall()
    for opp in opportunities:
        with st.container(border=True):
            c1, c2 = st.columns([5, 1])
            with c1:
                st.markdown(f"#### {opp['title']}")
                st.markdown(f"**{opp['organisation']}** · {opp['opportunity_type']}")
                st.caption(f"{opp['location']} · Shared by {opp['full_name']} · {opp['created_at']}")
            with c2:
                st.markdown(f"`{opp['opportunity_type']}`")
            st.write(opp["description"])
            skills = safe_split(opp["skills"])
            if skills:
                st.markdown("Skills: " + " · ".join(skills))
            if opp["posted_by"] == user["id"]:
                st.caption("You shared this opportunity.")
            elif opp["applied"]:
                st.button("✓ Interest submitted", key=f"applied_{opp['id']}", disabled=True)
            else:
                with st.form(f"apply_form_{opp['id']}"):
                    note = st.text_input("Optional note to the poster", placeholder="Why are you interested?")
                    apply = st.form_submit_button("I'm interested")
                if apply:
                    with get_conn() as conn:
                        conn.execute("INSERT OR IGNORE INTO applications(opportunity_id,user_id,note,created_at) VALUES(?,?,?,?)", (opp["id"], user["id"], note.strip(), now_text()))
                    st.success("Your interest has been recorded in this demo app.")
                    st.rerun()


def page_network_map(user: sqlite3.Row) -> None:
    st.title("My network map")
    st.caption("Explore how you connect to classmates and discover second-degree connections.")
    with get_conn() as conn:
        users = conn.execute("SELECT id,full_name,headline,department FROM users").fetchall()
        edges = conn.execute("SELECT requester_id,receiver_id FROM connections WHERE status='accepted'").fetchall()
    graph = nx.Graph()
    for person in users:
        graph.add_node(person["id"], name=person["full_name"], headline=person["headline"], department=person["department"])
    for edge in edges:
        graph.add_edge(edge["requester_id"], edge["receiver_id"])
    if user["id"] not in graph:
        st.info("Your profile is not in the network yet.")
        return
    ego = nx.ego_graph(graph, user["id"], radius=2)
    direct = set(graph.neighbors(user["id"]))
    second = set(ego.nodes()) - direct - {user["id"]}
    a, b, c = st.columns(3)
    a.metric("1st-degree connections", len(direct))
    b.metric("2nd-degree connections", len(second))
    c.metric("People in this view", ego.number_of_nodes())
    if ego.number_of_nodes() == 1:
        st.info("Connect with other students to start building your network map.")
        return
    pos = nx.spring_layout(ego, seed=42, k=0.9)
    edge_x, edge_y = [], []
    for u, v in ego.edges():
        x0, y0 = pos[u]
        x1, y1 = pos[v]
        edge_x.extend([x0, x1, None])
        edge_y.extend([y0, y1, None])
    edge_trace = go.Scatter(x=edge_x, y=edge_y, mode="lines", line=dict(width=1.5, color="#9fb3c8"), hoverinfo="none")
    node_x, node_y, node_text, node_color, node_size = [], [], [], [], []
    for node in ego.nodes():
        node_x.append(pos[node][0]); node_y.append(pos[node][1])
        details = ego.nodes[node]
        node_text.append(f"{details['name']}<br>{details['department']}<br>{details['headline']}")
        if node == user["id"]:
            node_color.append("#f59e0b"); node_size.append(34)
        elif node in direct:
            node_color.append("#2563eb"); node_size.append(26)
        else:
            node_color.append("#16a34a"); node_size.append(21)
    node_trace = go.Scatter(
        x=node_x, y=node_y, mode="markers+text", text=[ego.nodes[n]["name"].split()[0] for n in ego.nodes()],
        textposition="bottom center", hovertext=node_text, hoverinfo="text",
        marker=dict(size=node_size, color=node_color, line=dict(width=2, color="white")),
        textfont=dict(size=11),
    )
    fig = go.Figure(data=[edge_trace, node_trace])
    fig.update_layout(
        height=560, showlegend=False, margin=dict(l=10, r=10, t=20, b=10),
        xaxis=dict(visible=False), yaxis=dict(visible=False),
        plot_bgcolor="white", paper_bgcolor="white", hovermode="closest",
    )
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("**Legend:** 🟠 You · 🔵 Direct connections · 🟢 Second-degree connections")
    centrality = nx.degree_centrality(ego)
    ranked = sorted([(n, centrality[n]) for n in ego.nodes() if n != user["id"]], key=lambda item: item[1], reverse=True)
    if ranked:
        st.markdown("### Most connected people in this view")
        for node, score in ranked[:5]:
            st.write(f"**{ego.nodes[node]['name']}** — local degree centrality: {score:.2f}")


def main() -> None:
    init_db()
    if "user_id" not in st.session_state:
        st.session_state.user_id = None
    if st.session_state.user_id is None:
        render_auth()
        st.markdown("---")
        st.caption("CampusConnect is a classroom prototype. Demo data is fictional and stored locally in SQLite.")
        return

    user = fetch_user(st.session_state.user_id)
    if user is None:
        st.session_state.user_id = None
        st.rerun()

    with st.sidebar:
        st.markdown("<div class='brand'>🤝 CampusConnect</div>", unsafe_allow_html=True)
        st.caption("Student professional network")
        st.markdown(f"**{user['full_name']}**")
        st.caption(f"{user['department']} · {user['year']}")
        st.divider()
        page = st.radio(
            "Navigate",
            ["Home feed", "My Network", "Discover students", "My profile", "Opportunities", "My network map"],
            label_visibility="collapsed",
        )
        st.divider()
        if st.button("Sign out", use_container_width=True):
            st.session_state.user_id = None
            st.rerun()
        st.caption("CampusConnect · Student edition")

    if page == "Home feed":
        page_home(user)
    elif page == "My Network":
        page_network(user)
    elif page == "Discover students":
        page_discover(user)
    elif page == "My profile":
        page_profile(user)
    elif page == "Opportunities":
        page_opportunities(user)
    elif page == "My network map":
        page_network_map(user)


if __name__ == "__main__":
    main()
