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

## Start here

This page has three parts: a quick orientation (this section plus the
[mind map](#mind-map)), the case-study summary itself from
[Image generation techniques](#image-generation-techniques-) down, then
two reference tables — the [topic map](#topic-map) and
[revision and exam tools](#revision-and-exam-tools) — at the very end.

| You see | Meaning |
|---|---|
| A linked term in the summary | That term's definition in the [glossary](notes/glossary.md) |
| 📄 after a heading or term | A one-page concept deep dive, or an essay challenge page |
| (HL only) | Not examinable at SL — SL students can skip it |

Suggested study path (the [front page](index.md) lists every page in
learning order, so a CNN comes before diffusion and the models come before
the hybrids that combine them):

1. Read the [exam format](notes/exam-format.md) page: Section B is a short
   run of questions ending in one long evaluative part, not only an essay.
2. Read the summary sections below, top to bottom.
3. Open a 📄 concept page wherever a topic needs more than the summary
   gives (see the [topic map](#topic-map)).
4. Learn the vocabulary and figures: [glossary](notes/glossary.md) and
   [diagrams](notes/diagrams.md).
5. Prepare for the long evaluative question: the four challenge pages, then
   the [evidence cheat sheet](notes/essay-evidence-cheat-sheet.md) and the
   [worked essay answers](notes/worked-essay-answers.md).
6. Test yourself: [practice questions](notes/practice-questions.md) cold,
   then the [mark scheme](notes/practice-mark-scheme.md), then the
   [self-test checklist](notes/exam-prep.md#self-test-checklist).

## Mind map

How the case study's topics connect. Orange boxes are HL only; + marks a
strength, − a weakness.

```mermaid
flowchart TB
    root(("Generative AI<br>for image creation"))

    root --> IG["Image generation techniques"]
    IG --> IGd["Text-to-image<br>Conditional: class labels, sketches,<br>segmentation maps (image-to-image)<br>Unconditional"]

    root --> DM["Diffusion models"]
    DM --> DMd["Noise injection, then iterative<br>denoising by a CNN (DDPM)<br>+ photorealistic<br>− many steps, high compute cost"]

    root --> GAN["GANs"]
    GAN --> GANd["Generator vs. discriminator<br>(adversarial dynamic)<br>+ sharp images, fast generation<br>− unstable training, mode collapse"]

    root --> HY["Hybrid models"]
    HY --> HYd["VAEs: latent space<br>Flow-based: reversible mapping<br>Combine to balance strengths"]

    root --> EV["Evaluation criteria"]
    EV --> EVd["Output quality, efficiency,<br>training stability, flexibility<br>and scalability, consistency"]

    root --> ET["Ethics and law"]
    ET --> ETd["Dataset curation and IP<br>Bias mitigation<br>AI disclosure"]

    root --> CH["Essay challenges"]
    CH --> CHd["Diffusion cost<br>Dataset ethics<br>GAN balance (HL)<br>Hybrid trade-offs (HL)"]

    classDef hl fill:#fde2c8,stroke:#c46a1a,color:#000
    class GAN,GANd,HY,HYd hl
```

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
- Real-world example: NVIDIA's
  [StyleGAN](https://arxiv.org/abs/1812.04948) — samples a random face
  with no text/label/sketch input at all, used for royalty-free stock
  imagery and privacy-safe synthetic data.

## Diffusion models (SL + HL) [📄](notes/diffusion-models.md)

- Generate images via an iterative [denoising](notes/glossary.md#denoising-appendix-only) process.
- Start from [noise injection](notes/glossary.md#noise-injection): random noise as the starting point.
- A neural denoiser — typically a [CNN](notes/glossary.md#convolutional-neural-network-cnn) [📄](notes/convolutional-neural-networks.md) [layers and settings 📄](notes/cnn-architecture.md) — repeatedly refines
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
  approach alone. See [the model comparison table in diagrams.md](notes/diagrams.md#model-comparison-revision-table)
  for all five side by side.

HL note from the booklet: HL students need deep knowledge of diffusion
models, GANs and hybrid models, but only a broad understanding of VAEs
and flow-based models individually (know what they're for and their one key
mechanism — latent space vs. reversible mapping — not deep internals).

## Evaluating generative AI models [📄](notes/model-evaluation-metrics.md)

Visionary Studios' evaluation criteria (good source of "evaluate/discuss"
exam prompts):

1. Output quality — resolution, photorealism, stylistic coherence with
   project goals.
2. Computational efficiency [📄](notes/ml-hardware.md) — can existing infrastructure train/deploy
   the model without unacceptable delay or resource cost?
3. [Training stability](notes/glossary.md#training-stability) [📄](notes/ethics-and-training.md) — some models destabilize easily
   (repetitive/suboptimal output); more stable alternatives may cost more
   time/compute.
4. Flexibility and scalability — adaptable across use cases (ads, concept
   art, branded assets), and able to handle growing demand (more volume,
   more clients, higher resolution) without compute cost becoming
   unaffordable — see [diffusion cost](notes/challenge-diffusion-cost.md)
   for how that cost scales.
5. Consistency — needed for brand identity/artistic coherence:
   - [Character consistency](notes/glossary.md#character-consistency) [📄](notes/conditioning-image-generation.md): same character/motif must look
     uniform across many images;
     [embedding-based approaches](notes/glossary.md#embedding-based-approach-appendix-only)
     help with this.
   - Style adherence: conditional/text-to-image models must keep
     generated output aligned to the prompt's intended style.

## Ethical and legal considerations [📄](notes/ethics-and-training.md) [📄](notes/ml-ethics-checklist.md)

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
  [📄](notes/challenge-diffusion-cost.md)
- Navigating ethical issues of large training datasets — IP and
  [bias mitigation](notes/glossary.md#bias-mitigation) specifically.
  [📄](notes/challenge-dataset-ethics.md)

HL only:
- Balancing generator vs. discriminator performance in GANs to get realistic
  images (i.e. avoiding instability/mode collapse in practice).
  [📄](notes/challenge-gan-balance.md)
- Evaluating how a hybrid model could balance the strengths/weaknesses of
  VAEs, GANs, flow-based models and diffusion models.
  [📄](notes/challenge-hybrid-tradeoffs.md)

These four bullets are effectively the examiners' hint list for likely
essay/short-answer themes — see [notes/exam-prep.md](notes/exam-prep.md).

## Topic map

Every summary section, with the pages that go deeper on it.

| Summary section | Level | Concept pages 📄 | Essay challenge page | Also see |
|---|---|---|---|---|
| [Image generation techniques](#image-generation-techniques-) | SL + HL | [Conditioning image generation](notes/conditioning-image-generation.md), [Segmentation maps](notes/segmentation-maps.md) | — | [Conditional vs. unconditional chart](notes/diagrams.md#conditional-vs-unconditional-generation-quick-reference) |
| [Diffusion models](#diffusion-models-sl--hl-) | SL + HL | [Diffusion models](notes/diffusion-models.md), [Convolutional neural networks](notes/convolutional-neural-networks.md), [CNN architecture](notes/cnn-architecture.md) (Theme A bridge), [Hardware and cloud](notes/ml-hardware.md) (Theme A bridge) | [Diffusion cost](notes/challenge-diffusion-cost.md) | [Figure 1](notes/diagrams.md#figure-1--diffusion-model-denoising-process) |
| [GANs](#generative-adversarial-networks--gans-hl-only-lines-4859-) | HL only | [GAN mechanics](notes/gan-mechanics.md) | [GAN balance](notes/challenge-gan-balance.md) | [Figure 2](notes/diagrams.md#figure-2--gan-architecture) |
| [Hybrid models](#hybrid-models-hl-only-lines-6075-) (VAEs, flow-based) | HL only | [Hybrid models](notes/hybrid-models.md), [Latent space](notes/latent-space.md) | [Hybrid trade-offs](notes/challenge-hybrid-tradeoffs.md) | [Model comparison table](notes/diagrams.md#model-comparison-revision-table) |
| [Evaluating generative AI models](#evaluating-generative-ai-models-) | SL + HL | [Ethics and training](notes/ethics-and-training.md) (training stability), [Conditioning image generation](notes/conditioning-image-generation.md) (consistency), [Model evaluation metrics](notes/model-evaluation-metrics.md) (Theme A bridge) | — | [Model comparison table](notes/diagrams.md#model-comparison-revision-table) |
| [Ethical and legal considerations](#ethical-and-legal-considerations--) | SL + HL | [Ethics and training](notes/ethics-and-training.md), [ML ethics checklist](notes/ml-ethics-checklist.md) (Theme A bridge) | [Dataset ethics](notes/challenge-dataset-ethics.md) | — |
| [Challenges faced](#challenges-faced-as-framed-by-the-booklet) | SL + HL (first two), HL only (last two) | — | All four pages above | [Essay technique](notes/exam-prep.md#long-evaluative-question-6-marks-sl--12-marks-hl) |

## Revision and exam tools

| Page | What's in it | When to use it |
|---|---|---|
| [Exam format](notes/exam-format.md) | Paper 1 and Section B structure, mark patterns, command terms and how much to write | Before anything else |
| [Machine learning fundamentals](notes/ml-fundamentals.md) | Types of learning, perceptron and networks, data preprocessing, model selection (Theme A bridge) | Before the CNN and diffusion pages |
| [Glossary](notes/glossary.md) | Every case-study term, SL + HL first, then HL only | Any time you meet an unfamiliar word |
| [Diagrams](notes/diagrams.md) | Redrawn booklet figures, a five-model comparison table, a conditional vs. unconditional chart | Learning the models; drawing a diagram in an answer |
| [Exam prep](notes/exam-prep.md) | How Paper 1 uses the case study, command terms, essay technique, cause→effect chains, self-test checklist | Before starting practice |
| [Essay evidence cheat sheet](notes/essay-evidence-cheat-sheet.md) | Every figure and named study from the four challenge pages, with what each proves | Final essay revision |
| [Worked essay answers](notes/worked-essay-answers.md) | One model 6- or 12-mark answer per challenge, split by mark allocation | After drafting your own answer |
| [Practice questions](notes/practice-questions.md) | Short questions (SL + HL, HL only) and essay questions | Attempt cold, under time |
| [Practice mark scheme](notes/practice-mark-scheme.md) | Marking points for the practice questions | Only after attempting them |
