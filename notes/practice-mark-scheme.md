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

## Part D: Section B shaped sets (HL)

Marking points, one per mark unless stated. For each 12-mark part, mark it
against the bands on [exam format](exam-format.md): terminology, evidence,
analysis of both sides and a conclusion that follows from the analysis.
Evidence is from the challenge pages, where each figure is linked to its
source.

### D1: GAN training

| Part | Points awarded | Max |
|---|---|---|
| (a)(i) | Generator turns random noise into candidate images (1); discriminator judges real against generated and both improve by competing, trained in alternating turns (1) | 2 |
| (a)(ii) | Mode collapse (1); the generator settles on a narrow set of outputs that fool the discriminator instead of covering the range of the training data (1) | 2 |
| (b) | Two limitations, each a limitation (1) plus an explanation (1). Options: imbalance, where a discriminator that is too strong gives the generator no useful feedback (vanishing gradients); mode collapse; low-quality output; instability from two opposing objectives trained at once; sensitivity to settings such as learning rates. Any other valid limitation | 4 |
| (c) | Two solutions, each named (1) plus how it helps (1). Options: Wasserstein loss (smoother training signal); minibatch discrimination (discriminator compares samples within a batch, penalising low diversity); two learning rates (TTUR); spectral normalization (limits the discriminator); feature matching; one-sided label smoothing. "Controlling how often the discriminator wins" is accepted if it is explained as keeping the two networks balanced | 4 |
| (d) | Several named techniques with mechanism and cost: for example Wasserstein loss reported improved stability and no observed collapse but needs careful implementation; gradient penalty adds a second loss term; spectral normalization is low cost but not a complete fix; two learning rates mean two values to tune; minibatch discrimination adds per-batch cost. Detection with FID, which compares the whole distribution of generated images with real ones. Solutions grouped by what they change (loss, architecture, optimizer). A comparison with diffusion (more stable, much costlier per image). A conclusion for the studio that follows, for example detect with FID and apply a small number of low-cost fixes before accepting the cost of a different architecture | 12 |

### D2: GANs, VAEs and hybrids

| Part | Points awarded | Max |
|---|---|---|
| (a)(i) | As D1 (a)(i) | 2 |
| (a)(ii) | Encoder compresses an image to a point in a [latent space](glossary.md#latent-space-) (1); decoder turns a point back into an image, so new points give new images (1) | 2 |
| (b) | Two named architectures combined (1); a real example (1), for example latent diffusion (VAE plus diffusion, behind Stable Diffusion), VAE plus GAN, or adversarial distillation (GAN plus diffusion, behind SDXL Turbo); how they work together (1), for example denoising runs inside the VAE's latent space, or a discriminator judges a fast model against a slow one; the benefit (1) | 4 |
| (c) | Two strengths (1 each): for example faster, better quality, sharper than a plain VAE. Two weaknesses (1 each): for example an extra component to train, two training objectives to balance, a GAN part brings instability back. Max 2 each side | 4 |
| (d) | GAN: sharp and fast, but unstable and at risk of mode collapse. VAE: flexible for exploration, but blurrier alone. A VAE plus GAN hybrid gives sharper output than a plain VAE, at the cost of two objectives to balance. Evidence that gains can be large and measurable: latent diffusion at least 2.7 times faster with at least 1.6 times better FID than pixel-space diffusion. Costs and limits of hybrids. Judgement tied to the studio: a hybrid makes a meaningful difference only if a sector needs both sharpness and exploration and the tuning cost is worth it; suggest testing on one sector first | 12 |

### D3: Hybrid or single diffusion model

| Part | Points awarded | Max |
|---|---|---|
| (a)(i) | A model that combines two or more architectures (1) so that the strengths of one cover the weaknesses of another (1) | 2 |
| (a)(ii) | The VAE compresses the image so the denoising runs in the smaller latent space (1); its decoder turns the final result into a full image in one pass (1) | 2 |
| (b) | A GAN needs one forward pass (1); a diffusion model repeats a full network pass at every denoising step (1); the original DDPM used 1,000 steps (1); so more compute and time per image (1) | 4 |
| (c) | A fast few-step model is trained to match a slow diffusion model, with a discriminator judging its output (1); 1 to 4 steps instead of 20 to 50 or more (1); fewer network passes means less compute and time (1); lower cost, for example Stability AI listed a distilled variant at $0.04 per image against $0.065 for the full model in Dec 2026 (1) | 4 |
| (d) | For: speed and cost (latent diffusion, adversarial distillation), quality kept close (in [one report in The Batch](https://www.deeplearning.ai/the-batch/for-faster-diffusion-think-a-gan), judges preferred a four-step student over 50-step SDXL about 57 percent of the time for quality, but preferred the full model about 58 percent of the time against a one-step student), real-time previews. Against: extra components and engineering, a GAN part reintroduces instability, quality can drop at the extreme end, datasets and their IP and bias risks are unchanged. Judgement: adopt a hybrid for high-volume drafts and previews, and re-render final client work with the full multi-step model | 12 |

### D4 to D8

| # | Points awarded | Max |
|---|---|---|
| D4 | Repeated, near-identical outputs (1); clients want a range of ideas (1); wasted compute or reruns (1); a numeric check such as FID catches it before delivery (1) | 4 |
| D5 | Learns an exact, reversible mapping between noise and image (1); so you can trace how an image was formed by running it backwards (1) | 2 |
| D6 | GAN: two opposing objectives, risk of mode collapse, needs stabilisation techniques (2). Diffusion: generally more stable, at the price of many costly steps (2). Comparison on the same criterion | 4 |
| D7 | The character is stored as a reusable identity (embedding) (2); the model is pointed back at it instead of the character being re-described in words each time, so the look stays the same across generations (2) | 4 |
| D8 | Any two: copyright or IP risk in the training data; bias inherited from the data; transparency or disclosure to clients (1 each) | 2 |

## See also

- [Practice questions](practice-questions.md)
- [Worked essay answers](worked-essay-answers.md)
- [Essay evidence cheat sheet](essay-evidence-cheat-sheet.md)
- [Full glossary](glossary.md)
