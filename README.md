# 128 Big Numbers Divisor Sum

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/fsrx123/divisor-sum-128/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/fsrx123/divisor-sum-128/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Entry by @fusu888 for the make.fun bounty "128 Big Numbers Divisor Sum:
Fastest Python". Ranked by hidden tests passed (20 tests, 0.75 s each),
with smaller compressed size breaking ties — so the solver stays lean:
one file, no imports beyond `os`, `sys` and `math`.

## Problem

Input: N (1–128), then N integers X with 2 ≤ X < 2^62. For each X,
output sigma(X), the sum of all positive divisors of X (1 and X
included), one exact integer per line. On the grader the program reads
`/input/<id>.in` and writes `/output/<id>.out`; locally it falls back
to stdin/stdout. Each test has a 0.75 second wall limit.

## Approach

sigma is multiplicative, so the whole job is factoring each X:

1. **Batch-GCD trial division** — one gcd against the product of all
   primes up to 5000 decides whether any small factor exists; if so, a
   short trial pass strips them with multiplicities.
2. **Deterministic Miller-Rabin** — the known 7-base set that is exact
   for every n < 2^64, so primes (including X itself) are settled
   without factoring.
3. **Pollard-Brent rho** — batched gcd (blocks of 128) splits the
   remaining composites, recursing until every factor is prime.
4. sigma(X) = product over p^e || X of (p^(e+1) − 1)/(p − 1).

## Verification

- All four public examples (brief, edges, practice, full 128) match
  the reference outputs byte-for-byte; the full example runs in about
  0.14 s locally including interpreter start.
- 128 random small values checked against brute-force divisor sums.
- Stress: semiprimes with both factors near 2^31 mixed into a full
  128-number input finish well inside the limit.

## Run

    python3 -P -s main.py < input.txt

Python 3.13, standard library only. MIT licensed; see `LICENSE`.
