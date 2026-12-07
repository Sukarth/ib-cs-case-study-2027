# GAN mechanics (HL only)

[Glossary entry](glossary.md#generative-adversarial-network-gan): a
generative architecture made of two competing networks — a generator and a
discriminator — trained together.

## How the two networks interact

| Network | Role |
|---|---|
| [Generator](glossary.md#generator) | Takes a [D-dimensional noise vector](glossary.md#d-dimensional-noise-vector) — a list of D random numbers — and transforms it into a candidate image. |
| [Discriminator](glossary.md#discriminator) | Looks at an image, real or candidate, and predicts whether it's real. |

This is the [adversarial dynamic](glossary.md#adversarial-dynamic): the
generator keeps trying to fool the discriminator, the discriminator keeps
trying to catch fakes, and training pushes both to improve together. See
[Figure 2 in diagrams.md](diagrams.md#figure-2--gan-architecture) for the
full architecture diagram.

## When it goes wrong: mode collapse

[Mode collapse](glossary.md#mode-collapse) is what happens when the
generator finds *one* output that reliably fools the discriminator and
keeps producing minor variations of just that, instead of covering the
full range of the training data.

![Two panels of toy generator outputs: diverse shapes and colours under "healthy training" versus six nearly identical blue circles under "mode collapse"](images/mode-collapse-example.svg)

Both panels represent six outputs from the same generator. On the left,
each output looks meaningfully different — close to what a well-trained
generator should produce. On the right, the generator has settled into
producing the same thing repeatedly.

## Why it matters for Visionary Studios

- Mode collapse directly threatens the business case: a client commissioning
  generative concept art wants a *range* of ideas, not six near-copies of
  the same image.
- The booklet names "balancing generator vs. discriminator performance" as
  one of its central HL challenges — mode collapse is what that balance
  failing looks like in practice.

## See also

- [Diffusion models](diffusion-models.md) — a different architecture with a
  different training-stability profile, useful for comparison
- [Full glossary](glossary.md)
- [Generative Adversarial Networks](https://www.youtube.com/watch?v=OW_2zFqQ1TA) — Taylor Sparks: introductory video walking through the GAN architecture
