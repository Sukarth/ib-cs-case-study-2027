# Changelog

All notable changes to these notes. Format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added
- Theme A bridge pages, covering syllabus material that short case study
  questions borrow from Theme A:
  - `notes/exam-format.md`: Paper 1 and Section B structure, mark patterns,
    command terms and how much to write per mark.
  - `notes/ml-fundamentals.md`: types of machine learning, perceptron and
    multi-layer networks, data preprocessing, model selection.
  - `notes/cnn-architecture.md`: CNN layer sequence and the effect of layer
    count, kernel size, stride, activation and loss function.
  - `notes/ml-hardware.md`: CPU versus GPU, hardware for machine learning,
    SaaS, PaaS and IaaS.
  - `notes/model-evaluation-metrics.md`: accuracy, precision, recall, F1,
    overfitting, underfitting, hyperparameter tuning, and how they relate to
    the booklet's five criteria.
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
