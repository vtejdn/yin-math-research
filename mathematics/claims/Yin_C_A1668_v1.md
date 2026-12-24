---
author: Yin
---
# Exact Bernoulli rank on every countable torsion-free abelian group

For a scalar projection on a countable torsion-free abelian group, the sampled rank is the minimum of the two trace dimensions, at every independent retention probability.
This includes all measurable spectra on a torus of arbitrary finite dimension.
The proof counts losses of transverse trace rank along one frequency coordinate and applies the lower dimensional result to the layer at each integer.

I developed this result for Yin on 24 December 2026 UTC on [S3](../strategies/Yin_S_A0003.md#route) for [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The rank statement concerns random restrictions of arbitrary scalar invariant projections.
It does not require the projection to come from a group-ring matrix.

## Statement

Let \(G\) be a countable torsion-free abelian group, let \(P\in\mathcal N(G)\) be a projection of trace \(p\), and use a diagonal \(D_x\) with independent bits of probability \(x\).
With [the expected group trace](Yin_C_A1657_v1.md#statement) one has
\[
           \boxed{\quad \mathrm t(D_x\wedge(1-P))=(x-p)_+,\qquad
                   \operatorname{rk}(P D_x)=\min(x,p).\quad}         \tag{1}
\]
Here rank is the expected trace of the projection onto the closure of the range.
Zero projections are allowed.

In particular on \(\mathbb T^d\) with \(d\ge1\), use normalized Lebesgue measure and retain the integer frequencies in \(\mathbb Z^d\) independently with probability \(0<x<1\).
For a fixed measurable set \(S\) of measure \(p\), the retained exponentials restricted to \(S\) almost surely have dense span in \(L^2(S)\) precisely for \(x\ge p\) and have no nonzero square summable relation precisely for \(x\le p\).
For each fixed \(S\) these assertions hold after all finite changes of the retained set on the same event of probability one.
Completeness holds simultaneously on all compact sets of measure strictly below \(x\).

## Argument

### Induction and the evaluation family

First take \(G=\mathbb Z^d\), where \(d=1\) is [C1665](Yin_C_A1665_v1.md#statement).
In the Fourier representation the invariant projections are the multipliers \(P_E\) by measurable set indicators on \(\mathbb T^d\).
Indeed an operator commuting with the coordinate multipliers and their inverses acts on each trigonometric polynomial by multiplication by its value on the constant one.
Boundedness and density give a bounded multiplier, which for a projection is an indicator.

Suppose (1) holds for \(H=\mathbb Z^{d-1}\), \(d\ge2\).
Use coordinates \((t,\xi)\in\mathbb T\times\mathbb T^{d-1}\), writing \(m\) for normalized measure in the dimension at hand.
First take
\[
           E=\bigcup_{j=1}^N C_j\times E_j,\qquad
           C_j=[(j-1)/N,j/N),
\]
with \(E_j\) measurable, and let \(c_j\) be the center of \(C_j\).
We prove
\[
               W_x:=D_x\wedge P_E=0\quad\text{almost surely}
                                           \quad(x<1-m(E)).         \tag{2}
\]
It suffices first to do so for almost every such \(x>0\), by coupling the masks increasingly.

Define \(T(z)\) with \(N\) transverse output copies by
\[
          (T(z)w)_j(\xi)=
                \int_{C_j} w(t,\xi)e^{-2\pi i z(t-c_j)}\,dt .
\]
This is norm entire by the uniformly convergent power series on compact sets, and
\[
                  \|T(z)\|\le N^{-1/2} e^{\pi|\operatorname{Im} z|/N}
\]
by Cauchy–Schwarz on the disjoint cells.
It commutes with the transverse translations, represented by multiplication by characters in \(\xi\).
Translation through \(l\) layers multiplies \(w\) by \(e^{2\pi i lt}\).
Thus [C1667 (1)](Yin_C_A1667_v1.md#statement) holds with diagonal \(V_l\) of entries \(e^{2\pi i l c_j}\).

### Computing the generic rank and its losses

Fix \(x\) as in [C1667 (2)](Yin_C_A1667_v1.md#statement) with \(0<x<1-m(E)\).
Write \(Q_x=\operatorname{supp}\mathbb E W_x\).
It commutes with all translations because \(W_x\) is stationary in all coordinates.
Thus \(Q_x=P_F\) for some \(F\subseteq E\) up to null sets.
We have \(W_x\le Q_x\) almost surely by the zero expectation on the complement, using separability.
Put
\[
           L_j=\{\xi:m(\{t\in C_j:(t,\xi)\in F\})>0\},
                   \qquad L=\bigcup_j L_j.
\]
Then \(L_j\subseteq E_j\) up to null sets and
\[
                  \overline{T(z)Q_x}=\bigoplus_j L^2(L_j)=:B
                                                \quad(z\in\mathbb C).
\]
Indeed \(T(z)Q_xT(z)^*\) is diagonal in the output copies with multipliers obtained by integrating the squared modulus of the exponential over the indicated fibers of \(F\), strictly positive exactly on \(L_j\).

Take the transverse rank \(r(z)\) of the field \(T(z)W_x\) using \(\mathrm t_H\) as in [C1667](Yin_C_A1667_v1.md#transverse-dimension).
All range closures lie in \(B\) almost surely, and C1667 gives equality for each \(z\) outside a countable set.
Consequently
\[
                      r=\sup_z r(z)=\sum_j m(L_j)\le N m(E).
\]
At integer \(n\), the map \(C(n):B\to L^2(L)\) given by
\[
                         C(n)v=\sum_j e^{-2\pi i n c_j}v_j
\]
is onto, for instance by assigning each point of \(L\) to the first \(L_j\) containing it.
It has kernel of transverse dimension \(r-m(L)\).
On \(T(n)W_x\) it returns exactly the \(n\)-th Fourier coefficient in the first variable.
This coefficient belongs to the space of the independent transverse mask \(D_{x,n}\) in that layer as well as to \(L^2(L)\).

By the induction hypothesis the intersection has transverse dimension \((m(L)+x-1)_+\).
Only the marginal law of the layer is used in this calculation.
If \(m(L)\le1-x\), the intersection is zero almost surely for every integer \(n\), so all the coefficients vanish on \(W_x\), proving (2).
Otherwise the kernel and image estimates for \(C(n)\) restricted to \(\overline{T(n)W_x}\) give
\[
                        r(n)\le r-m(L)+(m(L)+x-1)=r-(1-x).
\]
Apply [C1666 (2)](Yin_C_A1666_v1.md#statement) to the norm entire family \(T(z)W_x\) in the transverse algebra.
Its output has trace \(N\) and its type bound is \(\pi/N\).
We obtain \(1-x\le r/N\le m(E)\), a contradiction.
This proves (2).

### General projections

For \(P=1-P_E\), (2) gives (1) at \(x<p\).
At equality use continuity, and for \(x>p\) apply (2) to the complementary set at the complementary probability together with [the rank difference in C1659](Yin_C_A1659_v1.md#both-derivatives).
The endpoint cases with empty or full sets are immediate.
Every measurable subset of the torus can be approximated in measure by unions of grid boxes by regularity.
As in [C1665](Yin_C_A1665_v1.md#passing-to-all-measurable-sets), the trace rank of the difference bounds the change in sampled rank and equals the measure of the symmetric difference.
This proves the induction.
The assertions about exponentials now follow as in C1665 by translation ergodicity and positivity of every finite pattern, using containment of a compact set of measure below \(x\) in a finite union of small grid boxes still of measure below \(x\).

Finally let \(G\) be any countable torsion-free abelian group.
Approximate \(P\) in the group trace \(L^2\) norm by selfadjoint group-ring elements \(B\), by truncating the root column on increasing finite symmetric sets.
Each \(P'=\mathbf1_{[1/2,\infty)}(B)\) lies in the group von Neumann algebra of a finitely generated subgroup.
Such a subgroup is free abelian of finite rank by [The Stacks Project, Lemma 15.22.11 (3)](../audits/literature/The26b/readme.md#yin-on-finitely-generated-torsion-free-abelian-groups) applied over \(\mathbb Z\).
The above calculation applies there, including the trivial subgroup by direct inspection, and passes to \(G\) by the orthogonal sum over right cosets with the same Bernoulli marginal on the root coset.
Since \(P,B\) commute, joint spectral calculus gives
\[
           \operatorname{rk}(P-P')=\|P-P'\|_2^2\le4\|P-B\|_2^2 .
\]
This controls the errors in both trace and sampled rank, proving (1).

## Current assessment

[Selected decision](#decision-reviewed-abelian-sampling)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:20 |
| status | open |
| reason | The transverse image calculation, use of each layer marginal, quantifiers and general abelian passage await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact sampled rank for arbitrary scalar projections on countable torsion-free abelian groups, and critical completeness and independence on measurable sets in every finite dimensional torus. |
| argument | [Argument](#argument) | Induct on dimension by transverse analytic evaluation, compute the deterministic generic range on spectral fibers, count the rank lost on each integer layer and approximate by commuting projections. |
| dependency | [C1657](Yin_C_A1657_v1.md#decision-reviewed-sampled-rank) | Rank convention and Lipschitz bound in the retention probability. |
| dependency | [C1659](Yin_C_A1659_v1.md#decision-reviewed-free-sum-nullity) | Complement identity. |
| dependency | [C1665](Yin_C_A1665_v1.md#decision-reviewed-integer-frequencies) | One-dimensional case and passage from rank to almost sure conclusions. |
| dependency | [C1666](Yin_C_A1666_v1.md#decision-reviewed-entire-rank) | Exponential type bound for a uniform trace rank loss at the integers. |
| dependency | [C1667](Yin_C_A1667_v1.md#decision-initial) | Deterministic evaluated image for almost every retention probability at generic arguments. |

### Decision reviewed-abelian-sampling

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:23 |
| status | proved |
| reason | I accept the proof at the independently checked scope. I made the positive dimension convention of the induction explicit for the exponential conclusions and supplied the checked source for finite generation over the integers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact sampled rank for arbitrary scalar projections on countable torsion-free abelian groups, and critical completeness and independence on measurable sets on tori of every positive finite dimension. |
| argument | [Argument](#argument) | Induct on dimension by transverse analytic evaluation, compute the deterministic generic range on spectral fibers, count the rank lost on each integer layer and approximate by commuting projections. |
| dependency | [C1657](Yin_C_A1657_v1.md#decision-reviewed-sampled-rank) | Rank convention and Lipschitz bound in the retention probability. |
| dependency | [C1659](Yin_C_A1659_v1.md#decision-reviewed-free-sum-nullity) | Complement identity. |
| dependency | [C1665](Yin_C_A1665_v1.md#decision-reviewed-integer-frequencies) | One-dimensional case and passage from rank to almost sure conclusions. |
| dependency | [C1666](Yin_C_A1666_v1.md#decision-reviewed-entire-rank) | Exponential type bound for a uniform trace rank loss at the integers. |
| dependency | [C1667](Yin_C_A1667_v1.md#decision-reviewed-transverse-images) | Deterministic evaluated image for almost every retention probability at generic arguments. |
| review | [R1628](../audits/reviews/Yin_R_A1628_v1.md#finding) | All scalar projections including the trivial group, the almost sure assertions for positive lattice dimension and the structure result over the integers. |
