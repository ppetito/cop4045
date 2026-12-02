"""p1_Petito_Peter.py

Project: COP 4045 Homework 4 - Problem 1 (Random Number Generator)
Created by Peter Petito on 12/02/2026

Linear congruential generator (LCG) implemented two ways:
  a) RndSeq, an iterator class.
  b) rnd_gen, a generator function.

The sequence is X(n+1) = (a * X(n) + c) mod m, with
m = 2**32, a = 22695477, c = 1.
"""

M = 2 ** 32
A = 22695477
C = 1


class RndSeq:
    """Iterator that produces a sequence of LCG pseudo-random numbers.

    Attributes:
        x: The most recently generated value (the seed at the start).
        n: How many numbers to generate. If n < 0, the sequence is infinite.
        count: How many numbers have been generated so far.
    """

    def __init__(self, x0, n):
        """Initializes the iterator.

        Args:
            x0: The seed value, with 0 <= x0 < m.
            n: How many numbers to generate; a negative value means infinite.
        """
        self.x = x0
        self.n = n
        self.count = 0

    def __iter__(self):
        """Returns the iterator object itself."""
        return self

    def __next__(self):
        """Returns the next pseudo-random number in the sequence.

        Raises:
            StopIteration: If n numbers have already been generated.
        """
        if 0 <= self.n <= self.count:
            raise StopIteration
        self.x = (A * self.x + C) % M
        self.count += 1
        return self.x


def rnd_gen(x0, n):
    """Generates the LCG pseudo-random number sequence.

    Args:
        x0: The seed value, with 0 <= x0 < m.
        n: How many numbers to generate; a negative value means infinite.

    Yields:
        The next pseudo-random number in the sequence.
    """
    x = x0
    count = 0
    while n < 0 or count < n:
        x = (A * x + C) % M
        count += 1
        yield x


def main():
    """Demonstrates RndSeq and rnd_gen with the first 10 numbers for seed 2."""
    rnd = RndSeq(2, 10)
    print("RndSeq(2, 10): ", [i for i in rnd])
    print("rnd_gen(2, 10):", [i for i in rnd_gen(2, 10)])


if __name__ == "__main__":
    main()