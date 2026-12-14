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

## Exam format

Paper 1 Section B is the case study: 12 marks at SL (parts of 2, 4, 6) and
24 marks at HL (parts of 2, 2, 4, 4, 12). The short parts apply syllabus
vocabulary, including Theme A material, to the scenario. The last part is a
longer evaluative question (6 marks SL, 12 marks HL) that draws on one or
more of the four "Challenges faced" bullets (see `README.md`'s "Challenges
faced" section and `notes/exam-prep.md`). Those four bullets matter more
than a typical bullet list because they are the likely source of that last
part, not just a recap. Full structure is in `notes/exam-format.md`.

## Planned: challenge essay pages

Each of the four "Challenges faced" bullets gets its own page, since each is
individually a 6/12-mark essay target — not just a one-line recap. These are
a **new, different page type** from the concept deep dives (see "Concept
deep-dive pages" below): a concept page explains *what something is*; a
challenge page explains *why it's hard and how to argue about it in an
essay*, and — new requirement — backs its claims with citations to real,
verified external sources. There's real conceptual overlap with existing
concept pages (e.g. the diffusion-cost challenge overlaps
`diffusion-models.md`); challenge pages should **link to that page for
background rather than re-explain the mechanism**, and focus on the
trade-off/argument framing instead.

**Pages to build** (filenames not yet created):

| File | Covers (booklet bullet) | Level/marks | Background page to link, not duplicate |
|---|---|---|---|
| `challenge-diffusion-cost.md` | Managing the iterative denoising process and its computational cost for photorealistic images | SL+HL, 6/12 marks | `diffusion-models.md` |
| `challenge-dataset-ethics.md` | Navigating ethical issues of large training datasets — IP and bias mitigation | SL+HL, 6/12 marks | `ethics-and-training.md` |
| `challenge-gan-balance.md` | Balancing generator vs. discriminator performance in GANs (avoiding mode collapse in practice) | HL only, 12 marks | `gan-mechanics.md` |
| `challenge-hybrid-tradeoffs.md` | Evaluating how a hybrid model could balance VAE/GAN/flow-based/diffusion strengths and weaknesses | HL only, 12 marks | `hybrid-models.md` |

**Template for each page** (title, subtitles where needed, then content as
lists/tables/diagrams — not paragraphs; this applies throughout, not just to
the sources section):

1. `# Challenge: <short title>` + a one-line, paraphrased restatement of the
   booklet's framing, with the level/marks noted (e.g. "SL+HL — 6 marks SL
   / 12 marks HL").
2. `## Why this is a genuine trade-off` — a bullet list of the underlying
   tension (not a paragraph, not a re-explanation of the mechanism — link
   to the relevant concept page for that). Use a small table if it's
   naturally a "benefit vs. cost" comparison, or a mermaid diagram if it's
   naturally a cause→effect chain.
3. `## How to structure an essay answer` — a table or ordered list mapped to
   command terms (define → explain the mechanism → discuss the trade-off →
   evaluate/conclude), with a column/row distinguishing what a 6-mark SL
   answer needs vs. a 12-mark HL answer (HL expects more breadth/depth —
   typically comparing more than one architecture, not just describing one).
4. `## Credible sources` — 2-4 real, externally verified citations backing
   the page's factual claims (format: `- **[Title](URL)** — Author/Org,
   Year: one-line note on what it supports`). **Never fabricate a citation
   or guess a URL.** Find candidates with WebSearch, confirm each is
   actually reachable with WebFetch before including it, and prefer
   foundational papers (arXiv etc.), official research-org publications, or
   established technical journalism over random blogs. These exist to (a)
   ground this revision material's claims in real sources and (b)
   optionally give students a real named example/study they could mention
   in an essay for extra credibility — not because IB requires citations in
   the exam itself (it doesn't).
5. `## See also` — the linked background concept page(s) and `glossary.md`.

**Wiring:** each page gets a 📄 marker at its specific bullet in
`README.md`'s "Challenges faced" section (not the section heading — the
four bullets are the four distinct topics here, unlike the single-topic
sections elsewhere) and, if relevant, from `notes/exam-prep.md`. Same
per-page discipline as the concept-page rollout: build one page at a time,
add its marker, commit, push, and verify the live rendered page (links,
and that each external citation URL actually resolves) before starting the
next.

**Progress:**
- [x] `challenge-diffusion-cost.md` — done, pushed. Sources: Ho/Jain/Abbeel
      2020 (DDPM paper), Song/Meng/Ermon 2020 (DDIM paper), MIT Technology
      Review 2025 (measured energy cost) — all fetched and verified live
      before citing.
- [x] `challenge-dataset-ethics.md` — done, pushed. Sources: Mayer Brown
      legal analysis of Getty Images v Stability AI (2025), Girrbach et al.
      2025 gender-bias study (arXiv), PBS NewsHour Dec 2023 (Stanford
      Internet Observatory's LAION dataset finding) — all fetched and
      verified live before citing. Note: a Nature/Scientific Reports
      article was found first but dropped because WebFetch hit a
      cookie-consent redirect loop and couldn't confirm it was actually
      readable — don't cite a source that can't be positively verified,
      swap in an equally credible alternative instead (here: the arXiv
      paper).
- [x] `challenge-gan-balance.md` — done, pushed. Sources: Goodfellow et al.
      2014 (original GAN paper), Arjovsky/Chintala/Bottou 2017 (Wasserstein
      GAN), Wiatrak/Albrecht/Nystrom 2019 (stabilization survey) — all
      fetched and verified live before citing.
- [x] `challenge-hybrid-tradeoffs.md` — done, pushed. Sources: Rombach et
      al. 2021 (Latent Diffusion/Stable Diffusion — a real VAE+diffusion
      hybrid), Larsen et al. 2015 (VAE-GAN), Yazdani et al. 2025 (survey
      comparing GAN/VAE/diffusion/hybrid approaches) — all fetched and
      verified live before citing.

All four challenge essay pages were built, linked, and verified against this
template — but see "Planned: challenge essay page depth pass" below: the
template above turned out to be too thin for a real 12-mark answer and is
being revised.

## Planned: challenge essay page depth pass

**Why:** user reviewed `challenge-diffusion-cost.md` and found it too thin
for a 12-mark HL question — a 3-4 row table plus a separate end-of-page
source list isn't enough material to actually answer a 12-mark essay from,
and the sources weren't tied to the specific claims they backed. 12 marks
needs real breadth: several distinct, evidenced points, not one table.

**What changes, for every challenge page (supersedes the original template's
steps 2 and 4 above; steps 1/3/5 are unchanged):**

- `## Why this is a genuine trade-off` expands into **several sub-sections**
  (use `###` subtitles), not one table. For each challenge, aim for
  something like: (a) the mechanism driving the problem — link to the
  concept page, don't re-explain, but *do* give the concrete numbers that
  make it real (step counts, measured costs, dataset sizes, specific
  findings); (b) named mitigation approaches that exist and what *they*
  cost/trade away; (c) how this challenge compares against at least one
  alternative architecture; (d) the business/stakeholder consequence for
  Visionary Studios specifically. Each still uses lists/tables/diagrams,
  not paragraphs — "detailed" means more rows and more sub-sections, not
  longer sentences.
- **Citations move inline, next to the specific claim they support** —
  `(Author, Year)` right in the table cell or bullet — in addition to the
  `## Credible sources` list at the end, which stays as the full
  bibliography. A source dumped at the bottom with no link to which claim
  it backs doesn't actually demonstrate the claim is grounded.
- `## How to structure an essay answer` gets a rough mark allocation per
  step (e.g. "define: ~2 marks, explain mechanism: ~4 marks, discuss
  trade-off with evidence: ~4 marks, evaluate/recommend: ~2 marks" scaled
  for 12 vs 6), not just a one-line description of what's expected — a
  student needs to know *how much* to write per step, not just *what kind*
  of thing to write.
- More source research per page is expected — 3 sources total was fine when
  they were just a reading list; now that specific numbers/findings get
  cited inline, a page may end up citing 4-6 sources, or the same source
  cited at more than one point. Same sourcing discipline as before: find
  with WebSearch, confirm reachable with WebFetch, never fabricate or guess
  a figure/URL.

**Research leads already identified for `challenge-diffusion-cost.md`**
(re-verify before using, none of these are confirmed yet):
- Original DDPM step count (~1000) vs. DDIM's reduced count (~20-50) vs.
  near-single-step distillation approaches (e.g. progressive distillation,
  consistency models, or a modern turbo/distilled model's technical report)
  — gives a concrete "here's how much the problem has actually been
  reduced, and by what method" narrative.
- A cloud/commercial inference cost-per-image figure (e.g. published API
  pricing or an infra cost report), to make the business angle concrete
  rather than asserted.
- The already-verified MIT Technology Review energy figures — keep, but
  attach them to the specific point they support instead of listing them
  separately.

**Other three pages:** not yet individually reviewed, but they were built to
the same original (now-superseded) template, so assume they need the same
depth pass unless a review says otherwise. Re-check each against the new
structure above rather than assuming a lighter touch is fine.

**Order:** `challenge-diffusion-cost.md` first (the one actually reviewed),
then `challenge-dataset-ethics.md`, `challenge-gan-balance.md`,
`challenge-hybrid-tradeoffs.md` in that order (same order they were
originally built, for continuity). Same per-page discipline as every other
rollout in this repo: one page at a time, update `README.md` if a new
source/point changes what's linked, commit, push, verify the live rendered
page (tables, inline citation links, and that nothing silently broke),
before starting the next page.

**Progress:**
- [x] `challenge-diffusion-cost.md` — revised, pushed. Added: concrete DDPM
      step count (T=1000), measured energy cost, official Stability AI
      per-image pricing (full vs. distilled, showing a real price gap),
      DDIM's 10–50× speedup figure, and Consistency Models (2023) as a
      single-step approach — each tied inline to its source, plus a
      mark-allocated essay scaffold. New sources: Consistency Models paper,
      Stability AI's official pricing page (noted as subject to change —
      re-verify before relying on it later). Cross-linked with
      `challenge-gan-balance.md` both ways.
- [x] `challenge-dataset-ethics.md` — revised, pushed. Added: LAION-5B's
      exact scale (5.85 billion pairs), Getty's US case alleging 12M+
      images (separate from the UK case already cited), the Stanford
      Internet Observatory's exact CSAM-link counts (3,226 suspected /
      1,008 validated), the Girrbach study's exact sample size (2,293,295
      images), and specific detail on what the UK court actually decided
      (narrow territoriality ruling, model weights ruled not "copies" —
      the underlying question remains unresolved, not safe either way).
      New sources: Reuters/Yahoo Finance (US case), the LAION-5B paper
      itself. README.md's marker was already correct — no change needed.
      **Later pruned** (2026-12-06): the booklet's own framing names only
      IP and bias mitigation as the focus, so the harmful/illegal-content
      material (Stanford Internet Observatory's CSAM finding, the PBS
      citation) was removed as off-focus for this specific challenge page
      — it was a real and well-sourced finding, just not one of the two
      named focus areas here. The LAION-5B scale citation was kept (it
      still supports "manual review is impractical at this scale" for IP
      and bias), just reframed away from the harmful-content angle. If a
      future page specifically needs a dataset-curation/harmful-content
      angle, `ethics-and-training.md` (which covers dataset curation as
      its own topic) is the more fitting home, not this challenge page.
- [x] `challenge-gan-balance.md` — revised, pushed. Added: two named,
      mechanism-explained stabilization techniques (spectral normalization,
      TTUR) alongside the existing Wasserstein loss entry, the FID metric
      as a quantitative way to detect mode collapse, and a direct GAN vs.
      diffusion-model comparison table. New sources: Miyato et al. 2018
      (spectral normalization), Heusel et al. 2017 (TTUR + FID) — all
      fetched and verified live before citing. README.md's marker was
      already correct — no change needed.
- [x] `challenge-hybrid-tradeoffs.md` — revised, pushed. Added: the exact,
      paper-quoted speedup/quality figures for latent diffusion (≥2.7×
      faster, ≥1.6× better FID vs. pixel-space diffusion) and a named
      mechanism table for both cited hybrids (VAE+diffusion, VAE+GAN).
      Note: an initial secondary-source-only version of the 2.7×/1.6×
      figures wasn't used until the exact sentence was located and quoted
      from the paper's own full text (`arxiv.org/html/2112.10752`) — the
      abstract alone didn't contain it, so secondary consensus alone
      wasn't treated as sufficient, matching how the Nature citation was
      dropped earlier rather than accepted on secondary confirmation only.
      Cross-linked with `challenge-diffusion-cost.md` both ways. README's
      marker was already correct — no change needed.

Depth pass complete for all four challenge pages.

**Convention added (2026-12-06): inline citations link to their source-list
entry.** On challenge pages, every inline `(Author, Year)` mention in the
text (not just the bibliography) is a link to that source's entry in
`## Credible sources`, so a reader can jump straight from a claim to the
exact reference backing it. Mechanism, verified working on GitHub before
rolling out to all four pages:
- Give each `## Credible sources` bullet a manually-chosen HTML anchor id,
  placed right at the start of the bullet: `- <a id="src-ddpm"></a>**[Title](url)** — ...`
- Link every inline mention to it: `([Ho, Jain & Abbeel, 2020](#src-ddpm))`.
- **Use a self-chosen id, don't rely on GitHub's auto-generated heading
  slug** — that mechanism is for `#`/`##`/`###` headings only (see the
  heading-anchor rule above); these bibliography bullets aren't headings,
  and author-name text full of commas/ampersands/parens is exactly the
  kind of input that made heading-slug guessing unreliable elsewhere in
  this repo. A manual id sidesteps that entirely.
- Not every source needs an inline link — some are general background
  reading only cited in the bibliography itself (e.g. a broad survey paper
  used as further reading, not tied to one specific claim). Only link where
  a real inline mention already exists or naturally belongs.
- Verify with `grep -oc '<a id="..."></a>'` and `grep -oc 'href="#..."'`
  against the live rendered page, same as any other link in this repo —
  don't assume a new mechanism works without checking.

## Structure

- `README.md` — the repo's front page *is* the section-by-section case
  study summary (tagged SL/HL), not just an index. Keep it that way: when a
  case-study section changes, edit it here, not in a separate summary file.
  The summary is bracketed by a navigation layer, added at the user's
  request (2026-12-09): "Start here" (legend + study path) and "Mind map"
  (a mermaid `flowchart TB` tree — top-down so the seven topics sit side
  by side; `LR` rendered ~1,900px tall — HL nodes styled orange —
  deliberately *not* mermaid's `mindmap` type: GitHub showed "Unable to
  render rich display" for it, while flowcharts render reliably) sit
  *above* the summary; "Topic map" (table: summary section → level →
  concept pages → challenge page → figures) and "Revision and exam tools"
  (table of the glossary/diagrams/exam-prep/practice pages) sit *below*
  it, after "Challenges faced" (moved there 2026-12-10 — reference tables
  belong after the content they index, not before it). When a page is
  added, renamed or removed in `notes/`, update the relevant nav table
  (and the mind map if it adds a topic) in the same commit.
- `notes/` — supporting study material that isn't the summary itself:
  `glossary.md`, `diagrams.md`, `exam-prep.md`, plus topic-named
  one-page deep dives on individual concepts (e.g. `segmentation-maps.md`)
  added as requested — these go beyond the glossary's one-line definition
  with a fuller explanation, still kept to about one page. No numbering
  prefixes on any file in this directory (removed 2026-12-06): a fixed
  trio plus an open-ended, order-less set of deep dives doesn't benefit
  from sequence numbers — name files by what they contain.
- `.agent-shell/transcripts/` — Claude Code session transcripts, written
  locally by the agent shell tool. **No longer version-controlled
  (reversed 2026-12-06 → 2026-12-07):** this repo briefly committed these
  to git for cross-machine history, but that was reverted at the user's
  request — `.agent-shell/` is now listed in the tracked `.gitignore`, and
  the transcript files already committed were untracked (`git rm
  --cached`) rather than deleted, so they still exist locally. Don't
  re-add transcripts to git or remove the `.gitignore` entry without the
  user asking again; this was a deliberate reversal, not an oversight.
  (History note: along the way, a separate, machine-local
  `.git/info/exclude` rule was also found silently blocking new
  transcripts from `git status` entirely — that's moot now that
  `.agent-shell/` is gitignored outright, but if a stray exclude rule like
  that turns up again elsewhere, it's worth clearing since it masks files
  from `git status` without any visible trace in the repo's tracked
  history.)

## Front page and site

- `index.md` is the front page of the GitHub Pages site. Its links are the
  reading order, in dependency order (CNN before diffusion, the models before
  the hybrids that combine them, evaluation and ethics after the models).
  When a page is added, put its link in the right place in `index.md`, not
  at the end.
- `site/build.py` converts every `.md` file (except `CLAUDE.md` and
  `CHANGELOG.md`) to HTML, rewrites relative `.md` links, and fails on any
  broken link or anchor. Run `python3 site/build.py` (needs
  `site/requirements.txt`) before pushing a change that touches links.
- Heading ids on the site follow GitHub's slug rules, so a link that works
  on GitHub works on the site. Mermaid diagrams render on both.
- The Theme A pages (`exam-format.md`, `ml-ethics-checklist.md`,
  `links.md`) paraphrase the IB guide's learning statements and the specimen
  paper style. Never copy sentences from IB documents. Theme A theory pages
  (ML types, CNN layers, hardware, metrics) were removed on 2026-12-14 because
  the class has already covered the syllabus; `links.md` maps each statement
  to the guide instead. Don't re-add them. `links.md` lists only URLs that
  were opened and checked; keep that rule and mark unchecked ones.
- Detailed change notes go in `CHANGELOG.md`; commit messages stay short.

## Conventions

- **All notes are written in Markdown (`.md`), not org-mode.** This repo
  used org-mode earlier, but GitHub's org renderer turned out to be an
  unreliable, loosely-maintained legacy implementation — it silently
  dropped links and once made an entire table fall back to raw unrendered
  text, verified by fetching the actual rendered page. Markdown's GitHub
  renderer is the actively-maintained, first-class path, so everything was
  converted (2026-12-06). Use `#`/`##`/`###` headings, fenced ` ```lang `
  code blocks, pipe tables, and `[description](path)` links.
- **Bold means exactly one thing: a linked glossary/figure term.** Don't use
  bold (or italics) for general "important phrase" emphasis, section labels,
  or skimmability — that crept in while writing and was stripped out
  (2026-12-06) because it's arbitrary, not tied to anything in the booklet,
  and visually indistinguishable from an actual glossary link. If a phrase
  isn't a linked term, leave it as plain text. The three `_(appendix only)_`
  italic markers in `notes/glossary.md` are a deliberate exception (they
  mark a real distinction, not emphasis) — don't remove those.
- Keep SL vs. HL scope markers accurate throughout: GANs and hybrid models
  (VAEs, flow-based models) are HL only; everything else is SL + HL.
- Commit messages in this repo should not include Claude co-authorship
  trailers.
- Material must be *summarizing*: prefer concise bullet lists, tables and
  diagrams over long prose paragraphs. A paragraph, if used at all to
  connect ideas, should be 1-2 short sentences; otherwise break it into a
  list.
- Any reference to another file, or a specific term/figure within one, must
  be a real Markdown link, not plain text, and must point at the **exact
  heading**, not just the file: `[description](relative/path.md#heading-slug)`.
  GitHub does compute heading anchors reliably (unlike org's `::*Heading`,
  which is why this repo left org-mode), but **never hand-compute the
  slug** — the naive "lowercase, spaces→hyphens" guess is wrong as soon as
  punctuation is involved (e.g. an em dash collapses to a *double* hyphen:
  "Figure 1 — X" → `figure-1--x`, not `figure-1-x`). Instead fetch the
  actual rendered page and read off the ground truth: GitHub embeds a JSON
  array of every heading on the page as
  `{"level":N,"text":"...","anchor":"...","htmlText":"..."}` — e.g.
  `curl -sL https://github.com/<org>/<repo>/blob/main/<path>.md -o /tmp/x.html`
  then `grep -oE '\{"level":[0-9]+,"text":"[^"]*","anchor":"[^"]*","htmlText":"[^"]*"\}' /tmp/x.html`
  (the raw response is `\u`-escaped; decode with
  `data.encode().decode('unicode_escape')` first if grepping for non-ASCII
  text). Use the `anchor` field verbatim as the `#fragment`.
  **Editing a heading's text changes its slug** — e.g. appending a 📄
  marker to a heading (as in `notes/glossary.md`) adds a trailing stray
  character to the rendered heading text, which shifts the anchor (a
  heading that was `#foo` becomes `#foo-`). This silently breaks every
  existing link elsewhere in the repo that still points at the old
  anchor — caught once already (2026-12-14) when adding 📄 markers to all
  glossary headings broke every cross-file link to them at once. After
  editing *any* heading's text, re-fetch the page and grep every file in
  the repo for the old anchor fragment, not just the file you edited.
- Every term the booklet italicizes at first mention — plus 3 appendix-only
  extras — is defined in `notes/glossary.md`, one heading per term.
  **Any file in this repo** that mentions a term with a glossary entry must
  link its *first* occurrence *within that file* to that term's heading,
  e.g. `[mode collapse](notes/glossary.md#mode-collapse-)` (path relative
  to the linking file; files inside `notes/` drop the `notes/` prefix).
  Don't link every repeat within the same file — only the first. When a new
  case-study term is introduced anywhere in the material, check whether it
  already has a glossary entry (or needs one), add it if not, then look up
  its real anchor (via the method above) before linking — don't guess it.
- A term that has its own one-page deep dive (see Structure above) gets a
  small 📄 link, e.g.
  `[segmentation maps](notes/glossary.md#segmentation-map-) [📄](notes/segmentation-maps.md)`
  — the glossary link stays the primary one; 📄 is a secondary "read more"
  pointer. **Place it at the most logical spot, not necessarily the literal
  first mention**: if `README.md` has a section heading dedicated to that
  topic (e.g. `## Diffusion models (SL + HL)`), put the marker on that
  heading — `## Diffusion models (SL + HL) [📄](notes/diffusion-models.md)` —
  even if the term was mentioned in passing earlier (e.g. the intro
  paragraph). A reader looking for "more on this" checks the section that's
  *about* the topic, not a one-line teaser mention higher up; a marker only
  on the teaser was a real mistake made and corrected in this repo
  (2026-12-06). Only fall back to "first mention in running text" when
  there's no dedicated section/heading for the topic at all. When a page
  covers several glossary terms together (e.g. `diffusion-models.md` covers
  Diffusion model, DDPM, Denoising and Noise injection), add only **one** 📄
  marker *per section* — don't repeat it after every covered sub-term within
  the same section. But if the page's covered terms are themselves split
  across multiple distinct `README.md` sections (e.g.
  `ethics-and-training.md` covers Training stability, discussed under
  "## Evaluating generative AI models", *and* Dataset curation/Bias
  mitigation, discussed under "## Ethical and legal considerations"), put a
  marker in each relevant section heading — one page, multiple legitimate
  entry points. Contextual 📄 markers in the summary are still required
  even though the README's navigation layer (see Structure) also lists
  every page — the map is for orientation, the inline markers are for
  "more on this" while reading. (The old flat "Further study material"
  link list removed on 2026-12-06 stays gone; the 2026-12-09 nav layer
  replaced it with a structured, per-topic map.) If a new file has no
  natural section to attach a marker to, find the closest relevant spot in
  the running text, and add it to the nav layer too.

## Concept deep-dive pages

All seven planned deep dives exist: `segmentation-maps.md`,
`diffusion-models.md`, `conditioning-image-generation.md`,
`ethics-and-training.md`, `convolutional-neural-networks.md`,
`latent-space.md`, `gan-mechanics.md`, `hybrid-models.md`. Template for any
future one (reuse it, don't invent a new shape): `# Title` + glossary-entry
link → `## What it looks like` → `## Example` (an original illustrative SVG
under `notes/images/`, rendered with `rsvg-convert` and visually checked
before committing — skip the image for process/ethics pages where a table
says more than a forced illustration would) → `## How it's used` →
`## Why it matters for Visionary Studios` → `## See also`.

Group new pages by *mechanism*, not 1:1 with glossary headings — a solo page
per heading produces several two-sentence pages (e.g. a lone
"D-dimensional noise vector" page isn't worth a click; it folds into
`gan-mechanics.md` instead). Cross-link sibling pages both ways (e.g.
`segmentation-maps.md` ↔ `conditioning-image-generation.md`) rather than
duplicating an explanation across two files.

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
