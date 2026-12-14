# Worked essay answers

One model answer per challenge: two at SL length (6 marks) and two at HL
length (12 marks). Use them to see what the scaffold on each challenge page
looks like once it's written out.

- Mark splits shown are this repo's own rough scaffold (see each challenge
  page), not an official IB mark scheme.
- Figures and sources come from the challenge pages; see the
  [evidence cheat sheet](essay-evidence-cheat-sheet.md) for full references.
- Try the question yourself first. Questions without answers are in
  [practice questions](practice-questions.md).
- Scaling up: an SL-style answer on diffusion cost or dataset ethics becomes
  a 12-mark HL answer by adding a comparison with a second architecture and
  a second named mitigation or study.

## Answer 1 — SL, 6 marks: diffusion cost

Question: Discuss the trade-off between image quality and computational
cost when Visionary Studios generates photorealistic images with a
[diffusion model](glossary.md#diffusion-model-). [6]

| Step | Answer |
|---|---|
| Describe (1) | A diffusion model starts from random noise ([noise injection](glossary.md#noise-injection-)) and removes it in many small steps until a coherent image appears. Each step is one pass through a neural network. |
| Explain the mechanism (2) | Every extra step is another full pass, so cost rises with the step count. The original [DDPM](glossary.md#denoising-diffusion-probabilistic-model-ddpm-) design used 1000 steps, and one 1024×1024 image on Stable Diffusion 3 Medium was measured at about 2,282 joules (MIT Technology Review, 2025). More steps generally give a cleaner image, which is why photorealism and cost are linked. |
| Discuss the trade-off (2) | The cost can be cut by using fewer steps. DDIM sampling was reported as 10–50× faster, and Stability AI lists $0.04 per image for its distilled Turbo model against $0.065 for the full model. But distilled models are positioned as lower fidelity, so the saving is paid for in quality. |
| Recommend (1) | Visionary Studios should run a two-tier workflow: the cheap distilled model for drafts and concepting, the full model for final client deliverables, because only the final images need the highest fidelity. |

## Answer 2 — SL, 6 marks: dataset ethics

Question: Discuss the ethical and legal issues Visionary Studios faces if
it trains an image generator on a large dataset collected from the web. [6]

| Step | Answer |
|---|---|
| Identify (1) | The two main issues are intellectual property (copyrighted work in the data) and bias (skewed representation in the data). |
| Explain the mechanism (2) | Web-scraped datasets are enormous — LAION-5B holds 5.85 billion image-text pairs — so nobody can review every item by hand. Any copyrighted or biased material is inherited unless filtered, and automatic filtering is imperfect. |
| Evidence (2) | IP: Getty Images alleged in a US lawsuit that more than 12 million of its photos were used without permission, and the UK High Court (Nov 2025) did not decide whether training itself infringes copyright, so the law is unsettled. Bias: a 2025 study of 2,293,295 filtered images from five leading models found they reinforce traditional gender roles in everyday scenarios. |
| Recommend (1) | Visionary Studios should apply [dataset curation](glossary.md#dataset-curation-) and [bias mitigation](glossary.md#bias-mitigation-) before training, and source conservatively rather than waiting for the law to settle. |

## Answer 3 — HL, 12 marks: balancing GAN training

Question: Evaluate the challenge of balancing generator and discriminator
performance when Visionary Studios trains a
[GAN](glossary.md#generative-adversarial-network-gan-), and recommend how
to manage it. [12]

| Step | Answer |
|---|---|
| Define (2) | A GAN trains two networks together: a [generator](glossary.md#generator-) that turns random noise into candidate images and a [discriminator](glossary.md#discriminator-) that tries to tell them from real ones. This is the [adversarial dynamic](glossary.md#adversarial-dynamic-). [Mode collapse](glossary.md#mode-collapse-) is the failure where the generator produces only a narrow range of outputs. |
| Explain the mechanism (4) | The two networks optimize opposing objectives at the same time, and training alternates between them, so each network's target keeps moving. If the discriminator gets too strong too early it rejects everything and the generator gets no useful signal to learn from. If the generator wins too easily it settles on one output that fools the current discriminator, which is mode collapse. Goodfellow et al. (2020) note that GANs rest on game theory, while most generative models rest on plain optimization, which is the root of this fragility. |
| Discuss with evidence (4) | Detection: the Fréchet Inception Distance compares the whole distribution of generated images with real ones, so collapse shows up as a poor score even when single images look sharp; the older Inception Score correlates poorly with human judgment. Mitigation: Wasserstein loss reported improved stability and no observed mode collapse (Arjovsky et al., 2017) but needs careful implementation; the Two Time-Scale Update Rule gives the networks different learning rates but leaves two to tune; minibatch discrimination targets collapse directly but adds per-batch cost. Compared with diffusion, a GAN generates in one pass but trains less stably, while diffusion trains more stably but needs many steps per image. The compensating advantage is that GANs need no labelled data (Radford et al., 2015). |
| Evaluate and recommend (2) | For fast, high-volume concept drafts where range matters, I would recommend a GAN with a stabilizing loss and FID monitoring, accepting the extra tuning because single-pass speed and no labelling suit that work. For final deliverables where reliability matters more than speed, I would use a diffusion model, since an unstable run wastes compute and a collapsed one gives clients repeats instead of ideas. |

## Answer 4 — HL, 12 marks: hybrid model trade-offs

Question: Evaluate how a hybrid model could balance the strengths and
weaknesses of different generative approaches for Visionary Studios. [12]

| Step | Answer |
|---|---|
| Define (2) | A [hybrid model](glossary.md#hybrid-model-) combines more than one generative approach, for example a [VAE](glossary.md#variational-autoencoder-vae-) with diffusion, so that one approach's strength covers another's weakness. |
| Explain (4) | Each approach has a different dominant weakness: GANs risk unstable training and mode collapse, diffusion models are computationally expensive, a VAE alone can give blurrier output, and [flow-based models](glossary.md#flow-based-model-) carry architectural constraints. Latent diffusion runs the denoising inside a compressed [latent space](glossary.md#latent-space-) learned by an autoencoder instead of on raw pixels, which targets diffusion's cost. A VAE + GAN hybrid uses the discriminator's learned features as the VAE's training signal, which gives sharper images than a plain VAE (Larsen et al., 2015). |
| Discuss with evidence (4) | Rombach et al. (2021) report latent diffusion as at least 2.7× faster and with at least 1.6× better FID than pixel-space diffusion, and it is the architecture behind Stable Diffusion, so the gain is large and proven in real use. The costs are real too: VAE + diffusion adds an autoencoder that must itself be trained well, VAE + GAN needs two objectives balanced (bringing back the GAN balance problem), and flow-based constraints still apply inside a hybrid. A second hybrid, adversarial diffusion distillation, uses a discriminator alongside a diffusion teacher to sample in 1–4 steps (Sauer et al., 2023), but it brings a discriminator, and some GAN instability risk, back in. |
| Evaluate (2) | A hybrid is worth its extra engineering when the combined gain is large and measurable, as with latent diffusion, and not for speculative combinations. Visionary Studios should adopt a proven hybrid rather than design its own, since the studio's goal is images, not research. |

## See also

- [Essay evidence cheat sheet](essay-evidence-cheat-sheet.md)
- [Practice questions](practice-questions.md) and its [mark scheme](practice-mark-scheme.md)
- [Exam prep](exam-prep.md)
- [Challenge pages' essay structure](exam-prep.md#long-evaluative-question-6-marks-sl--12-marks-hl)
