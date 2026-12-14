# CNN architecture (HL)

The syllabus version of the [CNN](glossary.md#convolutional-neural-network-cnn):
the standard layer sequence, and what changes when you alter the number of
layers, kernel size, stride, activation function or loss function. For the
plain-language intuition and the link to diffusion models, read
[convolutional-neural-networks.md](convolutional-neural-networks.md) first.

## The standard layer sequence

```mermaid
flowchart LR
    I["Input layer\n(the image)"] --> C["Convolutional layer\n(filters scan the image)"]
    C --> A["Activation function\n(adds non-linearity)"]
    A --> P["Pooling layer\n(shrinks the result)"]
    P --> F["Fully connected layer\n(combines everything)"]
    F --> O["Output layer\n(class or image)"]
```

In a real network the convolution, activation and pooling group repeats
several times before the fully connected layers.

| Layer | What it does | Why it is there |
|---|---|---|
| Input | Holds the image as a grid of pixel values | Entry point |
| Convolutional | Slides small filters (kernels) over the image; at each position it multiplies the filter's numbers with the pixels underneath and adds them up (a dot product) | Detects local patterns such as edges, then textures, then shapes in deeper layers |
| Activation | Applies a non-linear function to each value | Without it, stacked layers collapse into one simple calculation and cannot learn complex patterns |
| Pooling | Replaces each small patch with one value, usually the largest | Reduces size and cost, and makes the result less sensitive to small shifts in position |
| Fully connected | Every node connects to every value from the previous layer | Combines the detected features into a decision |
| Output | Produces the final result | A class label for classification, or an image-sized result for a [generator](glossary.md#generator) or denoiser |

## What each setting changes

| Setting | Effect of a larger or deeper choice | Effect of a smaller or shallower choice |
|---|---|---|
| Number of layers | Learns more complex, higher-level features; costs more to train and run; harder to train and easier to overfit | Cheaper and faster; may be too simple to capture the patterns (underfitting) |
| Kernel size | Sees more context per step, so it picks up larger patterns; more weights to learn; can blur fine detail | Captures fine local detail; needs more layers to build up a large view |
| Stride (how far the filter moves each step) | Skips positions, so the output shrinks and the layer is cheaper; some detail is lost | Checks every position, so the output stays large and detailed; costs more |
| Activation function | Choice decides how values are squashed or cut off. A common one, ReLU, keeps positive values and sets negatives to zero, which is cheap to compute and helps deep networks train. Sigmoid and softmax are typical at the output to produce probabilities | Using none, or a poor fit, limits what the network can learn |
| Loss function | The number the network tries to minimise during training; it defines what "good" means. Cross-entropy is typical for classification; a squared error is typical when predicting values | A poorly matched loss trains the network towards the wrong goal |

Output size, to show the effect of kernel size and stride (no padding,
rounded down): output width = (image width - kernel width) / stride + 1.

| Image width | Kernel | Stride | Output width |
|---|---|---|---|
| 8 | 3 | 1 | 6 |
| 8 | 3 | 2 | 3 |
| 8 | 5 | 1 | 4 |

- Larger kernel or larger stride gives a smaller output, so a cheaper
  next layer but less detail kept.
- Pooling also shrinks the output, with the same trade-off.

## Classifier versus denoiser

| | Image classifier (the usual syllabus example) | Diffusion denoiser (the case study) |
|---|---|---|
| Input | An image | A noisy image, plus information about how noisy it is |
| Output | A label or probabilities | An image-sized estimate of the noise to remove |
| Loss | Cross-entropy against the correct label | An error between the predicted noise and the noise that was actually added |
| Fully connected head | Yes, at the end | Usually not; the output must stay image-shaped |

- The booklet only says the denoiser is a CNN. Real systems commonly use a
  variant that shrinks the image and then expands it again, but that detail
  is beyond the booklet and the syllabus.
- A [GAN](glossary.md#generative-adversarial-network-gan) [discriminator](glossary.md#discriminator) is closer to the classifier: it looks at an image and
  outputs real or fake.

## How to use this in an answer

- "Describe the structure of a CNN": list the layers in order, one line
  each on purpose.
- "Explain the effect of kernel size or stride": say what each controls,
  then the consequence for detail kept versus cost.
- "Why is a CNN suited to a [diffusion model](glossary.md#diffusion-model)": local patterns, one filter
  reused across the whole image, and many layers building up from fine to
  coarse detail. Link it to the many repeated [denoising](glossary.md#denoising-appendix-only) steps, which is why
  efficiency matters.

## See also

- [CNN intuition and diffusion link](convolutional-neural-networks.md)
- [Diffusion models](diffusion-models.md)
- [ML fundamentals](ml-fundamentals.md): the perceptron and multi-layer
  networks that a CNN builds on
- [Model evaluation metrics](model-evaluation-metrics.md): loss, overfitting
- [Glossary](glossary.md)
