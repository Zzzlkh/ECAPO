# ECAPO

## Token-level LCS

[`lcs.py`](lcs.py) computes the exact length of the longest common subsequence (LCS) between the chosen and rejected completions. Tokens must match in order, but gaps are allowed. The algorithm sets aside the common prefix and suffix, runs a bit-parallel LCS algorithm on the remaining tokens, then adds back the matches at both ends.

For completion lengths $n_w$ and $n_l$ and LCS length $s$, ECAPO computes

- Normalized overlap $\rho = 2s/(n_w+n_l)$
- Effective token count $N_{\mathrm{eff}} = n_w+n_l-2\lambda s$
- Target gap $\tau = \delta N_{\mathrm{eff}}$

The defaults are $\lambda = 0.75$ and $\delta = 0.1$.

## Usage

Run this example from the repository root with Python 3.9 or later. No extra packages are required.

```python
from lcs import lcs_length, pair_stats

chosen = [1, 2, 3, 4]
rejected = [1, 3, 2, 4]

print(lcs_length(chosen, rejected))  # 3

stats = pair_stats(chosen, rejected)
if stats is not None:
    print(stats.rho, stats.n_eff, f"{stats.tau:.2f}")  # 0.75 3.5 0.35
```

For your own data, encode each completion with the policy tokenizer using `tokenizer.encode(text, add_special_tokens=False)`. Exclude the prompt, padding, and masked multimodal placeholders. Skip pairs with identical token sequences. For these pairs, `pair_stats` returns `None`.

## Remaining code

Coming soon
