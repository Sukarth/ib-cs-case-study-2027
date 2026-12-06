# Challenge: ethics of large training datasets

SL+HL — 6 marks (SL) / 12 marks (HL). Booklet framing: navigating the
ethical considerations of using large datasets for training generative AI
models, focusing on intellectual property and bias mitigation.

Background: [Ethics and training considerations](ethics-and-training.md).
This page is about the argument, not the definitions.

## Why this is a genuine trade-off

| Issue | What goes wrong | Real consequence |
|---|---|---|
| Intellectual property | Training data scraped from the web often includes copyrighted work without permission | Legal action from rights-holders |
| Bias | Training data reflects existing societal biases | Generated images reinforce stereotypes (e.g. gender roles in occupations) |
| Harmful content | Scale makes manual review impractical; automated filtering misses material | A dataset can become legally/ethically unusable and have to be withdrawn |

```mermaid
flowchart LR
    W["Scraped web data"] --> D["Training dataset"]
    D -->|uncurated| IP["IP risk"]
    D -->|uncurated| B["Bias risk"]
    D -->|uncurated| H["Harmful content risk"]
    IP & B & H --> C["Dataset curation + bias mitigation, needed before training"]
```

## How to structure an essay answer

| Step | SL (6 marks) | HL (12 marks) |
|---|---|---|
| Define/identify | Name the two issues the booklet flags: IP and bias | Same |
| Explain the mechanism | Briefly, how scraped data creates these risks | In depth, with a named real-world example |
| Discuss/evaluate | Optional | Expected — is curation alone enough at the scale these datasets reach, or does scale itself make perfect curation impractical? |

## Credible sources

- **[Getty Images v Stability AI: What the High Court's Decision Means](https://www.mayerbrown.com/en/insights/publications/2025/11/getty-images-v-stability-ai-what-the-high-courts-decision-means-for-rights-holders-and-ai-developers)** — Mayer Brown (Nov 2025): legal analysis of a real copyright case brought against a generative-AI image company over its training data.
- **[A Large Scale Analysis of Gender Biases in Text-to-Image Generative Models](https://arxiv.org/abs/2503.23398)** — Girrbach, Alaniz, Smith & Akata (2025): analysis of 2.2 million generated images across five major models, finding they consistently reinforce traditional gender stereotypes.
- **["Study shows AI image-generators are being trained on explicit photos of children"](https://www.pbs.org/newshour/science/study-shows-ai-image-generators-are-being-trained-on-explicit-photos-of-children)** — PBS NewsHour (Dec 2023): Stanford Internet Observatory found seriously harmful material in a major public training dataset, which was then taken offline — a stark real-world case for why dataset curation isn't optional.

## See also

- [Ethics and training considerations](ethics-and-training.md)
- [Full glossary](glossary.md)
