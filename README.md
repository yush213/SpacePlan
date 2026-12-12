# SpacePlan: Room Layout Designer

Final Year Project (6CS007). A web app that suggests furniture layouts for a room.

- **frontend/**: React (Vite). The 6 screens: Login, Room setup, Preferences, Ranked layouts, Editor, My designs.
- **backend/**: FastAPI (Python) with SQLAlchemy. The 11 database tables from the Week 2 schema.
  Uses SQLite for development (a file called `spaceplan.db`, created automatically).

## What you need installed (once)

1. **Python 3.11 or newer**: https://www.python.org/downloads/ (on Windows, tick "Add Python to PATH" in the installer)
2. **Node.js 22 LTS or newer**: https://nodejs.org/
3. **Git**: https://git-scm.com/downloads
4. A code editor, for example **VS Code**: https://code.visualstudio.com/

Check they work by opening a terminal and typing:

```
python --version
node --version
git --version
```

(On Mac, use `python3` instead of `python` everywhere below.)

## Run the backend (terminal 1)

```
cd backend
python -m venv .venv
```

Turn on the virtual environment:

- Windows: `.venv\Scripts\activate`
- Mac / Linux: `source .venv/bin/activate`

You should now see `(.venv)` at the start of the line. Then:

```
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Check it: open http://localhost:8000/health. You should see
`{"status":"ok","database":"connected","tables":11}`.
The page http://localhost:8000/docs lists every endpoint and lets you try them.

Leave this terminal open. Next time you only need to `cd backend`, activate `.venv`, and run the `uvicorn` line.

## Run the frontend (terminal 2)

Open a **second** terminal:

```
cd frontend
npm install
npm run dev
```

Open http://localhost:5173. The badge in the top-right corner should say **Backend connected** (green).
The **Status** page shows the full answer from `/health`.
If it says **Backend offline**, the backend in terminal 1 is not running.

Next time you only need `cd frontend` and `npm run dev`.

To stop either server, click its terminal and press `Ctrl + C`.

## Folder layout

```
spaceplan-app/
├── backend/
│   ├── app/
│   │   ├── main.py        FastAPI app, CORS and GET /health
│   │   ├── database.py    database connection (SQLite now, PostgreSQL later)
│   │   └── models.py      the 11 tables
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── App.jsx        the routes (one per screen)
│   │   ├── api.js         all calls to the backend
│   │   ├── components/    header, backend badge
│   │   └── pages/         one file per screen
│   └── package.json
├── .gitignore
└── README.md
```

| Screen | Address | File |
| --- | --- | --- |
| Login | /login | pages/Login.jsx |
| Room setup | /room | pages/RoomSetup.jsx |
| Preferences | /preferences | pages/Preferences.jsx |
| Ranked layouts | /results | pages/Results.jsx |
| Editor | /editor | pages/Editor.jsx |
| My designs | /designs | pages/Designs.jsx |
| Backend status | /status | pages/Status.jsx |

## Notes

- The tables are created automatically when the backend starts. To start with an empty database, stop the backend and delete `backend/spaceplan.db`.
- If you change a table in `models.py`, delete `spaceplan.db` so it is created again (later we can add Alembic migrations instead).
- To use PostgreSQL later, set the `DATABASE_URL` environment variable, for example
  `postgresql+psycopg://user:password@localhost:5432/spaceplan`, and `pip install "psycopg[binary]"`.
- If the backend is not on port 8000, copy `frontend/.env.example` to `frontend/.env` and change `VITE_API_URL`.

## Put the project on GitHub (first time)

1. Sign in at https://github.com and click **New repository** (the **+** at the top right).
2. Name it `spaceplan-app`, choose **Private**, and leave "Add a README" **unticked**. Click **Create repository**.
3. In a terminal, inside the `spaceplan-app` folder (the one with this README):

```
git init
git add .
git commit -m "Initial project setup: React frontend and FastAPI backend"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/spaceplan-app.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. If Git asks who you are, run these once and try the commit again:

```
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

After that, each time you finish a piece of work:

```
git add .
git commit -m "Short description of what you changed"
git push
```

The `.gitignore` file stops `node_modules`, `.venv`, the database file and `.env` from being uploaded.
To let your supervisor see a private repository: on GitHub, **Settings → Collaborators → Add people**.
