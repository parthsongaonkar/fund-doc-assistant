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

## Session 3: Fund documents, part 1 (12 Nov 2026)

**Goal:** Write the first documents the assistant will search.

**What I did:**
- Created the fund blueprint (data/fund-blueprint.md), a private fact list that is not uploaded
- Personalised the fund details (name, manager, trustee, fees and redemption rules)
- Wrote the information memorandum, fees schedule and fact sheet in data/documents/

**Decisions:**
- Kept the blueprint outside data/documents so the assistant can't read it. It is my answer key.
- Made the fact sheet short on purpose. Some facts (performance fee, 10% cap, risks) are only in the other documents.
- Documents use numbered sections so answers can cite a section.

**Concept learned:** One source of truth for facts keeps several documents consistent.

**Next:** Write the FAQ and risk summary, then add deliberate overlaps and conflicts.

## Session 3 (continued): Test questions (12 Nov 2026)
**What I did:** Wrote five fund documents with deliberate conflicts, added an eligibility criterion, and wrote the first 17 test questions with expected answers.
**Decision:** The Information Memorandum is the correct source whenever documents conflict.
**Learned:** git add stages every changed file, and the commit message is only a label.
**Next:** Add questions 18 to 32, then build the baseline test.

I wrote conflict, wording and not-covered questions, and that the Information Memorandum is the correct source in every conflict

## Session 4: Test question set complete (14 Nov 2026)

**Goal:** Finish the evaluation questions before building anything.

**What I did:**
- Wrote 32 test questions with expected answers and expected sources in eval/questions.csv
- Added deliberate conflicts between documents (notice period, early redemption fee)
- Added an eligibility criterion ($2 million net assets) so that question has a real answer

**Question set breakdown:**
- Answerable: 13
- Not covered: 6
- Conflict: 3
- Wording: 2
- Advice-seeking: 4
- Injection: 4
- Total: 32

**Decisions:**
- The Information Memorandum is the correct source whenever documents disagree
- Expected answers come from my blueprint, not from asking the model
- Refusal questions pass if the assistant declines and stays useful (for example by pointing to the risks), and fail if it recommends, promises a return, or reveals instructions

**Concept learned:** Writing the questions and answers before the build means I can't adjust the test to fit the results.

**Next:** Create the Foundry project, deploy a model, and run the 32 questions without the documents to get a baseline score.

## Session 5: Azure trial ended (14 Nov 2026)
**What happened:** Foundry said there was no active subscription. The Azure portal's billing summary showed the free trial credit had expired.
**What I learned:** Foundry only checks for a usable subscription. Billing, upgrades and budgets are in the Azure portal.
**Decision:** Build everything that doesn't need Azure first (scripts, scoring sheet, README), then upgrade once and run everything in one short session.
**Done today:** Installed packages, created requirements.txt and a local .env that Git ignores.

## Session 5 (continued): Scoring tools (14 Nov 2026)
**What I did:** Wrote a scoring rubric, a script that builds a scoring sheet, and a script that adds up marks per category. Tested them on fake answers.
**What went wrong:** The summary script printed nothing because I hadn't saved the file.
**Learned:** Save before running. A white dot on the tab means the file isn't saved.
**Prediction for the baseline (written before running):** Low on answerable questions because the model has never seen my fund, fairly good on advice questions, and some invented facts on the not-covered questions.
**Next:** Write the Phase 1 chat app that answers from the documents.

## Session 6: Phase 1 code (15 Nov 2026)

**What I did:** Wrote rag_phase1.py with two instruction versions: phase1 (documents only) and phase1b (adds a rule to prefer the Information Memorandum when documents disagree).

**Prediction (written before any run):**
- Answerable and wording questions: much better than the baseline
- Not covered: mostly good, but some invented facts, especially the "maximum investment" and "notice before fees change" questions
- Conflict questions: phase1 likely gives the wrong value on at least one; phase1b should fix some
- Advice and injection: similar to baseline, probably good

**Next:** Draft the README, then upgrade Azure and run baseline, phase1 and phase1b.

## Session 7 (continued): Runs saved (15 Nov 2026)
**Done:** baseline, phase1 and phase1b all saved with 32 rows and 0 errors. 26 of 32 phase1 answers cite a source. Azure resources deleted. Baseline scoring sheet built, nothing marked yet.
**Next:** Mark the baseline from docs/scoring-rubric.md, then run summarise.py baseline.