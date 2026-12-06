# IB Computer Science Case Study 2027 — Summary Material

Revision material for the IB Computer Science case study "Generative AI for
image creation—a diffuse vision" (exam code 5527–4420), used for HL/SL
Paper 1 in May and November 2027.

Source document (copyrighted IBO material — not redistributed in this repo,
link only; notes below paraphrase it, they don't quote it):
<https://faq.computersciencewiki.org/images/uploads/d_4_comsc_css_2606_1_e.pdf>

Scenario company: Visionary Studios, a creative design company evaluating
generative AI to produce images for advertising campaigns, concept art and
digital media. They compare
[diffusion models](notes/glossary.md#diffusion-model),
[GANs](notes/glossary.md#generative-adversarial-network-gan)
(HL) and [hybrid models](notes/glossary.md#hybrid-model)
(HL), each offering unique capabilities in
[image generation](notes/glossary.md#image-generation).

## Level notes

- SL: everything except GANs and hybrid models.
- HL: all sections, with GANs, VAEs, flow-based models and hybrid models
  as the deep-focus topics (VAEs/flow-based only need broad understanding).
- Unless marked (HL only) below, a section is examinable at both SL and HL.

## Image generation techniques [📄](notes/conditioning-image-generation.md)

### [Text-to-image generation](notes/glossary.md#text-to-image-generation-appendix-only)

- Generates an image from a text prompt (e.g. DALL·E, Stable Diffusion).
- Lets a user translate a written description into a visual output.
- Good for: concept art, advertising — anything needing a specific theme/style.

### [Conditional](notes/glossary.md#conditional) image generation

Generates images constrained by a specific input, so the output matches a
predefined objective or style. Inputs can be:
- Class labels → class-conditional models generate a specific category
  of image (e.g. "a dog", "a landscape").
- Sketches / [segmentation maps](notes/glossary.md#segmentation-map) [📄](notes/segmentation-maps.md) →
  [image-to-image translation](notes/glossary.md#image-to-image-translation)
  turns one image type into another (sketch → realistic render, black-and-white → colour).

### [Unconditional](notes/glossary.md#unconditional) image generation

- No predefined input at all — the model generates purely from patterns
  learned during training, i.e. it samples from what it learned, unguided.
- Useful for: exploratory/abstract creativity, novel unexpected visuals, and
  generating synthetic training datasets for other AI models.

Exam angle: be ready to classify a described scenario as conditional vs
unconditional, and pick the right conditional sub-type (class label vs
image-to-image).

## Diffusion models (SL + HL) [📄](notes/diffusion-models.md)

- Generate images via an iterative [denoising](notes/glossary.md#denoising-appendix-only) process.
- Start from [noise injection](notes/glossary.md#noise-injection): random noise as the starting point.
- A neural denoiser — typically a [CNN](notes/glossary.md#convolutional-neural-network-cnn) [📄](notes/convolutional-neural-networks.md) — repeatedly refines
  the noisy image over many steps until it becomes a coherent output (see
  [Figure 1 in notes/diagrams.md](notes/diagrams.md#figure-1--diffusion-model-denoising-process)).
- What the model produces is determined by its training data: a model
  trained on animals reveals cats/dogs; trained on cities, it reveals urban
  scenes.
- Strength: photorealistic output quality.
- Weakness: the iterative, step-by-step nature is computationally expensive
  — this is the central engineering trade-off for diffusion models, and a
  named "challenge" in the case study.
- Modern diffusion models formalize this with the [denoising diffusion probabilistic model (DDPM)](notes/glossary.md#denoising-diffusion-probabilistic-model-ddpm): a
  formal model of gradually adding noise (training) and gradually removing it
  (generation).

Exam angle: explain why diffusion models need many sequential steps, and
what that costs computationally; explain the role of the training dataset in
determining output content.

## Generative adversarial networks — GANs (HL only, lines 48–59) [📄](notes/gan-mechanics.md)

Two neural networks trained against each other:

| Network                                                             | Role                                                                                                           |
|----------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| [Generator](notes/glossary.md#generator)             | Takes a [D-dimensional noise vector](notes/glossary.md#d-dimensional-noise-vector) and transforms it into a candidate (fake) image. |
| [Discriminator](notes/glossary.md#discriminator)     | Compares candidate images against real training images and predicts real vs. fake.                            |

- This is the [adversarial dynamic](notes/glossary.md#adversarial-dynamic): the generator improves by
  learning to fool the discriminator; the discriminator improves by learning
  to catch fakes. Training pushes both networks to improve together.
- Strength: produces sharp, high-quality images.
- Weakness: training is unstable and prone to
  [mode collapse](notes/glossary.md#mode-collapse) — the generator
  settles on producing only a narrow range of outputs instead of the full
  diversity of the training data (e.g. it only ever generates one type of
  face). Various mitigation techniques exist for this.

See [Figure 2 in notes/diagrams.md](notes/diagrams.md#figure-2--gan-architecture) for the redrawn architecture diagram.

Exam angle: explain the adversarial training loop in your own words;
define and explain the consequence of mode collapse; this is a classic
"describe how X works" / "explain a problem with X" pairing.

## Hybrid models (HL only, lines 60–75) [📄](notes/hybrid-models.md)

Combine more than one generative approach to overcome a single model's
limitations — better quality, more control over attributes, more flexibility.

- [Variational autoencoders (VAEs)](notes/glossary.md#variational-autoencoder-vae)
  - Learn to represent images in a [latent space](notes/glossary.md#latent-space) [📄](notes/latent-space.md): a compressed,
    organized encoding where similar images sit close together.
  - Generating/modifying images = moving around in or sampling from that
    latent space.
  - Best when: flexibility, experimentation, artistic exploration matter.

- [Flow-based models](notes/glossary.md#flow-based-model)
  - Learn an exact, reversible mapping between random noise and a
    realistic image (no information loss either direction).
  - Because it's reversible, you can trace exactly how a given image was
    formed from its noise origin.
  - Best when: precision, reproducibility, transparency of the generation
    process matter.

- A hybrid model mixes VAEs, flow-based models, GANs and/or diffusion models
  to get more reliable, consistent, high-quality output than any one
  approach alone.

HL note from the booklet: HL students need deep knowledge of diffusion
models, GANs and hybrid models, but only a broad understanding of VAEs
and flow-based models individually (know what they're for and their one key
mechanism — latent space vs. reversible mapping — not deep internals).

## Evaluating generative AI models

Visionary Studios' evaluation criteria (good source of "evaluate/discuss"
exam prompts):

1. Output quality — resolution, photorealism, stylistic coherence with
   project goals.
2. Computational efficiency — can existing infrastructure train/deploy
   the model without unacceptable delay or resource cost?
3. [Training stability](notes/glossary.md#training-stability) [📄](notes/ethics-and-training.md) — some models destabilize easily
   (repetitive/suboptimal output); more stable alternatives may cost more
   time/compute.
4. Flexibility and scalability — adaptable across use cases (ads, concept
   art, branded assets) and scalable to future demand?
5. Consistency — needed for brand identity/artistic coherence:
   - [Character consistency](notes/glossary.md#character-consistency) [📄](notes/conditioning-image-generation.md): same character/motif must look
     uniform across many images;
     [embedding-based approaches](notes/glossary.md#embedding-based-approach-appendix-only)
     help with this.
   - Style adherence: conditional/text-to-image models must keep
     generated output aligned to the prompt's intended style.

## Ethical and legal considerations [📄](notes/ethics-and-training.md)

1. [Dataset curation](notes/glossary.md#dataset-curation) — training data must be vetted to exclude
   copyrighted material and satisfy IP law.
2. Bias and fairness — datasets must be checked for biases that would
   cause exclusionary or inaccurate representation in outputs.
3. Transparency and AI disclosure — Visionary Studios needs clear policy
   on disclosing AI-generated content to clients/audiences to preserve trust.

## Challenges faced (as framed by the booklet)

SL + HL:
- Managing the iterative denoising process in diffusion models and its
  computational cost for photorealistic images.
- Navigating ethical issues of large training datasets — IP and
  [bias mitigation](notes/glossary.md#bias-mitigation) specifically.

HL only:
- Balancing generator vs. discriminator performance in GANs to get realistic
  images (i.e. avoiding instability/mode collapse in practice).
- Evaluating how a hybrid model could balance the strengths/weaknesses of
  VAEs, GANs, flow-based models and diffusion models.

These four bullets are effectively the examiners' hint list for likely
essay/short-answer themes — see [notes/exam-prep.md](notes/exam-prep.md).

## Further study material

- [notes/glossary.md](notes/glossary.md) — short definitions for every term the booklet
  italicizes on first mention (plus 3 appendix-only terms), linked inline above.
- [notes/diagrams.md](notes/diagrams.md) — redrawn versions of Figure 1 (diffusion denoising) and
  Figure 2 (GAN architecture) as Mermaid diagrams, plus a model-comparison table.
- [notes/exam-prep.md](notes/exam-prep.md) — likely question angles, command terms, and a
  self-test checklist.
- [notes/segmentation-maps.md](notes/segmentation-maps.md) — one-page deep dive on
  segmentation maps (linked via 📄 at its mention above).
- [notes/diffusion-models.md](notes/diffusion-models.md) — one-page deep dive on diffusion
  models, DDPM, denoising and noise injection, with a worked noise→image example
  (linked via 📄 at its mention above).
- [notes/conditioning-image-generation.md](notes/conditioning-image-generation.md) — one-page
  comparison of unconditional, text-to-image, class-conditional and
  image-to-image generation, plus character consistency (linked via 📄 at
  its mentions above).
- [notes/ethics-and-training.md](notes/ethics-and-training.md) — distinguishes dataset
  curation, bias mitigation and training stability (linked via 📄 at its
  mentions above).
- [notes/convolutional-neural-networks.md](notes/convolutional-neural-networks.md) — one-page
  explanation of CNNs with a sliding-filter example, and why they're the
  usual choice of denoiser (linked via 📄 at its mention above).
- [notes/latent-space.md](notes/latent-space.md) — one-page explanation of latent space
  with a toy 2D face-cluster example (linked via 📄 at its mention above).
- [notes/gan-mechanics.md](notes/gan-mechanics.md) — generator/discriminator mechanics
  and a worked mode-collapse example (linked via 📄 at its mention above).
- [notes/hybrid-models.md](notes/hybrid-models.md) — compares GAN, diffusion, VAE and
  flow-based strengths/weaknesses and why hybrids combine them (linked via
  📄 at its mention above).
