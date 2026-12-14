# Diffusion models

[Glossary entry](glossary.md#diffusion-model-): a generative model that creates
images via an iterative noise-injection-then-denoising process.

## What it looks like

- Start from a canvas of pure random [noise](glossary.md#noise-injection-) —
  same size as the image you want to end up with.
- A neural denoiser (a [CNN](convolutional-neural-networks.md)) looks at the noisy canvas and predicts "what part
  of this is noise", then removes a bit of it.
- Repeat that prediction-and-removal step many times; a coherent image
  gradually emerges.
- What the image ends up showing is set entirely by the training data, not
  by the random starting noise — a model trained on cars reveals cars, one
  trained on cities reveals street scenes.

## Example

![A car image progressively emerging from random noise across six denoising steps, each labelled "Step N", with arrows captioned "each arrow = one denoise step"](images/diffusion-denoise-example.svg)

Every arrow is one pass of the denoiser. Early steps barely change anything;
by the last couple of steps the shape is already locked in and only fine
detail is being added.

## How it's used

| Term | Role |
|---|---|
| [Noise injection](glossary.md#noise-injection-) | The starting point: a canvas of random values, not yet anything. |
| [Denoising](glossary.md#denoising-appendix-only-) | The repeated predict-and-remove-a-bit-of-noise step that turns that canvas into an image. |
| [Denoising diffusion probabilistic model (DDPM)](glossary.md#denoising-diffusion-probabilistic-model-ddpm-) | The formal recipe behind this: during training, known amounts of noise are added to real images step by step; generation just runs that process backwards. |

```mermaid
flowchart LR
    N["Random noise"] -->|denoise| S1["..."] -->|denoise| S2["..."] -->|denoise| IMG["Coherent image"]
```

## Why it matters for Visionary Studios

- Strength: diffusion models are the current state of the art for
  photorealistic output quality.
- Weakness: many sequential denoising steps make generation
  computationally expensive — the booklet names this as a central
  engineering trade-off, not a minor detail.

## Exam angle

Explain why diffusion models need many sequential steps, and what that
costs computationally; explain the role of the training dataset in
determining output content.

## See also

- [Convolutional neural networks (CNN)](convolutional-neural-networks.md) — the denoiser itself
- [Noise injection](glossary.md#noise-injection-)
- [Denoising diffusion probabilistic model (DDPM)](glossary.md#denoising-diffusion-probabilistic-model-ddpm-)
- [Figure 1 in diagrams.md](diagrams.md#figure-1--diffusion-model-denoising-process) — the booklet's own version of this diagram
- [Full glossary](glossary.md)
