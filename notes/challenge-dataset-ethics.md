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
  image-text pairs ([Schuhmann et al., 2022](#src-laion5b)).
- At that scale, manual review of every item is impractical, so whatever
  risk exists in the source material — copyrighted work, biased
  representation — is inherited wholesale unless filtered.
- Automated filtering is not perfect, so some of that risk slips through
  regardless of good intent.

### Quantifying the risks

| Risk | Scale/evidence | Source |
|---|---|---|
| Intellectual property | Getty Images alleges Stability AI used **more than 12 million** of its copyrighted photos without permission | [Reuters, via Yahoo Finance (2023)](#src-reuters-getty) |
| Output can reproduce training images | Researchers extracted more than 1,000 training images, including photos of people and trademarked logos, from diffusion models, and found diffusion models less private than GANs | [Carlini et al. (2023)](#src-carlini) |
| Bias | A 2025 study built 3,217 gender-neutral prompts, generated 200 images for each of 5 prompt variations on five leading models, and kept **2,293,295 images** after filtering out ones with no person or with people of different perceived genders; it found models reinforce traditional gender roles in everyday scenarios, not just occupations | [Girrbach, Alaniz, Smith & Akata (2025)](#src-girrbach) |

### What the law says so far — not settled, not safe to assume either way

| Finding | Detail |
|---|---|
| [UK High Court, *Getty Images v Stability AI* (Nov 2025)](#src-mayerbrown) | Getty's primary copyright claim **failed** — but only because the training took place outside the UK (a territoriality technicality), so the court explicitly did **not** rule on whether training itself infringes copyright as a matter of law |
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
    IP & B --> C["Dataset curation + bias mitigation, needed before training"]
```

### Mitigation approaches, and what each one costs in return

| Approach | What it does | What it costs (reasoned from the mechanism, not reported by the source) | Source |
|---|---|---|---|
| Rebalance the latent space | Shifts the distribution of attributes in a trained GAN's latent space so outputs are more balanced, with no retraining | Someone has to decide which attributes to balance and by how much | [Tan, Shen & Zhou (2020)](#src-tan) |
| Dataset augmentation | Adds under-represented examples to the training data | More data to collect and curate, which is the original scale problem again | [Fernandez de Caleya Vazquez & Garrido-Merchan (2024)](#src-bias-taxonomy) |
| Fairness-penalizing regularizers | Adds a penalty during training when outputs are skewed | A second training goal that can trade against image quality | [Fernandez de Caleya Vazquez & Garrido-Merchan (2024)](#src-bias-taxonomy) |
| Statistical bias tests | Measures skew in generated output before release | Detects a problem but does not fix it | [Fernandez de Caleya Vazquez & Garrido-Merchan (2024)](#src-bias-taxonomy) |
| IP risk controls for a business | Clarify who owns outputs, review outputs, protect the studio's own data, use enterprise licences, vet vendors, keep an internal AI policy and update it | Staff time and slower delivery; reduces risk, does not remove it | [Saul Ewing (2025)](#src-saul) |

- The taxonomy paper groups image bias into four kinds: cultural,
  socioeconomic, biological and demographic ([same paper](#src-bias-taxonomy)).
  A useful checklist for naming what kind of bias a scenario shows.

### Business consequence for Visionary Studios

- Legal risk is real but legally unsettled — the safer business posture is
  conservative sourcing/curation, not waiting for case law to catch up.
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

- <a id="src-mayerbrown"></a>**[Getty Images v Stability AI: What the High Court's Decision Means](https://www.mayerbrown.com/en/insights/publications/2025/11/getty-images-v-stability-ai-what-the-high-courts-decision-means-for-rights-holders-and-ai-developers)** — Mayer Brown (Nov 2025): legal analysis of the UK ruling — the central copyright question remains unresolved.
- <a id="src-reuters-getty"></a>**["Getty Images lawsuit says Stability AI misused photos to train AI"](https://finance.yahoo.com/news/getty-images-lawsuit-says-stability-171912441.html)** — Reuters, via Yahoo Finance (Feb 2023): the separate US case, alleging 12+ million copyrighted images used without permission.
- <a id="src-girrbach"></a>**[A Large Scale Analysis of Gender Biases in Text-to-Image Generative Models](https://arxiv.org/abs/2503.23398)** — Girrbach, Alaniz, Smith & Akata (2025): 2,293,295 filtered generated images analysed across five leading models, finding that they reinforce traditional gender roles and stereotypes in everyday scenarios.
- <a id="src-laion5b"></a>**[LAION-5B: An open large-scale dataset for training next generation image-text models](https://arxiv.org/abs/2210.08402)** — Schuhmann et al. (2022): the dataset's own paper, confirming its 5.85-billion-pair scale — the scale that makes manual curation impractical.

- <a id="src-carlini"></a>**[Extracting Training Data from Diffusion Models](https://arxiv.org/abs/2301.13188)**: Carlini et al. (2023): more than 1,000 training examples recovered from diffusion models, including people's photos and trademarked logos; diffusion models were less private than GANs.
- <a id="src-tan"></a>**[Improving the Fairness of Deep Generative Models without Retraining](https://arxiv.org/abs/2012.04842)**: Tan, Shen & Zhou (2020): balances attributes by shifting the semantic distribution in a GAN's latent space.
- <a id="src-bias-taxonomy"></a>**[A Taxonomy of the Biases of the Images created by Generative Artificial Intelligence](https://arxiv.org/html/2407.01556v1)**: Fernandez de Caleya Vazquez & Garrido-Merchan (2024): four groups of image bias (cultural, socioeconomic, biological, demographic) and suggested mitigations (dataset augmentation, fairness-penalizing regularizers, statistical bias tests).
- <a id="src-saul"></a>**[Best Practices for Mitigating Intellectual Property Risks in Generative AI Use](https://www.saul.com/insights/alert/best-practices-mitigating-intellectual-property-risks-generative-ai-use)**: Mai Tong Yang, Saul Ewing (January 2025): law-firm checklist of business steps for IP risk.

## See also

- [Ethics and training considerations](ethics-and-training.md)
- [Full glossary](glossary.md)
