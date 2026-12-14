# Ethics and training considerations

Three separate evaluation criteria from the booklet that often get mixed up
because they all involve "the dataset" or "training" — this page keeps them
distinct.

| Term | What it means | Why it matters |
|---|---|---|
| [Dataset curation](glossary.md#dataset-curation-) | Vetting training data *before* it's used | Must exclude copyrighted material and satisfy IP law |
| [Bias mitigation](glossary.md#bias-mitigation-) | Checking for skewed/unfair patterns *carried through* from the dataset into generated output | Prevents exclusionary or inaccurate representations reaching clients/audiences |
| [Training stability](glossary.md#training-stability-) | How reliably the *training process itself* converges, independent of dataset content | Unstable training wastes compute time and can produce repetitive/suboptimal models; some architectures (e.g. GANs) are much less stable than others (e.g. diffusion models) |

## How they relate

```mermaid
flowchart LR
    DC["Dataset curation\n(before training)"] --> T["Model training"]
    T -->|"Did it converge reliably?"| TS["Training stability"]
    T --> O["Generated output"]
    O -->|"Does it reflect dataset bias?"| BM["Bias mitigation"]
```

Dataset curation and bias mitigation are both about *what went into the
dataset and what comes back out*; training stability is a separate concern
about *whether the training process itself behaves well*, regardless of how
clean the dataset is.

## Why it matters for Visionary Studios

- IP and bias issues are legal/reputational risk; training instability is a
  budget/timeline risk — both matter to a business case, for different
  reasons.
- All three appear explicitly in both the booklet's "Evaluating generative
  AI models" and "Ethical and legal considerations" sections — expect exam
  prompts that ask you to connect a described scenario to exactly one of
  the three.

## See also

- [Diffusion models](diffusion-models.md) — a concrete example of an
  architecture's training-stability/compute-cost trade-off
- [GAN mechanics](gan-mechanics.md) — mode collapse is training instability
  made concrete
- [Full glossary](glossary.md)
