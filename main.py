import os, sys
from math import gcd, isqrt

# Small primes by sieve; trial division strips cheap factors first.
def sieve(n=5000):  # trial primes; batch GCD makes the pass cheap
    bs = bytearray(b"\x01") * (n + 1)
    bs[0:2] = b"\x00\x00"
    for i in range(2, isqrt(n) + 1):
        if bs[i]:
            bs[i*i::i] = b"\x00" * len(bs[i*i::i])
    return [i for i, b in enumerate(bs) if b]

PRIMES = sieve()
# Batch-GCD product of the trial primes: one gcd tells whether any
# small factor exists, and the product tree walk finds which.
PROD = 1
for p in PRIMES:
    PROD *= p

# Deterministic Miller-Rabin bases, valid for all n < 2^64.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)

def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in BASES:
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

def pollard_brent(n):
    """Return a nontrivial factor of composite n (Brent's rho)."""
    if n % 2 == 0:
        return 2
    y, c, m = 2, 1, 128
    g = r = q = 1
    while g == 1:
        x = y
        for _ in range(r):
            y = (y * y + c) % n
        k = 0
        while k < r and g == 1:
            ys = y
            for _ in range(min(m, r - k)):
                y = (y * y + c) % n
                q = q * abs(x - y) % n
            g = gcd(q, n)
            k += m
        r *= 2
        if r > 1 << 22:  # unlucky polynomial: restart with new c
            c += 1
            y, g, r, q = 2 + c, 1, 1, 1
    if g == n:
        g = 1
        while g == 1:
            ys = (ys * ys + c) % n
            g = gcd(abs(x - ys), n)
        if g == n:
            return pollard_brent_retry(n, c + 1)
    return g

def pollard_brent_retry(n, c):
    y, m = 2 + c, 128
    g = r = q = 1
    while g == 1:
        x = y
        for _ in range(r):
            y = (y * y + c) % n
        k = 0
        while k < r and g == 1:
            ys = y
            for _ in range(min(m, r - k)):
                y = (y * y + c) % n
                q = q * abs(x - y) % n
            g = gcd(q, n)
            k += m
        r *= 2
    if g == n:
        g = 1
        while g == 1:
            ys = (ys * ys + c) % n
            g = gcd(abs(x - ys), n)
    return g if g != n else pollard_brent_retry(n, c + 1)

def factor(n, out):
    if n == 1:
        return
    if is_prime(n):
        out[n] = out.get(n, 0) + 1
        return
    d = pollard_brent(n)
    factor(d, out)
    factor(n // d, out)

def sigma(x):
    fac = {}
    n = x
    # Batch GCD: skip the whole trial-division pass when coprime.
    if gcd(n, PROD) != 1:
        for p in PRIMES:
            if p * p > n:
                break
            while n % p == 0:
                fac[p] = fac.get(p, 0) + 1
                n //= p
            if n == 1:
                break
    if n > 1:
        factor(n, fac)
    total = 1
    for p, e in fac.items():
        total *= (pow(p, e + 1) - 1) // (p - 1)
    return total

def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    count, xs = nums[0], nums[1:1 + nums[0]]  # first integer is N
    if len(xs) < count:  # tolerate a missing count line
        xs = nums
    return "\n".join(str(sigma(x)) for x in xs) + "\n"

def main():
    inp = "/input"
    if os.path.isdir(inp):
        names = [f for f in os.listdir(inp) if f.endswith(".in")]
        if names:
            name = names[0]
            with open(os.path.join(inp, name), "rb") as fh:
                data = fh.read()
            os.makedirs("/output", exist_ok=True)
            out_name = name[:-3] + ".out"
            with open(os.path.join("/output", out_name), "w") as fh:
                fh.write(solve(data))
            return
    sys.stdout.write(solve(sys.stdin.buffer.read()))

if __name__ == "__main__":
    main()
