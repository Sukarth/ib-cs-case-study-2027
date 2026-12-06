# Challenge: ethics of large training datasets

SL+HL — 6 marks (SL) / 12 marks (HL). Booklet framing: navigating the
ethical considerations of using large datasets for training generative AI
models, focusing on intellectual property and bias mitigation.

Background: [Ethics and training considerations](ethics-and-training.md).
This page is about the argument, not the definitions.

## Why this is a genuine trade-off

### The mechanism: how scraping the public web creates risk

- Large generative models are trained on datasets built by scraping the
  open web at enormous scale — e.g. LAION-5B contains **5.85 billion**
  image-text pairs (Schuhmann et al., 2022).
- At that scale, manual review of every item is impractical, so whatever
  risk exists in the source material (copyrighted work, biased
  representation, illegal content) is inherited wholesale unless filtered.
- Automated filtering is not perfect, so some of that risk slips through
  regardless of good intent.

### Quantifying the risks

| Risk | Scale/evidence | Source |
|---|---|---|
| Intellectual property | Getty Images alleges Stability AI used **more than 12 million** of its copyrighted photos without permission | Reuters, via Yahoo Finance (2023) |
| Harmful/illegal content | Stanford Internet Observatory found **3,226** suspected links to child sexual abuse material in LAION-5B, **1,008** externally validated; the dataset was taken offline as a result | PBS NewsHour (2023), reporting the Stanford Internet Observatory's findings |
| Bias | A 2025 study generated and analysed **2,293,295 images** (3,217 prompts × 200 variations, across 5 major models) and found systematic gender stereotyping beyond just occupations | Girrbach, Alaniz, Smith & Akata (2025) |

### What the law says so far — not settled, not safe to assume either way

| Finding | Detail |
|---|---|
| UK High Court, *Getty Images v Stability AI* (Nov 2025) | Getty's primary copyright claim **failed** — but only because the training took place outside the UK (a territoriality technicality), so the court explicitly did **not** rule on whether training itself infringes copyright as a matter of law |
| Same case | The court found AI model weights are **not "copies"** under copyright law — described as "statistically trained parameters", not stored visual data |
| Same case | Getty's trademark claim **partially succeeded**, over watermark reproduction in outputs from earlier model versions |

The practical takeaway: this remains a live legal question, not a resolved
one. A business cannot safely assume either "training on scraped data is
fine" or "training on scraped data is illegal" — the Getty case only
answered a narrow procedural question, not the underlying one.

```mermaid
flowchart LR
    W["Scraped web data\n(e.g. 5.85B pairs in LAION-5B)"] --> D["Training dataset"]
    D -->|uncurated| IP["IP risk\n(12M+ images alleged in Getty v Stability AI)"]
    D -->|uncurated| B["Bias risk\n(2.3M images studied, Girrbach et al. 2025)"]
    D -->|uncurated| H["Harmful content risk\n(LAION-5B taken offline, 2023)"]
    IP & B & H --> C["Dataset curation + bias mitigation, needed before training"]
```

### Business consequence for Visionary Studios

- Legal risk is real but legally unsettled — the safer business posture is
  conservative sourcing/curation, not waiting for case law to catch up.
- Harmful-content risk isn't just reputational: it can force an entire
  dataset (and anything trained on it) to be withdrawn, as happened to
  LAION-5B.
- Bias risk shows up directly in client-facing output — a real risk for an
  advertising/concept-art studio whose work represents real demographics.

## How to structure an essay answer

| Step | SL (6 marks) | HL (12 marks) |
|---|---|---|
| Define/identify (~1 SL / ~2 HL) | Name the two issues the booklet flags: IP and bias | Same |
| Explain the mechanism (~2 SL / ~4 HL) | Briefly, how scraped data creates these risks | In depth, with a named real-world example and a concrete figure (e.g. dataset scale, or the number of images/instances involved) |
| Discuss/evaluate (~2 SL / ~4 HL, optional at SL) | Optional | Expected — is curation alone enough at this scale, and is the legal position actually settled (it isn't)? |
| Recommend (~1 SL / ~2 HL) | Brief comment is enough | A reasoned recommendation for Visionary Studios given the law is unsettled |

## Credible sources

- **[Getty Images v Stability AI: What the High Court's Decision Means](https://www.mayerbrown.com/en/insights/publications/2025/11/getty-images-v-stability-ai-what-the-high-courts-decision-means-for-rights-holders-and-ai-developers)** — Mayer Brown (Nov 2025): legal analysis of the UK ruling — the central copyright question remains unresolved.
- **["Getty Images lawsuit says Stability AI misused photos to train AI"](https://finance.yahoo.com/news/getty-images-lawsuit-says-stability-171912441.html)** — Reuters, via Yahoo Finance (Feb 2023): the separate US case, alleging 12+ million copyrighted images used without permission.
- **[A Large Scale Analysis of Gender Biases in Text-to-Image Generative Models](https://arxiv.org/abs/2503.23398)** — Girrbach, Alaniz, Smith & Akata (2025): 2,293,295 generated images analysed across five major models, finding systematic gender stereotyping.
- **["Study shows AI image-generators are being trained on explicit photos of children"](https://www.pbs.org/newshour/science/study-shows-ai-image-generators-are-being-trained-on-explicit-photos-of-children)** — PBS NewsHour (Dec 2023): Stanford Internet Observatory found 3,226 suspected (1,008 validated) links to serious illegal material in LAION-5B, which was taken offline.
- **[LAION-5B: An open large-scale dataset for training next generation image-text models](https://arxiv.org/abs/2210.08402)** — Schuhmann et al. (2022): the dataset's own paper, confirming its 5.85-billion-pair scale.

## See also

- [Ethics and training considerations](ethics-and-training.md)
- [Full glossary](glossary.md)
