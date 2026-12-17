# adjacent-square-certificate

Find a nonempty block immediately followed by another copy of itself, or
verify that no such block appears. A certificate gives its zero-based start
and length. This is a property of a sequence, not of individual integers.
Tokens may be unhashable.

    >>> from adjacent_square_certificate import find_adjacent_square, is_squarefree, verify
    >>> w = find_adjacent_square([7, 2, 3, 2, 3, 8])
    >>> (w.start, w.period, verify([7, 2, 3, 2, 3, 8], w))
    (1, 2, True)
    >>> is_squarefree("012021")
    True

The finder splits the word in half. Any repeat crossing the split has one of
its copies crossing the split, so its period is detected by comparing the
middle position with one that is one period to the left or right. Two Z
arrays track matching symbols forward and backward, using a fresh sentinel
outside the input alphabet. Splits recurse to cover repeats within a half.
The direct certificate verifier checks only the claimed pair of blocks.
The result is deterministic, but need not be the earliest repeat.

Python 3.10+, no dependencies, MIT. At most O(n log n) symbol comparisons
and O(n) auxiliary space for constant-time symbols. Run tests with
`python -m unittest -q` and `python -m doctest README.md`.
