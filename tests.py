#!/usr/bin/env python3
"""Independent sanity checks (not part of the proof): sieve vs trial
division, primorial lemma and penultimate non-dividing property on random
small cases, known r=2 cycles, and the p=7,23 eliminations for e<=30."""
import random
from fractions import Fraction
from verify import sieve, alpha_initial, penult_bound

def phi(n):
    r, d = n, 2
    while d * d <= n:
        if n % d == 0:
            while n % d == 0: n //= d
            r -= r // d
        d += 1
    if n > 1: r -= r // n
    return r

def prime_factors(n):
    s, d = set(), 2
    while d * d <= n:
        while n % d == 0: s.add(d); n //= d
        d += 1
    if n > 1: s.add(n)
    return s

# sieve vs trial division, and known pi(200000)=17984
pr = sieve(200000)
assert len(pr) == 17984
assert [q for q in pr if q < 5000] == [n for n in range(2, 5000)
        if all(n % d for d in range(2, int(n**0.5) + 1))]

# primorial lemma: random odd M not divisible by 3, M < 10^6
alpha, L, nxt = alpha_initial(6, lambda q: q >= 5)
rng = random.Random(411)
for _ in range(3000):
    M = rng.randrange(1, 10**6) | 1
    if M % 3 == 0: continue
    assert Fraction(phi(M), M) >= alpha, M

# penultimate property: random u, p prime =7 mod 8, 2p^e = 2u+phi(u) form
# is rare; instead check the key implication directly: if q|u, q!=p and
# gcd(u,phi(u)) | p^e then q does not divide phi(u).
for _ in range(3000):
    u = rng.randrange(3, 10**6) | 1
    g = __import__('math').gcd(u, phi(u))
    for q in prime_factors(u):
        if g % q != 0:
            assert phi(u) % q != 0

# non-dividing bound vs brute force over squarefree A < 2e6 with
# q not dividing r-1 for distinct q,r | A (A odd); phi via sieve
N=2_000_000
phi_arr=list(range(N)); sqfree=[True]*N; fac=[[] for _ in range(N)]
for q in sieve(N):
    for m in range(q,N,q):
        phi_arr[m]-=phi_arr[m]//q
        if q*q<=m and m%(q*q)==0: sqfree[m]=False
        if m%2==1: fac[m].append(q)
best=Fraction(1)
for A in range(1,N,2):
    if not sqfree[A]: continue
    S=fac[A]
    if any((r-1)%q==0 for q in S for r in S if q!=r): continue
    v=Fraction(phi_arr[A],A)
    if v<best: best=v
bound,s0,_=penult_bound(6)  # A<1e6<2e6, bound must be <= brute min over larger range? no: use 10^7 bound
bound7,s0,_=penult_bound(7)
print(f"brute min phi(A)/A non-dividing A<2e6: {float(best):.6f}; lemma bound B=1e7: {float(bound7):.6f} (worst S0={s0})")
assert best>=bound7

# known r=2 odd cycles {1,3},{5,7},{35,47} under T(u)=odd part of 2u+phi(u)
def T(u):
    x = 2*u + phi(u)
    while x % 2 == 0: x //= 2
    return x
for a, b in [(1, 3), (5, 7), (35, 47)]:
    assert T(a) == b and T(b) == a, (a, b)

# p=7,23 eliminations, symbolic formulas checked for e<=30
for e in range(1, 31):
    # p=7: u0=5*7^(e-1); e=1 -> u1=7; e>=2 -> u1=47*7^(e-2)
    u0 = 5 * 7**(e-1)
    assert T(u0) == (7 if e == 1 else 47 * 7**(e-2))
    if e >= 3:
        u1 = 47 * 7**(e-2)
        assert (2*u1 + phi(u1)) // 2 == 467 * 7**(e-3) > 7**e
    # p=23: u0=17*23^(e-1); e=1 -> u1=25>23; e>=2 -> u1=567*23^(e-2)>23^e
    u0 = 17 * 23**(e-1)
    assert T(u0) == (25 if e == 1 else 567 * 23**(e-2))
    if e >= 2: assert 567 * 23**(e-2) > 23**e
print("ALL TESTS PASSED")
