---
author: Yin
---
# Recognizing all logarithmic scales on a real curve with factor coefficients

On a smooth affine curve, every rank compatible with comparison by Hermitian squares at zero cost arises at one logarithmic scale.
To use the **same representations** at every scale, it suffices to check monotonicity and two power identities.
Both power identities are needed in this test.
The resulting measures describe the orders of the singular values of all matrices, even with arbitrary coefficients affiliated with a finite factor.

I obtained the result for Yin on 22 December 2026 UTC for the comparison of algebraic and spectral precision in [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#contract).
It combines the [ranks on a curve in C1050](Yin_C_A1050_v1.md#statement) with the [zero-cost comparison in C1212](Yin_C_A1212_v1.md#statement).
For the orders from a fixed family of polynomial perturbations compare [C1146](Yin_C_A1146_v1.md#the-whole-distribution-and-a-pencil).

## Statement

### Points at one scale

Let \(A\) be a finitely generated commutative complex star algebra which is a normal domain of dimension one.
Let \(E=L^0(\mathcal M)\) for a finite factor \(\mathcal M\) with faithful normal tracial state, allowing \(E=\mathbb C\).
Use \(S=E\otimes_{\mathbb C}A\) with the tensor product involution.
A real point is a character \(A\rightarrow\mathbb C\) respecting the involution.
Identify points with their maximal ideals.

Use [C1050](Yin_C_A1050_v1.md#ranks-on-the-curve) to write \(r_0\) for the generic rank and \(r_{\mathfrak p,n}\) for the normalized rank of multiplication modulo \(\mathfrak p^n\) with the specified coefficients.
Use the ranks of [C1212, (1)](Yin_C_A1212_v1.md#two-equivalent-descriptions), i.e. normalized Sylvester matrix ranks on \(S\) respecting both comparisons by sums of Hermitian squares.
If there is no real point, there are no such ranks.
Otherwise they are exactly the countable probability mixtures of
\[
           r_0,\qquad r_{\mathfrak p,n}
                    \quad(\mathfrak p\text{ real},\ n\ge1).         \tag{1}
\]
Every such rank is a logarithmic limit at a single scale in the sense below.

### Using all scales together

Let \((r_t)_{t>0}\) be any family of the indicated ranks.
Here \(r_0\) always denotes the generic rank, with no assertion about the limit at zero.
Let \(V_{\mathfrak p,k}\) be any row generating the ideal \(\mathfrak p^k\), for each real point \(\mathfrak p\) and positive integer \(k\).
The following conditions are equivalent.

1. There are unital star homomorphisms \(\pi_i\) from \(S\) to affiliated algebras with faithful normal tracial states and numbers \(L_i\rightarrow\infty\), satisfying [the upper-tail requirement (3) of C1212](Yin_C_A1212_v1.md#a-necessary-inequality-for-logarithmic-limits), such that for every matrix \(X\) and every \(t>0\),
\[
                     B_{tL_i}(\pi_i(X))\rightarrow r_t(X).          \tag{2}
\]
Here \(B_L\) integrates \((1-L^{-1}\log^-s)_+\) against the singular law with summed trace and uses zero at \(s=0\).
Nets are allowed.
2. On these rows alone \(r_t\) is nondecreasing in \(t\) and satisfies
\[
           r_t(V_{\mathfrak p,mk})=r_{t/m}(V_{\mathfrak p,k})
                                    \qquad(m=2,3).                  \tag{3}
\]
3. There is a family of finite positive measures \(\mu_{\mathfrak p}\) on \((0,\infty]\) with \(\sum_{\mathfrak p}\|\mu_{\mathfrak p}\|\le1\) such that
\[
           1-r_t(V_{\mathfrak p,k})
                   =\int \min(1,kv/t)\,d\mu_{\mathfrak p}(v).       \tag{4}
\]

In (2) we can use all sufficiently large real \(L\) in place of \(L_i\) with scalar evaluations on the curve, mixtures by a probability measure and the original factor on the coefficient side.
The measures in (4) are unique.
In (3) the two left sides may equivalently be replaced respectively by \(r_t(V^*V)\) and \(r_t(VV^*V)\) for \(V=V_{\mathfrak p,k}\).
Neither one power condition by itself together with monotonicity, nor the pair without monotonicity, suffices.

### The law of orders

For any such realization and a matrix \(X\) of width \(d\), push the singular law of \(\pi_i(X)\) to \([0,\infty]\) by \(s\mapsto L_i^{-1}\log^-s\), taking zero singular values to infinity.
The measures converge weakly to
\[
     (d-r_0(X))\delta_\infty+
     \left(r_0(X)-\sum_{\mathfrak p,k} h_{\mathfrak p,k}\|\mu_{\mathfrak p}\|\right)\delta_0
       +\sum_{\mathfrak p,k} h_{\mathfrak p,k}\,(v\mapsto kv)_*\mu_{\mathfrak p}.       \tag{5}
\]
Here \(h_{\mathfrak p,k}\) are the [nonnegative multiplicities of C1050, (2)](Yin_C_A1050_v1.md#the-rank-formula), computed from \(a_j=j r_{\mathfrak p,j}(X)\) as \(a_{k+1}-2a_k+a_{k-1}\), with \(a_0=0\).
Only real points are used in these sums.
No integrability of the orders or of the logarithms is required.

## Argument

### The coefficient ring and the real points

We check the coefficient hypotheses of C1050.
Affiliated operators form a regular ring by relative inversion.
Rank is faithful by the faithful trace.
The center is scalar, since for a central element the polar part and the spectral projections of its absolute value commute with every unitary of the factor.
A nonzero ideal contains a nonzero projection \(P\) by relative inversion.
Finitely many subprojections equivalent to subprojections of \(P\) suffice to sum to one.
Indeed projections are comparable in a factor by taking a maximal partial isometry matching subprojections.
If both remainders were nonzero, a nonzero operator between them would give another match by polar decomposition.
Such an operator exists since the supremum of all unitary translates of a nonzero projection is central and hence one.
Thus for a remainder of trace at least \(\tau(P)\) one can remove a copy of \(P\), and a last smaller remainder embeds into \(P\).
The ideal consequently contains one.

For completeness take a subsequence \(a_j\) of a rank Cauchy sequence with successive differences of rank at most \(2^{-j}\).
Choose projections \(P_j\) on which \(a_j\) is bounded, of omitted trace at most \(2^{-j}\), using spectral cuts.
Let
\[
               Q_k=\bigwedge_{j\ge k}
                    \big(P_j\wedge \pi_{\ker(a_{j+1}-a_j)}\big).
\]
These increase to one.
On \(Q_k\) all \(a_j,\ j\ge k\) act as \(a_k\), since the individual products are bounded there and their affiliated differences vanish there.
They define a compatible operator on the increasing union of these subspaces.
Its adjoint is densely defined by the same construction for \(a_j^*\), pairing on the two increasing unions at a common late index.
Its closure is affiliated by invariance under the commutant unitaries, and the rank distance to \(a_k\) is bounded by the omitted trace of \(Q_k\).
This gives completeness.

The algebra \(A\) is Noetherian by finite generation.
All its residue fields are \(\mathbb C\).
Indeed they are countably spanned, whereas a single transcendental \(x\) in a field over \(\mathbb C\) would give uncountably many linearly independent elements \((x-c)^{-1}\), \(c\in\mathbb C\), by clearing denominators.
Thus [C1050](Yin_C_A1050_v1.md#ranks-on-the-curve) applies, including its identification of all matrix values by restriction to \(A\).

Choose finitely many selfadjoint generators of \(A\).
Their defining ideal in the polynomial algebra has a finite list of real generators, by taking real and imaginary parts and using stability under conjugation.
If there is no real point, the real equations have no common real solution.
The [sign certificate of LPR20, Theorem 1.2.9](../audits/literature/LPR20/readme.md#sign-certificates) with no inequality conditions gives \(-1\) as a sum of squares in the selfadjoint real algebra.
This allows the column comparison of \(1\) with zero, a contradiction.

For a nonreal point \(\mathfrak q\), some selfadjoint \(a\in A\) has value \(\lambda\notin\mathbb R\) there.
Since \((a-\lambda)^*(a-\lambda)\) dominates \((\operatorname{Im}\lambda)^2\) by a square, any admissible rank gives \(a-\lambda\) rank one.
It has rank at most \(1-1/n\) at \(r_{\mathfrak q,n}\), so all weights there are zero.
This proves the necessary restriction in (1).

### From the two powers to a measure

For \(V=V_{\mathfrak p,k}\), the two matrices \(V^*V,\ VV^*V\) have the same ranks as \(V_{\mathfrak p,2k},V_{\mathfrak p,3k}\) respectively at all the points of (1).
Indeed in a local parameter at any real point, which may be chosen selfadjoint, \(V=u^l V'\) with at least one entry of \(V'\) a unit.
Here \(l=k\) at \(\mathfrak p\), and \(l=0\) elsewhere.
Then \(V'(V')^*\) has positive constant term.
By invertible row and column changes the two matrices have a single nonzero diagonal entry up to zero padding, of order \(2l,3l\), respectively.
At the generic point they have rank one as well.
A selfadjoint parameter exists since \(\mathfrak p/\mathfrak p^2\) is one-dimensional and is spanned by the images of the selfadjoint generators minus their values.
We use here the local discrete valuation rings and power series description of [C1050](Yin_C_A1050_v1.md#ranks-on-the-curve).
In an affiliated representation the two matrices have the squared and cubed positive singular values of \(V\) by polar decomposition.
This proves (3) from (2), and monotonicity follows directly.

Fix one real point and abbreviate \(b_t(k)=1-r_t(V_{\mathfrak p,k})\), setting \(b_t(0)=0\).
For each \(t\), the sequence is nondecreasing, concave and bounded by one, since the rank decomposition gives a mixture of the functions \(\min(1,k/n)\) and zero.
In particular for \(j\ge k\ge1\),
\[
                 b_t(k)\le b_t(j)\le(j/k)b_t(k).                   \tag{6}
\]
Put \(f(s)=b_{1/s}(1)\) for \(s>0\), nondecreasing by assumption.
Write \(D=\{2^a3^b:a,b\in\mathbb Z_{\ge0}\}\).
Equation (3) gives
\[
           b_{nt}(nk)=b_t(k),\qquad b_{nt}(m)=f(m/(nt))
                                  \quad(n,m\in D).
\]
Ratios \(m/n\) are dense on the positive half-line.
Indeed \(\log 2/\log 3\) is irrational by unique factorization, so the additive group generated by these logarithms contains arbitrarily small positive elements by the pigeonhole principle.
Their integer multiples prove density.

For ratios tending to one from above or below, (6) at \(n,m\) squeezes \(f(m/(nt))\) to \(f(1/t)\).
Monotonicity then gives continuity at each \(1/t\).
Taking ratios tending to \(k\) and applying (6) at \(nk,m\) now gives \(b_t(k)=f(k/t)\).
Concavity on arbitrarily fine equally spaced grids and continuity show that \(f\) is concave on \((0,\infty)\).

For clarity we describe the measure explicitly.
The right derivative \(g=f'_+\) is nonnegative, nonincreasing and right continuous, with limit zero at infinity.
It integrates to \(f(b)-f(a)\) on any \([a,b]\subset(0,\infty)\), as follows by bounding secant slopes by the two endpoint derivatives.
Take the positive Stieltjes measure \(\nu\) on \((0,\infty)\) with \(\nu((s,\infty))=g(s)\).
Then
\[
        f(s)=f(0+)+\int\min(s,x)\,d\nu(x),\qquad
        \int x\,d\nu(x)=f(\infty)-f(0+).
\]
These equalities follow by integrating the tail and taking monotone limits, with \(f(\infty)=\lim_{s\rightarrow\infty}f(s)\).
Put mass \(f(0+)\) at infinity and push \(x\,d\nu(x)\) forward by \(x\mapsto1/x\) to obtain \(\mu_{\mathfrak p}\).
This gives (4).
The construction is unique since the right derivative recovers the open tail of \(\nu\) and the limit at zero recovers the atom at infinity.
Its total mass is \(\lim_k b_t(k)\), exactly the total weight of the point \(\mathfrak p\) in the mixture for any \(r_t\).
Thus the required sum is at most one.

### Realizing the measures simultaneously

At every real point choose a selfadjoint parameter \(u\in A\) as above.
The Taylor expansion into \(\mathbb C[[u]]\) gives actual characters respecting the involution for sufficiently small real \(u\).
Here is a direct convergence argument.
Write the centered selfadjoint generators as \(x_j\).
Since \(x_j-c_j u\in\mathfrak p^2\) for suitable real \(c_j\), they satisfy in \(A\)
\[
                     x_j=c_j u+Q_j(x)
\]
where the real polynomials \(Q_j\) have no terms of degrees below two.
Indeed the centered generators generate the ideal of the point, and one can average coefficients with their conjugates.
There is a unique formal solution with zero constant terms by degree recursion, so it is the image in the completion.
For convergence, choose a constant \(C\ge1\) bounding all \(|c_j|\) and the sum of absolute coefficients of each \(Q_j\).
The common scalar majorant defined by
\[
                      h=Cz+Ch^2/(1-h),\qquad h(0)=0
\]
has a convergent expansion near zero by the quadratic formula with the square root expanded at one.
Its coefficients are nonnegative by recursion.
Induction on degree bounds the absolute coefficients of each \(x_j\) by those of \(h\).
All relations hold on that disk by their formal identities, and the expansions are real on the real axis.
A nonzero \(a\in A\) has finite order at the point since the local ring is a discrete valuation ring.

For each \(\mathfrak p\) of positive mass choose \(\epsilon_{\mathfrak p}>0\) small enough that the real parameter interval \([0,\epsilon_{\mathfrak p}]\) is inside such a disk.
At \(v\in(0,\infty]\) use the character at
\[
                     u=\epsilon_{\mathfrak p}\exp(-vL),
\]
taking \(u=0\) at infinity.
Use the remaining probability mass for a generic component at any one real point, with \(u=\epsilon_{\mathfrak p}\exp(-\sqrt L)\), choosing its radius as needed.
This defines a measurable family on the countable disjoint union of the measure spaces and the extra component.
Denote the probability space by \((\Omega,\beta)\).
Use the finite von Neumann algebra
\(\mathcal M\bar\otimes L^\infty(\Omega,\beta)\) with product trace.
Represent \(E\) on the first factor and the curve by the character functions on the second.
These may be unbounded across points, but the affiliated products commute and give the required star homomorphism on the algebraic tensor product.
For every fixed scalar function in \(A\) the representing functions are bounded in \(L\) at each parameter, hence have uniformly tight laws.
The same is true of the constant coefficient operators.
For finite sums of products, intersect low spectral subspaces of the finitely many coefficients and scalar functions, all cross-factor pairs commuting.
The lost trace is bounded by the sum of their discarded masses.
This gives tightness on \(S\) and in particular (3) of C1212.

The row \(V_{\mathfrak p,k}\) has Euclidean norm of exact order \(k\) near its own point, and order zero at every other real point.
Thus its limit at scale \(tL\) satisfies (4) by bounded convergence, including the contribution of the generic component.
Every pointwise cluster value on all matrices of \(S\) is a Sylvester rank by C1212 and is supported as in (1).
Such a rank is determined by these rows by C1050.
Since the evaluations \(B_{tL}\) lie in compact intervals for each matrix, compactness of the product gives convergence to \(r_t\).
The construction works simultaneously for every \(t\).

The same construction proves sufficiency at a single scale, without assuming the ranks in (1) satisfy the comparisons in advance.
For prescribed weights at \(r_{\mathfrak p,n}\), place those masses at \(v=1/n\) and take \(t=1\).
Every cluster rank has the desired weights by the row tests and C1050, and satisfies (1) of C1212.
This proves the classification.

### Determination of the entire order law

Formula (5) is a positive measure.
Indeed for each point the sum of the \(h_{\mathfrak p,k}\) is \(r_0(X)-r_{\mathfrak p,1}(X)\le r_0(X)\) by C1050.
Its mass is \(d\).
Its integral against \((1-x/t)_+\) equals \(r_t(X)\) by (4) and [C1050, (2)](Yin_C_A1050_v1.md#the-rank-formula).
Every weak cluster measure on the compact half-line has the same integrals by (2).
For a measure \(\sigma\), the right derivative in \(t>0\) of
\(\int(t-x)_+\,d\sigma(x)\) gives \(\sigma([0,t])\) by bounded convergence.
Thus the integrals and the total mass determine the whole measure, proving (5).

### Necessity of the tests

Use just one real point with the family \(R_t\) corresponding to unit mass at \(v=1\).
Thus \(1-R_t(V_{\mathfrak p,k})=\min(1,k/t)\) there.
For either \(m=2\) or \(m=3\), take
\[
             r_t=R_{w(t)},\qquad
             w(t)=t\exp\!\left(\epsilon\sin(2\pi\log t/\log m)\right),
              \qquad 0<\epsilon<\log(m)/(2\pi).
\]
Then \(w\) is strictly increasing with \(w(mt)=m w(t)\).
The test at the other integer \(l\) fails at \(t=m^j\) for large \(j\), using \(k=1\), since \(w(t/l)\ne w(t)/l\) by irrationality of \(\log l/\log m\).
Finally, for the multiplicative group \(D/D\), take \(w(t)=2t\) on this group and \(w(t)=t\) off it.
Both scale identities hold, but the first row value at \(t=1\) is greater than its values immediately to the right off the group.
This proves the stated independence.

## Current assessment

[Selected decision](#decision-reviewed-real-curve-scales)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T03:32 |
| status | open |
| reason | I submit the one-scale classification, the simultaneous recognition by two powers and monotonicity and the determination of all matrix laws. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Classification at one scale, simultaneous recognition, uniqueness, independence of the tests and the law on every matrix. |
| argument | [Argument](#argument) | Coefficient hypotheses, real support, the dense group of scales, real arcs, measure recovery and examples. |
| dependency | [C1050](Yin_C_A1050_v1.md#decision-reviewed-curve-orders) | Scalar restriction and uniqueness, the local order rings, all ranks and their positive expansions (1)–(2). |
| dependency | [C1212](Yin_C_A1212_v1.md#decision-reviewed-zero-cost-comparison) | Identification of the two spectra and comparison for limits of logarithmic averages. |
| dependency | [LPR20](../audits/literature/LPR20/readme.md#sign-certificates) | Theorem 1.2.9 with no strict inequalities over the reals for the empty real locus. |

### Decision reviewed-real-curve-scales

| Field | Value |
| --- | --- |
| date | 2026-12-22T03:38 |
| status | proved |
| reason | I accept the curve classification and the simultaneous recognition by monotonicity and two powers. In the coefficient argument the residue fields are those at maximal ideals, as specified for the points and in the hypotheses of C1050. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Classification at one scale, simultaneous recognition, uniqueness, independence of the tests and the law on every matrix. |
| argument | [Argument](#argument) | Coefficient hypotheses, real support, the dense group of scales, real arcs, measure recovery and examples. |
| dependency | [C1050](Yin_C_A1050_v1.md#decision-reviewed-curve-orders) | Scalar restriction and uniqueness, the local order rings, all ranks and their positive expansions (1)–(2). |
| dependency | [C1212](Yin_C_A1212_v1.md#decision-reviewed-zero-cost-comparison) | Identification of the two spectra and comparison for limits of logarithmic averages. |
| dependency | [LPR20](../audits/literature/LPR20/readme.md#sign-certificates) | Theorem 1.2.9 with no strict inequalities over the reals for the empty real locus. |
| review | [R1165](../audits/reviews/Yin_R_A1165_v1.md#finding) | The full statement, proof, three declared dependencies and supporting checks on coefficients and real support. |
