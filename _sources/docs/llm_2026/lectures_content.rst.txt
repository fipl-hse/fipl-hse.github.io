.. _lectures-content-llm-label-2026:

History of Lectures
===================

+-------------+----------------------------+---------------------------------------------------+
| Date        | Lecture Topic              | Practice Materials.                               |
+=============+============================+===================================================+
| 06.11.2026  | Modern NLP Tasks           | Creating a fork.                                  |
|             | Lifecycle of a neural      |                                                   |
|             | network model.             |                                                   |
+-------------+----------------------------+---------------------------------------------------+
| 13.11.2026  | Inference                  | Datasets.                                         |
|             |                            | `Listing <https://github.com/fipl-hse/            |
|             |                            | 2026-hello-llm/blob/main/seminars/                |
|             |                            | listing_1_datasets.py>`__.                        |
|             |                            | Inference.                                        |
|             |                            | `Listing <https://github.com/fipl-hse/            |
|             |                            | 2026-hello-llm/blob/main/seminars/                |
|             |                            | listing_3_model.py>`__.                           |
+-------------+----------------------------+---------------------------------------------------+
| 20.11.2026  | Batch Inference            | Classification.                                   |
|             |                            | `Listing <https://github.com/fipl-hse/            |
|             |                            | 2026-hello-llm/blob/main/seminars/                |
|             |                            | listing_7_classification.py>`__.                  |
|             |                            | Generation.                                       |
|             |                            | `Listing <https://github.com/fipl-hse/            |
|             |                            | 2026-hello-llm/blob/main/seminars/                |
|             |                            | listing_8_generation.py>`__.                      |
+-------------+----------------------------+---------------------------------------------------+
| 27.11.2026  | Evaluation                 | Evaluate.                                         |
|             |                            | `Listing <https://github.com/fipl-hse/            |
|             |                            | 2026-hello-llm/blob/main/seminars/                |
|             |                            | listing_6_evaluate.py>`__.                        |
+-------------+----------------------------+---------------------------------------------------+
| 18.12.2026  | Transformer Architecture   | Transformer architecture.                         |
|             |                            | `Listing <https://github.com/fipl-hse/            |
|             |                            | 2026-hello-llm/blob/main/seminars/                |
|             |                            | listing_9_transformer.py>`__.                     |
|             |                            | Model analysis.                                   |
|             |                            | `Listing <https://github.com/fipl-hse/            |
|             |                            | 2026-hello-llm/blob/main/seminars/                |
|             |                            | listing_10_analyze_model.py>`__.                  |
+-------------+----------------------------+---------------------------------------------------+

Lecture 1. Modern NLP Tasks
------------------------------------------

Introduction of the instructor. General course structure. Formation of the final grade. Core ideas
behind the course. The place of the course in the degree programme. Structure of the laboratory work.
``LLM``. Typical ``NLP`` tasks solved with neural network models. Model lifecycle: ``pre-training``,
inference, ``fine-tuning``, inference. Tokenization as a way to move from text to numeric form and back.
Fundamental relationship between the tokenizer and the model. Model vocabulary. Main criteria when
choosing a model: quality of solving the task and the amount of computational resources required.

Lecture 2. Inference
------------------------------------------

Inference as a forward pass with fixed weights; difference from training. The pipeline: text,
tokens, IDs, forward pass, logits, probabilities, one class or one token. Tokenization: ``BPE``,
encoding and decoding, special tokens. Logits and softmax. Generation as repeated classification
over tokens: greedy decoding and sampling with temperature. ``TTFT`` and tokens/s.

Lecture 3. Batch Inference
------------------------------------------

A batch as data organisation: samples stay independent, each gets its own prediction; one sample is
a batch of size ``1``. Batch size and number of model calls; throughput versus latency.
Variable-length samples, truncation and padding; one input tensor, row-wise softmax and argmax.
Generation: greedy, top-k and top-p, renormalization.

Lecture 4. Evaluation
------------------------------------------

Arbitrary output of a text-to-text model and the need for explicit quality measurement. Human
evaluation of the answer by explicit criteria of what counts as good. Disagreement between
annotators. Evaluation against a pre-collected reference dataset: ``Accuracy`` and ``F1`` for
classification, ``BLEU`` and ``ROUGE-L`` for generation. ``LLM-as-a-judge``: application of a rubric
by a model instead of a human.

Lecture 5. Transformer Architecture
------------------------------------------

The model as a sequence of layers that turns tokens into logits. The ``Embedding`` layer: each token
ID selects a row of the embedding matrix (Vocabulary Size rows, Embedding Size columns), giving a
vector where meaning is encoded. The sequence of ``Transformer blocks``: ``Attention`` lets each
token take a weighted mix of information from the relevant tokens; the ``Feed-Forward Network``
(FFN) has two linear layers with an ``activation`` between them and transforms each token
separately; residual connections add the input to the output of the sublayer and ``normalization``
keeps the scale stable. The ``LM Head`` converts the final hidden vector to one logits.
