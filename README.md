# 🎯 SkillGap AI — DSA Learning Companion

SkillGap AI is a Streamlit-based learning companion that helps learners review DSA fundamentals, practise curated C++ problems, understand recurring concept-level mistake patterns, and follow a suggested learning roadmap.

## ✨ Features

- **DSA assessments** covering Arrays and Recursion.
- **Curated C++ practice library** with five beginner-friendly problems and sample test cases.
- **Progress dashboard** with assessment and coding summaries.
- **Concept-gap signals** derived from repeated assessment mistakes and failed coding attempts.
- **Personalized recommendations** with High / Medium priority labels.
- **Learning roadmap** that turns recommendations into suggested next steps.
- **Public demo mode** with per-browser-session assessment history and C++ execution disabled for server safety.
- **Local mode** with SQLite history and local C++ compilation/execution.

## 🧰 Tech stack

- Python
- Streamlit
- Pandas
- SQLite
- C++17 / G++ (local mode only)

## 🚀 Run locally on Windows

Open PowerShell in the project folder and run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:SKILLGAP_LOCAL_MODE = "1"
streamlit run app.py
```

The local-mode environment variable enables the local C++ evaluator. Without it, the app defaults to safe public-demo mode. If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` in that terminal, then activate again.

For local C++ execution, install G++ (for example, through MinGW-w64) and make sure `g++` is available on your PATH. The app's local evaluator is intended only for code you trust.

## ☁️ Deploy publicly with Streamlit Community Cloud

1. Push this project to a **public GitHub repository**.
2. Sign in at [Streamlit Community Cloud](https://share.streamlit.io/) with GitHub.
3. Choose **Create app**, select your repository and branch, and set the entrypoint to `app.py`.
4. Open **Advanced settings → Secrets** and add:

```toml
[app]
public_mode = true
```

5. Deploy. Your app will receive a public `*.streamlit.app` URL.

Public mode is the safe default: it keeps assessment history in each visitor's browser session and disables server-side C++ execution. On your own trusted computer, set `SKILLGAP_LOCAL_MODE=1` to opt into local C++ execution. Do not disable public mode on a server exposed to untrusted users unless C++ execution has been moved to a properly isolated sandbox service. Public demo session data is temporary and is not a permanent account or cloud database.

## 🗃️ Data and privacy

- Local mode stores history in `database/skillgap.db`.
- Database files are excluded from Git by `.gitignore`; do not commit personal practice history.
- Public mode stores each visitor's session history in that visitor's Streamlit session rather than a shared SQLite database.
- Public mode data may disappear when a browser session ends or the app restarts.

## 🧠 How the recommendations work

The current recommendation engine is **rule-based and heuristic**. It counts concepts associated with incorrect assessment answers and failed coding submissions, then highlights repeated patterns. A problem's tagged concepts are signals for review, not proof that a particular concept caused a failed submission. This project does not currently train or deploy a machine-learning model.

## 🔐 Security note

The local C++ evaluator compiles and runs programs as ordinary operating-system processes. It is for trusted local practice only. It is deliberately disabled in public demo mode. A production online judge requires a hardened sandbox/container with strict CPU, memory, process, filesystem, network and output limits.

## 📁 Project structure

```text
SkillGap-AI/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .streamlit/
│   └── config.toml
├── database/
│   ├── __init__.py
│   └── db.py
└── modules/
    ├── __init__.py
    ├── assessment.py
    ├── code_evaluator.py
    ├── gap_analyzer.py
    ├── problem_library.py
    ├── recommender.py
    └── roadmap.py
```

## 👤 Author

Add your name, GitHub profile and LinkedIn profile here before publishing.
