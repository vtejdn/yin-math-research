---
author: Yin
---

# Uniform inequalities for unitary words from rank to squared tracial distance

The rank comparison in [A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) uses the support of a positive element and its tracial observations use all its spectral levels.
On 29 December 2026 UTC I asked along [S116](../strategies/Yin_S_A0116.md#route) whether a qualitative word identity in matrix limits forces a linear error bound across different levels.
We use tensor amplification, as in the comparison between multiplicities and traces in [Arzhantseva and Păunescu, §5](../literature/pdf/AP17.pdf#page=8).
For unitary tuples a short average of Fourier coefficients lets the same argument work at every scale.

## Statement

### Testing a word by matrix limits

Fix a finite presentation
\[
                    G=\langle u_1,\ldots,u_l\mid R_1,\ldots,R_h\rangle
\]
and a word \(w\) in the generators and inverses.
For a unitary matrix \(U\) with normalized trace \(\tau\) set
\[
   D_t(U)=\tau\big(\min(1,|U-I|^2/t^2)\big)\quad (0<t\le2),
        \qquad D_0(U)=\operatorname{rk}(U-I),
\]
where the minimum is spectral and rank is normalized.
Fix any nonempty set \(S\subseteq[0,2]\).
For sequences of sizes \(n_j\) and \(t_j\in S\) and a free ultrafilter on the positive integers, use the product of the unitary groups \(U(n_j)\) modulo sequences with \(\lim_\omega D_{t_j}=0\).
These are group quotients.
The following conditions are equivalent.

1. Every homomorphism of \(G\) to every such quotient kills \(w\).
2. There is a finite \(C\), independent of matrix size, tuple and \(t\in S\), such that all unitary matrix tuples \(X\) of common size satisfy
   \[
                   D_t(w(X))\le C\sum_{a=1}^h D_t(R_a(X)).
   \tag{1}
   \]
3. Such a bound holds with all the costs in (1) replaced by their projective versions \(\inf_{|\lambda|=1} D_t(\lambda U)\).

At \(S=\{2\}\) the quotients are the unitary groups of tracial matrix ultraproducts.
At \(S=\{0\}\) this is a rank test.
For \(S=[0,2]\) condition 2 is equivalent to the following bound with the **same** \(C\) for every finite-valued nondecreasing concave function \(f:[0,4]\to[0,\infty)\) with \(f(0)=0\).
\[
      \tau f(|w(X)-I|^2)\le C\sum_{a=1}^h\tau f(|R_a(X)-I|^2).
   \tag{2}
\]
This includes rank and all normalized Schatten costs to their respective powers \(0<p\le2\).

If \(w\) has finite order in \(G\), condition 1 for \(S=\{2\}\) already gives (2).
It gives (2) also for any fixed product of conjugates of such words and their inverses, with a constant depending on the word and presentation.

### Two generators and a tracial separation

There exists a finitely presented group
\[
                   H=\langle a,b\mid R_1,\ldots,R_h\rangle
\]
with \(a\) of finite order \(m\), \(b\) of order two, and a quotient \(H\to C_m\) sending \(b\) to one and \(a\) to the cyclic generator.
For every unitary matrix tuple \(A,B\) there is a unitary \(A'\) with \((A')^m=I\) such that **simultaneously** for all \(f\) in (2),
\[
             \tau f(|A-A'|^2)+\tau f(|B-I|^2)
                       \le C\sum_i \tau f(|R_i(A,B)-I|^2).
\tag{3}
\]
In particular every unitary matrix representation factors through this finite cyclic quotient.

Yet \(H\) is infinite with all nontrivial conjugacy classes infinite.
For some infinite order word \(w\in\ker(H\to C_m)\), (2) holds for all unitary matrices, while for the two regular generators in the group von Neumann algebra the right side is zero and
\[
        \operatorname{rk}(w-I)=1,\qquad
                  \tau(|w-I|^2)=2 .
\tag{4}
\]
This is a \(\mathrm{II}_1\) factor model.
Thus for the two fixed integral elements
\[
          x=(w-1)^*(w-1),\qquad y=\sum_i(R_i-1)^*(R_i-1)
               \quad\text{in }\mathbb Z F_2 ,
\]
the inequality \(\rho(x)\le C'\rho(y)\) holds on the entire matrix rank closure of [C2422](Yin_C_A2422_v1.md#two-spaces-of-joint-limits), over every conjugation invariant subfield of \(\mathbb C\).
It fails at an actual extreme tracial rank on that free group algebra.
The group in (4) has torsion.

## Argument

### Common bounds and group quotients

For \(t>0\) the cost is the infimum, over all matrices \(Y\) of the same size, of
\[
             \operatorname{rk}(Y)+t^{-2}\|U-I-Y\|_2^2
\]
where the norm is the tracial Hilbert space norm.
Indeed for rank \(s\) in ordinary dimensions the squared error is at least the sum of the \(n-s\) smallest squared singular values of \(U-I\) divided by \(n\), by restricting to the kernel of \(Y\).
For this lower bound diagonalize \(|U-I|^2\) and use that the diagonal entries of a projection lie in \([0,1]\) and sum to its dimension.
Keeping the largest singular directions attains the bound.
Hence
\[
                D_t(UV)\le2(D_t(U)+D_t(V))
\tag{5}
\]
by writing \(UV-I=(U-I)V+(V-I)\), adding the two approximants and using the squared triangle bound.
For \(t=0\) rank subadditivity suffices.
All costs are invariant under conjugation and inversion, giving the group quotients and the implication from 2 to 1.
For \(t=2\) the cost is one quarter of squared tracial distance.
All unitaries in the tracial matrix ultraproduct lift to unitaries, by singular value decomposition and \(|s-1|\le|s^2-1|\) for \(s\ge0\).
This gives the assertion about the unitary groups with the [tracial quotient convention](../audits/literature/ALT26/Yin_U001.md#tracial-ultraproducts-and-the-group-consequences).

### A uniform amplification

For \(0<t\le2\) take \(L=\lceil 16/t\rceil\).
Write \(\mathbb E_L\) for the uniform average over \(1,\ldots,L\).
For every circle scalar \(z\),
\[
    \mathbb E_L(1-\Re z^k)
          \asymp \min(1,|z-1|^2/t^2),
\tag{6}
\]
with absolute positive comparison constants.
Moreover each summand is bounded by an absolute multiple of the right side.
The upper estimates follow from \(|1-z^k|\le k|1-z|\) and \(L\le18/t\).
If \(L|z-1|\ge4\), the absolute value of the average of \(z^k\) is at most \(2/(L|z-1|)\).
Otherwise, writing \(z=e^{\mathrm i\theta}\) with \(|\theta|\le\pi\), we have \(L|\theta|<2\pi\).
For \(1\le k\le\lfloor L/2\rfloor\) use \(1-\cos(k\theta)\ge 2k^2\theta^2/\pi^2\) and sum.
This gives the lower estimate.
At \(t=0\) use Cesàro limits as \(L\to\infty\), with the right side read as the indicator of \(z\ne1\).
Then (6) is equality, and the termwise upper estimate still holds.

Let \(U\) be any unitary matrix, \(\tau\) always normalized in the relevant size.
Take
\[
             P=U\oplus I,\quad V=P\otimes\overline P
\]
with an identity of the same size as \(U\).
For \(a_k=1-\Re\tau(U^k)\) and \(b_k=1-\tau(V^k)\) we have
\[
        0\le b_k=1-\left|(1+\tau(U^k))/2\right|^2\le1,\qquad
                          a_k/2\le b_k\le a_k .
\]
Thus \(\mathbb E_L b_k\asymp D_t(U)\) and \(b_k\le C_0 D_t(U)\), using the Cesàro convention also here.
Raise \(V\) to its \(s\)-th tensor power, \(s\ge1\).
The corresponding deficits become \(1-(1-b_k)^s\), between \(s b_k/(1+s b_k)\) and \(\min(1,s b_k)\).
It follows from (6) in both sizes that
\[
                   D_t(V^{\otimes s})\asymp
                                \min(1,sD_t(U)).
\tag{7}
\]
For the lower estimate use the common denominator \(1+s C_0D_t(U)\) before averaging.
All operations here act on whole tuples and commute with evaluation of group words.

If condition 2 fails, take tuples and scales with \(d=D_t(w)>0\) and \(\sum_a D_t(R_a)/d\) tending to zero.
Use (7) with \(s=\lceil1/d\rceil\) on each tuple.
The transformed relators have costs tending to zero and the word has cost bounded below by an absolute positive constant.
The resulting homomorphism in a quotient contradicts condition 1.

### Phases, concave costs and finite order

Write \(D_t^\circ\) for the phase infimum.
For independent uniform eigenvalues \(z,z'\) of \(U\) with multiplicity, \(D_t(U\otimes\bar U)\) is the expected scalar cost at \(z\bar z'\).
Conditioning on \(z'\) gives the lower bound \(D_t^\circ(U)\), and applying (5) after a common phase change gives the upper bound \(4D_t^\circ(U)\).
Applying condition 2 to the tuple tensored with its conjugate proves 3.
Conversely apply 3 after adjoining an equal trivial block.
We have
\[
           D_t(U)/4\le D_t^\circ(U\oplus I)\le D_t(U)/2
\]
by (5) on \(U=(\lambda U)(\bar\lambda I)\), and then by choosing phase one.
This proves 2.

Every truncated cost is one of the indicated concave costs, including the jump at zero.
Conversely for any one tuple interpolate \(f\) linearly at the finitely many squared singular values on both sides, including also \(0,4\).
The slopes are nonnegative and nonincreasing.
Thus the interpolant is a nonnegative linear combination of \(x\mapsto\min(1,x/t^2)\), using the slope drops at the breakpoints and \(t=2\) for the final slope.
This proves the equivalence with (2) and also works for (3).

Suppose \(w^n=1\) in \(G\).
Its expression in the free group as a finite product of conjugates of the relators and their inverses gives
\[
                D_t(w(X)^n)\le C_1\sum_i D_t(R_i(X))
\]
uniformly by (5).
On a fixed small arc about one we have \(|z-1|\le C_n |z^n-1|\) by factoring \(z^n-1\).
Off the arc the scalar cost \(D_2(z)\) is bounded below.
Hence at every scale
\[
            D_t(w(X))\le C'_n(D_t(w(X)^n)+D_2(w(X))) .
\]
Under condition 1 at scale two the last term is bounded by the right side of (1) at scale two, and \(D_2\le D_t\).
This gives all scales, and (5) gives the stated extension by products and conjugation.

### The two-generator group

Use an infinite finitely presented simple group \(G\) with a nontrivial involution and an infinite order element, admitting no embedding into any unitary group of a tracial matrix ultraproduct.
Take a sufficiently high Brin–Thompson group \(nV\) by [SS26, Theorem 1.4 and Appendix A](../audits/literature/SS26/Yin_U001.md#group-input).
For an infinite order element, in the first coordinate use the prefix replacements
\[
                      0\mapsto00,\quad 10\mapsto01,\quad 11\mapsto1 .
\]
Iterating on \(01\) followed by any tail gives arbitrarily many leading zeros.
All homomorphisms into the indicated unitary groups are trivial by simplicity.
No effective threshold for \(n\) is used.

Since the normal closure of a nontrivial involution is the whole group, we can choose finitely many involutions \(g_1,\ldots,g_l\) generating \(G\).
Indeed express a finite generating set in its conjugates.
Take \(m>2^{l+1}\) and put
\[
                     H=G^m\rtimes C_m
\]
with cyclic shift \(a\).
Let \(b\in G^m\) have entries \(g_i\) at positions \(2^i\bmod m\), and identity elsewhere.
Every nonzero ordered difference of two of those positions determines the ordered pair uniquely, by the power of two dividing the difference and the size bound on the positions.
Two shifted copies of \(b\) placing \(g_i,g_j\) at the origin with \(i\ne j\) therefore overlap only there.
Their commutator gives \([g_i,g_j]\) at that position alone.
Conjugation by the shifted copies realizes there all conjugations by \(G\).
These commutators normally generate \(G\), since killing them gives an abelian quotient of an infinite simple group.
Shifting proves that \(a,b\) generate \(H\).
Here \(b\) has order two.
A finite presentation for \(H\) uses the \(m\) finite presentations with cross commutations, the order of the shift and its action, giving the semidirect product by moving the shift to one end.
Express those generators by words in \(a,b\) and conversely and eliminate the old generators, giving the desired finite presentation.
Include \(a^m\) as a relator.

Any homomorphism of \(H\) into a unitary group of a tracial matrix ultraproduct is trivial on its direct factors \(G\), hence kills \(b\).
Apply the finite order assertion to \(b\).
Replace \(A\) by \(A'\) using a nearest \(m\)-th root of one at every eigenvalue.
Since the distance to the nearest root is at most a constant times \(|z^m-1|\) on the circle, the cost of this replacement is bounded by a fixed multiple of \(D_t(A^m)\) for every \(t\), including zero.
The tuple \(A',I\) is a representation through the cyclic quotient.
This proves (3) by interpolation.
Every fixed word in the kernel of that quotient lies in the normal closure of \(b\) in \(H\).
Use its expression modulo relators and (5) to obtain (2) as well.

### Failure at a factor

A nonidentity element of \(G\) has infinite conjugacy class.
Otherwise the action on that class maps \(G\) to a finite symmetric group and must be trivial, whereas the center is trivial.
Thus every nontrivial element of \(G^m\) has infinite conjugacy class in \(H\).
An element with nontrivial shift has infinitely many conjugates by varying the conjugator at just one position, since conjugation changes that entry by left multiplication and the shifted position is distinct.
The group von Neumann algebra of \(H\) is therefore a factor.
Indeed a central element has square summable coefficients constant on conjugacy classes, hence only its identity coefficient survives.
It has faithful normal group trace, and is infinite dimensional, giving type \(\mathrm{II}_1\).

Take an infinite order element in the first factor and a word \(w\) for it in \(a,b\).
The regular action has no fixed vectors for this element on \(\ell^2(H)\), since every orbit of its cyclic subgroup is infinite.
Its trace is zero.
This gives (4).
The actual rank over the two free generators is extreme over every stated coefficient field by [C2424](Yin_C_A2424_v1.md#extreme-ranks-of-actual-factors).
On finite matrix tuples the kernel of \(y\) is the common fixed space for the relators, so each rank on the right of (1) at \(t=0\) is bounded by the rank of \(y\).
The rank of \(x\) equals that of \(w-I\).
Absorb the number of relators into the constant and pass to the rank closure by continuity of the two coordinates.

## Current assessment

[Selected decision](#decision-reviewed-uniform-word-costs)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:05 |
| status | open |
| reason | The word inequalities and two-generator separation await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence at arbitrary sets of scales, phase costs, concave costs, torsion consequence, cyclic approximation and tracial separation. |
| argument | [Argument](#argument) | Uniform Fourier amplification, word bounds, two generators of a permutation extension and its regular representation. |
| dependency | [C2422](Yin_C_A2422_v1.md#decision-reviewed-joint-limits) | Definition of the matrix rank closure for the stated coefficient fields. |
| dependency | [C2424](Yin_C_A2424_v1.md#decision-reviewed-residual-faces) | Actual factorial ranks are extreme over all the stated subfields. |
| dependency | [SS26 U001](../audits/literature/SS26/Yin_U001.md#group-input) | Infinite finitely presented simple non-hyperlinear groups with involutions, [Theorem 1.4 in v2](../literature/pdf/SS26.pdf#page=4) and the prefix model. |
| support | [ALT26 U001](../audits/literature/ALT26/Yin_U001.md#tracial-ultraproducts-and-the-group-consequences) | Definition of hyperlinearity by injectivity and the tracial matrix ultraproduct convention. |
| support | [AP17](../audits/literature/AP17/readme.md#yin) | Comparison only with the tensor operation in §5. |
| support | [AP18](../audits/literature/AP18/readme.md#yin-edition) | Group trace and finite factor conventions. |

### Decision reviewed-uniform-word-costs

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:10 |
| status | proved |
| reason | I accept the proof for arbitrary sets of scales and the simultaneous cyclic approximation and tracial separation. The example uses the specific simple group input recorded in SS26. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence at arbitrary sets of scales, phase costs, concave costs, torsion consequence, cyclic approximation and tracial separation. |
| argument | [Argument](#argument) | Uniform Fourier amplification, word bounds, two generators of a permutation extension and its regular representation. |
| dependency | [C2422](Yin_C_A2422_v1.md#decision-reviewed-joint-limits) | Definition of the matrix rank closure for the stated coefficient fields. |
| dependency | [C2424](Yin_C_A2424_v1.md#decision-reviewed-residual-faces) | Actual factorial ranks are extreme over all the stated subfields. |
| dependency | [SS26 U001](../audits/literature/SS26/Yin_U001.md#group-input) | Infinite finitely presented simple non-hyperlinear groups with involutions, [Theorem 1.4 in v2](../literature/pdf/SS26.pdf#page=4) and the prefix model. |
| support | [ALT26 U001](../audits/literature/ALT26/Yin_U001.md#tracial-ultraproducts-and-the-group-consequences) | Definition of hyperlinearity by injectivity and the tracial matrix ultraproduct convention. |
| support | [AP17](../audits/literature/AP17/readme.md#yin) | Comparison only with the tensor operation in §5. |
| support | [AP18](../audits/literature/AP18/readme.md#yin-edition) | Group trace and finite factor conventions. |
| review | [R2409](../audits/reviews/Yin_R_A2409_v1.md#finding) | Independent verification of all assertions, including the phase and finite order cases, both group constructions and the stated use of the external result. |
