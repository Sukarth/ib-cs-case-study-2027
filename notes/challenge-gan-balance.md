# Challenge: balancing GAN training (HL only)

HL only — 12 marks. Booklet framing: balancing generator vs. discriminator
performance in GANs to get realistic images.

Background: [GAN mechanics](gan-mechanics.md). This page is about the
balancing act, not the architecture itself.

## Why this is a genuine trade-off

### The compensating advantage: why accept this instability risk at all

- GANs train directly on a collection of real images with no labels
  attached — the generator/discriminator setup supplies its own training
  signal, so GANs don't need a labeled dataset the way a classifier would
  ([Radford, Metz & Chintala, 2015](#src-dcgan)).
- The learning signal comes from the competition itself: each network's
  feedback is derived from the contest with the other, which is why
  extensive human annotation isn't needed ([Creswell et al., 2018](#src-creswell)).
- That's the other half of the trade-off this page is about: the
  instability below is the price paid for *not* needing labeled data,
  not an unavoidable cost with no upside.

### The mechanism: why training two competing networks at once is unstable

- Generator and discriminator optimize *opposing* objectives at the same
  time, not in turns with a stable target.
- GANs are built on game theory, whereas most other generative approaches
  are plain optimization problems; that's the root of their distinctive
  training difficulties ([Goodfellow et al., 2020](#src-goodfellow-cacm)).
- Three recurring problems are mode collapse, vanishing gradients (the
  generator's feedback signal fades to almost nothing) and low-quality
  output ([Cohen & Giryes, 2022](#src-cohen-giryes)).
- Surveys trace these training problems to three design choices: the
  network architecture, the objective (loss) function, and the choice of
  optimization algorithm — so fixes also come in those three kinds
  ([Saxena & Cao, 2021](#src-saxena-cao)).
- Discriminator too strong, too early → it rejects everything the
  generator produces, giving the generator no useful signal to learn from.
- Generator "wins" too easily → it settles on whichever output reliably
  fools the current discriminator and stops exploring further ([mode
  collapse](glossary.md#mode-collapse-)).

### Quantifying/measuring the problem

| Tool | What it measures | Limitation | Source |
|---|---|---|---|
| Inception Score (earlier metric) | How confidently and variedly a pretrained classifier labels the generated images | Correlates poorly with actual human judgment of quality, and can be fooled by crude manipulations — not a reliable way to catch mode collapse | [Barratt & Sharma (2018)](#src-inception-score) |
| Fréchet Inception Distance (FID) | How closely the *distribution* of generated images matches real data — mode collapse shows up as poor FID even when individual images look sharp, because diversity is part of what FID checks | A real improvement on Inception Score, but still a proxy measure, not a perfect substitute for human judgment | [Heusel, Ramsauer, Unterthiner, Nessler & Hochreiter (2017)](#src-ttur) |

### Named stabilization techniques, their mechanism, and their trade-off

A useful way to organize an answer is by what the fix changes
([Saxena & Cao, 2021](#src-saxena-cao) structure the field this way). The
placement of each technique below is by its mechanism, so treat it as a
study aid rather than the survey's own classification.

| What the fix changes | Techniques below |
|---|---|
| The objective (loss) function | Wasserstein loss, WGAN-GP, feature matching, one-sided label smoothing |
| The network architecture | Spectral normalization, minibatch discrimination |
| The optimization algorithm | TTUR (different learning rates) |

| Technique | Mechanism | Trade-off | Source |
|---|---|---|---|
| Wasserstein loss (WGAN) | Replaces the standard GAN loss with a distance measure (Wasserstein/Earth-mover distance) that gives smoother training gradients | Reports improved stability and no observed mode collapse, but needs its own careful implementation | [Arjovsky, Chintala & Bottou (2017)](#src-wgan) |
| WGAN-GP (gradient penalty) | Replaces WGAN's weight clipping with a penalty on the gradient norm of the discriminator, fixing convergence issues clipping could still cause | Stable across a wider range of architectures than plain WGAN, but adds a second loss term to tune | [Gulrajani, Ahmed, Arjovsky, Dumoulin & Courville (2017)](#src-wgan-gp) |
| Spectral normalization | Constrains the discriminator's weight matrices so its Lipschitz constant stays bounded — directly limiting how "sharp"/overpowered its gradients can get | Low extra compute cost, but is one piece of the puzzle, not a complete fix alone | [Miyato, Kataoka, Koyama & Yoshida (2018)](#src-spectral-norm) |
| Two Time-Scale Update Rule (TTUR) | Uses a different learning rate for the generator than the discriminator, so neither out-paces the other | Simple to apply, but now two learning rates need tuning instead of one | [Heusel et al. (2017)](#src-ttur) |
| Minibatch discrimination | Lets the discriminator compare examples *within* a batch against each other, instead of judging each in isolation, so it can penalize a generator that outputs low-diversity batches | Directly targets mode collapse, but adds per-batch comparison cost to the discriminator | [Salimans, Goodfellow, Zaremba, Cheung, Radford & Chen (2016)](#src-improved-gan) |
| One-sided label smoothing | Trains the discriminator against a softened target for real images (a value such as 0.9 instead of 1) and leaves the target for fake images at 0, so the discriminator cannot become over-confident | Cheap to apply, but it adds one more number to tune | [Salimans et al. (2016)](#src-improved-gan) |
| Feature matching | Gives the generator a new objective: match the average activations of an intermediate discriminator layer on real vs. generated batches, instead of chasing the discriminator's final verdict directly | Prevents the generator from overfitting to the current discriminator, but is a softer, less direct signal than fooling the discriminator outright | [Salimans et al. (2016)](#src-improved-gan) |

### GAN variants worth naming in an essay

Useful for HL breadth: each variant changes *what* the two networks are
trained on, but the generator-vs-discriminator balance problem stays.

| Variant | What it changes | Source |
|---|---|---|
| Conditional GAN (cGAN) | Feeds extra data (e.g. a class label) into both the generator and the discriminator, so output can be steered | [Mirza & Osindero (2014)](#src-cgan) |
| CycleGAN | Translates images between two styles/categories without paired examples, adding a cycle-consistency loss on top of the adversarial one | [Zhu, Park, Isola & Efros (2017)](#src-cyclegan) |
| StyleGAN | Redesigns the generator to separate high-level attributes from fine random detail, giving scale-specific control and better quality scores | [Karras, Laine & Aila (2018)](#src-stylegan) |

### Comparison to an alternative architecture

- For a side-by-side treatment of GANs, VAEs and diffusion models in one
  place, see [Prince (2023)](#src-prince); for how GANs compare with other
  generative models, see [Goodfellow (2016)](#src-goodfellow-tutorial).

| Factor | GAN | Diffusion model (for comparison) |
|---|---|---|
| Generation speed | Single forward pass | Many sequential steps (see [diffusion cost challenge](challenge-diffusion-cost.md)) |
| Training stability | Can be unstable without the techniques above | Generally more stable, at a higher compute cost |
| Main failure mode | Mode collapse | Expensive, slow generation |

### Business consequence for Visionary Studios

- Unstable training wastes compute budget if a run needs restarting or
  re-tuning — a direct cost, not just an inconvenience.
- Mode collapse directly threatens the business case: a client commissioning
  concept art wants a *range* of ideas, not repeats.
- A quantitative check (e.g. FID) during evaluation, not just eyeballing
  outputs, catches mode collapse before it reaches a client.

```mermaid
flowchart LR
    G["Generator"] -->|fools| D["Discriminator"]
    D -->|catches fakes, improves| G
    D -->|too strong too early| Stall["Generator stalls"]
    G -->|wins too easily| MC["Mode collapse"]
    MC -->|detected by| FID["Poor FID score"]
```

## How to structure an essay answer

| Step | What's expected (HL, 12 marks) |
|---|---|
| Define (~2 marks) | Adversarial dynamic, mode collapse |
| Explain the mechanism (~4 marks) | Why instability specifically arises from training two competing networks at once |
| Discuss with evidence (~4 marks) | A named mitigation technique (e.g. Wasserstein loss, spectral normalization) and what trade-off it introduces; optionally, how FID gives a quantitative way to detect the problem, or naming fixes from more than one lever (loss, architecture, optimizer) for breadth |
| Evaluate/recommend (~2 marks) | A recommendation for Visionary Studios, weighing diverse creative output against training time/engineering complexity |

## Credible sources

- <a id="src-goodfellow"></a>**[Generative Adversarial Networks](https://arxiv.org/abs/1406.2661)** — Goodfellow et al. (2014): the original paper defining the generator/discriminator setup this challenge is about.
- <a id="src-dcgan"></a>**[Unsupervised Representation Learning with Deep Convolutional Generative Adversarial Networks](https://arxiv.org/abs/1511.06434)** — Radford, Metz & Chintala (2015): demonstrates GANs as a strong approach to learning from image data with no labels attached.
- <a id="src-inception-score"></a>**[A Note on the Inception Score](https://arxiv.org/abs/1801.01973)** — Barratt & Sharma (2018): shows the Inception Score "fails to provide useful guidance when comparing models," motivating the move to FID.
- <a id="src-wgan"></a>**[Wasserstein GAN](https://arxiv.org/abs/1701.07875)** — Arjovsky, Chintala & Bottou (2017): a widely cited fix that improves training stability and reports no observed mode collapse.
- <a id="src-wgan-gp"></a>**[Improved Training of Wasserstein GANs](https://arxiv.org/abs/1704.00028)** — Gulrajani, Ahmed, Arjovsky, Dumoulin & Courville (2017): replaces WGAN's weight clipping with a gradient penalty (WGAN-GP) for more stable convergence.
- <a id="src-improved-gan"></a>**[Improved Techniques for Training GANs](https://arxiv.org/abs/1606.03498)** — Salimans, Goodfellow, Zaremba, Cheung, Radford & Chen (2016): introduces minibatch discrimination, feature matching and one-sided label smoothing (smoothing only the real-image label, not the fake one) as stabilisation techniques.
- <a id="src-spectral-norm"></a>**[Spectral Normalization for Generative Adversarial Networks](https://arxiv.org/abs/1802.05957)** — Miyato, Kataoka, Koyama & Yoshida (2018): a specific, low-cost technique that bounds the discriminator's Lipschitz constant to stabilize training.
- <a id="src-ttur"></a>**[GANs Trained by a Two Time-Scale Update Rule Converge to a Local Nash Equilibrium](https://arxiv.org/abs/1706.08500)** — Heusel, Ramsauer, Unterthiner, Nessler & Hochreiter (2017): introduces the FID metric and the TTUR balancing technique.
- <a id="src-wiatrak"></a>**[Stabilizing Generative Adversarial Networks: A Survey](https://arxiv.org/abs/1910.00927)** — Wiatrak, Albrecht & Nystrom (2019): surveys the range of techniques developed specifically to address this balance problem.
- <a id="src-saxena-cao"></a>**[Generative Adversarial Networks (GANs Survey): Challenges, Solutions, and Future Directions](https://arxiv.org/abs/2005.00065)** — Saxena & Cao (2021, ACM Computing Surveys): survey organized around GAN training challenges (mode collapse, non-convergence, instability) and their solutions, grouped as re-engineered architectures, new objective functions and alternative optimization algorithms.
- <a id="src-prince"></a>**[Understanding Deep Learning](https://udlbook.github.io/udlbook/)** — Prince (2023, MIT Press): free-to-read textbook with separate chapters on GANs, normalizing flows, VAEs and diffusion models, so the architectures can be compared in one consistent treatment.
- <a id="src-creswell"></a>**[Generative Adversarial Networks: An Overview](https://arxiv.org/abs/1710.07035)** — Creswell, White, Dumoulin, Arulkumaran, Sengupta & Bharath (2018, IEEE Signal Processing Magazine): review that explains GANs through familiar analogies, notes they learn without extensively annotated data, and flags open challenges.
- <a id="src-cohen-giryes"></a>**[Generative Adversarial Networks](https://arxiv.org/abs/2203.00667)** — Cohen & Giryes (2022): textbook chapter covering how GANs work and their inherent training problems (mode collapse, vanishing gradients, low-quality images), then loss- and architecture-variant fixes.
- <a id="src-goodfellow-cacm"></a>**[Generative adversarial networks](https://doi.org/10.1145/3422622)** — Goodfellow et al. (2020, Communications of the ACM, vol. 63 no. 11, open access): overview by the original authors; stresses that GANs rest on game theory while most generative models rest on optimization.
- <a id="src-goodfellow-tutorial"></a>**[NIPS 2016 Tutorial: Generative Adversarial Networks](https://arxiv.org/abs/1701.00160)** — Goodfellow (2016): tutorial on why generative modeling matters, how GANs work and how they compare with other generative models.
- <a id="src-cgan"></a>**[Conditional Generative Adversarial Nets](https://arxiv.org/abs/1411.1784)** — Mirza & Osindero (2014): introduces the conditional GAN, where extra data is fed to both networks to control what is generated.
- <a id="src-cyclegan"></a>**[Unpaired Image-to-Image Translation using Cycle-Consistent Adversarial Networks](https://arxiv.org/abs/1703.10593)** — Zhu, Park, Isola & Efros (2017): CycleGAN, translating images between domains without paired training examples.
- <a id="src-stylegan"></a>**[A Style-Based Generator Architecture for Generative Adversarial Networks](https://arxiv.org/abs/1812.04948)** — Karras, Laine & Aila (2018): StyleGAN, a redesigned generator for high-resolution, controllable image synthesis.

## See also

- [GAN mechanics](gan-mechanics.md)
- [Challenge: diffusion models' computational cost](challenge-diffusion-cost.md) — a comparison point: a different architecture, a different trade-off
- [Full glossary](glossary.md)
