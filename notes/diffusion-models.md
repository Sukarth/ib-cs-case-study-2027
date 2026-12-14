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

## A one-dimensional picture

The class lecture slides (Jarmo Hurri) show the whole idea on one number
instead of a whole image. The number is a colour hue, and the training data
is a mix of reds and greens.

| Stage | What happens in the demo |
|---|---|
| Training | Small amounts of random noise are added to the hue, one step at a time, until the original colour is lost |
| What is learned | A neural network learns to undo one step: given a slightly noisier value, where did it most likely come from |
| Generating | Start from a random value and take many small learned steps; the value drifts towards red or green, like a guided random walk |
| Why steps must be small | Because each added noise step is a bell curve, the way back is also a bell curve with a single peak, so the network only has to predict where the peak is. A large step breaks that, and the way back would have two peaks (red or green) |

- Code for the demo: [diffusion-demo](https://github.com/ib-computer-science/diffusion-demo) on the class
  GitHub organisation (checked: it exists and matches the slides; it has no README).
- An image is the same thing with millions of numbers instead of one.

## Why the denoiser predicts the noise

- The standard training goal is to predict the noise that was added, not the
  clean image directly. Predicting the noise and predicting where the clean
  value sits are two views of the same task
  ([Weng, 2021](https://lilianweng.github.io/posts/2021-07-11-diffusion-models/)).
- The original DDPM uses 1000 steps. That number is the reason generation is
  slow, covered with figures on the [cost challenge page](challenge-diffusion-cost.md).

## Where the work happens: latent diffusion

- Stable Diffusion does not denoise the full picture. A [VAE](glossary.md#variational-autoencoder-vae-) first
  compresses it, and the denoising runs on the compressed version, which is
  decoded back to an image at the end.
- Size example: a 512 by 512 colour image (786,432 values) becomes a 64 by
  64 grid with 4 channels (16,384 values), 48 times fewer
  ([NVIDIA NeMo documentation](https://docs.nvidia.com/nemo-framework/user-guide/24.09/nemotoolkit/multimodal/text2img/sd.html);
  the 48 is arithmetic on its numbers). The compressed form is called the
  [latent space](latent-space.md).
- The number of denoising steps is a setting, often 50 or 100
  ([Alammar, 2022](https://jalammar.github.io/illustrated-stable-diffusion/)).
- Newer models cut the step count further: see the speed-up techniques in
  [hybrid trade-offs](challenge-hybrid-tradeoffs.md). One example,
  Stable Diffusion 3, is trained with a method called rectified flow, which
  a secondary source says gives straighter paths from noise to image and so
  needs fewer steps
  ([Encord, 2024](https://encord.com/blog/stable-diffusion-3-text-to-image-model/);
  the paper is [Esser et al., 2024](https://arxiv.org/abs/2403.03206)).

## What the model can leak

- Not everything is "new": researchers extracted more than a thousand
  training images, including photos of people and trademarked logos, from
  diffusion models, and found them less private than GANs
  ([Carlini et al., 2023](https://arxiv.org/abs/2301.13188)).
- So "the model only learns patterns, nothing is copied" is too strong.
  It matters for the IP argument in
  [challenge: dataset ethics](challenge-dataset-ethics.md#src-carlini).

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
- [Challenge: diffusion cost](challenge-diffusion-cost.md): the essay page
- [Links](links.md): videos and reading
- [Figure 1 in diagrams.md](diagrams.md#figure-1--diffusion-model-denoising-process) — the booklet's own version of this diagram
- [Full glossary](glossary.md)
