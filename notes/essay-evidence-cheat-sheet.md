# Essay evidence cheat sheet

Every figure and named example from the four challenge pages, in one place.
Each row links to that page's source entry, which has the full reference.
Citing evidence in the exam is optional, but one precise figure or named
study makes an argument more convincing than a general claim.

How to use a row: state the fact, then say what it proves ("so fewer steps
really does lower cost"). A fact with no "so…" is just a fact.

## Diffusion cost — SL + HL

Full page: [challenge-diffusion-cost.md](challenge-diffusion-cost.md)

| Fact | Use it to argue | Source |
|---|---|---|
| The original [DDPM](glossary.md#denoising-diffusion-probabilistic-model-ddpm-) design for [diffusion models](glossary.md#diffusion-model-) used 1000 denoising steps per image | The cost is built into the mechanism, not an accident | [Ho, Jain & Abbeel, 2020](challenge-diffusion-cost.md#src-ddpm) |
| One 1024×1024 image from Stable Diffusion 3 Medium used about 2,282 joules (0.63 Wh) | Cost is measurable in energy, not just time | [O'Donnell & Crownhart, MIT Technology Review, 2025](challenge-diffusion-cost.md#src-mit-energy) |
| DDIM sampling was 10–50× faster than standard DDPM sampling | The cost can be cut a lot, but through a specific reformulation | [Song, Meng & Ermon, 2020](challenge-diffusion-cost.md#src-ddim) |
| Consistency models can generate in a single step; multistep sampling is still offered to recover quality | The fewest-step end of the scale trades some quality for speed | [Song, Dhariwal, Chen & Sutskever, 2023](challenge-diffusion-cost.md#src-consistency) |
| Stability AI listed $0.065 per image for SD 3.5 Large and $0.04 for the distilled Turbo variant — about 38% cheaper (prices as of Dec 2026, may change) | Fewer steps shows up as a real price gap; supports a draft/final two-tier workflow | [Stability AI pricing](challenge-diffusion-cost.md#src-stability-pricing) |

## Dataset ethics — SL + HL

Full page: [challenge-dataset-ethics.md](challenge-dataset-ethics.md)

| Fact | Use it to argue | Source |
|---|---|---|
| LAION-5B holds 5.85 billion image-text pairs | At this scale manual review is impractical, so [dataset curation](glossary.md#dataset-curation-) must be automated and imperfect | [Schuhmann et al., 2022](challenge-dataset-ethics.md#src-laion5b) |
| Getty Images' US lawsuit alleged Stability AI used more than 12 million of its photos without permission | IP risk is concrete and large-scale, not hypothetical | [Reuters via Yahoo Finance, 2023](challenge-dataset-ethics.md#src-reuters-getty) |
| UK High Court, Nov 2025: Getty's main copyright claim failed only because training happened outside the UK, so the court did not decide whether training itself infringes | The law is unsettled — not safe to assume training on scraped data is legal or illegal | [Mayer Brown, 2025](challenge-dataset-ethics.md#src-mayerbrown) |
| Same ruling: model weights are not "copies" under copyright law; Getty's trademark claim partly succeeded over watermarks in outputs | Even a "win" for the AI side was narrow; output can still cause liability | [Mayer Brown, 2025](challenge-dataset-ethics.md#src-mayerbrown) |
| A 2025 study kept 2,293,295 filtered images from five leading text-to-image models (3,217 gender-neutral prompts) and found they reinforce traditional gender roles in everyday scenarios | [Bias](glossary.md#bias-mitigation-) appears in client-facing output, beyond just occupations | [Girrbach, Alaniz, Smith & Akata, 2025](challenge-dataset-ethics.md#src-girrbach) |

## GAN balance — HL only

Full page: [challenge-gan-balance.md](challenge-gan-balance.md)

| Fact | Use it to argue | Source |
|---|---|---|
| [GANs](glossary.md#generative-adversarial-network-gan-) rest on game theory, while most generative models rest on plain optimization | The instability comes from the design itself | [Goodfellow et al., 2020](challenge-gan-balance.md#src-goodfellow-cacm) |
| Three recurring GAN problems: [mode collapse](glossary.md#mode-collapse-), vanishing gradients, low-quality output | Gives three named failure modes to explain | [Cohen & Giryes, 2022](challenge-gan-balance.md#src-cohen-giryes) |
| Training problems (mode collapse, non-convergence, instability) trace to architecture, loss function and optimizer choices, and fixes fall into the same three groups | Organize mitigations by what they change, which gives structure and breadth | [Saxena & Cao, 2021](challenge-gan-balance.md#src-saxena-cao) |
| GANs learn from images with no labels or extensive annotation | The compensating advantage — why accept the risk at all | [Radford, Metz & Chintala, 2015](challenge-gan-balance.md#src-dcgan); [Creswell et al., 2018](challenge-gan-balance.md#src-creswell) |
| FID compares the whole distribution of generated images with real ones, so mode collapse shows up as a poor score | A number can detect collapse before a client sees it | [Heusel et al., 2017](challenge-gan-balance.md#src-ttur) |
| The Inception Score correlates poorly with human judgment and can be fooled | Why FID replaced it; metrics are proxies | [Barratt & Sharma, 2018](challenge-gan-balance.md#src-inception-score) |

Stabilization techniques — name one, say what it does, say what it costs:

| Technique | What it does | Its cost | Source |
|---|---|---|---|
| Wasserstein loss (WGAN) | Smoother training signal; reported improved stability and no observed mode collapse | Needs careful implementation | [Arjovsky, Chintala & Bottou, 2017](challenge-gan-balance.md#src-wgan) |
| WGAN-GP | Gradient penalty replaces weight clipping | A second loss term to tune | [Gulrajani et al., 2017](challenge-gan-balance.md#src-wgan-gp) |
| Spectral normalization | Keeps the discriminator from becoming overpowered | Only part of a fix | [Miyato et al., 2018](challenge-gan-balance.md#src-spectral-norm) |
| TTUR | Different learning rates for the two networks | Two learning rates to tune | [Heusel et al., 2017](challenge-gan-balance.md#src-ttur) |
| Minibatch discrimination | Discriminator compares examples within a batch, so low-diversity batches get penalized | Extra per-batch cost | [Salimans et al., 2016](challenge-gan-balance.md#src-improved-gan) |
| Feature matching | Generator matches average discriminator features instead of chasing its verdict | A softer, less direct signal | [Salimans et al., 2016](challenge-gan-balance.md#src-improved-gan) |

Named variants for breadth: conditional GAN ([Mirza & Osindero, 2014](challenge-gan-balance.md#src-cgan)),
CycleGAN ([Zhu et al., 2017](challenge-gan-balance.md#src-cyclegan)),
StyleGAN ([Karras et al., 2018](challenge-gan-balance.md#src-stylegan)).

## Hybrid trade-offs — HL only

Full page: [challenge-hybrid-tradeoffs.md](challenge-hybrid-tradeoffs.md)

| Fact | Use it to argue | Source |
|---|---|---|
| Latent diffusion ([VAE](glossary.md#variational-autoencoder-vae-) + diffusion) was at least 2.7× faster than pixel-space diffusion | A [hybrid](glossary.md#hybrid-model-) can fix diffusion's cost problem | [Rombach et al., 2021](challenge-hybrid-tradeoffs.md#src-rombach) |
| The same hybrid improved FID by at least 1.6× | The speed gain did not cost quality | [Rombach et al., 2021](challenge-hybrid-tradeoffs.md#src-rombach) |
| Latent diffusion is the architecture behind Stable Diffusion | Hybrids are in widespread real use, not just theory | [Rombach et al., 2021](challenge-hybrid-tradeoffs.md#src-rombach) |
| VAE + GAN uses the discriminator's learned features as the VAE's training signal, giving sharper output than a plain VAE | A hybrid can fix a VAE's blurriness | [Larsen et al., 2015](challenge-hybrid-tradeoffs.md#src-larsen) |
| Adversarial diffusion distillation (GAN-style discriminator + diffusion teacher) samples large diffusion models in 1–4 steps and reaches SDXL-level quality at four | A hybrid can cut diffusion's cost by a different route than latent diffusion, enabling real-time generation | [Sauer, Lorenz, Blattmann & Rombach, 2023](challenge-hybrid-tradeoffs.md#src-add) |
| A second, independent VAE + diffusion model reached an FID of 2.10 on CIFAR-10 and sampled about two orders of magnitude faster than earlier score-based models on CelebA-HQ-256 | The latent-space idea holds up beyond one paper | [Vahdat, Kreis & Kautz, 2021](challenge-hybrid-tradeoffs.md#src-vahdat) |
| In latent diffusion the autoencoder is trained first and then frozen, and diffusion is trained inside its fixed latent space | Shows how a hybrid is made practical: trained in stages, not jointly | [how the components run together](challenge-hybrid-tradeoffs.md#how-the-components-actually-run-together) |
| Costs: VAE + GAN needs two objectives balanced; VAE + diffusion needs an extra autoencoder trained well; [flow-based](glossary.md#flow-based-model-) constraints carry over; GAN + diffusion brings a discriminator, and some GAN instability risk, back into a diffusion pipeline | Hybrids are a trade, not a free win | [challenge-hybrid-tradeoffs.md](challenge-hybrid-tradeoffs.md#whats-still-a-cost) |

## Facts that work in more than one essay

| Fact | Where it fits |
|---|---|
| Latent diffusion (2.7× faster, 1.6× better FID) | Diffusion cost (a mitigation) and hybrid trade-offs (the headline example) |
| GAN generates in one pass, diffusion in many steps | GAN balance (comparison) and diffusion cost (comparison) |
| Unstable GAN training is the price of not needing labelled data | GAN balance; also as a reason a studio might still choose a GAN |
| Law unsettled → conservative sourcing | Dataset ethics; also any "recommend for Visionary Studios" ending |

## See also

- [Exam prep](exam-prep.md)
- [Worked essay answers](worked-essay-answers.md)
- [Practice questions](practice-questions.md)
- [Full glossary](glossary.md)
