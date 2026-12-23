# Adversarial self-audit (23 Dec 2026)

No independent subagent reviewer was available (depth limit); this is
the author's adversarial pass. Each item was checked against the
README proof and code.

1. **Tail/cycle reduction.** Eventual equality only for large k:
   g_k even for k ≥ K+r, ≠2, odd parts cycle with period dividing r,
   sum (s−1)=1. u=1 in cycle ⇒ r=2 via s(1)=0,s(3)=3. Smaller period
   d|r would make the sum a multiple of the d-sum, so period = r.
   OK.
2. **s(u)=1 iff 4|φ(u)** for odd u≥3: 2u≡2 (mod 4). OK.
   **4∤φ(u) classification:** ≥2 distinct odd prime factors ⇒
   4|∏(q−1)|φ(u); prime power p^e ⇒ 4∤φ iff p≡3 mod 4; s=2 then
   forces p≡7 mod 8 (v₂(3p−1)=2). OK.
3. **Decompositions.** M=(3p−1)/4<p, p∤M, 3∤u₀. A<u² bound and
   A′<p² (r=3) / A′<p³ (r=4) checked in all e=1, e=2, e≥3 cases;
   p^{e−3}|φ(u₁) since v_p(u₁)≥e−2≥1. a_i ≥ (1−1/p)·(φ/·) checked
   case by case (prime set of u_i is that of M/A/A′ plus possibly p).
   OK.
4. **Lemma 1** sorted-dominance; empty S and A=1/M=1 edge cases give
   product 1 ≥ bound. Code: L is shortest initial segment with
   prod(L)·next ≥ B (loop returns before including next). OK.
5. **Lemma 2:** gcd(u,φ(u))|2p^e and odd ⇒ |p^e; q|A′, q≠p ⇒
   q∤φ(u) ⇒ q∤φ(A′) since φ(A′)|φ(u). Squarefree and q∤r−1 follow.
   Note q could divide p−1, but that only strengthens q∤φ(u); the
   implication used is valid. OK.
6. **Lemma 3 / code:** S₀ = prime divisors ≤29 (140 non-dividing
   subsets of 512); S₁ primes >29, r≢1 mod q for q∈S₀; code breaks
   when prod(S₀)·prod(L)·r ≥ B with r = next allowed prime, exactly
   Lemma 1's hypothesis for S₁ (∏_{S₁} < B/∏_{S₀}). Exact Fraction
   comparisons; floats only printed. Sieve to 200000, π checked =
   17984 and vs trial division <5000; code raises if sieve too short
   (largest prime needed: 23167). OK.
7. **Ranges:** p=7,23 eliminated explicitly (e=1,2,≥3 formulas also
   machine-checked e≤30 in tests.py). 31≤p≤10⁸: factor ≥30/31,
   target ≤124/92 (cross-multiplication at p≥31). p>10⁸: factor
   >1−10⁻⁸, target <4·10⁸/(3·10⁸−1) by monotonicity of 4p/(3p−1).
   Margins: r=3 product 1.334509 vs 1.333333 (margin 1.2e−3);
   r=4 1.334327 vs 1.333333 (margin 9.9e−4); exact, not float. OK.
8. **Novelty/scope:** prior p>10⁶⁰ (Martini, Lean, reviewed PARTIAL
   20 Dec 2026) cited; no stronger r=3/4 bound found in 23 Dec
   searches — stated as search result, not proof. PARTIAL only:
   r=3,4 not ruled out, #411 open, no prize claimed. OK.

Residual risks: novelty search is not exhaustive; proof is human +
exact computation, not Lean-formalised.
