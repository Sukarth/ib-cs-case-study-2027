# Hardware and cloud for machine learning

Where generative models actually run, and why. Short questions can ask
this from Theme A (GPU, cloud services, hardware for machine learning) and
apply it to Visionary Studios. It also gives the cost challenge its real
substance: a [denoising](glossary.md#denoising-appendix-only) step is a lot of arithmetic, and hardware decides
how fast and how cheaply it runs.

Level markers: the role of a GPU and the three cloud service types are SL
and HL; the CPU versus GPU comparison is HL only. The machine learning
hardware list is SL and HL.

## CPU versus GPU

| | CPU | GPU |
|---|---|---|
| Design idea | A few powerful, flexible cores that handle many kinds of task quickly, one after another | Hundreds to thousands of simpler cores that do the same operation on many values at once |
| Best at | Branching logic, operating system work, tasks that must run in order | Large amounts of repeated, independent arithmetic |
| Memory access | Small, fast caches to keep latency low | Very high bandwidth to feed many cores at once |
| Power efficiency | Better for light or varied work | Better per calculation when the work is highly parallel |
| Typical uses | Running programs, coordinating hardware, general computing | Graphics, simulations, and machine learning |

Working together:

- The CPU runs the program, prepares and loads the data, and sends the
  heavy calculation to the GPU.
- Data is copied between main memory and GPU memory, so moving it is a cost
  to minimise.
- The CPU coordinates; the GPU executes the parallel work and returns
  results.

## Why generative image models need GPUs

- Image models are built from layers that apply the same small filter or
  calculation across every part of the image. That is the kind of work a
  GPU does in parallel.
- A [diffusion model](glossary.md#diffusion-model) repeats a full pass of
  the denoising network once per step. Many steps multiplied by an
  expensive pass is the source of the cost in
  [diffusion cost challenge](challenge-diffusion-cost.md).
- Training is far heavier than generating one image, because it repeats
  the same calculation over a huge dataset many times.
- A [GAN](glossary.md#generative-adversarial-network-gan) needs one forward
  pass to generate an image, so it is cheap to run once trained, but it
  trains two networks together.

## Hardware used for machine learning

| Hardware | What it is | Strength | Limitation | Generative AI scenario |
|---|---|---|---|---|
| Standard laptop or desktop (CPU) | General-purpose processor | Cheap, available, fine for small models | Far too slow for large models | Prototyping, testing a small model |
| GPU | Parallel processor, originally for graphics | Fast for neural network arithmetic; widely supported | Expensive and power hungry at scale | Training and running diffusion models |
| TPU | A chip designed by Google specifically for the tensor arithmetic in neural networks | Very high throughput for large training runs | Tied to particular platforms and software | Large training runs in a cloud data centre |
| ASIC | A chip with a fixed design for one job | Highest efficiency for that job | Costly to design and cannot be changed afterwards | A vendor running one model design at huge volume |
| FPGA | A chip whose circuits can be reconfigured after manufacture | Flexible, low latency, efficient for fixed pipelines | Harder to program; less raw speed than top GPUs | Low-latency or specialised inference |
| Edge device | Computing at or near the user, such as a phone or camera | Low delay, works offline, data stays on the device | Limited power, memory and battery | Running a small or distilled model on a phone |
| Cloud platform | Computing rented over the internet | Scales up and down on demand, no hardware to own | Ongoing cost, data leaves your premises, dependence on the provider | Renting GPUs for a campaign, then releasing them |
| HPC centre | A facility with very many linked processors | Enormous combined power | Access is limited and scheduled | Training the largest models |

The syllabus asks you to consider processing, storage and scalability when
matching hardware to a scenario. A quick check for any scenario: how much
computation, how much data, and how much will it need to grow?

## Cloud service models

| Model | You manage | Provider manages | Generative AI example | Trade-off |
|---|---|---|---|---|
| SaaS (software as a service) | Only your use of it | Everything else | Using a hosted image generation app through a browser | Easiest, least control, limited customisation |
| PaaS (platform as a service) | Your model, code and data | Servers, operating system, the ML tooling | Deploying your own model on a managed machine learning platform | Good balance of control and convenience |
| IaaS (infrastructure as a service) | Operating system, software, model, data | The physical servers and networking | Renting raw GPU machines to train a custom model | Most control and flexibility, most work and expertise |

More control means more flexibility and more responsibility. Less control
means faster start-up and less to maintain.

## Visionary Studios decisions

| Decision | Points to weigh |
|---|---|
| Own GPUs or rent cloud GPUs | Buying has a large upfront cost and idle time between projects; renting turns that into a running cost that scales with demand |
| Use a hosted service or run your own model | A hosted service is quicker and cheaper to start but gives less control over training data, style and client confidentiality |
| Where client assets are processed | Uploading unreleased client material to a third party raises confidentiality and IP questions |
| Full model or distilled model | Fewer denoising steps cut compute and cost, at some cost in quality (see [diffusion cost challenge](challenge-diffusion-cost.md#quantifying-the-cost)) |
| Running on a user's own device | An edge deployment keeps data private and works offline, but only suits small models |

These are reasoned points for essays. They are not claims from the booklet.

## See also

- [Diffusion models](diffusion-models.md)
- [Challenge: diffusion cost](challenge-diffusion-cost.md)
- [ML fundamentals](ml-fundamentals.md)
- [Exam format](exam-format.md)
- [Glossary](glossary.md)
