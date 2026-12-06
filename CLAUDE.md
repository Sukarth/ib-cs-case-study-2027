# Project instructions

This repo produces revision/summary material for the IB Computer Science
case study *"Generative AI for image creation—a diffuse vision"*
(exam code 5527-4420), used for HL/SL Paper 1 in May and November 2027.
Source PDF (copyrighted IBO material — do not add it to this repo, link only):
https://faq.computersciencewiki.org/images/uploads/d_4_comsc_css_2606_1_e.pdf

The booklet's *text*, not just the PDF file, is copyrighted: notes must
paraphrase/summarize its content in original wording, never copy its
sentences verbatim. Named terms, model names (DALL·E, DDPM, etc.) and the
booklet's own vocabulary are fine to reuse — it's the prose expression that
must not be lifted.

## Structure

- `README.org` — the repo's front page *is* the section-by-section case
  study summary (tagged SL/HL), not just an index. Keep it that way: when a
  case-study section changes, edit it here, not in a separate summary file.
- `notes/` — supporting study material that isn't the summary itself:
  `01-glossary.org`, `02-diagrams.org`, `03-exam-prep.org`.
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
- Material must be *summarizing*: prefer concise bullet lists, tables and
  diagrams over long prose paragraphs. A paragraph, if used at all to
  connect ideas, should be 1-2 short sentences; otherwise break it into a
  list.
- Any reference to another file, or a specific term/figure within one, must
  be a real org-mode link, not plain text — but **only in this exact form:
  `[[file:relative/path.org][description]]` (whole file, no heading/search
  target)**. Two things that look reasonable both silently break on
  GitHub's org renderer (verified empirically by fetching the rendered page
  and diffing against the source — plain-text extraction/visual inspection
  isn't enough to catch this):
  - `[[file:path.org::*Heading][desc]]` (a heading-search target) often
    fails to render as a link at all — sometimes it silently drops to plain
    text, and inside a table it can make the *whole table* fall back to
    raw unrendered text instead of HTML.
  - `*[[file:path][desc]]*` (bold asterisk directly touching the brackets,
    no other text inside the bold) frequently drops the link and leaves
    only bold text. Bold is fine if it wraps a *phrase containing* a link
    (`*some words [[file:path][desc]] more words*`) — only the bare
    `*[[...]]* ` case is broken.
  - Net effect: never use `::*Heading`, and never let `*`/`[[` or `]]`/`*`
    touch directly. If in doubt, link to the whole file with no bold.
  - After adding or changing links, verify on the actual GitHub-rendered
    page (`curl` the `blob/main/...` URL, check for `<a href` around the
    term), not just by reading the `.org` source.
- Every term the booklet italicizes at first mention — plus 3 appendix-only
  extras — is defined in `notes/01-glossary.org`, one heading per term (kept
  as headings, not table rows, since a per-term definition needs to be
  individually addressable even though GitHub currently only lets us link
  to the whole file).
  **Any file in this repo** that mentions a term with a glossary entry must
  link its *first* occurrence *within that file* to
  `[[file:notes/01-glossary.org][term]]` (path relative to the linking
  file; files inside `notes/` drop the `notes/` prefix). Don't link every
  repeat within the same file — only the first. When a new case-study term
  is introduced anywhere in the material, check whether it already has a
  glossary entry (or needs one) and link it.

## Audience / math level

The students know **univariate functions and their optimization**
(single-variable derivatives, finding minima/maxima of f(x)) and **vectors**,
including the **dot product**. They have **no** matrices/linear algebra
beyond that (no matrix notation/operations, no eigenvalues, no general
vector spaces of transformations). The topic is inherently mathematical, but
all explanations must stay at or below that level:

- OK: "the denoiser is trained to minimize an error", "noise is random
  values added to each pixel", vectors and dot products used directly
  (e.g. a noise vector, measuring similarity via a dot product).
- Avoid: matrix notation/operations (weight matrices, matrix multiplication),
  eigenvectors, gradients/partial derivatives over many parameters.
- Where a concept genuinely needs matrix reasoning to be precise, explain it
  qualitatively instead of introducing the formal machinery.
