# Fund Document Assistant

## Problem
Investors and relationship managers regularly ask the same questions about a fund: what the fees are, how redemptions work, what the main risks are, and how the strategy operates. The answers are in long offer documents, so staff spend time searching for them and replies can be slow or inconsistent between people. This project builds an assistant that answers those questions quickly and consistently from the fund's own documents.

## What the assistant does
- Answers factual questions about the fund using only the fund's documents
- Shows which document and section each answer came from, so it can be checked
- Says "I can't find that in the documents" when the answer isn't there, instead of guessing

## What it will not do
- Give personal investment advice or tell anyone whether they should invest
- Use information from outside the fund documents or make up figures

## How I will measure success
I will write 30 test questions with known answers (answerable questions, questions the documents don't cover, advice-seeking questions and attempts to trick the assistant). I will score the model once without the documents and once with them, and compare the two results.

## Data
The fund and all its documents are fictional and created for this project.
No real investor or company data is used.