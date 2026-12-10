# Temperature in Sampling

The **temperature** parameter reshapes the probability distribution the model samples the next token from.

## How it works

1. The model produces a raw score for every candidate token. These scores are called **logits**.
2. Each logit is divided by the temperature: `logit / T`.
3. The scaled logits go through a **softmax** function, which turns them into a probability distribution.

## Sharpen vs. flatten

| | Temperature | Effect on scores | Distribution shape | Output |
|---|---|---|---|---|
| **Sharpen** | `T < 1` | Gaps between scores grow. Likely tokens gain probability, unlikely ones get almost none. | Tall, narrow peak | More predictable |
| **Flatten** | `T > 1` | Gaps shrink. Probabilities move closer together, so less likely tokens get a real chance. | Low, wide hill | More varied ("creative") |

## Example

Probabilities for three candidate tokens at different temperatures:

| Temperature | `cat` | `dog` | `bird` |
|---|---:|---:|---:|
| 0.5 (sharpened) | 0.84 | 0.11 | 0.04 |
| 1.0 (unchanged) | 0.63 | 0.23 | 0.14 |
| 2.0 (flattened) | 0.48 | 0.29 | 0.23 |

## Extremes

- **T → 0:** close to greedy decoding. The top token always wins.
- **T → very high:** the choice becomes close to random.