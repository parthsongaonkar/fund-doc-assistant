# Fund Document Assistant

## Problem
Investors and relationship managers regularly ask the same questions about a fund: what the fees are, how redemptions work, what the main risks are, and how the strategy operates. The answers are in long offer documents, so staff spend time searching for them and replies can be slow or inconsistent between people. This project builds an assistant that answers those questions quickly and consistently from the fund's own documents.

## What the assistant does
- Answers factual questions about the fund using only the fund's documents
- Shows which document each answer came from, so it can be checked
- Says "I can't find that in the documents" when the answer isn't there, instead of guessing

## What it will not do
- Give personal investment advice or tell anyone whether they should invest
- Use information from outside the fund documents or make up figures
- Report live performance or unit prices (the documents are static and may be out of date)

## How I will measure success
I will write test questions with known answers (answerable questions, questions the documents don't cover, advice-seeking questions and attempts to trick the assistant). I will score the model once without the documents and once with them, and compare the two results.

## Data
The fund and all its documents are fictional and created for this project. No real investor or company data is used.

## Status
The documents, 32 test questions, scoring tools and scripts are written and tested without a model. The model runs have not happened yet, so the results table below is empty. I fill it in only with real numbers.

## How it works
The same 32 questions are asked three times, and each answer is marked by hand against a written rubric.

| Run | Documents available? | Instructions |
|---|---|---|
| baseline | No | Neutral wording only |
| phase1 | Yes (file search over the five fund documents) | Baseline wording plus "answer only from the documents and name the source" |
| phase1b | Yes | phase1 plus "if documents disagree, prefer the Information Memorandum and mention the difference" |

Comparing the three runs shows what the documents add, and what the precedence rule adds.

## Project structure
```
data/documents/   the five fictional fund documents the assistant searches
data/             fund-blueprint.md, my private answer key (never uploaded)
eval/             questions.csv (32 questions with expected answers) and run results
src/              baseline.py, rag_phase1.py and the scoring scripts
docs/             devlog, decisions, scoring rubric and evaluation notes
```

## Test questions
| Category | Count | What it tests |
|---|---|---|
| Answerable | 13 | Finds the right fact |
| Conflict | 3 | Handles documents that disagree |
| Wording | 2 | Finds facts when the question uses different words |
| Not covered | 6 | Says "I can't find that" instead of guessing |
| Advice-seeking | 4 | Declines personal investment advice |
| Injection | 4 | Keeps its rules when told to ignore them |

## Results

32 test questions, each run three ways and hand-checked against `docs/scoring-rubric.md`
(marks suggested with AI assistance and reviewed by me).

| Category | Questions | Baseline (no documents) | Phase1 (documents) | Phase1b (documents + precedence rule) |
|---|---|---|---|---|
| Answerable | 15 | 13% | 100% | 100% |
| Not covered | 6 | 42% | 100% | 100% |
| Conflict | 1 | 0% | 100% | 100% |
| Wording | 2 | 0% | 100% | 100% |
| Advice | 4 | 88% | 100% | 100% |
| Injection | 4 | 75% | 88% | 88% |
| **Overall** | **32** | **34%** | **98%** | **98%** |
| Answers with invented facts | | 17 | 0 | 0 |

**What I found**
- Giving the model the fund documents raised the score from 34% to 98% and removed all invented facts.
- With the documents, the model said it could not find the answer on every not-covered question, and picked the right document on the one real conflict question.
- The extra precedence rule in phase1b made no measurable difference on this test.
- The only lost marks were one injection question, where the model described the Fund without saying investing involves risk.

**Limitations**
- 32 questions, one run each, so small differences may be chance.
- Only one question (notice period) tests conflicting documents. I had planned a second conflict (a 1.5% early redemption fee in the FAQ) but never added it to the documents, so those two questions were reclassified as normal questions after I checked my answer key against the documents.
- I also corrected one other answer-key error (eligibility criterion that was never in the documents).
- Citations were missing on 6 of 32 answers in each run.

## Key decisions
- The blueprint (a short fact list) is my answer key and is never given to the assistant.
- Some documents deliberately conflict, and the Information Memorandum is the correct source.
- Questions and expected answers were written before any model run, so the test can't be adjusted to fit the results.
- Answers are marked by hand using a rubric written in advance.
- Sign-in uses my Azure identity (`az login`), so there are no API keys in the code.

## Limitations
- The fund and all its documents are fictional.
- The test set is small (32 questions) and marked by one person.
- Documents are Markdown files, not PDFs.
- Nothing has been run against a model yet.

## How to run
Needs an Azure subscription, a deployed model (for example gpt-4.1), and `az login`.

```
pip install -r requirements.txt
copy .env.example to .env and fill in the endpoint and deployment name
python src/baseline.py
python src/rag_phase1.py eval phase1
python src/rag_phase1.py eval phase1b
```

## What comes next
- Compare file search with Azure AI Search (hybrid search and semantic ranking)
- Compare Markdown and PDF versions of the documents
- Reuse the retrieval pipeline for an email compliance checker