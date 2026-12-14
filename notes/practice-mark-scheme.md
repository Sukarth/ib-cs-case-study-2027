# Practice mark scheme

Answers for [practice questions](practice-questions.md). Don't read this
before attempting them.

- One point per mark unless stated; "max" is the mark cap.
- Wording doesn't have to match — any equivalent point scores.
- Marks are practice allocations, not an official IB mark scheme. Figures
  come from the challenge pages; see the
  [evidence cheat sheet](essay-evidence-cheat-sheet.md) for sources.

## Part A — Short questions (SL + HL)

| # | Points awarded | Max |
|---|---|---|
| Q1 | Random noise is used as the starting point for generating an image (1); in a [diffusion model](glossary.md#diffusion-model-), instead of starting from an existing image (1) — this is [noise injection](glossary.md#noise-injection-) | 2 |
| Q2 | Starts from random noise (1); noise is removed gradually over many steps (1); each step uses a neural network (a [CNN](glossary.md#convolutional-neural-network-cnn-)) as the denoiser (1); coherent structure appears step by step until the image is clear (1) | 3 |
| Q3 | [Conditional](glossary.md#conditional-): generation is constrained by a specific input such as a class label, sketch or [segmentation map](glossary.md#segmentation-map-) (1); [unconditional](glossary.md#unconditional-): no input, output sampled from patterns learned in training (1); contrast — conditional lets you steer output towards a predefined objective or style, unconditional gives no such control (1) | 3 |
| Q4 | Intellectual property / copyright infringement from copyrighted material in the data (1); bias — skewed or unrepresentative output inherited from the data (1) | 2 |
| Q5 | The dataset is far too large to review by hand (1); so whatever risk is in it is inherited unless filtered, and automatic filtering is imperfect (1) | 2 |
| Q6 | Turbo/distilled variants use fewer denoising steps (1); each step is a full pass through the network, so less compute and time per image (1); supporting evidence, e.g. Stability AI's $0.04 vs $0.065 per image (1) | 3 |
| Q7 | [Character consistency](glossary.md#character-consistency-) is the goal — same appearance across separate generations (1); use an [embedding-based approach](glossary.md#embedding-based-approach-appendix-only-), representing the character as a reusable identity vector (1); point the model back at that identity instead of re-describing the character in words each time (1) | 3 |
| Q8 | A segmentation map labels regions of an image by category (1); using it as input gives high control over exact layout/structure, e.g. converting a signed-off layout into a realistic image ([image-to-image translation](glossary.md#image-to-image-translation-)) (1) | 2 |

## Part B — Short questions (HL only)

| # | Points awarded | Max |
|---|---|---|
| Q9 | A [GAN](glossary.md#generative-adversarial-network-gan-) training failure (1); the generator produces only a limited range of outputs, often variations of one image, instead of the full diversity of the training data (1) | 2 |
| Q10 | [Generator](glossary.md#generator-) turns noise vectors into candidate images (1); [discriminator](glossary.md#discriminator-) is updated on real and candidate images to tell them apart (1); generator is then updated to fool the current discriminator (1); repeat, so each network's target keeps moving (1) | 3 |
| Q11 | The two networks optimize opposing objectives at the same time (1); discriminator too strong too early → rejects everything, generator gets no useful signal (1); generator wins too easily → settles on one output that fools the discriminator, [mode collapse](glossary.md#mode-collapse-) (1); each network's target moves as the other improves / GANs rest on game theory rather than plain optimization (1) | 4 |
| Q12 | Technique named (1); how it works (1); a trade-off (1). Options: Wasserstein loss (smoother signal; needs careful implementation); WGAN-GP (gradient penalty; a second loss term to tune); spectral normalization (limits discriminator's sharpness; only part of a fix); TTUR (different learning rates; two to tune); minibatch discrimination (penalizes low-diversity batches; extra per-batch cost); feature matching (generator matches average discriminator features; softer signal) | 3 |
| Q13 | FID compares the distribution of generated images with real images (1); diversity is part of what it checks (1); so mode collapse gives a poor FID even when each image looks sharp (1). Credit also: it is still a proxy, not a perfect substitute for human judgment | 3 |
| Q14 | [VAE](glossary.md#variational-autoencoder-vae-): learns a latent-space representation of images (1); best for flexibility, experimentation, artistic exploration (1). [Flow-based](glossary.md#flow-based-model-): learns an exact, reversible mapping between noise and image (1); best for precision, reproducibility, traceability (1) | 4 |
| Q15 | No single architecture is good at everything (1); each has a different dominant weakness, e.g. GAN instability, diffusion cost, VAE blurriness (1); a [hybrid](glossary.md#hybrid-model-) pairs one model's strength with another's gap, at the price of more engineering complexity (1); example such as latent diffusion (1) | 3 |
| Q16 | Extra data, such as a class label, is fed to both the generator and the discriminator (1); so the output can be steered or controlled (1) | 2 |
| Q17 | Denoising runs inside a compressed latent space learned by an autoencoder, instead of on raw pixels (1); reported at least 2.7× faster than pixel-space diffusion (1); with at least 1.6× better FID, so quality improved too (1) | 3 |

## Part C — Essay questions

Allocation for 12 marks: define/context ~2, explain mechanism ~4, discuss
with evidence ~4, evaluate/recommend ~2. For 6 marks halve each step,
keeping at least one piece of evidence and one recommendation. Any
justified conclusion scores; the reasoning matters, not which side wins.

### Q18 — distilled variants for client work

| Step | Points to look for |
|---|---|
| Mechanism | Each step is a full network pass, so fewer steps means less compute; the original DDPM used 1000 steps |
| Evidence for | $0.04 vs $0.065 per image (about 38% cheaper); DDIM 10–50× faster; consistency models can generate in one step |
| Evidence against | Distilled variants are positioned as lower fidelity; single-step output trades some quality, with multistep available to recover it |
| Evaluate | Depends on the stage: drafts and concepting suit distilled variants, final deliverables suit the full model; a two-tier workflow is a strong conclusion |
| HL extra | Compare with a GAN (one pass but unstable training) or with latent diffusion as a different way to cut cost |

### Q19 — reliance on dataset curation

| Step | Points to look for |
|---|---|
| Mechanism | LAION-5B has 5.85 billion pairs, so [dataset curation](glossary.md#dataset-curation-) review is automated and imperfect; risk is inherited unless filtered |
| IP evidence | Getty alleged 12M+ images in a US case; UK High Court (Nov 2025) did not decide whether training infringes, so the law is unsettled; model weights not ruled "copies" |
| Bias evidence | 2025 study: 2,293,295 filtered images from five leading models reinforced traditional gender roles in everyday scenarios |
| Evaluate | Curation reduces risk but cannot guarantee removal at this scale; pair it with [bias mitigation](glossary.md#bias-mitigation-) and conservative sourcing |
| HL extra | Distinguish IP (legal, unsettled) from bias (appears in client-facing output) and say why each needs a different response |

### Q20 — mode collapse and the business case

| Step | Points to look for |
|---|---|
| Define | GAN, generator/discriminator, mode collapse as limited diversity |
| Mechanism | Opposing objectives, alternating training, generator settling on one output; discriminator too strong → no signal |
| Business threat | Clients want a range of concept art, not repeats; unstable runs waste compute budget |
| Mitigation evidence | FID to detect collapse; Wasserstein loss reported no observed collapse; TTUR, minibatch discrimination — each with its cost |
| Counterweight | One-pass generation and no need for labelled data (Radford et al., 2015) |
| Evaluate | Threat is significant but manageable with detection and stabilization; weigh against engineering effort |

### Q21 — no single architecture is best

| Step | Points to look for |
|---|---|
| Strengths and weaknesses | GAN: sharp, fast / unstable. Diffusion: photorealistic, stable / expensive. VAE: flexible / blurrier alone. Flow-based: precise, traceable / constrained |
| Hybrid as the response | Latent diffusion (VAE + diffusion): at least 2.7× faster, 1.6× better FID; VAE + GAN: sharper than a plain VAE; GAN + diffusion (adversarial distillation): 1–4 sampling steps instead of many |
| Costs of hybrids | Extra autoencoder to train; two objectives to balance; flow constraints persist; a GAN component brings instability risk back in |
| Evaluate | Agree to a large extent — the best choice depends on the brief; a proven hybrid is justified when the gain is large and measurable |

### Q22 — GAN vs diffusion, recommend for concept art

| Step | Points to look for |
|---|---|
| Comparison criteria | Speed (one pass vs many steps), training stability, output quality, main failure mode (mode collapse vs cost) |
| Diffusion evidence | 1000 original steps; about 2,282 joules per 1024×1024 image; DDIM 10–50×; distilled price gap |
| GAN evidence | Mode collapse and vanishing gradients; FID detection; stabilization techniques and their costs |
| Recommend | Any justified choice scores, e.g. a stabilized GAN for fast diverse drafts, or distilled diffusion for reliable quality; a split by workflow stage is also strong |

### Q23 — legal uncertainty and how the studio builds models

| Step | Points to look for |
|---|---|
| Context | Scraped data at scale (5.85 billion pairs); Getty's 12M+ allegation |
| Legal position | UK High Court (Nov 2025): main claim failed on territoriality, training question undecided; weights not "copies"; trademark claim partly succeeded over watermarks |
| Consequence | Cannot assume training on scraped data is safe or unlawful; waiting for case law is itself a risk |
| Evaluate | Favour conservative sourcing and curation now, weighed against cost and a smaller dataset; mention bias risk as a separate reason to curate |

## See also

- [Practice questions](practice-questions.md)
- [Worked essay answers](worked-essay-answers.md)
- [Essay evidence cheat sheet](essay-evidence-cheat-sheet.md)
- [Full glossary](glossary.md)
