# Erdős Problem #411, periods r = 3 and r = 4: bottleneck prime > 10^300 (r=3), > 10^5000 (r=4)

**Author:** David Balsa (davidbp87@gmail.com) · 23 December 2026
**Outcome class: PARTIAL.** This does not solve #411, does not rule out
r = 3 or r = 4, and no prize is attached to #411 that we know of. It
improves the best bottleneck-prime lower bound we could find for the
specific periods r = 3 and r = 4.

## Statement and status

Erdős–Graham (1980, p. 81), catalogued as Erdős Problem #411: for
g(n) = n + φ(n), for which n and r is g_{k+r}(n) = 2 g_k(n) for all
large k? The problem is open (erdosproblems.com/411; board of
erdosproblemaday.com as of 20 Dec 2026: OPEN, partial r = 2 result).
Known solutions have r = 2. The strongest recent bound we found is
Martini's Lean-verified theorem (github.com/rolottr/erdos-411-totient-doubling,
reviewed PARTIAL on erdosproblemaday.com, 20 Dec 2026, submission quhbbp):
every r ≥ 3 solution has a "bottleneck" prime p ≡ 7 (mod 8) with
p > 10^60. Searches on 23 Dec 2026 found no stronger r = 3 or r = 4
bound and no complete solution. The proof below is self-contained: it
re-proves the bottleneck structure elementarily and then strengthens
the bound for r = 3, 4 using one extra ingredient (Lemma 3, the
penultimate step is "non-dividing") that the two-step primorial
argument does not use.

## Theorem

If g_{k+r}(n) = 2 g_k(n) for all large k with r = 3, then the
bottleneck prime p of §1 satisfies p > 10^300. If r = 4, then
p > 10^5000.

## 1. The bottleneck cycle

For large k, g_k(n) is even (g_k(n) = 2 g_{k-r}(n)) and ≠ 2 (else the
next iterate is 3, odd), so g_k(n) ≥ 4 is even. Write
g_k(n) = 2^{a_k} u_k, u_k odd, a_k ≥ 1. Since φ(2^a u) = 2^{a-1}φ(u),

  g(2^a u) = 2^{a-1}(2u + φ(u)),

so u_{k+1} = T(u_k) := odd part of 2u_k + φ(u_k) and
a_{k+1} = a_k − 1 + s(u_k), s(u) := v₂(2u + φ(u)).
Eventual doubling gives u_{k+r} = u_k and a_{k+r} = a_k + 1 for large
k, i.e. Σ_{i=0}^{r−1} (s(u_{k+i}) − 1) = 1. (∗)

If some u = 1 occurs, the cycle is 1 → 3 → 1 (T(1) = 3, T(3) = 1),
s(1) = 0, s(3) = 3, and (∗) forces r = 2. Henceforth r ∈ {3, 4}, so
every u ≥ 3, φ(u) is even, s(u) ≥ 1, and (∗) says exactly one
s(u_i) = 2 and the rest equal 1. (The minimal period of the u-cycle
is exactly r: a smaller period d | r would make the sum in (∗) a
multiple of the period-d sum.)

For odd u ≥ 3: s(u) = 1 iff 4 | φ(u) (2u ≡ 2 mod 4). And
4 ∤ φ(u) iff u = p^e with p prime, p ≡ 3 (mod 4): two distinct odd
prime factors each contribute a factor 2 to φ(u), and for a prime
power φ(p^e) = p^{e−1}(p−1). For such u,
2u + φ(u) = p^{e−1}(3p − 1), and s(u) = v₂(3p − 1) = 2 iff
p ≡ 7 (mod 8).

Rotate the cycle so u_{r−1} = p^e, p ≡ 7 (mod 8). Then

  u₀ = p^{e−1}(3p − 1)/4 = p^{e−1} M,   M := (3p − 1)/4 < p,  p ∤ M,  3 ∤ u₀

(3 | u₀ would give 3 | p^{e−1}(3p−1), impossible as p ≠ 3), and for
0 ≤ i ≤ r−2, s(u_i) = 1 gives

  2u_{i+1} = 2u_i + φ(u_i),   u₀ < u₁ < … < u_{r−1} = p^e.      (1)

Put a_i = φ(u_i)/u_i. From (1), u_{i+1}/u_i = 1 + a_i/2, and

  ∏_{i=0}^{r−2} (1 + a_i/2) = u_{r−1}/u₀ = 4p/(3p − 1).        (2)

We lower-bound each a_i. Note a_i = ∏_{q | u_i} (1 − 1/q).

**Decompositions.** (i) a₀ ≥ (1 − 1/p)·φ(M)/M: equality if e ≥ 2
(p ∤ M), and a₀ = φ(M)/M if e = 1.
(ii) For r = 4, write u₁ = p^{e−2}A if e ≥ 2, where
A = pM + (p−1)φ(M)/2 = u₁/p^{e−2} < p²; if e = 1 put A = u₁ < p.
Then a₁ ≥ (1 − 1/p)·φ(A)/A, since the prime divisors of u₁ are those
of A, possibly plus p.
(iii) Penultimate step: u := u_{r−2} satisfies 2p^e = 2u + φ(u).
Write u = p^K A′, p ∤ A′. Then a_{r−2} ≥ (1 − 1/p)·φ(A′)/A′, and
A′ < p² if r = 3 (e = 1: A′ ≤ u₁ < p; e ≥ 2: u₁ = p^{e−2}A as in
(ii) with A < p² and A′ | A), while A′ < p³ if r = 4 (e ≤ 2:
A′ ≤ u₂ < p²; e ≥ 3: p^{e−3} | u₂ because p^{e−3} | 2u₁ and
p^{e−3} | φ(u₁) as u₁ = p^{e−2}A, so u₂ = p^{e−3}B, B < p³, and
A′ | B).

## 2. Two lemmas

**Lemma 1 (primorial).** Let C be a set of odd primes, L its shortest
initial segment with (∏_{q∈L} q)·next_C ≥ B, where next_C is the next
prime of C after L. If S ⊆ C is finite with ∏_{q∈S} q < B, then
∏_{q∈S} (1 − 1/q) ≥ ∏_{q∈L} (1 − 1/q).
*Proof.* If |S| ≥ |L| + 1, sorted dominance gives
∏_S q ≥ (∏_L q)·next_C ≥ B, contradiction; so |S| ≤ |L|, the i-th
smallest element of S is ≥ the i-th of L, and the claim follows since
each factor is < 1. ∎

Applied with S = prime divisors of M (all ≥ 5, since M odd, 3 ∤ M;
∏_S q ≤ M < p) and of A (odd; ∏_S q ≤ A < p²), Lemma 1 bounds
φ(M)/M and φ(A)/A from below given an upper bound on p.

**Lemma 2 (penultimate is non-dividing).** With u, A′ as in (iii),
A′ is squarefree and q ∤ (r − 1) for distinct primes q, r dividing A′.
*Proof.* gcd(u, φ(u)) | p^e: any common divisor divides
2u + φ(u) = 2p^e and is odd. So a prime q | A′ (q ≠ p, q | u) does
not divide φ(u), hence not φ(A′) (which divides φ(u)). If q² | A′
then q | φ(A′); if q | (r − 1) for another prime r | A′ then
q | φ(A′) = ∏_{s|A′} (s − 1) (once squarefree). ∎

**Lemma 3 (penultimate bound).** Let A′ be as in Lemma 2 with
A′ < B. Split its prime divisors at Y = 29: S₀ = {q | A′ : q ≤ 29},
S₁ = {q | A′ : q > 29}. Then φ(A′)/A′ ≥ β(B), where β(B) is the
minimum, over all non-dividing S₀ ⊆ {odd primes ≤ 29}, of
[∏_{q∈S₀}(1 − 1/q)] · [∏_{r∈L}(1 − 1/r)], L being the shortest
initial segment of primes r > 29 with r ≢ 1 (mod q) for all q ∈ S₀
such that (∏_L r)·next·(∏_{S₀} q) ≥ B.
*Proof.* S₀ is non-dividing by Lemma 2; every r ∈ S₁ satisfies
r ≢ 1 (mod q) for q ∈ S₀ (else q | r − 1); ∏_{S₁} r < B/∏_{S₀} q;
apply Lemma 1 to S₁ inside that prime class. ∎

There are 140 non-dividing S₀; β(B) is computed exactly (integer
arithmetic only) by `verify.py`.

## 3. Numerics

p = 7 and p = 23 are impossible for r ≥ 3: p = 7 gives
u₀ = 5·7^{e−1}; e = 1 gives u₁ = 7 (so r = 2), e = 2 gives u₁ = 47
with s(47) = 2 ≠ 1, e ≥ 3 gives u₁ = 47·7^{e−2},
u₂ = 467·7^{e−3} > 7^e, contradicting (1). p = 23 gives
u₀ = 17·23^{e−1}; e = 1 gives u₁ = 25 > 23, e ≥ 2 gives
u₁ = 567·23^{e−2} > 23^e, contradicting (1).

Hence p ≥ 31. Two ranges, both checked exactly by `verify.py`
(all comparisons are exact rational/integer comparisons; floats are
only printed):

*31 ≤ p ≤ 10⁸:* factor (1 − 1/p) ≥ 30/31, RHS of (2) ≤ 124/92.
Lemma 1/3 bounds: φ(M)/M ≥ 0.490765 (B = 10⁸, primes ≥ 5),
φ(A)/A ≥ 0.283439 (B = 10¹⁶, odd primes), β(10¹⁶) ≥ 0.436257 (r = 3),
β(10²⁴) ≥ 0.425852 (r = 4). Product in (2) ≥ 1.4987 (r = 3),
≥ 1.6971 (r = 4), both > 124/92 ≈ 1.3478. Contradiction.

*p > 10⁸:* factor (1 − 1/p) > 1 − 10⁻⁸, RHS of (2) < 4·10⁸/(3·10⁸−1)
≈ 1.33333334.
- r = 3, assume p ≤ 10³⁰⁰: φ(M)/M ≥ 0.254578 (Lemma 1, B = 10³⁰⁰,
  primes ≥ 5, |L| = 126, last prime 719), φ(A′)/A′ ≥ β(10⁶⁰⁰) ≥
  0.367642 (worst S₀ = {3,5,17,23,29}). Product ≥ 1.334509 >
  1.33333334. Contradiction, so p > 10³⁰⁰.
- r = 4, assume p ≤ 10⁵⁰⁰⁰: φ(M)/M ≥ 0.179735 (B = 10⁵⁰⁰⁰, |L| =
  1401, last 11689), φ(A)/A ≥ 0.111643 (B = 10¹⁰⁰⁰⁰, |L| = 2583,
  last 23159), φ(A′)/A′ ≥ β(10¹⁵⁰⁰⁰) ≥ 0.319146 (worst
  S₀ = {5,7,13,17,19,23}). Product ≥ 1.334327 > 1.33333334.
  Contradiction, so p > 10⁵⁰⁰⁰. ∎

## 4. How to check

    python3 verify.py    # exact checks above, ~11 s
    python3 tests.py     # independent sanity checks, ~35 s

`verify.py` sieves primes to 200000 (π = 17984, checked in tests.py
against trial division below 5000), builds the exact initial segments
of Lemma 1 and all 140 subset bounds of Lemma 3 as exact fractions,
and asserts each product exceeds its target. It raises if the sieve
were too short. `tests.py` checks Lemma 1 and the Lemma 3 bound
against brute force on small cases, the known r = 2 cycles
{1,3}, {5,7}, {35,47}, and the p = 7, 23 formulas for e ≤ 30.

## 5. What is ours and what isn't

The bottleneck structure (§1) and the primorial bound (Lemma 1) are
essentially Martini's (Dec 2026, Lean-verified, p > 10⁶⁰ for all
r ≥ 3); we reprove them elementarily and claim no priority. The new
ingredient is Lemma 2/3 (penultimate non-dividing constraint, applied
via the S₀ case split), which is what pushes r = 3 to 10³⁰⁰ and
r = 4 to 10⁵⁰⁰⁰; using all r − 1 steps of (2) instead of two is also
needed for r = 4. We found no earlier r = 3 / r = 4 bound beyond
10⁶⁰ in searches on 23 Dec 2026 (erdosproblemaday.com problem and
submission pages, general web search); that is a search result, not a
proof of novelty. #411 remains open; r = 3 and r = 4 are not ruled
out, only pushed to bottleneck primes above 10³⁰⁰ / 10⁵⁰⁰⁰.

## References

- P. Erdős, R. L. Graham, *Old and New Problems and Results in
  Combinatorial Number Theory* (1980), p. 81.
- T. F. Bloom, Erdős Problem #411, erdosproblems.com/411.
- F. Steinerberger, arXiv:2504.08023 (2025), r = 2 reduction.
- N. F. Martini, github.com/rolottr/erdos-411-totient-doubling
  (v0.1.0); review: erdosproblemaday.com/submission/quhbbp
  (PARTIAL, 20 Dec 2026), p > 10⁶⁰ for r ≥ 3.
