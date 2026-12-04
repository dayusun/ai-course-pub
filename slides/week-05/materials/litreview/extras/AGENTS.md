# Literature on walking after meals in type 2 diabetes (real PubMed records)

## Sources
- `literature/records.json` holds 72 real PubMed records (title, journal, year, DOI,
  publication types, abstract). It is large: read it about 12 records at a time, never
  whole.
- Search PubMed yourself through its public E-utilities API. Record the query, the date,
  the count and how PubMed translated the query.
- Never invent a paper, a DOI, an author or a number. If a claim needs a source we do not
  have, write [SOURCE?].

## Reading papers
- Before you answer anything about a paper, get its open-access full text yourself
  (Europe PMC or PubMed Central) and save it as `fulltext/<PMID>.txt`. If there is none,
  write "abstract only" next to every statement about that paper.
- Read one paper at a time, the whole file, and write `notes/<PMID>.md` before the next.
- Every fact gets a verbatim quote in double quotes and the section it came from.
- Never fill a field from memory, or from the abstract when the full text exists.
- When you finish, search `fulltext/` for every quote you wrote and list any you cannot
  find.

## References
- Check a reference against Crossref's public API: the DOI exists, the title, year and
  first author match, and the record has no retraction in its `updated-by` field. Show
  what Crossref returned.

## Files
- Do not change `literature/`, `refs/` or `word/`. Write new files in `notes/` and
  `fulltext/`.
- If something is not covered here, stop and ask.
