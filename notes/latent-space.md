# Latent space (HL only)

[Glossary entry](glossary.md#latent-space-): a compressed, organized
representation of data learned by a model (e.g. a VAE), where similar
images are placed close together.

## What it looks like

- Think of it as a map where every point stands for one possible image.
- Images that look alike end up near each other on the map; very
  different-looking images end up far apart.
- Each point's position is just a short list of numbers (a vector) — not
  literally meaningful axes with units, just learned dimensions that
  happen to correlate with visual traits.
- Because positions are vectors, "how similar are these two images?" can
  be answered just by comparing their positions (e.g. with a dot product) —
  no need for anything beyond that.

## Example

![A toy 2D map of simple face icons arranged so similar-looking faces sit near each other: smile intensity increasing left to right, age-looking increasing bottom to top](images/latent-space-example.svg)

Faces next to each other on this toy map differ only slightly; faces far
apart differ a lot. A real latent space has far more than two dimensions
and the dimensions aren't hand-labelled like this — but the underlying
idea, nearby = similar, is exactly the same.

## How it's used

| Role | Explanation |
|---|---|
| Compression | A full image is reduced to a short vector of numbers — the "latent code". |
| Organization | Similar inputs end up with nearby codes, automatically, from training. |
| Generation | Pick *any* point in the space — even one never seen in training — and decode it into a brand-new image. |
| Exploration | Moving smoothly from one point to a nearby one produces a smooth transition between the two images. |

## Why it matters for Visionary Studios

- Lets a designer explore variations by nudging around in the latent space
  rather than redescribing an image from scratch each time.
- This is exactly why the booklet says VAEs suit "flexibility,
  experimentation, artistic exploration" — the latent space is what makes
  that possible.

## See also

- [Variational autoencoder (VAE)](glossary.md#variational-autoencoder-vae-)
- [Full glossary](glossary.md)
