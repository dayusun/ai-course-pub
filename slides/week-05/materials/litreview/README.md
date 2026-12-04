# The literature on walking after meals: the running project of Week 5

One question: in adults with type 2 diabetes, does walking after meals lower post-meal
glucose? The 72 PubMed records are real. There are no prepared tools: the agent searches
PubMed, downloads full texts and checks references itself, through the public APIs.

- `literature/`: the course's PubMed query (`query.txt`), its 72 records (`records.json`),
  and five open-access trials to read in full (`core-pmids.txt`).
- `refs/`: a paragraph a colleague sent (`introduction.md`) and its eight references
  (`refs.bib`).
- `word/manuscript.docx`: a manuscript with three reviewer comments, to look inside.
- `extras/`: `AGENTS.md` (rules for the agent) and `opencode.json` (permissions).

## Set up

    cd ~/week-05/litreview
    cp extras/AGENTS.md extras/opencode.json .
    mkdir -p notes fulltext
    git init && git add -A && git commit -m "start"
    opencode

## The steps (prompts on the hands-on slides)

1. Part 2, "Drafting and running a query": the agent writes a PubMed query, runs it through
   E-utilities, and compares it with `literature/query.txt`.
2. Part 3, "Reading five trials in full": the agent downloads the five full texts and
   extracts with a quote for every field; a new session checks every quote.
3. Part 4, "Checking the references": the agent checks `refs/refs.bib` against Crossref;
   then you read the papers against the sentences in `refs/introduction.md`.
4. Part 5, "Searching the records": which records used continuous glucose monitoring, and
   what did the agent search for?
5. Part 7 (to look at, no task): `unzip -l word/manuscript.docx`.
