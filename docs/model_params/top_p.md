# Top_p in sampling

With the temperature, we define how "flattened" or "sharpened" the probability distribution is.
While we can define the max number of token to be sampled with Top K, we can also limit the number of tokens in a sample with **Top P** by setting up the distribution threshold for sampling, given that the max threshold for the distribution is always 1 or 100%.

## Example: `top_p: 0.5`

Flattened distribution (`T > 1`) over the same 7 tokens, sorted by probability. Top-p adds probabilities from the top down and stops as soon as the running total reaches **0.5**:

| Rank | Token | Probability | Cumulative | `top_p: 0.5` |
|---:|---|---:|---:|:---:|
| 1 | `cat` | 0.25 | 0.25 | ✅ kept |
| 2 | `dog` | 0.18 | 0.43 | ✅ kept |
| 3 | `bird` | 0.15 | 0.58 | ✅ kept (crosses 0.5) |
| 4 | `fish` | 0.13 | 0.71 | ❌ removed |
| 5 | `horse` | 0.11 | 0.82 | ❌ removed |
| 6 | `mouse` | 0.10 | 0.92 | ❌ removed |
| 7 | `frog` | 0.08 | 1.00 | ❌ removed |

The 3 kept tokens add up to 0.58, so they are **renormalized** (each divided by 0.58) before sampling:

| Token | Before | After renormalizing |
|---|---:|---:|
| `cat` | 0.25 | 0.43 |
| `dog` | 0.18 | 0.31 |
| `bird` | 0.15 | 0.26 |
| **Total** | **0.58** | **1.00** |

### Top-k vs. top-p

- **Top-k** always keeps a fixed *number* of tokens.
- **Top-p** keeps a variable number, depending on the shape of the distribution. With a sharpened distribution, `top_p: 0.5` would keep only `cat` (0.80). With this flattened one, it keeps 3 tokens.