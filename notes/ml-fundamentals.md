# Machine learning fundamentals

The Theme A machine learning vocabulary that short case study questions
borrow: types of learning, how a neural network is built, how data is
prepared, and how to choose between models. Each section ends by saying
where the idea shows up in the generative AI case study.

Level markers follow the syllabus: types of learning are SL and HL;
preprocessing and neural network structure are HL only.

## Types of machine learning (SL + HL)

| Type | Core idea | Everyday example | In the case study |
|---|---|---|---|
| Supervised learning | Learn from examples that come with the right answer | Spam filter trained on emails labelled spam or not | A text-to-image model learns from image and caption pairs, so the caption acts as the label. A denoiser learns from noisy images where the added noise is known |
| Unsupervised learning | Find structure in data with no answers given | Grouping customers by buying habits | A [GAN](glossary.md#generative-adversarial-network-gan) has no label for "correct image"; the [discriminator](glossary.md#discriminator)'s feedback replaces it. A [VAE](glossary.md#variational-autoencoder-vae) learns a [latent space](glossary.md#latent-space) from images alone |
| Reinforcement learning | An agent acts, gets rewards, and learns a policy that earns more reward | A robot learning to navigate a room | Not part of the booklet's models. Know the definition for Theme A questions only |
| Deep learning | Learning with neural networks that have many layers | Image classification | All the booklet's models (diffusion, GAN, VAE, flow-based) are deep learning |
| Transfer learning | Start from a model trained on a large task, then adapt it to a smaller one | Reusing an image classifier for medical scans | A studio can start from a pretrained image model and adapt it to a brand style or a recurring character, instead of training from scratch |

- The "In the case study" column is a way to frame answers, not wording from
  the booklet. Pick the framing that fits the question and say why.
- The categories overlap. Deep learning describes how the model is built;
  supervised and unsupervised describe what feedback it gets.
- Diffusion training is often described as supervised, because the correct
  answer (the noise that was added) is known. It needs no human labels, so
  some sources call it self-supervised. Either is defensible if you explain it.

## Artificial neural networks (HL)

### A single perceptron

| Part | Role |
|---|---|
| Inputs | The values coming in, for example pixel brightness values |
| Weights | One number per input saying how much that input matters |
| Bias | A constant added to shift the result |
| Weighted sum | Multiply each input by its weight and add them up (a dot product of the input vector and the weight vector), then add the bias |
| Activation function | Turns the sum into the node's output, for example "fire only if the sum is above a threshold" |
| Output | The value passed on to the next layer, or the final answer |

```mermaid
flowchart LR
    x1["input 1"] -->|"weight 1"| S["weighted sum + bias"]
    x2["input 2"] -->|"weight 2"| S
    x3["input 3"] -->|"weight 3"| S
    S --> A["activation function"]
    A --> O["output"]
```

- Training means adjusting the weights and biases so the output error gets
  smaller. The error is measured by a loss function (see
  [model evaluation metrics](model-evaluation-metrics.md)).

### Multi-layer networks

| Layer | Role |
|---|---|
| Input layer | Receives the raw data, one node per input value |
| Hidden layers (one or more) | Each node combines the previous layer's outputs. Early hidden layers find simple patterns, later ones combine them into complex ones |
| Output layer | Produces the final result: a class, a number, or in a [generator](glossary.md#generator), an image |

- One perceptron can only draw a simple dividing line. Hidden layers, with
  non-linear activation functions, let the network model complex patterns.
  This is why "deep" learning means many layers.
- A [convolutional neural network](glossary.md#convolutional-neural-network-cnn)
  is a multi-layer network with a special layer type for images. See
  [CNN architecture](cnn-architecture.md).
- Every network in the booklet is built from this idea: the diffusion
  denoiser, the GAN's generator and discriminator, and the VAE's encoder and
  decoder are all multi-layer neural networks.

## Data preprocessing (HL)

### Data cleaning

| Problem | Typical fix |
|---|---|
| Outliers | Check whether they are errors or real, then remove, cap or keep them |
| Duplicates | Remove or merge them |
| Incorrect data | Identify it and correct or delete it |
| Irrelevant data | Filter it out |
| Wrong format | Transform it into a consistent format |
| Missing values | Impute (fill in), delete the record, or predict the value with a model |

- Normalization rescales values to a common range, for example 0 to 1.
- Standardization shifts and scales values to an average of 0 and a
  standard deviation of 1.
- Both stop a feature with large numbers from dominating a feature with
  small ones.
- Data quality limits model quality: a model cannot learn better than its
  data allows.

### Feature selection and dimensionality reduction

| Idea | What it does | Methods or notes |
|---|---|---|
| Feature selection | Keep the most informative attributes, drop the rest | Filter methods score features on their own; wrapper methods test feature subsets by training a model; embedded methods select features during training |
| Dimensionality reduction | Represent the data with fewer variables while keeping what matters | Fights the curse of dimensionality: with many dimensions data becomes sparse, distances stop being informative, models overfit more easily, and compute and memory grow |

- PCA and LDA are named in the guide as out of scope. Don't spend time on them.

### Where this appears in the case study

| Syllabus idea | Case study counterpart |
|---|---|
| Data cleaning | [Dataset curation](glossary.md#dataset-curation): vetting training images and captions, at a scale where manual review is impractical (see [dataset ethics challenge](challenge-dataset-ethics.md)) |
| Bad data in, bad output out | [Bias mitigation](glossary.md#bias-mitigation): skewed data produces skewed images |
| Dimensionality reduction | A [latent space](glossary.md#latent-space) is a compressed representation of images, so the idea is similar. The VAE learns it during training, rather than applying one of the listed techniques (see [latent-space.md](latent-space.md)) |

## Model selection and comparison (HL)

- Different algorithms give different results on the same data, and the
  best choice depends on the problem, how complex it is, and what outcome
  is wanted.
- The booklet's five evaluation criteria are the case study's version of a
  model comparison: output quality, computational efficiency, training
  stability, flexibility and scalability, and consistency.
- A comparison table already exists: see the model comparison in
  [diagrams.md](diagrams.md#model-comparison-revision-table) and the
  extended version in [hybrid-models.md](hybrid-models.md).
- A good answer to "which model should Visionary Studios choose" names the
  criterion that matters most for the stated need first, then compares.

## Other HL machine learning topics

Linear regression, k-nearest neighbours, decision trees, clustering,
association rules, reinforcement learning and genetic algorithms are in the
Theme A syllabus. The booklet does not use them, so they are not covered
here. Section A can ask about them; revise them from your class notes.

## See also

- [Exam format](exam-format.md)
- [CNN architecture](cnn-architecture.md) and
  [CNN intuition](convolutional-neural-networks.md)
- [Model evaluation metrics](model-evaluation-metrics.md)
- [Glossary](glossary.md)
