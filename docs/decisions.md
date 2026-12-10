## Baseline instructions
The baseline tells the model it answers questions about the PPS Index Fund, must not give personal advice, and should say so when it doesn't know. It has no documents. The Phase 1 run will use the same wording plus a rule to answer from the documents, so the only difference is the documents.

## Phase 1 instructions
phase1 uses the baseline wording plus a rule to answer only from the documents and name the source. phase1b adds a rule to prefer the Information Memorandum when documents disagree. Keeping them separate lets me measure what the documents alone achieve and what the precedence rule adds.

## Decision: correct the answer key instead of changing the documents (10 Dec 2026)
Problem: Row 13 expected a $2 million eligibility criterion, but the documents
used in the runs never contained it. The model correctly said the criteria were
not detailed.
Options: (A) fix the expected answer to match the documents, (B) add the
sentence to the documents and rerun all three runs.
Chose A: the answer key was wrong, not the model, and a rerun would cost money
and a redeploy for one question.
Effect: row 13 re-marked as correct in phase1 and phase1b. Baseline row 13
stays 0 (it invented PPS membership rules either way).

## Decision: score with AI assistance and review the marks (10 Dec 2026)
Marks were suggested by an AI assistant against docs/scoring-rubric.md, then
reviewed by me. I changed none in the baseline and one (row 13) after checking
the documents. At larger scale I would use an AI judge validated against a
human-checked sample.

## Decision: delete Azure resources after the runs
Deleted the project and Foundry resource once all three runs were saved, so no
charges build up while idle. Results are stored in eval/ as CSV files, so
marking and analysis need no Azure.



## Decision: reclassify rows 19 and 20 instead of editing the FAQ (10 Dec 2026)
Problem: Rows 19 and 20 expected the FAQ to say 1.5% (a planned conflict), but
the FAQ says 2%. The edit was never made.
Options: (A) fix the answer key and relabel the rows as normal questions,
(B) add the 1.5% to the FAQ and rerun the runs.
Chose A: same reasoning as row 13. The model's answers were correct, and a
rerun would need a new Azure deployment.
Effect: rows 19 and 20 relabelled answerable, row 19 re-marked as 1, results
now 98% for phase1 and phase1b. Only row 18 is a real conflict question. Fixing
the documents and rerunning the conflict questions is planned for later.