#!/usr/bin/env python3
"""Exact verification of primorial / penultimate bounds for Erdos #411 r=3,4.
All comparisons are exact integer arithmetic. Floats are used only to order
subsets; every subset is then checked exactly (no float in any decision
except the initial sieve bound, which is verified by exact product checks:
if the sieve were too short the code raises)."""
from fractions import Fraction
import math, sys, time

def sieve(n):
    s = bytearray(b"\x01")*(n+1); s[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5)+1):
        if s[i]: s[i*i::i] = b"\x00"*len(s[i*i::i])
    return [i for i in range(2, n+1) if s[i]]

PRIMES = sieve(200000)
ODD = [q for q in PRIMES if q >= 3]

def alpha_initial(B_exp, filt):
    """L = shortest initial segment of primes satisfying filt with
    prod(L)*next >= 10**B_exp. Return (Fraction prod(1-1/q), L, next)."""
    B = 10**B_exp; prod = 1; num = 1; L = []
    for q in ODD:
        if not filt(q): continue
        if prod * q >= B:
            return Fraction(num, prod), L, q
        L.append(q); prod *= q; num *= (q-1)
    raise RuntimeError("sieve too short")

def penult_bound(B_exp, Y=29):
    """Min over non-dividing S0 subset of odd primes <=Y of
    prod_{S0}(1-1/q) * prod_{L}(1-1/r), L shortest initial segment of
    primes r>Y, r!=1 mod q (q in S0), with prod(L)*next*prod(S0) >= 10**B_exp.
    Exact integer arithmetic throughout."""
    B = 10**B_exp
    small = [q for q in ODD if q <= Y]
    best = None; best_S0 = None; checked = 0
    for mask in range(1 << len(small)):
        S0 = [small[i] for i in range(len(small)) if mask >> i & 1]
        if any((r-1) % q == 0 for q in S0 for r in S0 if q != r):
            continue
        checked += 1
        prod0 = 1; num0 = 1
        for q in S0: prod0 *= q; num0 *= (q-1)
        prod = prod0; num = num0
        for r in ODD:
            if r <= Y: continue
            if any((r-1) % q == 0 for q in S0): continue
            if prod * r >= B:
                break
            prod *= r; num *= (r-1)
        else:
            raise RuntimeError("sieve too short")
        val = Fraction(num, prod)
        if best is None or val < best:
            best = val; best_S0 = tuple(S0)
    return best, best_S0, checked

def check_case(name, X_exp, alphas, factor, target):
    prod = Fraction(1)
    for a in alphas:
        prod *= (1 + factor * a / 2)
    print(f"{name}: X=10^{X_exp} alphas={[float(a) for a in alphas]} "
          f"product_lower={float(prod):.10f} target<={float(target):.10f} "
          f"margin={float(prod-target):.3e}")
    assert prod > target, f"FAILED {name}"
    return prod

def main():
    t0 = time.time()
    # --- small range 31 <= p <= 10^8 : factor >= 30/31, target <= 124/92
    f_small = Fraction(30, 31); t_small = Fraction(124, 92)
    a0s, L, nxt = alpha_initial(8, lambda q: q >= 5)
    print(f"small alpha0={float(a0s):.6f} L_last={L[-1] if L else None} next={nxt}")
    pen3s, s0, n = penult_bound(16)
    print(f"small penult r3 (B=1e16) >={float(pen3s):.6f} worst S0={s0} subsets={n}")
    check_case("r=3 small p", 8, [a0s, pen3s], f_small, t_small)
    a1s, L, nxt = alpha_initial(16, lambda q: q >= 3)
    pen4s, s0, n = penult_bound(24)
    print(f"small alpha1={float(a1s):.6f} penult r4 (B=1e24) >={float(pen4s):.6f} worst S0={s0}")
    check_case("r=4 small p", 8, [a0s, a1s, pen4s], f_small, t_small)

    # --- large range p > 10^8, assume p <= X for contradiction
    f_big = Fraction(10**8 - 1, 10**8)
    t_big = Fraction(4*10**8, 3*10**8 - 1)
    # r=3, X=10^300
    a0, L, nxt = alpha_initial(300, lambda q: q >= 5)
    print(f"r3 alpha0={float(a0):.6f} |L|={len(L)} last={L[-1]} next={nxt}")
    pen3, s0, n = penult_bound(600)
    print(f"r3 penult (B=1e600) >={float(pen3):.6f} worst S0={s0} subsets={n}")
    check_case("r=3 p<=1e300", 300, [a0, pen3], f_big, t_big)
    # r=4, X=10^5000
    a0, L, nxt = alpha_initial(5000, lambda q: q >= 5)
    print(f"r4 alpha0={float(a0):.6f} |L|={len(L)} last={L[-1]} next={nxt}")
    a1, L, nxt = alpha_initial(10000, lambda q: q >= 3)
    print(f"r4 alpha1={float(a1):.6f} |L|={len(L)} last={L[-1]} next={nxt}")
    pen4, s0, n = penult_bound(15000)
    print(f"r4 penult (B=1e15000) >={float(pen4):.6f} worst S0={s0} subsets={n}")
    check_case("r=4 p<=1e5000", 5000, [a0, a1, pen4], f_big, t_big)
    print(f"ALL CHECKS PASSED in {time.time()-t0:.1f}s")

if __name__ == "__main__":
    main()
