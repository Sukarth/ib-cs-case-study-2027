# Challenge: diffusion models' computational cost

SL+HL — 6 marks (SL) / 12 marks (HL). Booklet framing: managing the
iterative denoising process in diffusion models and its computational cost
for photorealistic images.

Background on the mechanism itself: [Diffusion models](diffusion-models.md).
This page is about the trade-off, not the mechanism.

## Why this is a genuine trade-off

| Factor | Diffusion model | GAN (for comparison) |
|---|---|---|
| Passes needed per image | Many sequential denoising steps, each a full network pass | One forward pass |
| Output quality | State-of-the-art photorealism | Sharp, but training can be unstable ([mode collapse](glossary.md#mode-collapse)) |
| Compute/energy cost | Scales with number of steps | Lower per image |
| Business consequence | Slower turnaround, higher cost per image at scale | Faster, cheaper per image, but a riskier training process |

```mermaid
flowchart LR
    Q["Want higher photorealism"] --> S["Need more denoising steps"]
    S --> C["More compute + time per image"]
    C --> B["Higher cost, slower turnaround"]
```

## How to structure an essay answer

| Step | SL (6 marks) | HL (12 marks) |
|---|---|---|
| Describe/explain | Describe the iterative denoising process | Same, in more technical depth (noise injection → repeated denoising → DDPM) |
| Discuss the trade-off | Quality vs. compute cost | Same, plus compare against at least one alternative architecture (GAN or hybrid) |
| Evaluate/recommend | Brief comment is enough | A reasoned recommendation for Visionary Studios, weighing turnaround time and budget against output quality |

## Credible sources

- **[Denoising Diffusion Probabilistic Models](https://arxiv.org/abs/2006.11239)** — Ho, Jain & Abbeel (2020): the foundational paper describing the iterative denoising process this challenge is about.
- **[Denoising Diffusion Implicit Models](https://arxiv.org/abs/2010.02502)** — Song, Meng & Ermon (2020): a widely cited method for cutting the number of sampling steps needed — i.e. a direct response to this cost challenge.
- **["We did the math on AI's energy footprint"](https://www.technologyreview.com/2025/05/20/1116327/ai-energy-usage-climate-footprint-big-tech/)** — O'Donnell & Crownhart, *MIT Technology Review* (2025): measured real energy cost of generating a single image, grounding "computationally expensive" in concrete numbers.

## See also

- [Diffusion models](diffusion-models.md)
- [Full glossary](glossary.md)
