# Hybrid models (HL only)

[Glossary entry](glossary.md#hybrid-model): a generative system combining
more than one generative AI approach (e.g. VAE + GAN, or diffusion +
flow-based) to overcome the limits of any single approach.

## The two building blocks covered here

- [Variational autoencoder (VAE)](glossary.md#variational-autoencoder-vae) —
  learns to represent images in a [latent space](latent-space.md) (see that
  page for a worked example). Best when flexibility, experimentation or
  artistic exploration matters.
- [Flow-based model](glossary.md#flow-based-model) — learns an exact,
  reversible mapping between random noise and a realistic image, so you can
  trace exactly how any given image was formed by running the mapping
  backwards. Best when precision, reproducibility or transparency matters.

Only a broad understanding of these two is expected — know what each is
for and its one key mechanism (latent space vs. reversible mapping), not
deep internals.

## Why combine them at all

| Model | Strength | Weakness |
|---|---|---|
| [GAN](gan-mechanics.md) | Sharp, high-quality images, fast generation | Unstable training, mode collapse |
| [Diffusion model](diffusion-models.md) | Photorealistic quality, stable training | Computationally expensive (many steps) |
| Variational autoencoder (VAE) | Flexible, good for creative exploration | Output can be blurrier alone |
| Flow-based model | Precise, reproducible, traceable | Architectural constraints limit flexibility |

No single architecture is good at everything on this table. A hybrid model
is a deliberate trade: accept more engineering complexity in exchange for a
system that's reliably good across quality, consistency *and* flexibility,
rather than picking just one strength.

## Why it matters for Visionary Studios

- Lets the studio avoid picking one architecture's weakness as a permanent
  limitation — e.g. pairing a VAE's flexible exploration with a GAN or
  diffusion model's sharper output quality.
- HL students are expected to go deep on diffusion models, GANs and hybrid
  models specifically, since those are where the booklet's named
  trade-offs live.

## See also

- [Latent space](latent-space.md)
- [GAN mechanics](gan-mechanics.md)
- [Diffusion models](diffusion-models.md)
- [Full glossary](glossary.md)
- [Variational Autoencoders - EXPLAINED!](https://www.youtube.com/watch?v=fcvYpzHmhvA) — CodeEmporium: introductory video on VAEs
