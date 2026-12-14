# Machine learning ethics checklist

The Theme A list of machine learning ethical issues, each tied to the
generative AI case study. The booklet itself names three ethical and legal
points ([dataset curation](glossary.md#dataset-curation-), bias and fairness, transparency and AI
disclosure). The syllabus list is longer, so a question can ask about an
issue the booklet never names. This page gives you something to say for
each one.

Level marker: SL and HL.

## The nine issues

| Issue | What it means | Visionary Studios example |
|---|---|---|
| Accountability | Someone must be answerable for what the system does | If a generated image infringes copyright or harms someone, is the studio, the model vendor or the dataset provider responsible? |
| Algorithmic fairness | The system should not treat groups of people unfairly | Generated images that systematically under-represent or stereotype some groups |
| Bias | Systematic skew, often inherited from training data | A model trained on skewed data repeats the skew (see [bias mitigation](glossary.md#bias-mitigation-)) |
| Consent | People agreed to how their data or work is used | Artists and photographers whose work was scraped for training never agreed to it |
| Environmental impact | The energy and resources used to build and run the system | Many [denoising](glossary.md#denoising-appendix-only-) steps per image, multiplied by millions of images (see [diffusion cost challenge](challenge-diffusion-cost.md)) |
| Privacy | Personal information is protected | Training images that contain identifiable people or private places |
| Security | The system and its data are protected from misuse | Stolen model weights, or the model used to produce convincing fakes |
| Societal impact | Effects on jobs, culture and trust | Pressure on freelance illustrators; realistic fake images that weaken trust in real ones |
| Transparency | People can see how the system works and when it was used | Telling clients and audiences when images are AI-generated and what data trained the model |

## Link each issue to a booklet theme

| Booklet theme | Issues from the list that fit |
|---|---|
| [Dataset curation](glossary.md#dataset-curation-) | Consent, privacy, accountability (who vetted the data) |
| Bias and fairness | Bias, algorithmic fairness, societal impact |
| Transparency and AI disclosure | Transparency, accountability |
| Challenge: dataset ethics | All of the above, with the legal evidence on [dataset ethics challenge](challenge-dataset-ethics.md) |
| Challenge: diffusion cost | Environmental impact |

## Biased training data

- The guide singles this out: bias in training data is a named challenge.
- The chain to be able to state: skewed data in, skewed patterns learned,
  skewed images out, so some people are shown wrongly or not at all.
- Mitigation is not free: checking and balancing a dataset of billions of
  images needs automated tools that are themselves imperfect.
- The booklet's term for this work is
  [bias mitigation](glossary.md#bias-mitigation-). The evidence is on
  [dataset ethics challenge](challenge-dataset-ethics.md).

## Emerging technology (A4.4.2)

- Ethical guidelines need regular review, because capabilities change
  faster than rules do.
- Generative AI is one example of technology becoming part of daily life.
  Others the syllabus names are quantum computing, augmented and virtual
  reality, and widespread use of AI.
- The effects to weigh are on society, individual rights, privacy and equity.
- For the case study, link this to the legal position: courts have not
  settled whether training on scraped images is lawful, so a studio acts
  under uncertainty. The detail is on
  [dataset ethics challenge](challenge-dataset-ethics.md).

## How to use the list in a discuss or evaluate answer

1. Choose two or three issues that fit the scenario. Naming all nine
   leaves no room for evidence.
2. For each, give one concrete consequence for the studio, not just the label.
3. Back at least one with a real case or figure from a challenge page.
4. Weigh them: say which risk is most serious for this studio and why, and
   what policy reduces it (curation, disclosure, human review, an opt-out
   process).
5. End with a recommendation that follows from your weighing.

## See also

- [Ethics and training considerations](ethics-and-training.md): the booklet's
  curation, bias mitigation and [training stability](glossary.md#training-stability-)
- [Challenge: dataset ethics](challenge-dataset-ethics.md)
- [Essay evidence cheat sheet](essay-evidence-cheat-sheet.md)
- [Links](links.md): the syllabus statements this list comes from (A4.4)
- [Glossary](glossary.md)
