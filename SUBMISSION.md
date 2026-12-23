# Submission text — Erdős #411 (PARTIAL)

Submitter: David Balsa <davidbp87@gmail.com>
Problem: Erdős #411, g(n)=n+φ(n), g_{k+r}(n)=2g_k(n) for all large k.
Label claimed: PARTIAL (bound improvement for r=3,4; problem remains open).

Result: any eventual-doubling solution with r=3 has bottleneck prime
p>10^300, and with r=4 has p>10^5000 (p≡7 mod 8 prime in the odd-part
cycle, u_{r-1}=p^e). This improves, for r=3 and r=4, the p>10^60 bound
for all r≥3 in Martini's Lean development (reviewed PARTIAL 20 Dec 2026,
submission quhbbp), which we cite and reprove elementarily.

New ingredient: the penultimate odd part u_{r-2} (2p^e=2u+φ(u)) has
gcd(u,φ(u))|p^e, so after removing p-factors it is squarefree with no
prime divisor q dividing r−1 for another prime divisor r
("non-dividing"). Splitting its prime divisors at 29 (140 non-dividing
subsets) and applying a primorial initial-segment bound in each
residue-restricted prime class gives φ(A′)/A′≥0.367642 for A′<10^600
(r=3) and ≥0.319146 for A′<10^15000 (r=4), versus ~0.29/~0.18 from the
unrestricted primorial bound. Combined with primorial bounds for the
other steps in ∏(1+a_i/2)=4p/(3p−1), exact rational arithmetic gives
product ≥1.334509 (r=3, assuming p≤10^300) and ≥1.334327 (r=4,
assuming p≤10^5000), both >4p/(3p−1)≈1.333333. Small p (7, 23, and
31≤p≤10^8) handled separately in the package.

Package: README.md (full proof), verify.py (exact checks, ~11 s),
tests.py (independent sanity/brute-force checks), AUDIT.md
(adversarial self-audit; no independent reviewer was available).
Repo: https://github.com/davidbp87-droid/erdos-411-r34-bottleneck commit b24d56f

What is not claimed: #411 is not solved; r=3 and r=4 are not ruled
out; no prize. Novelty: no stronger r=3/4 bound found in searches on
23 Dec 2026; bottleneck structure and primorial lemma are Martini's,
reproved here.
