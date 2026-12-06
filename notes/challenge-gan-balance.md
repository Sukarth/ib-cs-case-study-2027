# Challenge: balancing GAN training (HL only)

HL only — 12 marks. Booklet framing: balancing generator vs. discriminator
performance in GANs to get realistic images.

Background: [GAN mechanics](gan-mechanics.md). This page is about the
balancing act, not the architecture itself.

## Why this is a genuine trade-off

| Imbalance | What happens | Consequence |
|---|---|---|
| Discriminator too strong, too early | Generator gets no useful signal to improve from | Generator stalls |
| Generator "wins" too easily | Generator exploits one weakness instead of exploring broadly | [Mode collapse](glossary.md#mode-collapse) — low output diversity |
| Well balanced | Both networks improve together | Sharp, realistic, diverse output |

```mermaid
flowchart LR
    G["Generator"] -->|fools| D["Discriminator"]
    D -->|catches fakes, improves| G
    D -->|too strong too early| Stall["Generator stalls"]
    G -->|wins too easily| MC["Mode collapse"]
```

## How to structure an essay answer

| Step | What's expected (HL, 12 marks) |
|---|---|
| Define | Adversarial dynamic, mode collapse |
| Explain the mechanism | Why instability specifically arises from training two competing networks at once |
| Discuss | A named mitigation technique (e.g. Wasserstein loss) and what trade-off it introduces |
| Evaluate | A recommendation for Visionary Studios, weighing diverse creative output against training time/engineering complexity |

## Credible sources

- **[Generative Adversarial Networks](https://arxiv.org/abs/1406.2661)** — Goodfellow et al. (2014): the original paper defining the generator/discriminator setup this challenge is about.
- **[Wasserstein GAN](https://arxiv.org/abs/1701.07875)** — Arjovsky, Chintala & Bottou (2017): a widely cited fix that improves training stability and reports no observed mode collapse — a concrete example of "balancing" in practice.
- **[Stabilizing Generative Adversarial Networks: A Survey](https://arxiv.org/abs/1910.00927)** — Wiatrak, Albrecht & Nystrom (2019): surveys the range of techniques developed specifically to address this balance problem.

## See also

- [GAN mechanics](gan-mechanics.md)
- [Challenge: diffusion models' computational cost](challenge-diffusion-cost.md) — a comparison point: a different architecture, a different trade-off
- [Full glossary](glossary.md)
