"""Find and independently validate adjacent equal-block certificates."""

from collections.abc import Sequence
from dataclasses import dataclass


@dataclass(frozen=True)
class Square:
    """Two adjacent identical blocks of length period starting at start."""

    start: int
    period: int


def verify(sequence: Sequence, witness: Square) -> bool:
    """Check a witness directly, independent of the finder."""
    a, p = witness.start, witness.period
    return (
        a >= 0 and p > 0 and a + 2 * p <= len(sequence)
        and all(sequence[a + j] == sequence[a + p + j] for j in range(p))
    )


def _ztable(data: list, separator: object) -> list[int]:
    n = len(data)
    z = [0] * n
    if not n:
        return z
    z[0] = n
    left = right = 0
    for i in range(1, n):
        k = min(right - i, z[i - left]) if i < right else 0
        while i + k < n:
            a, b = data[k], data[i + k]
            match = (a is b) if (a is separator or b is separator) else (a == b)
            if not match:
                break
            k += 1
        z[i] = k
        if i + k > right:
            left, right = i, i + k
    return z


def find_adjacent_square(sequence: Sequence) -> Square | None:
    """Return a detectable adjacent repeat, or None if the word is squarefree.

    The chosen witness is deterministic but not necessarily lexicographically
    first. Input symbols need only ordinary equivalence-style equality.
    Complexity assumes constant-time indexing and symbol comparison.
    """
    data = list(sequence)
    sep = object()

    def divide(l: int, r: int) -> Square | None:
        if r - l < 2:
            return None
        m = (l + r) // 2
        zr = _ztable(data[m:r] + [sep] + data[l:r], sep)
        zl = _ztable(data[l:m][::-1] + [sep] + data[l:r][::-1], sep)
        dr, dl = r - m + 1, m - l + 1

        for p in range(1, m - l + 1):
            a = m - p
            forward = zr[dr + a - l]
            back = zl[dl + r - a] if a > l else 0
            if back + forward >= p:
                return Square(a - back, p)

        for p in range(1, r - m + 1):
            b = m + p
            forward = zr[dr + b - l] if b < r else 0
            back = zl[dl + r - b]
            if back + forward >= p:
                return Square(m - back, p)

        witness = divide(l, m)
        return witness if witness is not None else divide(m, r)

    return divide(0, len(data))


def is_squarefree(sequence: Sequence) -> bool:
    """True precisely when no nonempty contiguous block repeats immediately."""
    return find_adjacent_square(sequence) is None
