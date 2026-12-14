# Convolutional neural networks (CNN)

[Glossary entry](glossary.md#convolutional-neural-network-cnn-): a neural
network architecture (using convolutional filters over spatial data)
commonly used as the neural denoiser inside diffusion models.

## What it looks like

- Instead of looking at a whole image at once, a CNN scans it with a small
  filter — a window that only sees a few pixels at a time.
- That filter slides across the whole image, checking each small patch for
  a specific pattern (e.g. "is there an edge here?").
- Early layers pick up simple patterns like edges and textures; later
  layers combine those into bigger, more complex shapes and objects.

## Example

![A small filter window sliding across a pixel grid containing a vertical edge, with low activation over plain patches and high activation where the patch contains the edge](images/cnn-filter-example.svg)

The dashed boxes are the filter at three different positions. Over a plain
patch it reports "nothing interesting here"; over the patch straddling the
edge it reports a strong response — that's the pattern it's built to
notice.

## Layer stack: what each layer detects

A CNN isn't one filter — it's many filters per layer (each watching for a
different pattern), stacked into several layers. Each layer's output feeds
into the next, so what gets detected grows more abstract with depth:

| Layer | What it detects | Built from |
|---|---|---|
| 1 | Edges — simple light/dark boundaries | Raw pixels directly |
| 2 | Corners and repeated textures | Combinations of layer 1's edges |
| 3 | Object parts (e.g. a wheel, a panel) | Combinations of layer 2's textures |
| Deeper layers | The whole object | Combinations of layer 3's parts |

![A CNN's layers shown left to right: a raw pixel grid, then three layers of feature-map stacks detecting edges, then corners and textures, then object parts, ending in a recognized object](images/cnn-layer-stack.svg)

This bottom-up build-up — simple local patterns combining into bigger,
more abstract ones — is what makes a CNN "deep": depth isn't just more
computation, it's more levels of abstraction.

## Why it's the right tool for a denoiser

| Property | Why it matters for diffusion models |
|---|---|
| Looks at local patches | Noise and fine detail are local properties — a filter checking nearby pixels is enough to judge "does this bit look like noise?" |
| Same filter reused everywhere | One filter scans the entire image, so the same noise-detection logic applies uniformly across it. |
| Stacks into deeper understanding | Early layers clean up fine noise; later layers (combining many filters' results) help keep the overall image coherent. |

## Why it matters for Visionary Studios

- CNNs are the default choice of denoiser precisely because they're
  efficient at the kind of local, repetitive pattern-checking that
  denoising needs — understanding this justifies *why* diffusion models
  are built the way they are, not just *that* they are.

## See also

- [Diffusion models](diffusion-models.md) — the CNN's role as the
  "neural denoiser" in the overall generation loop
- [Full glossary](glossary.md)
