---
author: Yin
---

# From approximation of an inverse on double cosets to finite equations over a subgroup

Let a square integral group-ring matrix be injective.
Its inverse may be unbounded.
Suppose it can be approximated in measure on a union of double cosets satisfying the three geometric conditions below.
Under an abelian hypothesis on the first subgroup we recover the inverse using just the relative inverses of two finite integral matrices, one on each subgroup.
Their sizes and coefficient sums depend only on the original budgets and the bound on the number of common neighbors.
The Fourier support of the large approximating matrices need not have bounded cardinality, and the approximation need not have a known rate.

I obtained the result for Yin on 27 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
The [two cuts in C2159](Yin_C_A2159_v1.md#weights-at-all-thresholds) turn a measure approximation into a bounded calculation on large projections.
The two projections have to come from the specified subgroups.

## Statement

Let \(H,K\) be subgroups of a discrete group \(G\).
Use \(M_H,U_H\) for the left regular von Neumann algebra of \(H\) and its affiliated ring, and likewise on the other groups.
Use trace \(\mathrm t\) summed over matrix coordinates.
Let \(\Omega\subset G\) be a union of double cosets \(H g K\).
Join \(H x\) to \(K y\) when \(x y^{-1}\in\Omega\).
Assume the following.

1. This graph has the coloring of [C2159](Yin_C_A2159_v1.md#statement), meaning at most \(d\) red edges at each \(H\)-vertex and at most \(d\) blue edges at each \(K\)-vertex for some finite \(d\).
2. Any two distinct vertices on the \(H\) side have at most \(b<\infty\) common neighbors.
3. For each \(a\notin H\), \(H\cap aHa^{-1}\) is finite and \(H,aHa^{-1}\) admit the coloring of [C2156 (1)](Yin_C_A2156_v1.md#statement), with a bound allowed to depend on \(a\).

Require \(H\) torsion-free abelian.
Let \(A\) be an injective \(k\)-square matrix over \(\mathbb ZG\) with sum of absolute coefficients at most \(l\).
Write \(\mathcal V_\Omega\) for the entrywise measure closure of finite complex group sums supported on \(\Omega\).
Assume
\[
                                T=A^{-1}\in M_k(\mathcal V_\Omega) . \tag{1}
\]
The inverse uses \(U_G\).
The graph need not be a forest and \(K\) need not be abelian.

There are rectangular injective matrices \(D\) over \(\mathbb ZH\), \(C\) over \(\mathbb ZK\), and matrices \(J,E\) with entries zero or group elements such that
\[
             \boxed{\quad A^{-1}=D^\dagger J C^\dagger E.\quad}      \tag{2}
\]
Here \(\dagger\) denotes the relative inverse between supports extended by zero.
All matrix sizes and sums of absolute coefficients before taking inverses are bounded in terms of \(k,l,b\) alone.
In particular for \(b_X(t)=\mathrm t\mathbf1_{(0,t]}(|X|)\) one has
\[
                b_A(t^2/M)\le b_D(t)+b_C(t)\qquad(t>0)              \tag{3}
\]
for a constant \(M\ge1\) depending only on those three parameters.
No coloring bound enters the constant.

* Individual determinant class for integral matrices on \(K\) implies \(\mathcal P_G(A)>-\infty\), using the omitted-zero logarithm.
  Complexity-controlled lower bounds on \(K\) give the corresponding bounds on these \(A\) at fixed \(b\), also for families of groups with common bounds.
* If also \(K\) is torsion-free abelian, there are \(c,\alpha>0\) depending only on \(k,l,b\) with
  \[
                          b_A(t)\le c\,t^\alpha\qquad(0<t<1).      \tag{4}
  \]
  The powers and group labels are unrestricted.
* Under the other hypotheses, membership (1) is equivalent to solvability over \(U_K\) of the finite system constructed below.
  One may take the solution over the actual division closure of \(\mathbb CK\) there.

### A geometric case

Suppose \(G\) acts on the left on a connected hyperbolic graph of bounded valence, freely on vertices.
Take \(H\) maximal infinite cyclic and malnormal, \(K\) with a quasiconvex orbit, and \(\Omega\) a fixed finite union of \(H,K\) double cosets.
Then all three geometric conditions hold.
In a torsion-free group with such an action one may take any maximal infinite cyclic \(H\) and any cyclic \(K\), including \(K=H\).
In particular (4) holds in this case at fixed \(k,l,\Omega,H,K\), with **no** bound on the word lengths in \(A\).
We do not know that the inverse of an arbitrary injective matrix on such a group satisfies (1).

## Argument

### Bounded pieces of measure limits

We first show that for \(Z\in M_{m,n}(\mathcal V_\Omega)\) and any \(\epsilon>0\) there are projections \(p\) over \(M_H\) on the rows and \(q\) over \(M_K\) on the columns with
\[
    \mathrm t(p)+\mathrm t(q)<\epsilon,\qquad
                   (I-p)Z(I-q)\text{ bounded and supported in }\Omega.  \tag{5}
\]
Support for bounded operators refers to their Fourier coefficients.
The finite trace measure topology is the one in [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface).
For finite matrices the entrywise and matrix versions agree by the coordinate maps and finite addition.
Choose supported group-ring approximants \(Z_j\to Z\) with successive differences \(W_j=Z_{j+1}-Z_j\), \(j\ge1\), satisfying
\[
                    \sum_{j\ge1}32d F_{W_j}(2^{-j}/(8\sqrt d))
                                          <\epsilon ,
\]
where \(F\) denotes the strict upper count.
This is possible by bounding the counts for \(Z_j-Z\) at half the indicated threshold with summable errors, since counts of a sum at the sum of thresholds are bounded by the sum of counts.
The [proof of C2159 (2)](Yin_C_A2159_v1.md#weights-at-all-thresholds) supplies \(p_j,q_j\) with that trace cost and \(\|(I-p_j) W_j (I-q_j)\|\le 2^{-j}\).
Take the joins \(p,q\) in the two subgroups.
The corresponding cut approximants converge in norm and give (5) by continuity in measure.
They retain the support since the multipliers act within \(H\)-rows and \(K\)-columns.

The same argument implies that **every bounded member** of this measure closure is supported in \(\Omega\).
Indeed the cuts in (5) then converge in trace square norm to the given member as \(\epsilon\downarrow0\).
Also the closure itself is stable under bounded matrix multiplications over \(H\) on the left and \(K\) on the right.
The cut or multiplied bounded approximants have the stated support and are therefore approximated in trace square norm by finite group sums there, and multiplication is continuous in measure.

### Separating the translates in the inverse equation

Write with distinct left cosets \(a_i H\)
\[
       A=\sum_{i=1}^h a_i A_i,\qquad A_i\in M_k(\mathbb ZH),\qquad
       D=\begin{pmatrix}A_1\\ \vdots\\ A_h\end{pmatrix},\qquad
       L=[a_1 I_k,\ldots,a_h I_k].
\]
Thus \(A=L D\), \(h\le l\) and \(D\) is injective.
Set \(Z_i=A_i T\), so that
\[
                 \sum_i a_i Z_i=I_k,\qquad Z_i\in M_k(\mathcal V_\Omega).
                                                                    \tag{6}
\]
Here \(a_i\) acts diagonally.
The same separation argument below works without the abelian assumption on \(H\).

Apply (5) to these finitely many matrices with arbitrarily small total trace cost, using the join on the right for a common \(q\).
Write \(p_i\) for their left cuts.
We claim that **each** \(Z_i(I-q)\) is bounded when the cost is sufficiently small.
Indeed the projections \(a_i p_i a_i^{-1}\) have pairwise products of arbitrarily small operator norm.
For \(i\ne j\) use the pair \(H,a H a^{-1}\) with \(a=a_i^{-1}a_j\notin H\).
For \(p=p_i\), \(p'=a p_j a^{-1}\), the two conditional Grams of \(p p'\) are
\[
               p E_{H\cap aHa^{-1}}(p')p,\qquad
                         p' E_{H\cap aHa^{-1}}(p)p'.
\]
For a finite intersection of order \(e\) the two expectations inside have norm at most \(e\) times the respective projection traces by the finite regular representation.
Now [C2156 (6)](Yin_C_A2156_v1.md#two-conditional-expectations-and-one-norm-bound) gives the claim about products, since there are just finitely many pairs.

For small enough costs the map adding one vector from each of these translated projection spaces is bounded below.
In fact its Gram on the direct sum has diagonal identity and off-diagonal blocks of norm less than \(1/(2h)\), so differs in norm from the identity by at most \(1/2\).
It has a bounded left inverse there, over \(M_G\) by inversion of the Gram on this corner.
The sum of \(a_i p_i Z_i(I-q)\) is bounded by (6) after subtracting the bounded pieces of (5).
Applying the left inverse in the affiliated algebra proves that all these summands are bounded, as claimed.

Thus \(Z_i(I-q)\) is supported on \(\Omega\) by the bounded member assertion.
In (6) after multiplication by \(I-q\), the right hand side is supported in \(K\).
Therefore the support of \(Z_i(I-q)\) is in
\[
     \Omega_i=\Omega\cap a_i^{-1}
                     \left(K\cup\bigcup_{j\ne i} a_j\Omega\right).    \tag{7}
\]
This is a union of at most \(1+(h-1)b\) left cosets \(xK\).
Indeed \(a_i\Omega\) is right \(K\)-invariant and \(zK\subset a_i\Omega\) precisely when \(Kz^{-1}\) is adjacent to \(H a_i^{-1}\).
Now use condition 2 on these distinct vertices.

Choose a set \(S_i\) of representatives for (7).
As the costs tend to zero, \(Z_i(I-q)\to Z_i\) even in rank.
The measure closure of sums on a finite union of \(xK\) is precisely \(\sum_x x U_K\).
To see this use [C2159 (2)](Yin_C_A2159_v1.md#bounds-on-the-given-support) with trivial first subgroup on that union, coloring all edges red since each row has at most the number of cosets in the list as degree.
Each single-coset extraction is continuous in measure on the supported closure.
After translating back by \(x^{-1}\), each resulting limit belongs to \(U_K\) by completeness there and the same trace measure topology under the subgroup inclusion.
The converse follows by bounded truncation and trace square approximation.
Consequently
\[
                         Z_i=\sum_{x\in S_i} x Z_{ix},
                                 \qquad Z_{ix}\in M_k(U_K).         \tag{8}
\]

### Equations on the second subgroup

Now use the torsion-free abelian hypothesis on \(H\).
Over its commutative integral group ring set
\[
        p=\det(D^*D),\qquad R=\operatorname{adj}(D^*D)D^*,\qquad
                N=p I_{hk}-D R.
\]
Here \(p\ne0\) by injectivity of \(D\) and the torus representation on the finitely generated support subgroup.
Indeed \(D\) has full column rank almost everywhere by the trace of the fiber kernel projection.
The nonzero \(p\) is invertible in \(U_H\), and \(p^{-1} R=D^\dagger\).
Since \(p\) commutes with the entries, \(p^{-1} N=I-DD^\dagger\).
Thus the kernel of \(N\) on affiliated columns over \(G\) is precisely the image module of \(D\), by the support and Gram identities of [C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).
Consequently the integral matrix
\[
                             W=\binom L N
\]
is injective on affiliated columns.
Indeed a column killed by \(N\) is \(D u\), and \(L D u=A u\) forces \(u=0\).

Let \(J\) put the blocks \(x I_k\) for \(x\in S_i\) into row block \(i\), with one input block per pair \(i,x\), and zeros in all other rows of those columns.
With \(Z'\) the stack of the unknowns in (8) the system is
\[
                    W J Z'=\binom{I_k}{0}.                          \tag{9}
\]
To turn (9) into an equation over \(K\), list all left cosets \(zK\) meeting the support of \(WJ\), including also \(K\), using the identity to represent \(K\).
Write
\[
                   W J=\sum_z z C_z,\qquad
                         C=\operatorname{col}_z C_z,\qquad
                  E=\operatorname{col}_z
                      \left(\mathbf1_{\{z=e\}}\binom{I_k}0\right).
\]
Here \(C_z\) has entries in \(\mathbb ZK\).
Equation (9) with unknowns over \(U_K\) is equivalent to
\[
                               C Z'=E.                             \tag{10}
\]
The independence of distinct cosets follows for bounded coefficients by disjoint Fourier supports.
For affiliated coefficients clear them together on the right, multiplying a finite stack \(Y\) of coefficients by \((I+Y^*Y)^{-1/2}\), then cancel this affiliated unit.
The same independence makes \(J\) injective on columns over \(U_K\).
Therefore \(C\) is injective there by the injectivity of \(W\), and is injective in the regular representation since otherwise a nonzero column of its kernel projection would contradict this.
Thus the unique solution when it exists is \(Z'=C^\dagger E\) over the actual division closure on \(K\), using \(C^\dagger=(C^*C)^{-1}C^*\) and C1985.

Under (1), (6) and (8) give a solution to (9), since \(N D=0\).
Conversely any solution gives \(J Z'=D u\) with \(A u=I_k\), hence \(u=T=D^\dagger J Z'\).
Each entry of \(J Z'\) belongs to \(\mathcal V_\Omega\) since all cosets in (7) are included there.
Multiplication by \(D^\dagger\) on the left preserves this closure by bounded truncation over \(H\) and continuity in measure.
This proves the equivalence and (2), also when some \(S_i\) are empty.

### Size, integer coefficients and powers

For clarity, let \(|B|_1\) denote the sum of absolute coefficients of an integral matrix here.
It is submultiplicative.
The bounds
\[
 \begin{split}
      & |D|_1\le l,\qquad |L|_1=hk,\qquad
                |J|_1\le k h(1+(h-1)b),\\
      & |p|_1\le k! l^{2k},\qquad
                  |R|_1\le k^2(k-1)! l^{2k-1},\\
      & |N|_1\le hk |p|_1+l|R|_1,\qquad
                  |C|_1\le(|L|_1+|N|_1)|J|_1
 \end{split}
\]
follow by expansion and collection.
The number of row blocks \(C_z\) is at most \(1+|W J|_1\), so the required size bounds follow as well.
Take \(M=\max(1,k h(1+(h-1)b))\) or replace \(h\) by \(l\) in this bound.
Then \(\|J\|\le M,\ \|E\|=1\).
Drop the singular parts above \(1/t\) from both relative inverses in (2).
By polar decomposition the total cost in rank is at most \(b_D(t)+b_C(t)\).
The remaining norm is at most \(M/t^2\).
To include equality at the endpoint in (3), first use the strict count of \(A^{-1}\) above \(M/u^2\) for \(u>t\), and let \(u\downarrow t\).
By the [rank comparison of C1867](Yin_C_A1867_v1.md#logarithms-and-singular-values) and reciprocal singular values this proves (3).

For an injective rectangular integral matrix on a torsion-free abelian group, pass to the torus of the finitely generated support subgroup.
There is a maximal square minor using all columns with nonzero polynomial determinant.
At a fiber with smallest singular value at most \(t\), the modulus of that minor is at most \(t\) times the norm bound to the power one less than the column count, by row restriction and the product formula for the determinant.
The polynomial has a bounded number of terms in terms of size and coefficient sum, and largest coefficient modulus at least one.
The [sublevel estimate of C1790 (4)](Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies) bounds the Haar probability by a uniform power of \(t\), also for a single monomial by the trivial estimate.
Multiplication by the column count thus gives the same kind of bound for the summed low count.
Apply this to \(D\), and to \(C\) when the second subgroup is also torsion-free abelian.
This proves (4) by (3).
For the logarithmic assertion integrate (3) on \(0<t<1\) against \(dt/t\), paying the fixed extra length \(\log M\) times \(k\) on the original logarithmic axis.
The positive logarithmic parts are bounded by size and coefficient sum.
Rectangular matrices can be padded by zeros without changing their positive laws, so the asserted uses of the square lower bounds are valid.

### Common neighbors in the graph action

Take a base vertex \(o\).
The cyclic orbit is quasiconvex by [C1411](Yin_C_A1411_v1.md#a-single-amalgam).
Apply [C2156](Yin_C_A2156_v1.md#coloring-the-cosets) to \(H,aHa^{-1}\), using malnormality, and to \(H,gKg^{-1}\) for the finitely many double cosets in \(\Omega\), with quasiconvexity unchanged by conjugation and change of base vertex.
This proves conditions 1 and 3 by combining the edge colorings as in C2159.

Consider the two vertices \(H a_i^{-1},H a_j^{-1}\).
For distinct vertices the translates \(a_i H o,a_j H o\) have uniformly bounded intersection of neighborhoods at each fixed radius by malnormality and the [overlap argument of C1411](Yin_C_A1411_v1.md#the-graph-and-the-paths).
For any point of one orbit and point of the other, a geodesic between them passes within a uniform distance of a fixed point \(p\) of the first orbit chosen to minimize distance to the second, by [C1411 (3)](Yin_C_A1411_v1.md#quasiconvex-sets-and-nearest-points).
Here \(p\) is fixed for the pair of vertices.
Each common neighbor corresponds to a left coset \(zK\) in both \(a_i\Omega\) and \(a_j\Omega\).
Thus \(z K o\) has points within distance at most \(\max_g d(o,go)\) of the two respective orbits, with \(g\) from the fixed representatives of \(\Omega\).
By slim quadrilaterals and quasiconvexity of \(z K o\), this orbit meets a ball of uniformly bounded radius at \(p\).
Distinct cosets have disjoint orbits since the action is free on vertices.
Bounded valence gives the uniform finite bound in condition 2.
For an empty union the condition is immediate.
Finally maximal infinite cyclic subgroups are malnormal for torsion-free actions here by C1411.

## Current assessment

[Selected decision](#decision-reviewed-inverse-equations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:18 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact finite equations and factorization (1)–(3) from measure approximation of the affiliated inverse, controlled integral budgets, power bounds and the geometric application. |
| argument | [Argument](#argument) | Two-sided cuts, separation of translated large summands, finite coset extraction, clearing the abelian Gram, the system over the second subgroup, positive tails and the bound on common neighbors. |
| dependency | [C2159](Yin_C_A2159_v1.md#decision-reviewed-double-coset-multipliers) | Proof of (2) for supported differences, blockwise multiplication and continuous extraction of a finite union of single cosets. |
| dependency | [C2156](Yin_C_A2156_v1.md#decision-reviewed-coset-comparison) | Matrix conditional norm estimate (6) on a product of projections, and colorings for quasiconvex orbits. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Gram inversion for rational entries and the affiliated images of projection modules. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Rank and norm comparison at strict counts, reciprocity of the positive singular values. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Uniform sparse polynomial sublevel estimate (4) independent of the exponents. |
| dependency | [C1411](Yin_C_A1411_v1.md#decision-reviewed-hyperbolic-amalgam) | Quasiconvex cyclic orbits, malnormal maximal cyclic subgroups, overlap diameter and estimate (3) at a closest pair. |
| dependency | [FK86 U001](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Completeness and continuity of multiplication in the finite trace measure topology, statement and application. |

### Decision reviewed-inverse-equations

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:22 |
| status | proved |
| reason | I accept the equivalence with the finite system, the uniform integral budgets, the spectral tail estimates and the geometric application. The support in measure is an assumption on the actual inverse. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact finite equations and factorization (1)–(3) from measure approximation of the affiliated inverse, controlled integral budgets, power bounds and the geometric application. |
| argument | [Argument](#argument) | Two-sided cuts, separation of translated large summands, finite coset extraction, clearing the abelian Gram, the system over the second subgroup, positive tails and the bound on common neighbors. |
| dependency | [C2159](Yin_C_A2159_v1.md#decision-reviewed-double-coset-multipliers) | Proof of (2) for supported differences, blockwise multiplication and continuous extraction of a finite union of single cosets. |
| dependency | [C2156](Yin_C_A2156_v1.md#decision-reviewed-coset-comparison) | Matrix conditional norm estimate (6) on a product of projections, and colorings for quasiconvex orbits. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Gram inversion for rational entries and the affiliated images of projection modules. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Rank and norm comparison at strict counts, reciprocity of the positive singular values. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Uniform sparse polynomial sublevel estimate (4) independent of the exponents. |
| dependency | [C1411](Yin_C_A1411_v1.md#decision-reviewed-hyperbolic-amalgam) | Quasiconvex cyclic orbits, malnormal maximal cyclic subgroups, overlap diameter and estimate (3) at a closest pair. |
| dependency | [FK86 U001](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Completeness and continuity of multiplication in the finite trace measure topology, statement and application. |
| review | [R2130](../audits/reviews/Yin_R_A2130_v1.md#finding) | Independent review of the entire statement and argument, including conversion of bounded pieces to coset equations, relative inverses and the uniform geometric bound. |
