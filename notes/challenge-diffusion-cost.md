# Challenge: diffusion models' computational cost

SL+HL — 6 marks (SL) / 12 marks (HL). Booklet framing: managing the
iterative denoising process in diffusion models and its computational cost
for photorealistic images.

Background on the mechanism itself: [Diffusion models](diffusion-models.md).
This page is about the trade-off, not the mechanism.

## Why this is a genuine trade-off

### The mechanism: why so many steps are needed

- Each denoising step is one full pass through a neural network (the
  [CNN](convolutional-neural-networks.md) denoiser) — not a cheap operation
  repeated for free.
- The original DDPM formulation used **T = 1000** denoising steps per image
  ([Ho, Jain & Abbeel, 2020](#src-ddpm)).
- More steps generally means a cleaner, more coherent result — the quality
  gain is real, not just a design choice that could be dropped for free.

### Quantifying the cost

| Metric | Figure | Source |
|---|---|---|
| Steps in the original DDPM | 1000 | [Ho, Jain & Abbeel (2020)](#src-ddpm) |
| Measured energy for one 1024×1024 image (Stable Diffusion 3 Medium) | ≈2,282 joules (0.63 Wh) | [O'Donnell & Crownhart, *MIT Technology Review* (2025)](#src-mit-energy) |
| Commercial price per image, full-quality model (SD 3.5 Large) | $0.065 | [Stability AI official pricing](#src-stability-pricing) (accessed Dec 2026) |
| Commercial price per image, distilled/fewer-step variant (SD 3.5 Large Turbo) | $0.04 | [Stability AI official pricing](#src-stability-pricing) (accessed Dec 2026) |

The price gap between the full model and its distilled "Turbo" variant is
itself evidence of the trade-off: fewer steps measurably costs less to run.

### Mitigation approaches, and what each one costs in return

| Approach | What it does | Gain | What it trades away |
|---|---|---|---|
| DDIM ([Song, Meng & Ermon, 2020](#src-ddim)) | Reformulates sampling so each step no longer has to depend only on the one immediately before it, allowing bigger jumps that skip steps | 10–50× faster wall-clock time than standard DDPM sampling | A specific reformulation — not a universal fix for every diffusion variant |
| Consistency models ([Song, Dhariwal, Chen & Sutskever, 2023](#src-consistency)) | Trains a model to map noise to image directly, by distilling the multi-step process | Can generate in a single step | Output quality trade-off vs. the full multi-step process; multistep sampling is still offered to recover quality |
| Commercial "Turbo"/distilled variants (e.g. Stability AI's SD 3.5 Large Turbo) | Applies distillation techniques like the above in a shipped product | Noticeably cheaper per image ($0.04 vs. $0.065) | Generally positioned as lower output fidelity than the full model |

### Comparison to an alternative architecture

| Factor | Diffusion model | GAN (for comparison) |
|---|---|---|
| Passes needed per image | Many sequential denoising steps (historically ~1000, reducible — see above) | One forward pass |
| Output quality | State-of-the-art photorealism | Sharp, but training can be unstable ([mode collapse](glossary.md#mode-collapse-)) |
| Business consequence | Slower turnaround and/or higher cost per image at full quality, unless a distilled variant is used | Faster, cheaper per image, but a riskier training process ([GAN balance challenge](challenge-gan-balance.md)) |

### Business consequence for Visionary Studios

- Full-quality models cost more per image and take longer — appropriate for
  final client deliverables.
- Distilled/"Turbo" variants cost less and are faster — appropriate for
  early drafts, concepting, or high-volume/low-budget work, accepting a
  quality trade-off.
- A two-tier workflow (cheap/fast for drafts, full-quality for final
  output) directly follows from the cost data above, not just intuition.

```mermaid
flowchart LR
    Q["Want higher photorealism"] --> S["More denoising steps (historically ~1000)"]
    S --> C["More compute + time per image"]
    C --> B["Higher cost, slower turnaround"]
    S -->|"DDIM / consistency models"| F["Fewer steps"]
    F --> Cheaper["Lower cost, faster — some quality trade-off"]
```

## How to structure an essay answer

| Step | SL (6 marks) | HL (12 marks) |
|---|---|---|
| Define/describe (~1 SL / ~2 HL) | Describe the iterative denoising process | Same, plus name noise injection and DDPM specifically |
| Explain the mechanism (~2 SL / ~4 HL) | Why more steps costs more compute | Same, with a concrete figure (e.g. the 1000-step original design) |
| Discuss the trade-off with evidence (~2 SL / ~4 HL) | Quality vs. compute cost, in general terms | Same, citing at least one named mitigation approach (DDIM or consistency models) with its actual speed/quality trade-off, and comparing against GAN |
| Evaluate/recommend (~1 SL / ~2 HL) | Brief comment is enough | A reasoned recommendation for Visionary Studios — e.g. a two-tier draft/final workflow — weighing turnaround time and budget against output quality |

## Credible sources

- <a id="src-ddpm"></a>**[Denoising Diffusion Probabilistic Models](https://arxiv.org/abs/2006.11239)** — Ho, Jain & Abbeel (2020): the foundational paper; used T = 1000 denoising steps.
- <a id="src-ddim"></a>**[Denoising Diffusion Implicit Models](https://arxiv.org/abs/2010.02502)** — Song, Meng & Ermon (2020): reports 10–50× faster sampling than standard DDPM.
- <a id="src-consistency"></a>**[Consistency Models](https://arxiv.org/abs/2303.01469)** — Song, Dhariwal, Chen & Sutskever (2023): single-step generation by distilling the multi-step process.
- <a id="src-mit-energy"></a>**["We did the math on AI's energy footprint"](https://www.technologyreview.com/2025/05/20/1116327/ai-energy-usage-climate-footprint-big-tech/)** — O'Donnell & Crownhart, *MIT Technology Review* (2025): measured ≈2,282 joules per 1024×1024 image.
- <a id="src-stability-pricing"></a>**[Stability AI pricing](https://docs.stability.ai/pricing)** — Stability AI official documentation (accessed Dec 2026): per-image commercial pricing, showing a real price gap between full and distilled models. Pricing pages change over time — re-verify the figures before relying on them in a future revision.

## See also

- [Diffusion models](diffusion-models.md)
- [GAN mechanics](gan-mechanics.md)
- [Challenge: balancing GAN training](challenge-gan-balance.md)
- [Challenge: hybrid model trade-offs](challenge-hybrid-tradeoffs.md) — latent diffusion (a hybrid) directly addresses this cost
- [Full glossary](glossary.md)
