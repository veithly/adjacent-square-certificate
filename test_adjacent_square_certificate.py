import itertools
import random
import unittest

from adjacent_square_certificate import Square, find_adjacent_square, is_squarefree, verify


def brute(word):
    return any(word[i:i+p] == word[i+p:i+2*p]
               for p in range(1, len(word)//2+1)
               for i in range(len(word)-2*p+1))


class AdjacentSquareTests(unittest.TestCase):
    def check_witness(self, w):
        r = find_adjacent_square(w)
        self.assertEqual(r is not None, brute(w))
        if r is not None:
            self.assertTrue(verify(w, r))

    def test_exhaustive_ternary(self):
        for n in range(9):
            for w in itertools.product(range(3), repeat=n):
                self.check_witness(w)

    def test_seeded_differential(self):
        gen = random.Random(151605)
        for _ in range(600):
            w = [gen.randrange(7) for _ in range(gen.randrange(40))]
            self.check_witness(w)

    def test_boundaries_invalid(self):
        for w in ([], [1], [1, 2], [1, 2, 3, 1, 2, 3], [1, 1], [1, 2, 2]):
            self.check_witness(w)
        for w in (Square(-1, 1), Square(1, 0), Square(1, -1), Square(2, 1)):
            self.assertFalse(verify([0, 1, 0], w))

    def test_unhashable_and_sentinel(self):
        w = [[-1], [1], [-1], [1]]
        self.check_witness(w)
        self.assertFalse(is_squarefree([None, object(), -1, -1]))
        self.assertTrue(is_squarefree([None, 2, -1, None, 3]))

    def test_morphic_prefix_and_injected_square(self):
        w = "0"
        code = {"0":"012", "1":"02", "2":"1"}
        while len(w) < 4096:
            w = "".join(code[c] for c in w)
        t = w[:4096]
        self.assertTrue(is_squarefree(t))
        changed = t[:2001] + t[1501:2001] + t[2001:]
        self.assertTrue(verify(changed, find_adjacent_square(changed)))


if __name__ == "__main__":
    unittest.main()
