# Devlog

## Session 1: Project setup (9 Nov 2026)

**Goal:** Set up the Fund Document Assistant project from scratch.

**What I did:**
- Installed Python 3.13 alongside 3.14, and checked Git and VS Code
- Created the project folder and structure (docs, data, eval, src)
- Wrote .gitignore and .env.example so secrets never reach GitHub
- Created a virtual environment locked to Python 3.13
- Initialised Git, made the first commit, and pushed to GitHub

**What went wrong and how I fixed it:**
- Ran `git log` before `git init` and got "not a git repository".
  Git has to be switched on for each folder with `git init`.
- Almost saved placeholder text as my Git name. Corrected it before the first commit.

**Concepts learned:**
- Endpoint = address of the model, key = secret that proves access
- .gitignore keeps secrets off GitHub
- A commit is a saved snapshot, and git init creates the .git folder that holds the history
- Git (history) and GitHub (online copy) are connected with `git remote add origin`

**Next:** Write the project scope (half a page).