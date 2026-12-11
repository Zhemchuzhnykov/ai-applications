# Top_k in sampling

With the temperature, we define how "flattened" or "sharpened" the probability distribution is.
The parameter **Top K** will define how many tokens with the highest probability will be "isolated" into a sample for the next token pick-up.

The value of the parameter, for example, **5** in **top_k:5** will define that the model
can sample up to 5 tokens.

## Example: `top_k: 5`

Sharpened distribution (`T = 0.5`) over 7 candidate tokens, sorted by probability:

| Rank | Token | Probability | `top_k: 5` |
|---:|---|---:|:---:|
| 1 | `cat` | 0.80 | ✅ kept |
| 2 | `dog` | 0.08 | ✅ kept |
| 3 | `bird` | 0.05 | ✅ kept |
| 4 | `fish` | 0.03 | ✅ kept |
| 5 | `horse` | 0.02 | ✅ kept |
| 6 | `mouse` | 0.01 | ❌ removed |
| 7 | `frog` | 0.01 | ❌ removed |
| | **Total** | **1.00** | |

The 5 kept tokens add up to 0.98, so they are **renormalized** (each divided by 0.98) before sampling:

| Token | Before | After renormalizing |
|---|---:|---:|
| `cat` | 0.80 | 0.82 |
| `dog` | 0.08 | 0.08 |
| `bird` | 0.05 | 0.05 |
| `fish` | 0.03 | 0.03 |
| `horse` | 0.02 | 0.02 |
| **Total** | **0.98** | **1.00** |

`mouse` and `frog` can never be picked, no matter how high the temperature is.

### Top-k vs. top-p

- **Top-k** always keeps a fixed *number* of tokens.
- **Top-p** keeps a variable number, depending on the shape of the distribution. With a sharpened distribution, `top_p: 0.5` would keep only `cat` (0.80). With this flattened one, it keeps 3 tokens.