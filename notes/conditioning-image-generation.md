# Conditioning image generation

[Glossary entry](glossary.md#image-generation-): the different ways a
generative model can be given (or not given) a starting input that shapes
what it produces.

## The four main approaches

| Approach | Input given | How much control it gives | Example |
|---|---|---|---|
| [Unconditional](glossary.md#unconditional-) | None | None — model samples freely from what it learned | Abstract/exploratory art, synthetic training data |
| [Text-to-image generation](glossary.md#text-to-image-generation-appendix-only-) | A written description | High over theme/style, loose over exact layout | DALL·E, Stable Diffusion concept art |
| Class-conditional (a form of [Conditional](glossary.md#conditional-)) | A category label | Medium — output is some example of that category | "Generate a dog", "generate a landscape" |
| [Image-to-image translation](glossary.md#image-to-image-translation-) | Another image (sketch, segmentation map, greyscale photo) | High over exact structure/layout | Sketch → realistic render; [segmentation map → photo](segmentation-maps.md) |

```mermaid
flowchart TB
    IG["Image generation"] --> U["Unconditional\n(no input)"]
    IG --> C["Conditional\n(specific input given)"]
    C --> CC["Class label\n(e.g. 'a cat')"]
    C --> TT["Text prompt"]
    C --> IT["Another image\n(image-to-image translation)"]
```

## Adding control to a model that already exists

- ControlNet adds a condition image (edges, depth, a [segmentation map](segmentation-maps.md)
  or a body pose) to a pretrained diffusion model. It keeps the original
  model's weights fixed and trains a copy that is joined to it, so the base
  model's quality is not lost
  ([Zhang, Rao & Agrawala, 2023](https://arxiv.org/abs/2302.05543)).
- Why this matters here: it is a real route to the exact-layout control that
  the image-to-image row above promises.

## Keeping output on-brand

Two extra tools matter once a studio is producing many related images, not
one:

- [Character consistency](glossary.md#character-consistency-) — the same
  recurring character/motif has to look the same across many separate
  generations, not drift each time.
- [Embedding-based approach](glossary.md#embedding-based-approach-appendix-only-) —
  the usual way to get that consistency: represent the character as a
  reusable identity the model can be pointed back at, rather than
  re-describing it in words every time.

## Why it matters for Visionary Studios

- The right approach depends on the brief: full creative freedom
  (unconditional), a themed look (text-to-image), a specific category
  (class-conditional), or an exact layout the client has already signed off
  on (image-to-image translation).
- Brand work usually needs more than one of these at once — e.g. a fixed
  mascot (character consistency) rendered into a specific scene layout
  (image-to-image translation).

## Exam angle

Be ready to classify a described scenario as conditional vs unconditional,
and pick the right conditional sub-type (class label vs. text prompt vs.
image-to-image).

## See also

- [Segmentation maps](segmentation-maps.md) — a concrete worked example of
  image-to-image translation
- [Unconditional](glossary.md#unconditional-) image generation
- [Conditional](glossary.md#conditional-) image generation
- [Full glossary](glossary.md)
