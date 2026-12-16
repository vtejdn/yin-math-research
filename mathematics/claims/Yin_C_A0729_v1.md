---
author: Yin
---

# Invariant subspaces and a minimax identity for continuous dimensions

On 16 December 2026 UTC I investigated the replacement of the finite block symmetries of [C459](Yin_C_A0459_v1.md#repeating-one-choice-at-different-sizes) by arbitrary groups in the [subgroup question of S45](../strategies/Yin_S_A0045.md#the-remaining-subgroup-question).
For a projection in a rank closure, how much does one lose by imposing exact invariance?
This is relevant to [A0005](../tasks/Yin_T_A0005_v1.md#contract), [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#contract).

The finite orbit argument is in [Polishchuk and Ryan, arXiv v1, Theorem 3.1](../literature/pdf/PR26--arxiv-v1.pdf#page=6).
For comparison, their [Theorem 4.3](../literature/pdf/PR26--arxiv-v1.pdf#page=9) uses the geometry of the orthoscheme complex at finite lattice rank.
I use an integral in the parameter of a submodular objective.
The selection of a common measure at several levels is related to [their Lemma 5.1](../literature/pdf/PR26--arxiv-v1.pdf#page=10).
That argument uses integer gaps between distinct comparable elements.
Here the dimensions may be arbitrary real numbers and the conclusion is a minimax identity for a single lower semicontinuous submodular cost.
All estimates and existence assertions used below are proved directly.

## Statement

Let \(\mathcal L\) be a complete lattice with least element \(0\) and greatest element \(1\), with a strictly increasing dimension \(d\) taking values in \([0,n]\), \(n<\infty\), \(d(0)=0\), continuous on increasing and decreasing nets.
Suppose
\[
          d(a\vee b)+d(a\wedge b)=d(a)+d(b).
\]
Thus \(\rho(a,b)=d(a)+d(b)-2d(a\wedge b)\) is a metric.
For the triangle inequality use
\(d(a\wedge b)+d(b\wedge c)\le d(b)+d(a\wedge c)\)
by taking the join and meet of the two intersections.
Let \(\Gamma\) be any group acting on \(\mathcal L\) by dimension-preserving order automorphisms.
Let \(f:\mathcal L\to\mathbb R\cup\{+\infty\}\) be bounded below, lower semicontinuous for \(\rho\), finite at \(0\), and satisfies
\[
                 f(a\vee b)+f(a\wedge b)\le f(a)+f(b).
\]
Write \(\mu\) for any finitely supported probability measure on \(\Gamma\).
Then
\[
   \min_{x\in\mathcal L^\Gamma} f(x)
       =\min_{x\in\mathcal L}\sup_{g\in\Gamma} f(gx)
       =\sup_\mu\ \min_{x\in\mathcal L}\sum_{g}\mu(g) f(gx).         \tag{1}
\]
The finite sum is over the positive masses.
In particular for any \(p\in\mathcal L\),
\[
  \min_{q\in\mathcal L^\Gamma}\rho(p,q)
     =\min_{x\in\mathcal L}\sup_{g\in\Gamma}\rho(gp,x)
     \le\sup_{g\in\Gamma}\rho(gp,p).                                \tag{2}
\]
This holds for the lattice of matrix projections in a finite tracial von Neumann algebra, with \(\rho\) the rank of the difference.
It holds as well on each complete sublattice containing zero and the identity with its induced dimensions and ambient meets and joins.
For integer ranks the last inequality need not give the strict improvement by one in the finite cases of Polishchuk and Ryan.

For the application take a discrete group \(G\), an abelian subgroup \(A\), the left group von Neumann algebras with canonical trace summed on matrix diagonals, and
\[
        J=M_A'\cap M_G,\qquad Z=Z(J),\qquad
        L=\langle\operatorname{supp}z:z\in Z\rangle
\]
using Fourier support.
Write \(E_K(G)\) for the rank closure of the actual regular closure of \(KG\) in the affiliated algebra for a conjugation-stable subfield \(K\subseteq\mathbb C\).
For a matrix projection \(P\) over \(E_K(G)\) put
\[
          \eta(P)=\sup_{b\in\mathbb ZG\cap J}
                         \operatorname{rk}((1-P)bP)
\]
using diagonal copies of \(b\).
There exists a projection \(Q\) of the same size over \(E_K(G)\cap Z\) with
\[
                        \operatorname{rk}(P-Q)\le2\eta(P).          \tag{3}
\]
No determinant hypothesis is needed so far.
If in addition \(D(G)\) holds, then \(Q\) is over \(E_K(L)\), where \(L\) is locally virtually abelian.
Here \(D(G)\) denotes the nonnegative logarithmic Fuglede–Kadison determinant bound for integral matrices over \(G\) with zero omitted.
In particular, when \(Z=M_A\) and \(A\) is torsion-free this gives a projection over \(\operatorname{Frac}(KA)\) with (3).

## Averages and the width of near minimizers

We record the needed completeness argument.
If \(\sum_i\rho(x_i,x_{i+1})<\infty\), the join of a tail starting at \(i\) has dimension at most \(d(x_i)\) plus the tail sum.
Indeed adjoining \(x_{j+1}\) to a join containing \(x_j\) increases dimension by at most \(d(x_{j+1})-d(x_j\wedge x_{j+1})\).
The tail meet has the analogous lower bound.
Continuity on monotone nets gives equality of the decreasing limit of joins and the increasing limit of meets by strict increase of \(d\).
The common element is the metric limit since the distance between two elements of an interval is at most the dimension difference of its endpoints.
Thus \(\mathcal L\) is complete in \(\rho\) by taking subsequences.

Every cost as in the statement attains its minimum and has a largest minimizer.
Indeed subtract its finite infimum.
For a sequence of values below \(2^{-i}\) the finite tail joins have cost bounded by the corresponding sums by submodularity.
Pass to the full tail joins and their decreasing limit by lower semicontinuity and monotone continuity of dimension.
The limiting element has zero cost.
The join of all minimizers is a minimizer by the same argument with the net of finite joins.
These arguments also apply in the fixed sublattice, which is complete with the inherited operations.
They are the real-dimension argument of [C417](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) and [C712](Yin_C_A0712_v1.md#exact-invariance-of-the-approximants).

For each \(\mu\) and \(t\in\mathbb R\) write
\[
           F_{\mu,t}(x)=\sum_g\mu(g)f(gx)+t d(x),\qquad
           m_\mu(t)=\min_x F_{\mu,t}(x).
\]
These costs have the same properties, since the averaging is finite, all summands have a common lower bound and \(d\) is a continuous valuation.
Write \(x_\mu(t)\) for the largest minimizer.
The minimum is \(n\)-Lipschitz in \(t\).
The family \(x_\mu(t)\) is decreasing.
For \(s<t\), use the join of the two minimizers as a trial at \(s\) and their meet at \(t\).
The sum of changes is nonnegative and at most
\(-(t-s)(d(x_\mu(t))-d(x_\mu(t)\wedge x_\mu(s)))\).
Thus the latter dimension difference vanishes.

If \(F_{\mu,t}(y)\le m_\mu(t)+r\) and \(h>0\), then
\[
             \rho(y,x_\mu(t))
                \le 2r/h + d(x_\mu(t-h))-d(x_\mu(t+h)).             \tag{4}
\]
In fact use \(y\vee x_\mu(t-h)\) at \(t-h\) and \(y\wedge x_\mu(t-h)\) at \(t\).
By the same sum of changes one gets
\(d(y)-d(y\wedge x_\mu(t-h))\le r/h\).
Using \(t\) and \(t+h\) gives
\(d(x_\mu(t+h))-d(y\wedge x_\mu(t+h))\le r/h\).
Moving each end to \(x_\mu(t)\) costs at most the corresponding increment of dimension in this chain.
This proves (4).

## A common sequence of finite averages

Work on \([-1,1]\) with Lebesgue measure and put
\[
            b=\sup_\mu\int_{-1}^1 m_\mu(t)\,dt .
\]
This is finite by the lower bound and the trial zero.
Choose \(\mu_i\) with integral tending to \(b\).
For \(a_i(t)=x_{\mu_i}(t)\), we claim
\[
                        \int_{-1}^1 \rho(a_i(t),a_j(t))\,dt
                               \longrightarrow0\quad(i,j\to\infty). \tag{5}
\]
The integrand is measurable, since the two dimension functions and that of the meet are monotone.
Take \(\mu=(\mu_i+\mu_j)/2\) and \(y(t)=x_\mu(t)\).
By concavity in the measure,
\[
              r(t)=2m_\mu(t)-m_{\mu_i}(t)-m_{\mu_j}(t)\ge0 .
\]
The two losses of \(y(t)\) at \(\mu_i,\mu_j\) sum to \(r(t)\).
Apply (4) to both with \(r(t)\) as the bound for each, and integrate.
For \(0<h<1\) either integrated dimension increment is at most \(2nh\) by translation of the intervals.
Hence the integral in (5) is at most
\[
        4h^{-1}\left(2b-\int_{-1}^1(m_{\mu_i}+m_{\mu_j})\,dt\right)
                                +4nh .
\]
First take \(i,j\) large and then let \(h\) decrease, proving (5).
Replacing \(\mu_j\) by the distribution of \(g u^{-1}\) for \(g\) with law \(\mu_i\) and any \(u\in\Gamma\) leaves its minimum function unchanged and gives largest minimizer \(u a_i(t)\).
We thus have
\[
                  \sup_{u\in\Gamma}
                         \int_{-1}^1\rho(a_i(t),u a_i(t))\,dt\to0 . \tag{6}
\]

Pass to a subsequence for which successive integrals in (5) are summable.
There is a single set \(T\subset(-1,1)\) of full measure on which \(a_i(t)\) converges in rank distance to a decreasing family \(a(t)\), by completeness.
Order is preserved since \(x\le y\) is characterized by \(\rho(x,y)=d(y)-d(x)\).
For each fixed \(u\) we have \(ua(t)=a(t)\) almost everywhere by (6) and bounded convergence along this subsequence.
At every point of \(T\) where \(d(a(t))\) is continuous on \(T\), the element \(a(t)\) itself is continuous there in rank distance by nesting.
The same is true of \(u a(t)\).
Thus at each of these points equality holds for **every** \(u\), since for each \(u\) the set of equality has full measure and accumulates at the point.
This excludes at most countably many further parameters without taking an uncountable intersection of full-measure sets.

At every retained point \(t\), the elements \(g a_i(t)\) converge to \(a(t)\) uniformly over \(g\) in distance since \(a(t)\) is fixed.
Lower semicontinuity at this single point gives
\[
  \min_{x\in\mathcal L^\Gamma}\big(f(x)+t d(x)\big)
      \le f(a(t))+t d(a(t))
      \le \liminf_i m_{\mu_i}(t)
      \le\sup_\mu m_\mu(t).
\]
Indeed every lower bound strictly below \(f(a(t))\) holds throughout a neighborhood, so it bounds all terms in the average eventually.
Both outer functions are \(n\)-Lipschitz in \(t\), and the reverse inequality follows by testing any fixed point.
Use density to conclude equality at \(t=0\).
For \(t=0\) the last term of (1) is at most \(\inf_x\sup_g f(gx)\), itself at most the fixed minimum.
The fixed minimizer attains the latter infimum.
This proves (1).

The distance to \(p\) is submodular as a function of its other argument by the dimension formula and supermodularity of \(d(p\wedge x)\).
Apply (1) to obtain (2).
For the projection lattices in the statement, strictness and the continuity assumptions follow from faithfulness and normality, and the dimension formula follows from the [two-projection identity](../literature/pdf/AP18.pdf#page=43).
The kernel of the difference of projections is the sum of their common range and common kernel, giving the metric formula.

## Uniform displacement under an algebra of orbit sums

Use the complete lattice of subspaces over \(E_K(G)\) in the size of \(P\), by [C417](Yin_C_A0417_v1.md#operations-and-limits).
For every \(b\in\mathbb ZG\cap J\) and every integer \(c>\|b\|\), \(c+b\) and its inverse are bounded and over \(E_K(G)\).
Let \(\Gamma\) be the group generated by these units, acting by diagonal left multiplication on the ranges.
Each action is an order automorphism by relative inversion and taking the range of the product with the projection.
Dimensions are preserved by injectivity and the polar decomposition.

Every \(g\in\Gamma\) belongs to \(J\) and has real Fourier coefficients.
The latter assertion holds on the generators and is preserved by products and inverses, by conjugating the operators with coefficientwise complex conjugation on the group basis.
Its Fourier coefficients are constant on the finite conjugacy orbits under \(A\) and vanish on the infinite ones.
Consequently \(g\) is approximated in tracial \(2\)-norm by rational linear combinations of finite orbit sums.
Clearing a nonzero common denominator and using the definition of \(\eta(P)\) shows
\[
                       \operatorname{rk}((1-P)gP)\le\eta(P).
\]
Here rank is lower semicontinuous in tracial \(2\)-norm.
Indeed if \(X_i\to X\), the spectral dimension of \(|X|\) strictly above \(v>0\) is at most
\(\operatorname{rk}X_i+v^{-2}\|X_i-X\|_2^2\)
by intersecting with the kernel of \(X_i\) and using the squared trace norm on that intersection.
First pass to the lower limit and then let \(v\downarrow0\).
No common operator norm bound on the rational approximations is needed.

For \(p=\operatorname{im}P\) the rank on the left equals \(d(p)-d(p\cap gp)\), since \(g\) is invertible.
Hence \(\rho(p,gp)\le2\eta(P)\) for every \(g\).
By (2) there is an invariant \(q\) within this distance.
Its projection \(Q\) commutes with the diagonal copies of \(\mathbb ZG\cap J\).
Indeed invariance under \(c+b\) gives invariance under \(b\), and the same applies to \(b^*\).
These elements generate \(J\) by the orbit argument of [C724](Yin_C_A0724_v1.md#filtrations).
As \(A\) is abelian they include \(A\), so the entries of \(Q\) belong to \(J\) and commute with it.
This proves (3).

Under \(D(G)\), [C724 (1)](Yin_C_A0724_v1.md#statement) puts \(Q\) over \(E_{\mathbb C}(L)\).
Use [C725 (3)](Yin_C_A0725_v1.md#statement) with the rank invariance of [C476](Yin_C_A0476_v1.md#statement) to put it over \(E_K(L)\).
If \(Z=M_A\), the support group \(L\) is exactly \(A\).
For torsion-free \(A\) the fraction field conclusion now follows by C725.

The comparison uses a supremum over **all** integral sums commuting with the subgroup.
Small commutators with a single generating list give no such bound from the foregoing proof.

## Current assessment

[Selected decision](#decision-reviewed-minimax)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:37 |
| status | open |
| reason | Integrate the minimum over a real parameter to obtain an invariant minimizer without a finite orbit or integer gaps. Check the uniform quantifier over the group and the application to displacement in the algebra of conjugacy sums. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Complete lattices with bounded real dimension, lower semicontinuous submodular costs, (1)–(3) and their group algebra consequences. |
| argument | [Width](#averages-and-the-width-of-near-minimizers) | Completeness, attainment, nesting and the dimension estimate (4). |
| argument | [Averages](#a-common-sequence-of-finite-averages) | Integrated near-optimality, pair comparison, invariant point at continuity parameters and minimax identity. |
| argument | [Displacement](#uniform-displacement-under-an-algebra-of-orbit-sums) | Invertible elements, rational approximation, distance bound and descent to the support group. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Complete projection lattice under the indicated operations. |
| dependency | [C724](Yin_C_A0724_v1.md#statement) | Orbit algebra, Fourier support group and center intersection. |
| dependency | [C725](Yin_C_A0725_v1.md#statement) | Changing subfields by (3) and the abelian specialization. |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Rank invariance from the sign. |
| support | [C712](Yin_C_A0712_v1.md#exact-invariance-of-the-approximants) | Lower semicontinuous costs and greatest minimizers. |
| support | [C459](Yin_C_A0459_v1.md#repeating-one-choice-at-different-sizes) | Earlier application of the finite orbit bound. |
| support | [Anantharaman and Popa](../literature/pdf/AP18.pdf#page=43) | Proposition 2.4.5 on two projections. |
| support | [Polishchuk and Ryan](../literature/pdf/PR26--arxiv-v1.pdf#page=10) | Lemma 5.1 and the comparison with Theorems 3.1 and 4.3, which use integer ranks. |

### Decision reviewed-minimax

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:08 |
| status | proved |
| reason | The integrated minimum supplies a common sequence of finite averages and invariant minimizers even with real dimensions. The displacement bound in the relative center is unconditional. The descent to the support group uses the indicated determinant sign. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Complete lattices with bounded real dimension, lower semicontinuous submodular costs, (1)–(3) and their group algebra consequences. |
| argument | [Width](#averages-and-the-width-of-near-minimizers) | Completeness, attainment, nesting and the dimension estimate (4). |
| argument | [Averages](#a-common-sequence-of-finite-averages) | Integrated near-optimality, pair comparison, invariant point at continuity parameters and minimax identity. |
| argument | [Displacement](#uniform-displacement-under-an-algebra-of-orbit-sums) | Invertible elements, rational approximation, distance bound and descent to the support group. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Complete projection lattice under the indicated operations. |
| dependency | [C724](Yin_C_A0724_v1.md#statement) | Orbit algebra, Fourier support group and center intersection. |
| dependency | [C725](Yin_C_A0725_v1.md#statement) | Changing subfields by (3) and the abelian specialization. |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Rank invariance from the sign. |
| support | [C712](Yin_C_A0712_v1.md#exact-invariance-of-the-approximants) | Lower semicontinuous costs and greatest minimizers. |
| support | [C459](Yin_C_A0459_v1.md#repeating-one-choice-at-different-sizes) | Earlier application of the finite orbit bound. |
| support | [Anantharaman and Popa](../literature/pdf/AP18.pdf#page=43) | Proposition 2.4.5 on two projections. |
| support | [Polishchuk and Ryan](../literature/pdf/PR26--arxiv-v1.pdf#page=10) | Lemma 5.1 and the comparison with Theorems 3.1 and 4.3, which use integer ranks. |
| review | [R680](../audits/reviews/Yin_R_A0680_v1.md#finding) | Independent check of (1)–(4), simultaneous quantifiers, displacement, descent and known comparisons. |
