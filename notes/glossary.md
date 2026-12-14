# Glossary

Short definitions for every term the booklet introduces in _italics_ at
first mention in its body text (its signal for "this is examinable
vocabulary"), plus three appendix-only terms also worth knowing, marked
(appendix only). Paper 1 "define" / "identify" questions draw directly
from this list. Other files link to this glossary by filename at a
term's first mention; browse by heading once here.

## Standard level and higher level

### Bias mitigation

Techniques to detect and reduce skewed/unfair patterns in training data so
generated outputs don't produce exclusionary or inaccurate representations.

### Character consistency

The ability of a model to generate a recurring character or motif with a
uniform appearance across multiple separate images.

### Convolutional neural network (CNN) [📄](convolutional-neural-networks.md)

A neural network architecture (using convolutional filters over spatial
data) commonly used as the neural denoiser inside diffusion models.

### Dataset curation

The process of selecting/vetting training data, e.g. to exclude copyrighted
material and satisfy IP law.

### Denoising _(appendix only)_

The step-by-step removal of noise from an image, gradually revealing
coherent structure.

### Denoising diffusion probabilistic model (DDPM)

The formal model underlying modern diffusion models, with a fixed, known
recipe run in two directions:
- Training (forward): add a small, known amount of noise to a real image,
  many times over (around 1000 steps) until it's pure noise. Because the
  amount added at each step is fixed and known, the denoiser can be trained
  to predict exactly that noise and have its prediction checked against it.
- Generation (reverse): start from pure noise and run the same steps
  backwards — at each step, the trained denoiser predicts and removes a
  step's worth of noise — until a coherent image emerges.

### Diffusion model

A generative model that creates images via an iterative
noise-injection-then-denoising process.

### Embedding-based approach _(appendix only)_

A technique that represents entities (e.g. a character) as vectors so the
same identity can be reproduced consistently across generations.

### Image generation

#### Conditional

Image generation constrained by a specific input (class label, sketch,
segmentation map) so output matches a predefined objective/style.

#### Unconditional

Image generation with no predefined input; output is sampled purely from
patterns learned in training.

### Image-to-image translation

A conditional generation technique that transforms one image type into
another (e.g. sketch → realistic render, greyscale → colour).

### Noise injection

Introducing random noise as the starting point for image generation in a
diffusion model.

### Segmentation map

An input image where regions are labelled/divided by category, used to
condition image generation.

### Text-to-image generation _(appendix only)_

Generating an image directly from a textual prompt (e.g. DALL·E, Stable
Diffusion).

### Training stability

How reliably the training process itself converges — independent of
dataset content; that convergence behaviour is the defining property.
Training repeatedly measures an error (how far the model's current output
is from what it should be) and adjusts the model to reduce it, the same
minimizing-an-error idea as finding where a function's value is lowest.
Converging means that error settles near a low value and stays there;
failing to converge means it keeps swinging between values, climbs back up,
or the model locks onto one narrow output instead of improving further
(e.g. [mode collapse](#mode-collapse) in GANs). Repetitive/suboptimal output
is the symptom you'd observe when it fails, not the definition. Traded off
against training time/compute: more stable alternatives may cost more of
both.

## Higher level only

### Adversarial dynamic

The competitive training relationship in a GAN: the generator tries to fool
the discriminator while the discriminator tries to catch fakes, and both
improve together.

### D-dimensional noise vector

The random vector of D numbers fed into a GAN's generator network, which it
transforms into a candidate image.

### Generative adversarial network (GAN)

A generative architecture made of two competing networks — a generator and
a discriminator — trained together.

#### Discriminator

The GAN sub-network that compares candidate (fake) images to real training
images and predicts which is real.

#### Generator

The GAN sub-network that transforms a noise vector into a candidate (fake)
image.

### Hybrid model

A generative system combining more than one generative AI approach (e.g.
VAE + GAN, or diffusion + flow-based) to overcome the limits of any single
approach.

#### Flow-based model

A generative model that learns an exact, reversible mapping between random
noise and a realistic image, enabling precise, traceable generation.

#### Variational autoencoder (VAE)

A generative model that learns to represent images in a latent space,
enabling flexible modification/generation by exploring that space.

### Latent space

A compressed, organized representation of data learned by a model (e.g. a
VAE), where similar images are placed close together.

### Mode collapse

A GAN training failure where the generator produces only a limited range of
outputs instead of the full diversity of the training dataset.
