# Exam prep

## How the case study is used

- Paper 1 (both SL and HL) draws its scenario-based questions from this
  booklet — you're allowed to bring an unmarked copy into the exam.
- Questions apply general CS syllabus concepts (networks, databases,
  object-oriented thinking, abstraction, etc.) _to this scenario_, plus
  direct recall of the terms/processes the booklet itself defines.
- SL questions stay out of
  [GANs](glossary.md#generative-adversarial-network-gan-) and
  [hybrid models](glossary.md#hybrid-model-) entirely (booklet
  says so explicitly). HL can be asked about anything in the booklet.

## Command-term patterns to expect

For the full list of command terms with the depth the IB attaches to each,
and how much to write per mark, see [exam-format.md](exam-format.md).

- Define/Identify — e.g. "Define _[mode collapse](glossary.md#mode-collapse-)_."
  → pull the definition straight from [glossary.md](glossary.md).
- Describe/Outline — e.g. "Describe the iterative process used by
  [diffusion models](glossary.md#diffusion-model-) to generate an
  image." → walk [noise injection](glossary.md#noise-injection-)
  → repeated [denoising](glossary.md#denoising-appendix-only-) → coherent
  output, referencing the [CNN](glossary.md#convolutional-neural-network-cnn-) denoiser.
- Explain — e.g. "Explain why GAN training can be unstable." → the
  [adversarial dynamic](glossary.md#adversarial-dynamic-) + mode
  collapse causal chain.
- Compare/Distinguish — e.g. "Distinguish between
  [conditional](glossary.md#conditional-) and
  [unconditional](glossary.md#unconditional-) image generation." →
  use [the diagram in diagrams.md](diagrams.md#conditional-vs-unconditional-generation-quick-reference).
- Discuss/Evaluate — e.g. "Discuss the ethical implications of Visionary
  Studios using a large, scraped training dataset." →
  [dataset curation](glossary.md#dataset-curation-) + bias +
  transparency, each with a consequence, not just a list.
- Suggest/Recommend — e.g. "Visionary Studios needs consistent recurring
  characters across a campaign — suggest which model/technique is most
  appropriate and justify it." →
  [character consistency](glossary.md#character-consistency-) →
  [embedding-based approaches](glossary.md#embedding-based-approach-appendix-only-);
  possibly a hybrid model for extra control.

## Long evaluative question (6 marks SL / 12 marks HL)

Section B is not one essay. It is a run of short parts (SL 2, 4; HL 2, 2,
4, 4) that ends in one longer evaluative part worth 6 marks at SL and 12
at HL. See [exam-format.md](exam-format.md) for the full structure.

The challenges bullets in the booklet are the likely source of that last
part. Each has its own page with an essay scaffold, mark allocation and
sources:

| Challenge | Level | Page |
|---|---|---|
| Diffusion cost (iterative denoising vs. compute) | SL + HL | [challenge-diffusion-cost.md](challenge-diffusion-cost.md) |
| Dataset ethics (IP and bias) | SL + HL | [challenge-dataset-ethics.md](challenge-dataset-ethics.md) |
| GAN balance (generator vs. discriminator) | HL only | [challenge-gan-balance.md](challenge-gan-balance.md) |
| Hybrid trade-offs (combining model strengths) | HL only | [challenge-hybrid-tradeoffs.md](challenge-hybrid-tradeoffs.md) |

- Shape that scores: define → mechanism → trade-off with a concrete
  named example or figure → a justified recommendation for Visionary
  Studios.
- HL answers need breadth: compare at least two architectures, don't just
  describe one.
- A named, real example (a paper, a case, a measured figure) is optional
  but makes an argument more convincing; each challenge page lists some.
- End with a decision, not a summary — "so Visionary Studios should…
  because…".

## Practice and revision aids

| File | Use it for |
|---|---|
| [essay-evidence-cheat-sheet.md](essay-evidence-cheat-sheet.md) | Every figure and named study from the four challenge pages, with what each proves |
| [worked-essay-answers.md](worked-essay-answers.md) | One model 6-mark or 12-mark answer per challenge, split by mark allocation |
| [practice-questions.md](practice-questions.md) | Short and essay questions to attempt cold |
| [practice-mark-scheme.md](practice-mark-scheme.md) | Marking points for those questions — check after attempting |

## High-yield cause→effect chains to have ready

1. Diffusion = many sequential denoising steps → high compute cost →
   trade-off against output photorealism.
2. GAN = [generator](glossary.md#generator-) vs
   [discriminator](glossary.md#discriminator-) adversarial
   training → unstable training → possible mode collapse → mitigation
   techniques needed.
3. Training dataset content → determines what a diffusion/GAN model can ever
   generate (garbage/narrow data in → narrow or biased output).
4. Large/scraped datasets → IP risk (copyrighted material) + bias risk →
   need for dataset curation and
   [bias mitigation](glossary.md#bias-mitigation-).
5. Business need for brand consistency → character consistency (embeddings)
   + style adherence (conditional/text-to-image control).

## Self-test checklist

- [ ] Can you explain noise injection and denoising without notes?
- [ ] Can you draw the GAN diagram from memory and label every arrow?
- [ ] Can you give one business reason to pick a diffusion model over a GAN,
      and vice versa?
- [ ] Can you give one business reason to pick a
      [VAE](glossary.md#variational-autoencoder-vae-) over a
      [flow-based model](glossary.md#flow-based-model-), and
      vice versa? (HL)
- [ ] Can you explain mode collapse using the word "diversity"?
- [ ] Can you describe how GAN training alternates between the two
      networks, and why that makes it fragile? (HL)
- [ ] Can you name one technique that stabilises GAN training and the
      trade-off it brings? (HL)
- [ ] Can you say what a conditional GAN adds to a basic GAN? (HL)
- [ ] Can you name all three ethical/legal considerations and give a concrete
      consequence for each?
- [ ] Can you explain, in your own words, why a hybrid model exists at all?
      (HL)
