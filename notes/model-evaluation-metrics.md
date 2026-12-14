# Model evaluation metrics (HL)

The syllabus tools for judging a machine learning model (accuracy,
precision, recall, F1, overfitting, underfitting, hyperparameter tuning)
and how they relate to the five criteria the booklet uses to judge image
generators.

Level marker: these are HL syllabus statements about supervised learning.
Section A can ask them directly; Section B can ask you to apply them to
the scenario.

## Classification metrics

Start from the four outcomes of a yes/no prediction:

| | Actually yes | Actually no |
|---|---|---|
| Predicted yes | True positive (TP) | False positive (FP) |
| Predicted no | False negative (FN) | True negative (TN) |

| Metric | Formula | Question it answers |
|---|---|---|
| Accuracy | (TP + TN) / all cases | How often is the model right overall? |
| Precision | TP / (TP + FP) | Of the cases it flagged, how many were truly positive? |
| Recall | TP / (TP + FN) | Of the truly positive cases, how many did it find? |
| F1 score | 2 x precision x recall / (precision + recall) | A single score that is low unless both precision and recall are reasonable |

### Worked example: a copyright filter for training data

A studio runs a classifier over 1,000 images to flag ones that contain
protected material. Of the 1,000, 100 truly are protected. The filter flags
80 images, and 60 of those are correct.

| Quantity | Value |
|---|---|
| TP | 60 |
| FP | 20 (flagged 80, 60 correct) |
| FN | 40 (100 protected, only 60 found) |
| TN | 880 (1,000 minus 60, 20 and 40) |
| Accuracy | (60 + 880) / 1,000 = 0.94 |
| Precision | 60 / 80 = 0.75 |
| Recall | 60 / 100 = 0.60 |
| F1 | 2 x 0.75 x 0.60 / (0.75 + 0.60) = about 0.67 |

- Accuracy looks excellent at 94 percent, yet 40 protected images got
  through. When positives are rare, accuracy hides the failure; recall shows it.
- Which metric matters depends on the cost of each error. Here a missed
  protected image (low recall) is a legal risk; a wrongly flagged image (low
  precision) only wastes a good image. That points to prioritising recall.

## Overfitting and underfitting

| | Underfitting | Overfitting |
|---|---|---|
| What happens | The model is too simple to capture the pattern | The model memorises the training data, including its noise |
| Training performance | Poor | Very good |
| Performance on new data | Poor | Much worse than on training data |
| Typical causes | Too few layers or features, too little training | Too complex a model, too little or too narrow data, training too long |
| Typical remedies | A more capable model, better features, more training | More and more varied data, a simpler model, stopping training earlier |

- The tell-tale sign of overfitting is a gap: good on the training data,
  poor on data it has not seen. That is why a separate validation set is
  held back.
- In an image [generator](glossary.md#generator), over-memorising the training set is a recognised
  concern. A model that can reproduce training images raises the same
  intellectual property problems as the data it learned from (see
  [dataset ethics challenge](challenge-dataset-ethics.md)).

## Hyperparameters and tuning

| | Parameters | Hyperparameters |
|---|---|---|
| Set by | Learned during training | Chosen by the developer before training |
| Examples | Weights and biases | Learning rate, number of layers, kernel size, stride, number of [denoising](glossary.md#denoising-appendix-only) steps, batch size |

- Hyperparameter tuning means trying different settings and comparing
  performance on validation data, then keeping the best.
- Poor settings cause underfitting or overfitting, so tuning is how a
  developer moves between the two.
- Each trial is a full training run. For a large image model that is days of
  expensive computing time, which links tuning to the cost and stability
  themes in the booklet.

## Evaluating generators: the booklet's five criteria

Accuracy, precision and recall need a correct answer to compare against. A
generator has no single correct image, so the booklet judges it differently.

| Booklet criterion | What it asks | Closest idea from this page |
|---|---|---|
| Output quality | Are the images realistic and diverse? | A distribution measure such as FID compares generated images with real ones, and diversity is part of what it checks (see [GAN balance challenge](challenge-gan-balance.md#quantifyingmeasuring-the-problem)) |
| Computational efficiency | How much time and compute per image? | The cost of training runs and of each generation step (see [hardware and cloud](ml-hardware.md)) |
| [Training stability](glossary.md#training-stability) | Does training converge reliably? | Whether training behaves well from run to run; unstable training wastes tuning effort |
| Flexibility and scalability | Does it handle different tasks, and grow with demand? | Whether tuning and retraining stay affordable as the model and workload grow |
| Consistency | Does it keep a character or style the same across images? | No direct classification metric; judged by comparing outputs |

- Say the matching metric out loud in an answer when one fits. It shows you
  can carry a syllabus term into the scenario.

## See also

- [ML fundamentals](ml-fundamentals.md)
- [CNN architecture](cnn-architecture.md): loss functions
- [Ethics and training considerations](ethics-and-training.md)
- [Exam format](exam-format.md)
- [Glossary](glossary.md)
