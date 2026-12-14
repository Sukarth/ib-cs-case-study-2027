# IB Computer Science case study 2027

Study notes for the Paper 1 case study, "Generative AI for image creation:
a diffuse vision" (Visionary Studios), for the May and November 2027
sessions. The booklet itself is IB material and is not reproduced here;
read it alongside these notes.
[Booklet PDF](https://faq.computersciencewiki.org/images/uploads/d_4_comsc_css_2606_1_e.pdf)

The pages below are in learning order. Each builds on the ones before it,
for example the diffusion pages assume you already know what a CNN is, and
the hybrid pages assume you know the models they combine. Follow the
numbers, not the order of the booklet.

| Mark | Meaning |
|---|---|
| (HL) | Higher level only. SL students skip these |
| (SL + HL) | Everyone studies this |
| Theme A bridge | Syllabus material that short case study questions borrow from Theme A; also useful for Section A |

## How to learn each page

1. Read the page once, with the matching booklet paragraph open
   (about 20 minutes).
2. Close it. On a blank sheet write what it is, how it works, one strength,
   one weakness, how it applies to Visionary Studios, and redraw the figure.
   Open the page and mark the gaps in red.
3. Write two exam-style answers from memory: an outline worth 2 marks
   (a point plus an expansion) and an explain worth 4 marks. Compare them
   with the wording on the [practice mark scheme](notes/practice-mark-scheme.md).
4. Redo the blank sheet after 2 days and again after a week, only on the
   red gaps.

Use flashcards only for lists and vocabulary (CNN layers, types of machine
learning, the F1 formula, the five evaluation criteria, the ethics list).
Do not use them for explanations or trade-offs; those need blank-page recall.

## Reading order

### Step 0: Orient

1. [Exam format](notes/exam-format.md): how Paper 1 and Section B are built, and which page answers which question
2. [Full summary](README.md): the whole case study on one page. Skim it once before the detail

### Step 1: Machine learning foundations (Theme A bridge)

3. [Machine learning fundamentals](notes/ml-fundamentals.md): types of learning, the perceptron, preprocessing, model selection

### Step 2: Convolutional neural networks

4. [CNN intuition](notes/convolutional-neural-networks.md): what a CNN does and why it suits denoising
5. [CNN architecture](notes/cnn-architecture.md) (HL, Theme A bridge): layers, kernel size, stride, activation, loss

### Step 3: Diffusion models (SL + HL)

6. [Diffusion models](notes/diffusion-models.md): noise injection and iterative denoising
7. [Conditioning image generation](notes/conditioning-image-generation.md): steering the output with a prompt or other input
8. [Segmentation maps](notes/segmentation-maps.md): a layout-level way to control the image
9. [Hardware and cloud for machine learning](notes/ml-hardware.md) (Theme A bridge): why generation is expensive and where it runs
10. [Challenge: diffusion cost](notes/challenge-diffusion-cost.md): essay page, SL 6 marks and HL 12 marks

### Step 4: GANs (HL)

11. [GAN mechanics](notes/gan-mechanics.md): generator, discriminator and mode collapse
12. [Challenge: balancing GAN training](notes/challenge-gan-balance.md): essay page

### Step 5: Latent space (HL)

13. [Latent space](notes/latent-space.md): compressed representations of images

### Step 6: VAEs, flow-based models and hybrids (HL)

14. [Hybrid models](notes/hybrid-models.md): the VAE and flow-based building blocks, and why models are combined
15. [Challenge: hybrid trade-offs](notes/challenge-hybrid-tradeoffs.md): essay page

### Step 7: Evaluation criteria

16. [Model evaluation metrics](notes/model-evaluation-metrics.md) (HL, Theme A bridge): accuracy, precision, recall, F1, overfitting, tuning, and the booklet's five criteria
17. [Ethics and training considerations](notes/ethics-and-training.md): dataset curation, bias mitigation and training stability, kept apart

### Step 8: Ethics (SL + HL)

18. [Machine learning ethics checklist](notes/ml-ethics-checklist.md) (Theme A bridge): the syllabus ethics list applied to the case study
19. [Challenge: dataset ethics](notes/challenge-dataset-ethics.md): essay page, IP and bias

### Step 9: Exam practice

20. [Essay evidence cheat sheet](notes/essay-evidence-cheat-sheet.md): every figure and named study, and what each proves
21. [Worked essay answers](notes/worked-essay-answers.md): model answers, split by mark allocation
22. [Practice questions](notes/practice-questions.md): attempt these cold, under time
23. [Practice mark scheme](notes/practice-mark-scheme.md): only after attempting them
24. [Exam prep](notes/exam-prep.md): command terms, cause and effect chains, self-test checklist

### Reference

25. [Diagrams](notes/diagrams.md): redrawn booklet figures and the model comparison table
26. [Glossary](notes/glossary.md): every case study term, SL and HL first, then HL only
