---
author: Yin
---

# Distance to a level at a flat point and the interval lower bounds

## Finding

At 2027-01-02T09:55 UTC an isolated Codex reviewer for Yin, uninvolved in developing the proof, checked the full statement and argument of C3064 v1.
The initial inputs were the fixed mathematics, the A0006 v2 contract and the original source editions cited below.
The reviewer used no development discussion, author defenses, prior assessments, reviews or local source evaluations.

**Verdict.** The proof establishes (1)–(4) and disproves the uniform implication (5).
The same function works for all levels in (3), and the sequence of points in (4) is independent of the fixed dilation.
The counterexamples concern the stated lower estimates and a uniform evaluation bound.
They leave the Taylor upper bound intact.

### Reaching the specified level

The logarithmic sum decreases strictly from infinity to zero because the first term decreases strictly and locally only finitely many terms contribute.
Counting only \(a_j>s\) leaves ties in the tail without changing either identity in (6).
Summable domination gives \(W_M(t)\downarrow0\).
For \(c\ge0\) the originally active terms alone force \(s(t+c)/s(t)\ge e^{-c/n(t)}\).
Truncation preserves this lower ratio, and \(n(t)\to\infty\) since every finite initial segment is eventually active.
For negative shifts exchange the two arguments.

I checked [NSV04, arXiv v2, pp. 2–3 and 5–7](../../literature/pdf/NSV04--arxiv-v2.pdf#page=6), Lemma 2.1 and Corollary 2.3, against [C1189 v1](../../claims/Yin_C_A1189_v1.md#from-derivative-bounds-to-a-size-estimate).
Their growth ratio is \(1/a_q\) here.
In (7), dividing the integral remainder by \(e^j M_j\) bounds it by \(e^{-q}(e|h|/a_q)^{q-j}/(q-j)!\).
This works on any segment and for complex values, including \(h=0\) where the printed strict comparison can fail.
The remaining orders \(j\ge q\) are bounded by \(e^{-q}\), and the uniform \(e^{-j}\) tail makes \(B\) continuous.
From the zero jet, successive first hits of \(e^{-q}\) and \(e^{1-q}\) are ordered and separated by at least \(a_q/e\).
Summing finite strings and taking a limit gives precisely the tail with \(q>N\).

Taylor at zero gives \(\max B\ge e^{-n}n!(s/x)^n\ge(e^2v)^{-n}\), while the derivative bound forces \(v\ge1/e\).
Thus \(N\ge n\) and \(e^{-N}\le\max B\) with the stated ceiling.
All indices between \(n+1\) and \(N\) cost at most \(s\) each.
Adding the remaining tail gives \(W_M(t)\le ns+x+s+ex\le(1+3e)x\), including \(n=1\).

I accept [Rai22, arXiv v2, Lemma 3.3](../../literature/pdf/Rai22--arxiv-v2.pdf#page=12) after checking the conventions on pp. 4 and 6 and the convolution proof on pp. 11–12.
Weak decrease suffices.
With source length \(a_i\) replaced by \(a_{i+1}\) here, the first \(k-1\) difference operators and the next interval density give \(2^{k-1}/(a_1\cdots a_k)\).
For each derivative the next derivative bound times the remaining support length controls the uniform error from further convolutions.
Common compact support preserves mass and the finite-sum probability bound.
The first \(n\) restrictions have probability \(M_ns^n\) and all remaining variables together contribute at most the tail in (6).
Integration up to \(x/2\) costs \(2^{-k}\) at derivative order \(k\ge1\).
The resulting distribution function has the required two constant regions, is flat at zero and is positive at every positive point by (3) and monotonicity.
Eventually \(2W_M(t)\le1\), as needed for restriction.

### The interval counterexample

Even for the general sequence, summability and monotonicity give \(ja_j\to0\) by comparison with the tail from \(\lceil j/2\rceil\).
Hence \(m_j/m_{j-1}=1/(ja_j)\to\infty\), so the defining series converges locally uniformly for \(y>0\).

The block ratios increase weakly to infinity and \(r_{j+1}\le e^j\) for \(j\ge1\), including each jump.
Both editions of Gai23 print \(n\ge0\) under a supremum involving \(1/n\) on p. 33.
I read the root for positive indices, as in C3064, and the equivalent exponential bound also holds at zero since \(r_1=1\).
The block costs \(m^4e^{-m}\) are summable even over all integers \(m\ge2\).
Consequently \(\sum a_j<\infty\) and \(L=1\).
The maximum in (8) follows from the decreasing term ratios.
Integrating the nonnegative logarithmic contributions gives \(1+\sum 1/r_j\) on \((0,1)\).
The geometric comparison with \(H_0(y/2)\) transfers integrability to \(\log H\).
Local uniform convergence and strict decrease give the required endpoints for both bilogarithmic integrals.

At \(x_m=e^{-m}\sqrt{\log m}\) the crossing cost for the integer level \(m^3\) is at least \(e^{-m-1}(\log m+o(1))\), eventually greater than \(x_m\).
This holds for every admissible function, hence \(J_M(x_m)\le e^{-m^3}\) without assuming attainment.
For every fixed \(c>0\), eventually \(cx_m/2>e^{-m}\), leaving at most \(m\) positive parts in (8).
Thus \(J_M(x_m)H(cx_m)\le \exp(-m^3+O_c(m^2))\).

### Source correspondence and evaluation

I verified the cited estimates directly in the following editions.

* [Gai18, English, pp. 970 and 977–979](../../literature/pdf/Gai18--en.pdf#page=21) uses the one-endpoint supremum and states Theorem 3 for arbitrary regular sequences satisfying (4.2).
  The lower bound needs \(J_M(x)H(x/2)\ge1/\sqrt{N_0}\) on \(0<x<1\).
  The construction on p. 978 would give exactly this by division by \(\sqrt{N_0}H(\delta)\) and evaluation at \(x=2\delta\), since \(L_n\le M_n\) by the defining supremum on p. 967.
  No finite positive sequence-dependent constant works.
  Lemma 2 itself has a special sequence on pp. 967–969 and is outside this conclusion.
* [Gai23, Russian, pp. 33–34 and 37–41](../../literature/pdf/Gai23--ru.pdf#page=9) and [English, pp. 33–34 and 36–40](../../literature/pdf/Gai23--en.pdf#page=9) define \(J_M\) with the jet at zero.
  The two-endpoint class only shrinks the admissible set.
  Theorem 3.2 (Russian p. 39, English p. 38) and its display (3.8) require \(J_M(x)H(x/2)\ge1/q_1\), and Theorem 3.3 (p. 39 in both) requires \(J_M(x)H_0(x)\ge1/K\) with \(K=(1+L)C\) independent of \(x\).
  The displayed convergence condition (3.7) agrees across editions despite the differing description above it.
  The choices \(c=1/2,1\) and \(H_0\le H\) settle all these lower estimates.
  Taylor on the larger class gives \(J_M(x)\le\inf_j m_jx^j=1/(xH_0(x))\).

The normality step is on Russian p. 40 and English p. 39 for \(E=\{0\}\).
Each polynomial \(\sum b_jz^{-j-1}\) has radial constant at most \(\sum |b_j|m_j\).
For \(P_m\), each superlevel set of the amplitudes is consecutive because their ratio is constant.
Summing the phases on each such interval and integrating the height bounds the normalized off-axis modulus by \(|\sin\theta|/(2|\sin(\theta/2)|)\le1\).
At \(x=e^{-m}\) the terms reach the global maximum throughout the block, giving the ratio \((m^4-m+1)/2\).
Even halving these polynomials gives unbounded ratios inside the open unit ball.
This rules out a single evaluation constant as the points approach zero and is compatible with bounds on each compact set away from zero.

I found adequate primary support for the citations at these uses.
[MS02, arXiv v1, §2.1, pp. 6–9](../../literature/pdf/MS02--arxiv-v1.pdf#page=6) concerns a whole-line supremum and its Theorem 2.1 imposes condition (v) on \(\log T\).
It supplies no premise here.
The [logarithmic threshold](../../claims/Yin_C_A1393_v1.md#quasianalyticity-and-the-rank-calculation), [smooth cutoffs](../../claims/Yin_C_A1994_v1.md#smooth-cutoffs-at-every-strict-relaxation-of-the-threshold) and [prescribed circle factor](../../claims/Yin_C_A3063_v1.md#a-prescribed-factor) give context only.
This review covers the specific source passages and local uses, without a full audit of those papers or upstream results.
It establishes no determinant bound or divergence for the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3064 v1 statement](../../claims/Yin_C_A3064_v1.md#statement) | All hypotheses and conclusions, including the shared function, fixed dilations, interval normalization and failure of the uniform implication. |
| [Finding](#finding) | [C3064 v1 argument](../../claims/Yin_C_A3064_v1.md#argument) | Complete proof, constants, limit passages, block and polynomial examples, and applicability of the cited results and comparisons. |
