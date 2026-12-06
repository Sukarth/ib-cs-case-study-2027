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

- `README.md` — the repo's front page *is* the section-by-section case
  study summary (tagged SL/HL), not just an index. Keep it that way: when a
  case-study section changes, edit it here, not in a separate summary file.
- `notes/` — supporting study material that isn't the summary itself:
  `glossary.md`, `diagrams.md`, `exam-prep.md`, plus topic-named
  one-page deep dives on individual concepts (e.g. `segmentation-maps.md`)
  added as requested — these go beyond the glossary's one-line definition
  with a fuller explanation, still kept to about one page. No numbering
  prefixes on any file in this directory (removed 2026-12-06): a fixed
  trio plus an open-ended, order-less set of deep dives doesn't benefit
  from sequence numbers — name files by what they contain.
- `.agent-shell/transcripts/` — full history of Claude Code sessions run in
  this repo, kept under version control so it's available across machines.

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
- Every term the booklet italicizes at first mention — plus 3 appendix-only
  extras — is defined in `notes/glossary.md`, one heading per term.
  **Any file in this repo** that mentions a term with a glossary entry must
  link its *first* occurrence *within that file* to that term's heading,
  e.g. `[mode collapse](notes/glossary.md#mode-collapse)` (path relative
  to the linking file; files inside `notes/` drop the `notes/` prefix).
  Don't link every repeat within the same file — only the first. When a new
  case-study term is introduced anywhere in the material, check whether it
  already has a glossary entry (or needs one), add it if not, then look up
  its real anchor (via the method above) before linking — don't guess it.
- A term that has its own one-page deep dive (see Structure above) gets a
  small 📄 link, e.g.
  `[segmentation maps](notes/glossary.md#segmentation-map) [📄](notes/segmentation-maps.md)`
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
  entry points.
  Also add the new deep-dive file to the "Further study material" list in
  `README.md`.

## Planned: concept deep-dive pages

`notes/segmentation-maps.md` is the template for one-page concept deep dives.
Structure: `# Title` + glossary-entry link → `## What it looks like` →
`## Example` (an original illustrative SVG under `notes/images/`, rendered
with `rsvg-convert` and visually checked before committing — skip the image
for process/ethics pages where a table says more than a forced illustration
would) → `## How it's used` → `## Why it matters for Visionary Studios` →
`## See also`. Pages are grouped by *mechanism*, not 1:1 with glossary
headings — a solo page per heading produces several two-sentence pages (e.g.
a lone "D-dimensional noise vector" page isn't worth a click).

Planned pages, in build order (4 batches; after each batch, add the 📄
first-mention links and the "Further study material" entries in `README.md`,
then push and verify the live rendered page before starting the next batch):

| Batch | File | Covers | Level | Image? |
|---|---|---|---|---|
| 1 | `diffusion-models.md` | Diffusion model, DDPM, Denoising, Noise injection | SL+HL | Yes — toy image noised then denoised across ~6 frames |
| 2 | `conditioning-image-generation.md` | Image generation (Conditional/Unconditional), Text-to-image generation, Image-to-image translation, Embedding-based approach, Character consistency | SL+HL | No — table + mermaid branch diagram; cross-link with `segmentation-maps.md` as its concrete worked example |
| 3 | `ethics-and-training.md` | Bias mitigation, Dataset curation, Training stability | SL+HL | No — table only, each term too thin alone for an image to earn its keep |
| 3 | `convolutional-neural-networks.md` | Convolutional neural network (CNN) | SL+HL | Yes — pixel grid with a filter window sliding across it, qualitative only (no kernel/matrix math) |
| 4 | `latent-space.md` | Latent space | HL only | Yes — toy 2D scatter of face icons clustered by two informal traits, vector-only math |
| 4 | `gan-mechanics.md` | GAN, Generator, Discriminator, Adversarial dynamic, Mode collapse, D-dimensional noise vector | HL only | Yes — "diverse" vs. "repetitive/collapsed" toy-shape outputs panel for mode collapse; link the existing GAN-loop mermaid in `diagrams.md` rather than redrawing it |
| 4 | `hybrid-models.md` | Hybrid model, Flow-based model, Variational autoencoder (VAE) | HL only | No new image — comparison table; link `latent-space.md`'s image rather than redraw |

Batch 4's order matters: `latent-space.md` first, since `gan-mechanics.md`
and `hybrid-models.md` both link to it. Not given a page: D-dimensional
noise vector (folds into `gan-mechanics.md`), Denoising/DDPM (folds into
`diffusion-models.md` — same mechanism as the diffusion loop, not a separate
page repeating the same arrows).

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
