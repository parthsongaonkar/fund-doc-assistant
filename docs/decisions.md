## Baseline instructions
The baseline tells the model it answers questions about the PPS Index Fund, must not give personal advice, and should say so when it doesn't know. It has no documents. The Phase 1 run will use the same wording plus a rule to answer from the documents, so the only difference is the documents.

## Phase 1 instructions
phase1 uses the baseline wording plus a rule to answer only from the documents and name the source. phase1b adds a rule to prefer the Information Memorandum when documents disagree. Keeping them separate lets me measure what the documents alone achieve and what the precedence rule adds.