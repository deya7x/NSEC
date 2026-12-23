# CampusConnect — Student Professional Network

A local, LinkedIn-inspired Streamlit prototype for a college community. Students can create profiles, share updates, connect with classmates, comment/like posts, share project/internship opportunities, and explore their first- and second-degree network using NetworkX.

## Features

- Student registration and sign-in (passwords stored as salted PBKDF2 hashes).
- Editable student profiles with headline, department, year, college, location, bio, skills and interests.
- Campus-wide post feed with likes and comments.
- Discover/search students by name, headline, skill, interest, department and year.
- Connection requests, accept/ignore workflow and connection list.
- Student-shared internships, projects, competitions and volunteer opportunities; record interest.
- NetworkX graph view of first- and second-degree connections, with degree-centrality insight.
- SQLite persistence in `student_network.db` (created automatically beside `app.py`).
- Fictional seed data for a ready-to-explore demo experience.

## Run locally

Use Python 3.10 or later.

```bash
python -m venv .venv

# Windows PowerShell / CMD
.venv\Scripts\activate

# macOS / Linux
# source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

Open `http://localhost:8501`.

## Demo accounts

The database is seeded on first run. Choose a demo identity from the sign-in page, or sign in with one of the following credentials:

- `aarav.sen@campusconnect.demo`
- `mira.das@campusconnect.demo`
- `rohan.iyer@campusconnect.demo`
- `sana.khan@campusconnect.demo`
- `dev.mukherjee@campusconnect.demo`
- `priya.nair@campusconnect.demo`
- `kabir.ghosh@campusconnect.demo`

Password for all demo accounts: `student123`

## NetworkX use

Accepted connections are loaded into an undirected `networkx.Graph`. The app creates an ego graph with radius 2 around the signed-in student, separates direct and second-degree connections, visualises the graph with Plotly, and calculates degree centrality within the displayed network.

## Important limitations

This is an educational/local prototype, not a production LinkedIn replacement. It does not include email verification, password reset, moderation, private messaging, file uploads, privacy controls, deployment hardening, or production-grade account security. Demo users and their content are fictional. Do not expose the app publicly or use real sensitive student data without adding appropriate security, privacy and moderation controls.

The SQLite database is local to this project folder. Back it up before deleting or replacing it. To reset the demo data, stop Streamlit and delete `student_network.db`; the database and sample content will be recreated on next launch.
