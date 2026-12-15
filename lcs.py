"""Exact token-level LCS and ECAPO pair statistics (Python 3.9+).

Pass only completion IDs from the policy tokenizer. Exclude prompts, padding
and masked multimodal placeholders. For plain completion strings, use

    chosen = tokenizer.encode(chosen_text, add_special_tokens=False)
    rejected = tokenizer.encode(rejected_text, add_special_tokens=False)
    stats = pair_stats(chosen, rejected)

Skip the pair if stats is None. Otherwise cache stats.s, stats.n_eff and
stats.tau. Both likelihoods still use every completion token.

>>> lcs_length([1, 2, 3, 4], [1, 3, 2, 4])
3
>>> pair_stats([1, 2, 3, 4], [1, 3, 2, 4]).n_eff
3.5
"""

import math
from typing import NamedTuple, Optional, Sequence


def lcs_length(a: Sequence[int], b: Sequence[int]) -> int:
    """Return the exact longest common subsequence length of two ID sequences."""
    if isinstance(a, (str, bytes)) or isinstance(b, (str, bytes)):
        raise TypeError("Pass token ID sequences, not raw text or bytes")
    if len(a) > len(b):
        a, b = b, a

    # Strip disjoint common ends. Each contributes one match per token.
    start = 0
    i, j = len(a), len(b)
    while start < i and a[start] == b[start]:
        start += 1
    while start < i and a[i - 1] == b[j - 1]:
        i -= 1
        j -= 1
    ends = start + len(a) - i
    if start == i:
        return ends

    # Each bit marks an occurrence in the shorter remaining sequence.
    masks = {}
    for k in range(start, i):
        token = a[k]
        masks[token] = masks.get(token, 0) | (1 << (k - start))

    # Bit k is set where the LCS DP row increases from column k to k+1.
    # Subtraction selects the earliest possible extension for each length.
    row = 0
    for k in range(start, j):
        candidates = row | masks.get(b[k], 0)
        starts = (row << 1) | 1
        row = candidates & ~(candidates - starts)
    count = row.bit_count() if hasattr(int, "bit_count") else bin(row).count("1")
    return ends + count


class PairStats(NamedTuple):
    n_w: int
    n_l: int
    s: int
    rho: float
    unmatched: int
    n_eff: float
    tau: float


def pair_stats(
    chosen: Sequence[int],
    rejected: Sequence[int],
    *,
    lam: float = 0.75,
    delta: float = 0.1,
) -> Optional[PairStats]:
    """Compute ECAPO evidence and target, excluding pairs with no differences."""
    if not 0 <= lam <= 1:
        raise ValueError("lam must be in [0, 1]")
    if not math.isfinite(delta) or delta < 0:
        raise ValueError("delta must be finite and nonnegative")
    s = lcs_length(chosen, rejected)
    total = len(chosen) + len(rejected)
    unmatched = total - 2 * s
    if unmatched == 0:
        return None
    n_eff = total - 2 * lam * s
    return PairStats(len(chosen), len(rejected), s, 2 * s / total,
                     unmatched, n_eff, delta * n_eff)
