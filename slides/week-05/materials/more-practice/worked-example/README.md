# Week 5 worked examples: raw material

All data are synthetic (Week 4's walking trial).

**Results → paragraph (Part 3)** (21 October 2026). OpenCode 1.19.3 in the course hub
image with the course's default model, `nrp/qwen3-small` (Qwen3.8-27B on NRP), run with
`opencode run --auto` in a throwaway container holding only `results-table.md` and
`AGENTS.md`. Three runs of the same prompt (`runs/*/prompt-writer.txt`).
`verify_numbers.py` was run by us afterward on `draft/results.md` + `draft/conclusion.md`
(`runs/*/verifier-numbers.txt`).

**Revising a manuscript, the Markdown route (Part 4)** (`word-route/`). `make_manuscript.py` builds a small
manuscript `.docx` with two reviewer comments (python-docx 1.2);
`pandoc manuscript.docx --track-changes=all -t markdown -o manuscript.md` (pandoc 3.1.3)
gives `manuscript.md`. `check_response.py` is the verifier for a revision: every comment
has a row in `response.md`, and no number from the original is missing from `revised.md`.
