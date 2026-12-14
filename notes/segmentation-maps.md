# Segmentation maps

[Glossary entry](glossary.md#segmentation-map-): an input image where regions are
labelled/divided by category, used to condition image generation.

## What it looks like

- Same size/shape as the target image, but every pixel or region is replaced
  by a category label instead of real colour/texture — like a "paint by
  numbers" version of a scene.
- Typical categories in a street scene: road, sky, building, vehicle,
  pedestrian — each shown as a flat block of colour standing in for "this
  region is a road", etc.
- Can be drawn by hand (concept layout) or produced automatically from an
  existing photo (automatic scene labelling).

## Example

![A flat-colour segmentation map of a toy street scene (blue sky, red building, gray road, green tree) next to a stylized generated image that fills in the same layout with texture and detail](images/segmentation-map-example.svg)

The map on the left only assigns a category to each region — it carries no
texture or lighting. The model's job is to turn that into the image on the
right: same layout, now filled in with plausible detail.

## How it's used

| Role | Explanation |
|---|---|
| Conditioning input | The map tells the model what goes where, not what it should look like in detail. |
| Model's job | Fill in realistic texture, lighting and detail inside each labelled region. |
| Technique family | A form of [image-to-image translation](glossary.md#image-to-image-translation-), under [conditional](glossary.md#conditional-) image generation. |

```mermaid
flowchart LR
    SM["Segmentation map\n(labelled regions: road, sky, building, ...)"] --> M["Conditional generation model"]
    M --> IMG["Photorealistic image\nmatching that exact layout"]
```

## Why it matters for Visionary Studios

- Gives precise control over composition and layout, while the model
  handles photorealism — useful for advertising shots with a fixed
  framing/product placement.
- The same map can be reused with different style prompts to produce many
  on-brand variations without redrawing the layout each time.

## See also

- [Conditioning image generation](conditioning-image-generation.md) — the
  general concept this is one worked example of
- [Image-to-image translation](glossary.md#image-to-image-translation-)
- [Conditional](glossary.md#conditional-) image generation
- [Full glossary](glossary.md)
