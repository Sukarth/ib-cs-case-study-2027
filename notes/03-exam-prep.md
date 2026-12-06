# Exam prep

## How the case study is used

- Paper 1 (both SL and HL) draws its scenario-based questions from this
  booklet — you're allowed to bring an unmarked copy into the exam.
- Questions apply **general CS syllabus concepts** (networks, databases,
  object-oriented thinking, abstraction, etc.) _to this scenario_, plus
  direct recall of the terms/processes the booklet itself defines.
- SL questions stay out of
  [GANs](01-glossary.md) and
  [hybrid models](01-glossary.md) entirely (booklet
  says so explicitly). HL can be asked about anything in the booklet.

## Command-term patterns to expect

- **Define/Identify** — e.g. "Define _[mode collapse](01-glossary.md)_."
  → pull the definition straight from [01-glossary.md](01-glossary.md).
- **Describe/Outline** — e.g. "Describe the iterative process used by
  [diffusion models](01-glossary.md) to generate an
  image." → walk [noise injection](01-glossary.md)
  → repeated [denoising](01-glossary.md) → coherent
  output, referencing the [CNN](01-glossary.md) denoiser.
- **Explain** — e.g. "Explain why GAN training can be unstable." → the
  [adversarial dynamic](01-glossary.md) + mode
  collapse causal chain.
- **Compare/Distinguish** — e.g. "Distinguish between
  [conditional](01-glossary.md) and
  [unconditional](01-glossary.md) image generation." →
  use [the diagram in 02-diagrams.md](02-diagrams.md).
- **Discuss/Evaluate** — e.g. "Discuss the ethical implications of Visionary
  Studios using a large, scraped training dataset." →
  [dataset curation](01-glossary.md) + bias +
  transparency, each with a consequence, not just a list.
- **Suggest/Recommend** — e.g. "Visionary Studios needs consistent recurring
  characters across a campaign — suggest which model/technique is most
  appropriate and justify it." →
  [character consistency](01-glossary.md) →
  [embedding-based approaches](01-glossary.md);
  possibly a hybrid model for extra control.

## High-yield cause→effect chains to have ready

1. Diffusion = many sequential denoising steps → high compute cost →
   trade-off against output photorealism.
2. GAN = [generator](01-glossary.md) vs
   [discriminator](01-glossary.md) adversarial
   training → unstable training → possible mode collapse → mitigation
   techniques needed.
3. Training dataset content → determines what a diffusion/GAN model can ever
   generate (garbage/narrow data in → narrow or biased output).
4. Large/scraped datasets → IP risk (copyrighted material) + bias risk →
   need for dataset curation and
   [bias mitigation](01-glossary.md).
5. Business need for brand consistency → character consistency (embeddings)
   + style adherence (conditional/text-to-image control).

## Self-test checklist

- [ ] Can you explain noise injection and denoising without notes?
- [ ] Can you draw the GAN diagram from memory and label every arrow?
- [ ] Can you give one business reason to pick a diffusion model over a GAN,
      and vice versa?
- [ ] Can you give one business reason to pick a
      [VAE](01-glossary.md) over a
      [flow-based model](01-glossary.md), and
      vice versa? (HL)
- [ ] Can you explain mode collapse using the word "diversity"?
- [ ] Can you name all three ethical/legal considerations and give a concrete
      consequence for each?
- [ ] Can you explain, in your own words, why a hybrid model exists at all?
      (HL)
