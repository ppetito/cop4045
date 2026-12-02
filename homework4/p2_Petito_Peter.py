"""p2_Petito_Peter.py

Project: COP 4045 Homework 4 - Problem 2 (Functional Programming)
Created by Peter Petito on 12/02/2026

Uses the rnd_gen LCG generator from Problem 1 together with lambda
expressions, map, filter, itertools and functools to build and filter
sequences of pseudo-random numbers.
"""

import functools
import itertools

from p1_Petito_Peter import rnd_gen


def gen_rndtup(m):
    """Generates an infinite sequence of random tuples (a, b).

    Two consecutive numbers from rnd_gen(1, -1) are taken modulo m and
    ordered so that 0 <= a <= b < m.

    Args:
        m: Upper bound (exclusive) for the tuple elements; m > 0.

    Yields:
        A tuple (a, b) with 0 <= a <= b < m.
    """
    rnd = rnd_gen(1, -1)
    while True:
        a = next(rnd) % m
        b = next(rnd) % m
        yield (min(a, b), max(a, b))


def part_a():
    """Displays the first 8 tuples produced by gen_rndtup(10)."""
    print("a) First 8 tuples from gen_rndtup(10):")
    print(list(itertools.islice(gen_rndtup(10), 8)))


def part_b():
    """Displays the first 8 tuples from gen_rndtup(10) with a + b >= 6."""
    tuples = itertools.filterfalse(lambda t: t[0] + t[1] < 6, gen_rndtup(10))
    print("b) First 8 tuples from gen_rndtup(10) with a + b >= 6:")
    print(list(itertools.islice(tuples, 8)))


def part_c():
    """Displays the first 8 tuples (a, b) with 0 <= a <= b <= 100.

    a comes from rnd_gen(1, -1) and b from rnd_gen(2, -1); tuples with
    a > b are filtered out.
    """
    pairs = ((a % 101, b % 101)
             for a, b in zip(rnd_gen(1, -1), rnd_gen(2, -1)))
    ordered = ((a, b) for a, b in pairs if a <= b)
    print("c) First 8 tuples (a, b) with 0 <= a <= b <= 100:")
    for t in itertools.islice(ordered, 8):
        print(t, end=" ")
    print()


def part_d():
    """Displays the first 10 random numbers in [0, 100] divisible by 13."""
    numbers = map(lambda x: x % 101, rnd_gen(1, -1))
    divisible = filter(lambda x: x % 13 == 0, numbers)
    print("d) First 10 random numbers between 0 and 100 divisible by 13:")
    print(list(itertools.islice(divisible, 10)))


def part_e():
    """Displays the component-wise sum of the first 10 tuples with a + b >= 5.

    The tuples come from gen_rndtup(10).
    """
    tuples = filter(lambda t: t[0] + t[1] >= 5, gen_rndtup(10))
    first_10 = itertools.islice(tuples, 10)
    total = functools.reduce(
        lambda s, t: tuple(map(lambda x, y: x + y, s, t)), first_10)
    print("e) Sum of the first 10 tuples from gen_rndtup(10) with a + b >= 5:")
    print(total)


def main():
    """Runs the demonstrations for parts a) through e)."""
    part_a()
    print()
    part_b()
    print()
    part_c()
    print()
    part_d()
    print()
    part_e()


if __name__ == "__main__":
    main()
