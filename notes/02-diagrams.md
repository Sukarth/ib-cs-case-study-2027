# Diagrams

Redrawn versions of the booklet's figures, plus a model-comparison table for
quick revision. Render the Mermaid blocks with any Mermaid-capable viewer
(e.g. `ob-mermaid`, or paste into a Mermaid live editor).

## Figure 1 — Diffusion model denoising process

The booklet shows a strip of 8 images going from pure noise to a coherent
photo (a truck in one example, an aeroplane in another), with a "denoise"
step between each pair.

```mermaid
flowchart LR
    N0["Pure noise"] -->|denoise| N1["Mostly noise"]
    N1 -->|denoise| N2["Faint structure"]
    N2 -->|denoise| N3["Rough shape"]
    N3 -->|denoise| N4["Emerging detail"]
    N4 -->|denoise| N5["Recognizable object"]
    N5 -->|denoise| N6["Sharper detail"]
    N6 -->|denoise| N7["Coherent photorealistic image"]
```

Key points:
- Each "denoise" arrow = one pass of the **neural denoiser** (a
  [CNN](01-glossary.md#convolutional-neural-network-cnn)).
- The denoiser is trained to predict and remove a bit more noise each step.
- **Content** is set by the training dataset, not the starting noise (the
  noise is just a random seed).

## Figure 2 — GAN architecture

```mermaid
flowchart LR
    V["D-dimensional noise vector"] --> G["Generator network"]
    G --> F["Fake images"]
    R["Real images\n(training data)"] --> D["Discriminator network"]
    F --> D
    D --> L["Predicted labels\n(real / fake)"]
    L -.->|trains| G
    L -.->|trains| D
```

Reading it:
- Generator only ever sees noise.
- Discriminator sees both real and fake images and must tell them apart.
- Dotted lines = prediction error flowing back to improve **both** networks —
  that feedback loop is the
  "[adversarial dynamic](01-glossary.md#adversarial-dynamic)".

## Model comparison (revision table)

| Model                                                                       | Input                                                  | Core mechanism                                         | Strength                                          | Weakness / risk                                            | Level            |
|--------------------------------------------------------------------------------|-------------------------------------------------------------|------------------------------------------------------------|-------------------------------------------------------|------------------------------------------------------------------|---------------------|
| [Diffusion model](01-glossary.md#diffusion-model)               | Random noise (+ optional prompt)                       | Iterative denoising via CNN                             | Photorealistic quality                            | Computationally expensive (many steps)                     | SL+HL             |
| [GAN](01-glossary.md#generative-adversarial-network-gan)      | [D-dimensional noise vector](01-glossary.md#d-dimensional-noise-vector) | Generator vs. discriminator, trained adversarially      | Sharp, high-quality images, fast single-pass generation | Unstable training; [mode collapse](01-glossary.md#mode-collapse) | HL                |
| [VAE](01-glossary.md#variational-autoencoder-vae)             | Data encoded into [latent space](01-glossary.md#latent-space) | Encode → latent space → decode                          | Flexible, good for creative exploration           | Outputs can be blurrier than GAN/diffusion                  | HL (broad only)   |
| [Flow-based model](01-glossary.md#flow-based-model)            | Random noise                                           | Exact, reversible noise ↔ image mapping                 | Precise, reproducible, traceable                  | Architectural constraints limit flexibility vs. other approaches | HL (broad only)   |
| [Hybrid model](01-glossary.md#hybrid-model)                     | Varies                                                 | Combines ≥2 of the above                                | Best of combined strengths; more reliable/consistent | More complex to build and train                            | HL                |

## Conditional vs. unconditional generation (quick reference)

```mermaid
flowchart TB
    IG["Image generation"] --> C["Conditional\n(specific input given)"]
    IG --> U["Unconditional\n(no input, pure learned patterns)"]
    C --> CC["Class-conditional\n(generate a given category)"]
    C --> IT["Image-to-image translation\n(sketch to render, B/W to colour)"]
```
