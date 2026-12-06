# Project instructions

This repo produces revision/summary material for the IB Computer Science
case study *"Generative AI for image creation—a diffuse vision"*
(exam code 5527-4420), used for HL/SL Paper 1 in May and November 2027.
Source PDF: https://faq.computersciencewiki.org/images/uploads/d_4_comsc_css_2606_1_e.pdf

## Structure

- `source/` — the official case study PDF, unmodified.
- `notes/` — derived study material: summary, glossary, diagrams, exam prep.
- `.agent-shell/transcripts/` — full history of Claude Code sessions run in
  this repo, kept under version control so it's available across machines.

## Conventions

- **All notes must be written in Emacs org-mode (`.org`), never Markdown.**
  Use `*`/`**`/`***` headings, `#+BEGIN_SRC` blocks, org tables, and
  `[[link][desc]]` links.
- Keep SL vs. HL scope markers accurate throughout: GANs and hybrid models
  (VAEs, flow-based models) are HL only; everything else is SL + HL.
- Commit messages in this repo should not include Claude co-authorship
  trailers.
