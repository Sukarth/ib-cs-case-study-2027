# Links

Links only, no theory. Part 1 maps the Theme A syllabus statements to where
they are in the guide and where the specimen papers tested them. Part 2 is
reading and video for the case study itself.

Every link in Part 2 was opened and its title or content checked in
December 2026. Pages can move or change, so treat "checked" as a snapshot.

## Part 1: Theme A syllabus statements

The class has already covered these. The case study booklet does not use
most of them, but Paper 1 Section A (38 of 50 marks at SL, 56 of 80 at HL)
tests Theme A, so they are still examinable. Statement numbers and page
numbers are from the 2027 Computer Science guide, as supplied in the class Project (A1.1 on guide pages 28 to 29, A4 on pages 35 to 37).

| Statement | Topic | Level | Seen in the 2027 specimen |
|---|---|---|---|
| A1.1.2 | Role of a GPU | SL + HL | HL Section A, question 4(c): why a GPU for training on a large dataset |
| A1.1.3 | CPU versus GPU | HL | Not asked directly |
| A1.1.9 | Cloud service types (SaaS, PaaS, IaaS) | SL + HL | Section A, question 1(e): PaaS advantages |
| A4.1.1 | Types of machine learning | SL + HL | Question 4(e): reinforcement versus supervised learning |
| A4.1.2 | Hardware for machine learning | SL + HL | Not asked directly |
| A4.2.1 to A4.2.3 | Data cleaning, feature selection, dimensionality reduction | HL | Question 4(b): why clean data before training a CNN |
| A4.3.1 to A4.3.5 | Regression, k-NN, decision trees, clustering, association rules | HL | Not in the case study booklet |
| A4.3.3 | Evaluation metrics, hyperparameter tuning, over and underfitting | HL | Question 4(d): evaluating a CNN with an F1 score |
| A4.3.6 | Reinforcement learning | HL | Question 4(e) |
| A4.3.7 | Genetic algorithms | HL | Not in the case study booklet |
| A4.3.8 | Artificial neural networks | HL | Not asked directly |
| A4.3.9 | [CNN](glossary.md#convolutional-neural-network-cnn-) architecture | HL | Question 4(a): name a layer |
| A4.3.10 | Model selection and comparison | HL | Not asked directly |
| A4.4.1 | Ethics of machine learning | SL + HL | Question 4(f): an NLP comment-monitoring scenario |
| A4.4.2 | Ethics of technology in daily life | SL + HL | Not asked directly |

- The specimen's own case study is about cyber security, so these question
  styles are the useful part, not its content.
- Ethics list for the case study: [ML ethics checklist](ml-ethics-checklist.md).

### Syllabus video

- [MIT 6.S191: Convolutional Neural Networks](https://www.youtube.com/watch?v=pqIcoskUuWs) (Alexander Amini, MIT). Checked: title matches. Covers the CNN statement A4.3.9.

## Part 2: Case study reading and video

### Video

| Video | Channel | Topic | Level | Checked |
|---|---|---|---|---|
| [But how do AI images and videos actually work? Guest video by Welch Labs](https://www.youtube.com/watch?v=iv-5mZ_9CPY) | 3Blue1Brown | [Diffusion model](glossary.md#diffusion-model-) and conditioning | SL + HL | Title and channel |
| [How AI Image Generators Work (Stable Diffusion / Dall-E)](https://www.youtube.com/watch?v=1CIpzeNxIhU) | Computerphile | Diffusion | SL + HL | Title and channel |
| [How AI "Understands" Images (CLIP)](https://www.youtube.com/watch?v=KcSXcpluDe4) | Computerphile | Text prompts and images | SL + HL | Title and channel |
| [Diffusion Models for AI Image Generation](https://www.youtube.com/watch?v=x2GRE-RzmD8) | IBM Technology | Diffusion, 12 minutes | SL + HL | Title and channel |
| [26. Generative Adversarial Networks](https://www.youtube.com/watch?v=OW_2zFqQ1TA) | Taylor Sparks | [GAN](glossary.md#generative-adversarial-network-gan-), 15 minutes | HL | Title and channel |
| [CS 152 NN, 16: GANs: Mode Collapse](https://www.youtube.com/watch?v=TLc6u8jwt7M) | Neil Rhodes | [Mode collapse](glossary.md#mode-collapse-) | HL | Title and channel |
| [Overcoming the Curse of Dimensionality and Mode Collapse](https://www.youtube.com/watch?v=lO4HDchiegY) | Institute for Advanced Study (Ke Li) | Mode collapse, a research talk | HL | Title and channel |
| [Variational Autoencoders, EXPLAINED!](https://www.youtube.com/watch?v=fcvYpzHmhvA) | CodeEmporium | [VAE](glossary.md#variational-autoencoder-vae-) | HL | Title and channel |
| [What is a Variational Autoencoder (VAE)?](https://www.youtube.com/watch?v=gUWiYCforH8) | The Vibe Engineer | VAE | HL | Title and channel |
| [Variational Autoencoder, VISUALLY EXPLAINED!](https://www.youtube.com/watch?v=h9kWaQQloPk) | Kapil Sachdeva | VAE | HL | Title and channel |

- "Title and channel" means the title and uploader matched what the class
  notebook said. It does not mean every claim in the video was checked.
- The three VAE videos overlap. Pick one.

### Articles and papers

| Source | Topic | Checked |
|---|---|---|
| [The Illustrated Stable Diffusion](https://jalammar.github.io/illustrated-stable-diffusion/) (Jay Alammar) | Latent diffusion, step by step with diagrams | Loaded and read |
| [What are diffusion models?](https://lilianweng.github.io/posts/2021-07-11-diffusion-models/) (Lilian Weng) | Maths-heavy overview: DDPM, DDIM, distillation, latent diffusion, ControlNet. Above the course maths level, read for the structure | Loaded and read |
| [Diffusion models explained](https://builtin.com/articles/diffusion-models) (Built In) | Plain overview | Loaded and read |
| [Adversarial Diffusion Distillation](https://stability.ai/research/adversarial-diffusion-distillation) (Stability AI) | One to four step generation (SDXL Turbo) | Loaded |
| [For faster diffusion, think a GAN](https://www.deeplearning.ai/the-batch/for-faster-diffusion-think-a-gan) (The Batch, DeepLearning.AI) | A GAN-style discriminator used to speed up diffusion | Loaded and read |
| [SDXL Turbo in the Hugging Face docs](https://huggingface.co/docs/diffusers/en/api/pipelines/stable_diffusion/sdxl_turbo) | How the few-step model is run | Loaded |
| [Stable Diffusion in NVIDIA NeMo (24.09 docs)](https://docs.nvidia.com/nemo-framework/user-guide/24.09/nemotoolkit/multimodal/text2img/sd.html) | The U-Net, the VAE and the text encoder in one model, with the 512 by 512 to 64 by 64 compression | Loaded (archived version) |
| [Improving the Fairness of Deep Generative Models without Retraining](https://arxiv.org/abs/2012.04842) (Tan, Shen & Zhou, 2020) | Bias mitigation by adjusting the latent space | Loaded |
| [A Taxonomy of the Biases of the Images created by Generative AI](https://arxiv.org/html/2407.01556v1) | Four groups of bias in generated images | Loaded |
| [EU guidelines on AI transparency obligations](https://digital-strategy.ec.europa.eu/en/policies/guidelines-ai-transparency-obligations) | Labelling of AI-generated content | Loaded |
| [Best practices for mitigating IP risks in generative AI use](https://www.saul.com/insights/alert/best-practices-mitigating-intellectual-property-risks-generative-ai-use) (Saul Ewing, January 2025) | Practical IP risk steps for a business | Loaded and read |
| [Stable Diffusion 3, explained](https://encord.com/blog/stable-diffusion-3-text-to-image-model/) (Encord, March 2024) | Rectified flow and the diffusion transformer, a secondary source | Loaded |
| [Stable Diffusion 3.5: architecture and inference](https://learnopencv.com/stable-diffusion-3/) (LearnOpenCV, November 2024) | Same, with the text encoders, a secondary source | Loaded |
| [Case study page](https://faq.computersciencewiki.org/index.php/home/article/case-study-generative-ai-for-image-creationa-diffuse-vision-may-and-november-2027) (Computer Science KB) | Links to the booklet PDF and a key term list | Loaded, last edited June 2026 |
| [Diffusion demo code](https://github.com/ib-computer-science/diffusion-demo) (class organisation) | A one-dimensional diffusion demonstration that goes with the lecture slides | Loaded; no README |
| [Case study notes, 2027](https://github.com/d-prieto/2027IBComputerScienceCaseStudy) (d-prieto) | Another school's notes | Loaded; not reviewed line by line |
| [Case study teaching page](https://educs.me/topics/IBCS/case-study/2027-generative-ai/) (educs.me) | Independent resource, not affiliated with the IB | Loaded |
| [Case study note-taking guide](https://www.revisiondojo.com/blog/case-study-note-taking-ib-computer-science-2027) (RevisionDojo) | Study method, not content | Loaded |
| [GAN mode collapse mitigation](https://apxml.com/courses/synthetic-data-gans-diffusion/chapter-3-gan-training-stability-optimization/gan-mode-collapse-mitigation) (ApX Machine Learning) | Lists minibatch discrimination, unrolled GANs, alternative losses, feature matching | Loaded |
| [Understanding Deep Learning](https://udlbook.github.io/udlbook/) (Simon Prince) | Free textbook | Site loads; chapters not individually checked |

The papers these notes cite are listed on the challenge pages, each with an
anchor from the claim it supports, for example
[challenge-gan-balance.md](challenge-gan-balance.md#credible-sources).

### Checked, and what was wrong in the class notebook

| Notebook claim | Finding |
|---|---|
| Label smoothing sets the real label to between 0.9 and 1.1 | Wrong. The paper smooths only the positive label, to a value such as 0.9, and leaves the negative label at 0. Corrected version in [the GAN challenge page](challenge-gan-balance.md#named-stabilization-techniques-their-mechanism-and-their-trade-off) |
| A healthy discriminator should sit at 70 to 80 percent accuracy | No source found. The ApX page above gives no such target. Dropped |
| A diffusion model does not retrieve or copy anything from its training set | Too strong. Researchers extracted more than a thousand training images from a diffusion model (Carlini et al., 2023). Covered in [Diffusion models](diffusion-models.md#what-the-model-can-leak) |
| TRIPS dates from 1994 | The agreement was concluded in 1994 but came into force in 1995 (WTO). Not used in these notes |
| Which countries have not joined the Berne Convention | Could not be verified from the WIPO pages. Left out |
| AI should have the same user rights as a regular person | No source found. Left out |

### Not checked

| Item | Why |
|---|---|
| The class SharePoint slide deck | Private, needs a school login |
| Quizlet sets (diffusion terms and the user folder) | Not opened. Flashcards written by students are unverified |
| Medium articles (two on the notebook) | Not opened |
| EITCA article on GANs, Domo hybrid-model glossary, Sirine Amrane hybrid-model article | Not opened |
| The Google Doc and the TheCSClassroom YouTube channel | Not opened |
| EU Code of Practice on AI-generated content labelling (news page) | The fetch tool was blocked. The EU guidelines page was checked instead, see [ethics and training](ethics-and-training.md#transparency-about-ai-generated-images) |
