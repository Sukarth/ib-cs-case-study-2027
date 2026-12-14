# Practice questions

Questions only — no answers here, so you can attempt them cold. Check
yourself against the [mark scheme](practice-mark-scheme.md) afterwards.
Marks shown are practice allocations modelled on the command terms in
[exam-prep.md](exam-prep.md), not official IB questions. Part D is shaped
like a real HL Section B (2, 2, 4, 4, 12).

Tips:
- Answer in the number of points the marks suggest: roughly one point per
  mark on short questions.
- For essays, use the scaffold on the relevant challenge page and the
  [evidence cheat sheet](essay-evidence-cheat-sheet.md) for figures.
- See [worked essay answers](worked-essay-answers.md) only after you've
  tried the matching essay.

## Part A — Short questions (SL + HL)

| # | Question | Marks |
|---|---|---|
| Q1 | Define "[noise injection](glossary.md#noise-injection-)". | 2 |
| Q2 | Describe the process a [diffusion model](glossary.md#diffusion-model-) uses to generate an image. | 3 |
| Q3 | Distinguish between [conditional](glossary.md#conditional-) and [unconditional](glossary.md#unconditional-) image generation. | 3 |
| Q4 | Identify two ethical or legal risks of training an image generator on data scraped from the web. | 2 |
| Q5 | Explain why manually checking every item in a dataset of 5.85 billion image-text pairs is impractical. | 2 |
| Q6 | Explain why a distilled "Turbo" version of a diffusion model costs less per image than the full model. | 3 |
| Q7 | Suggest how Visionary Studios could keep a recurring mascot looking the same across an entire campaign. | 3 |
| Q8 | Outline why a studio might give a model a [segmentation map](glossary.md#segmentation-map-) as input. | 2 |

## Part B — Short questions (HL only)

| # | Question | Marks |
|---|---|---|
| Q9 | Define "[mode collapse](glossary.md#mode-collapse-)". | 2 |
| Q10 | Describe how training alternates between the networks in a [GAN](glossary.md#generative-adversarial-network-gan-). | 3 |
| Q11 | Explain why GAN training can be unstable. | 4 |
| Q12 | Outline one technique that improves GAN training stability and one trade-off it introduces. | 3 |
| Q13 | Explain how the Fréchet Inception Distance (FID) can help detect mode collapse. | 3 |
| Q14 | Distinguish between a [variational autoencoder](glossary.md#variational-autoencoder-vae-) and a [flow-based model](glossary.md#flow-based-model-) in terms of what each is best suited to. | 4 |
| Q15 | Explain why a [hybrid model](glossary.md#hybrid-model-) might be developed. | 3 |
| Q16 | State what a conditional GAN adds to a basic GAN. | 2 |
| Q17 | Explain how latent diffusion addresses the computational cost of diffusion models. | 3 |

## Part C — Essay questions

| # | Level | Question | Marks |
|---|---|---|---|
| Q18 | SL + HL | Evaluate whether Visionary Studios should use distilled, fewer-step diffusion variants for client work. | 6 (SL) / 12 (HL) |
| Q19 | SL + HL | To what extent can Visionary Studios rely on [dataset curation](glossary.md#dataset-curation-) to manage the intellectual property and bias risks of its training data? | 6 (SL) / 12 (HL) |
| Q20 | HL | Discuss the extent to which mode collapse threatens the business case for using a GAN at Visionary Studios. | 12 |
| Q21 | HL | Evaluate the claim that no single generative architecture is best for Visionary Studios. | 12 |
| Q22 | HL | Compare GANs and diffusion models for Visionary Studios, and recommend one for producing concept art. | 12 |
| Q23 | SL + HL | Discuss whether legal uncertainty over training data should change how Visionary Studios builds its models. | 6 (SL) / 12 (HL) |

## Part D: Section B shaped sets (HL)

Rewritten from the questions in the class notebook so that each set has the
real HL Section B shape: parts worth 2, 2, 4, 4 and 12 marks, 24 in total.
The class versions had marks such as 5, 9 and 3 that no real paper uses, and
one of them (D2 part b) asked for a diffusion plus flow-based example that
this repo has no verified source for, so it now asks for any two
architectures. Time yourself at about 36 minutes per set.

### D1: GAN training (from the notebook page "Balancing Discriminator and Generator")

| Part | Question | Marks |
|---|---|---|
| (a)(i) | Define how a GAN functions. | 2 |
| (a)(ii) | The GAN that Visionary Studios is training produces very similar images. Identify and explain the issue. | 2 |
| (b) | Explain two limitations in the training process of a GAN. | 4 |
| (c) | Outline two solutions Visionary Studios could use to fix the issue in (a)(ii). | 4 |
| (d) | Evaluate possible solutions for balancing the training of a GAN. | 12 |

### D2: GANs, VAEs and hybrids (from "Hybrid Models", page 32)

| Part | Question | Marks |
|---|---|---|
| (a)(i) | Define and describe how GANs work. | 2 |
| (a)(ii) | Define and describe how VAEs work. | 2 |
| (b) | Using at least one real-world example, explain how a hybrid model can combine two generative architectures. | 4 |
| (c) | State two strengths and two weaknesses of a hybrid model compared with using its component architectures individually. | 4 |
| (d) | Visionary Studios uses VAEs and GANs separately in different business sectors and doubts that a hybrid would make a meaningful difference. By considering the strengths and weaknesses of GANs and VAEs, evaluate whether a hybrid model could balance them effectively to make a meaningful difference for the studio. | 12 |

### D3: Hybrid or single diffusion model (from "Test Your Understanding", page 27)

| Part | Question | Marks |
|---|---|---|
| (a)(i) | Define a hybrid model. | 2 |
| (a)(ii) | Describe the role of the VAE in a latent diffusion model. | 2 |
| (b) | Explain why a GAN generates an image faster than a standard diffusion model. | 4 |
| (c) | Explain how combining a diffusion model with an adversarial component can reduce generation cost. | 4 |
| (d) | Discuss whether Visionary Studios should adopt a hybrid model rather than a single diffusion model. | 12 |

### D4 to D8: short questions kept from the class list

| # | Question | Marks |
|---|---|---|
| D4 | Explain how mode collapse would affect Visionary Studios' concept art work. | 4 |
| D5 | Outline one property of flow-based models that supports transparency in the generation process. | 2 |
| D6 | Compare the training stability of GANs and diffusion models. | 4 |
| D7 | Explain how an [embedding-based approach](glossary.md#embedding-based-approach-appendix-only-) supports character consistency across a campaign. | 4 |
| D8 | Identify two ethical risks that a hybrid system does not solve. | 2 |

## See also

- [Mark scheme](practice-mark-scheme.md)
- [Worked essay answers](worked-essay-answers.md)
- [Essay evidence cheat sheet](essay-evidence-cheat-sheet.md)
- [Exam prep](exam-prep.md)
- [Full glossary](glossary.md)
