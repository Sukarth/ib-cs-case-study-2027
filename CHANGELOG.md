# Changelog

All notable changes to these notes. Format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Removed
- `notes/ml-fundamentals.md`, `notes/cnn-architecture.md`,
  `notes/ml-hardware.md`, `notes/model-evaluation-metrics.md`: Theme A
  theory the class has already covered and the case study booklet does not
  use. Replaced by `notes/links.md`.

### Added
- `notes/practice-questions.md` and `notes/practice-mark-scheme.md`: Part D, three
  HL Section B shaped sets (2, 2, 4, 4, 12) and five short questions,
  rewritten from the class notebook's model questions, with marking points.
- `notes/links.md`: Theme A syllabus statements mapped to the guide and the
  2027 specimen questions; checked videos and reading for the case study;
  notebook claims that were wrong or unsourced; links that were not checked.
- `notes/diffusion-models.md`: a one-dimensional picture from the class
  slides, why the denoiser predicts noise, latent diffusion sizes, and a
  caveat that diffusion models can reproduce training images.
- `notes/challenge-dataset-ethics.md`: mitigation table (latent-space
  rebalancing, augmentation, fairness penalties, bias tests, business IP
  controls) and the training-data extraction finding, each with a source.
- `notes/challenge-gan-balance.md`: one-sided label smoothing.
- `notes/ethics-and-training.md`: EU transparency rules for AI-generated
  content. `notes/conditioning-image-generation.md`: ControlNet.
- `notes/exam-format.md`: mark bands from the specimen markscheme, and a
  note that Section A still tests Theme A.
- Theme A bridge pages, covering syllabus material that short case study
  questions borrow from Theme A (now only these two remain):
  - `notes/exam-format.md`: Paper 1 and Section B structure, mark patterns,
    command terms and how much to write per mark.
  - `notes/ml-ethics-checklist.md`: the syllabus ethics list applied to the
    case study.
- `index.md`: front page listing every page in learning order (dependency
  order), plus a per-page study method.
- GitHub Pages site built from the notes: `site/build.py`, `site/template.html`,
  `site/style.css`, and `.github/workflows/pages.yml`. The build fails on a
  broken internal link or anchor, and the order of links in `index.md` sets
  the previous and next buttons.

### Changed
- `notes/exam-prep.md`: the long question section no longer says Section B
  is a single essay. It now describes the short parts plus one long
  evaluative part, and points to the exam format page.
- `README.md`: study path starts with the exam format page and points to the
  front page for learning order; topic map, revision tools table and section
  markers include the new pages.
- `CLAUDE.md`: exam format description corrected; site build and reading
  order conventions documented.
