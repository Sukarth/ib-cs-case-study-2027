# Challenge: hybrid model trade-offs (HL only)

HL only — 12 marks. Booklet framing: evaluating how a hybrid model could
balance the strengths and weaknesses of VAEs, GANs, flow-based models and
diffusion models.

Background: [Hybrid models](hybrid-models.md). This page is about whether
combining is worth it, not how each component works alone.

## Why this is a genuine trade-off

| Combination | What it gains | What it costs |
|---|---|---|
| VAE + GAN | VAE's stable training + GAN's sharper output | Two different training objectives to balance; more complex to tune |
| VAE (latent space) + diffusion | Diffusion-level quality at a fraction of the compute, by denoising in a compressed latent space instead of raw pixels | An extra component (the autoencoder) that must itself be trained well |
| Flow-based + another model | Exact, traceable generation plus another model's flexibility/quality | Flow-based models' architectural constraints still apply inside the hybrid |

```mermaid
flowchart LR
    A["Base model A\n(e.g. VAE)"] --> H["Hybrid"]
    B["Base model B\n(e.g. diffusion)"] --> H
    H --> S["Combined strengths"]
    H --> C["Added engineering complexity"]
```

## How to structure an essay answer

| Step | What's expected (HL, 12 marks) |
|---|---|
| Define | Hybrid model, naming the ≥2 components being combined |
| Explain | How combining them addresses a named weakness of each component alone |
| Discuss | The added engineering cost of balancing more than one training objective |
| Evaluate | When is a hybrid worth that extra complexity for Visionary Studios, versus just picking one architecture and living with its weakness? |

## Credible sources

- **[High-Resolution Image Synthesis with Latent Diffusion Models](https://arxiv.org/abs/2112.10752)** — Rombach, Blattmann, Lorenz, Esser & Ommer (2021): the paper behind Stable Diffusion — a real, widely used VAE + diffusion hybrid, running the diffusion process in a compressed latent space to cut compute cost.
- **[Autoencoding beyond pixels using a learned similarity metric](https://arxiv.org/abs/1512.09300)** — Larsen, Sønderby, Larochelle & Winther (2015): an early, influential VAE + GAN hybrid, using the GAN's discriminator to give the VAE a sharper training signal.
- **[Generative AI in Depth: A Survey of Recent Advances, Model Variants, and Real-World Applications](https://arxiv.org/abs/2510.21887)** — Yazdani et al. (2025): a broad, recent survey directly comparing GANs, VAEs, diffusion models and their combined/hybrid approaches.

## See also

- [Hybrid models](hybrid-models.md)
- [Latent space](latent-space.md)
- [GAN mechanics](gan-mechanics.md)
- [Diffusion models](diffusion-models.md)
- [Full glossary](glossary.md)
