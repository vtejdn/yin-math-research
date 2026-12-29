---
author: Yin
---

# Classical couplings for ranks and logarithms of ordered products

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for Yin on the torsion-free part of [A0006](../tasks/Yin_T_A0006_v2.md#contract).
For an ordered polynomial in two variables, with all occurrences of the first variable to the left of those of the second, a scalar transport problem detects the free rank and the finiteness of the free logarithmic determinant.
In fact the largest possible determinant at maximum rank occurs for a commuting pair.

Two comparisons motivate the question.
[Arizmendi, Cébron, Speicher and Yin, Theorem 1.1 on p. 3](../literature/pdf/ACSY24.pdf#page=3) give maximal rank for rational expressions of free normal variables under a comparison of the input atom masses.
[Proposition 5.4 on pp. 51–52](../literature/pdf/ACSY24.pdf#page=51) treats polynomial output eigenspaces by a limit using matrix tuples.
Here we fix whole marginal laws, allow arbitrary continuous functions separately on both sides, and attain the free rank by a classical coupling.
[Arizmendi and Johnston, Theorem 1.1 (1.8)](../audits/literature/AJ23/readme.md#yin) use transport with a relative entropy penalty to compute the logarithmic potential of free addition at an exterior real argument.
We use transport without a penalty and estimate the error at every leading mass.
I checked the cited statements in the published ACSY24 and arXiv v4 of AJ23 on the date above.
They are comparisons only.

## Statement

### Two abelian algebras

Let \(\mu,\nu\) be Borel probability measures on compact metric spaces \(X,Y\).
Take continuous functions with values in complex rows and columns of length \(d\ge1\),
\[
         a(x)=(a_1(x),\ldots,a_d(x)),\qquad
         b(y)=(b_1(y),\ldots,b_d(y))^{\mathsf T},\qquad
         f(x,y)=a(x)b(y).
\]
In any tracial coupling use trace-preserving normal copies of the two abelian algebras \(L^\infty(\mu),L^\infty(\nu)\) in a von Neumann algebra with faithful normal tracial state.
In each copy write functions with the same names.
Use
\[
             T=\sum_{i=1}^d a_i b_i,\qquad
             T_{\rm free}\quad\text{for free copies}.
\]
The two algebras need not commute with one another.
The operator formulas cover arbitrary bounded measurable rows and columns by taking their laws on compact subsets of the coordinate spaces.
Write \(F_s\) for the integral of the first \(s\) units of decreasing log singular values and \(\mathcal P\) for the logarithmic determinant omitting zero, as in [C2471](Yin_C_A2471_v1.md#leading-logarithms-and-metrics).

Let \(\Pi_s\) consist of positive measures \(\pi\) on \(X\times Y\) of mass \(s\in[0,1]\) whose marginals are bounded by \(\mu,\nu\).
Set
\[
           W_s=\max_{\pi\in\Pi_s}\int\log|f|\,d\pi,\qquad
           \log0=-\infty .
\]
This equals the maximum of \(F_s(T)\) over commuting couplings.
Write \(r=r(T_{\rm free})\).
Then
\[
 \boxed{
 \begin{split}
   1-r
     &=\max_{S\times L\subseteq\{f=0\}}\{\mu(S)+\nu(L)-1\},\\
   r &=\max_{\pi\in\Pi_1}\pi\{f\ne0\}
      =\max_{\text{tracial couplings}}r(T).
 \end{split}}                                                        \tag{1}
\]
Use Borel rectangles, allowing empty sides.
The rank maximum among ordinary probability couplings can be attained by a bounded density relative to \(\mu\otimes\nu\), constant on each of finitely many measurable rectangles partitioning the product.

### Leading integrals

For every \(0<s\le r\),
\[
 \boxed{
 W_s-\tfrac d2 h(s/d)
       \ \le\ F_s(T_{\rm free})\ \le\
             W_s+\tfrac s2\log(r/s)
 }                                                                   \tag{2}
\]
where \(h\) is the binary entropy in natural logarithms.
The upper bound holds also for every tracial coupling.
Above \(r\) all these leading integrals and \(W_s\) equal \(-\infty\).
At \(s=r>0\),
\[
  W_r-\tfrac d2 h(r/d)\le\mathcal P(T_{\rm free})\le W_r
      =\max_{r(T)=r}\mathcal P(T).                                     \tag{3}
\]
A commuting coupling attains the last maximum even if its value is \(-\infty\).
At \(r=0\) the same display has all values zero.
The lower error in (2) is best possible at each \(s\in(0,1]\) and \(d\), already at \(s=r\).
The positive term in the upper bound can be necessary below full rank, even with \(|f|=1\) and a free coupling.

In particular, at bounded \(d\) a uniform lower bound for \(\mathcal P(T_{\rm free})\) is equivalent to one for \(W_r\).
For a single instance,
\[
   \int_{\{f\ne0\}}(\log |f|)_-\,d(\mu\otimes\nu)<\infty
      \quad\Longrightarrow\quad
      \mathcal P(T_{\rm free})>-\infty .                              \tag{4}
\]
The implication need not reverse.
For integral entries of the rows and columns in two group rings, each family generating an abelian von Neumann algebra, (4) transfers determinant class for the single tensor expression on the direct product to the ordered expression on the free product.

### Ordered polynomials and a repeated lamp

For \(P(X,Y)=\sum_{j,k} c_{jk}X^jY^k\) and two free bounded normal operators, apply (1) at \(f(x,y)=P(x,y)-\lambda\) on their scalar spectra.
This gives the trace of the kernel of \(P(X,Y)-\lambda\) for **every** \(\lambda\in\mathbb C\).
One can use the rank of the coefficient matrix of \(P-\lambda\) as \(d\) in (2)–(3) whenever this rank is positive.
There is no assertion here identifying kernel dimension with a Brown atom.
If the two families lie in the group von Neumann algebra of the same torsion-free group, replacing the second family by its conjugate by a single origin lamp in the regular wreath product gives the same free rank whenever \(d\le3\).
For this last rank assertion one need only require separate commutativity within each family, with adjoints included.

## Argument

### Subspaces and rectangles

Use [C2471 (3)](Yin_C_A2471_v1.md#ranks-and-group-coefficients) for the row and column over the numerical matrix base.
Indeed the matrix algebras of the free copies are free over that base by expanding centered entries.
For a subspace \(D\le\mathbb C^d\), write \(P_D\) for orthogonal projection.
The formula reads
\[
       r=\min_D
            \left(\mu\{aP_D\ne0\}+\nu\{P_{D^\perp}b\ne0\}\right).     \tag{5}
\]
The two zero sets form a zero rectangle.
Conversely for any zero rectangle take \(D\) to be the span of the \(b(y)\) on the second set.
The zero sets then contain the respective sets of the rectangle.
This proves the first equality of (1) and the upper bound on rank for all couplings, using either C2471 or the two terms obtained by splitting the middle identity by \(P_D\).

We prove attainment by a commuting pair with the claimed density.
More generally take finite positive measures, possibly of unequal masses, and bounded measurable rows and columns.
Use \(r_0\) for the minimum in (5), which exists by lower semicontinuity on the finite union of compact Grassmannians, using Fatou's lemma.
We construct a measure of mass \(r_0\) supported in the sense of full measure on \(ab\ne0\), dominated in its marginals by the given measures.
It will be a finite sum of constant multiples of products of restrictions to measurable sets.
Such a measure cannot have mass greater than \(r_0\), by the two sets in (5).

Argue by induction on \(d\).
Drop all zero rows and columns, which do not affect (5), and return the zero measure if either remaining measure vanishes.
If a proper nonzero \(D\) minimizes, put
\[
    X_1=\{aP_D\ne0\},\quad X_0=X\setminus X_1,\qquad
    Y_1=\{P_{D^\perp}b\ne0\},\quad Y_0=Y\setminus Y_1
\]
on the remaining sets.
On \(X_1\times Y_0\) use the restricted rows and columns in \(D\).
Their minimum is \(\mu(X_1)\), since the cut at \(L\le D\) in the original problem adds exactly \(\nu(Y_1)\) to the cut there.
On \(X_0\times Y_1\) use \(D^\perp\).
The original cut at \(D\oplus L\) for \(L\le D^\perp\) adds exactly \(\mu(X_1)\) to the new cut, so its minimum is \(\nu(Y_1)\).
The pairings agree with the originals on each rectangle.
The two inductive outputs add without overlap of either marginal and give the required mass.

It remains to consider the case without such a minimizer, including \(d=1\).
Write \(m,l\) for the remaining total masses, so \(r_0=\min(m,l)\).
Normalize each nonzero row and column to its unit direction and use the two image measures on compact unit spheres.
For some \(\delta>0\), every rectangle of Borel direction sets \(U,V\) with all pairings of modulus at most \(\delta\) has sum of masses at most \(m+l-r_0\).
Otherwise take a sequence of violating rectangles for \(\delta\downarrow0\).
Both sides are nonempty.
Pass to a subsequence on which the two closures converge in Hausdorff distance to nonempty compact sets.
For example their distance functions have a uniformly convergent subsequence by finite nets and the Lipschitz bound, and compactness identifies each limit as the distance to its zero set.
The limiting sets have zero pairing and the sum of their masses is at least \(m+l-r_0\), since every open neighborhood eventually contains the corresponding sets and finite measures are continuous on decreasing neighborhoods.
The span of the limiting columns is nonzero and proper by the presence of a unit row annihilating it.
It gives a minimizing subspace, a contradiction.

Partition each sphere into finitely many Borel cells so the modulus of the pairing oscillates by less than \(\delta\) on every cell pair.
Join a row cell to a column cell if the pairing is nowhere zero on their rectangle.
For any two collections of cells with no edges between them, all pairings on the union rectangle have modulus at most \(\delta\).
The sum of their masses is bounded as above.
Use the finite directed [maximum flow identity of C2469](Yin_C_A2469_v1.md#duality-on-the-graph), with arcs from the source and to the sink of capacities the cell masses and with middle arc capacities greater than \(m+l\).
The preceding bound on unjoined collections says that every cut costs at least \(r_0\), by taking the row cells on the source side and column cells on the sink side.
Thus a flow of mass \(r_0\) exists.
For each positive arc flow take that multiple of the product of the normalized restrictions to the two cell preimages.
This proves the construction.

For probability measures complete the result to mass one by adding the product of the remaining marginals divided by their common mass if positive.
The added part is concentrated on the zero set since the nonzero mass cannot exceed \(r\).
Refining the finitely many sets on each side gives the asserted bounded density.
This proves (1).

### An upper bound for every coupling

The sets \(\Pi_s\) are weakly compact, being closed sets of measures of fixed mass on a compact metric space.
The truncated rewards \(c_l=\max(-l,\log|f|)\) are continuous and decrease to the indicated logarithm.
Thus \(W_s\) exists and equals the decreasing limit of the truncated maxima.
Indeed pass to a limit of maximizing measures along a subsequence and compare first with each fixed truncation.
Any partial coupling completes to a probability coupling by the residual product construction above.
In the other direction the best part of mass \(s\) of a probability coupling is obtained by keeping its largest \(|f|\) values, allowing fractions of a level.
Its integral is precisely \(F_s\) for the corresponding multiplication operator.
A commuting coupling gives such a probability coupling by joint spectral calculus.
This proves the assertion about the commuting maximum.

For \(s>0\) the following formula suffices, with \(A,B\) bounded nonnegative Borel functions on \(X,Y\) respectively and \(w\) real,
\[
 W_s=\inf\left\{s w+\int A\,d\mu+\int B\,d\nu:
             \log|f(x,y)|\le w+A(x)+B(y)\right\}.                    \tag{6}
\]
Every such majorant bounds the primal integral.
For the converse approximate a fixed \(c_l\) from above uniformly by a function on pairs of cells of two finite Borel partitions, using uniform continuity.
A matrix of masses with row and column sums bounded by the cell masses lifts to a partial coupling by normalized product restrictions on the positive entries.
For cell rewards \(c_{ij}'\) use the [finite graph duality of C2469 (8)](Yin_C_A2469_v1.md#duality-on-the-graph).
The outside arcs of the bipartite graph have the cell masses as capacities and zero reward.
All middle arcs have capacity one and linear reward of slope \(c_{ij}'\).
Write \(\phi_i,\psi_j,\theta\) for the row, column and sink potentials with source zero.
Use
\[
  w=-\theta,\qquad
  A_i=(\phi_i)_++\sum_j(c_{ij}'+\psi_j-\phi_i)_+,\qquad
  B_j=(\theta-\psi_j)_+.
\]
Then \(w+A_i+B_j\ge c_{ij}'\).
The objective of (6) at these trials is no greater than the graph dual value at the chosen potentials, since each row mass is at most one.
Taking infima, removing the approximation and then taking \(l\) in the truncation to infinity proves (6).

Given a tracial coupling, let \(\sigma\) be the joint probability law at the identity vector of left multiplication by the first functions and right multiplication by the second on the trace Hilbert space.
These two abelian representations commute and have the prescribed marginals.
For \(Z=e^{-w}e^{-A}T e^{-B}\), applying their joint functional calculus to the identity vector gives
\[
           \|Z\|_2^2=\int e^{-2(w+A+B)}|f|^2\,d\sigma
                              \le\sigma\{f\ne0\}\le r .
\]
By concavity of \(\log\) on the first \(s\) units and the [product inequality in C565 (8)](Yin_C_A0565_v1.md#singular-values-and-brown-projections),
\[
 F_s(T)\le sw+\int A\,d\mu+\int B\,d\nu+F_s(Z)
         \le sw+\int A\,d\mu+\int B\,d\nu+\tfrac s2\log(r/s).
\]
Here the logarithms of the positive expansion factors are nonnegative, so their full integrals dominate their leading ones.
Infimizing gives the upper bound in (2), even at a value of \(-\infty\).

### The free lower bound

For any positive invertible numerical matrix \(H\), Cauchy–Schwarz gives
\[
       |f(x,y)|\le \|a(x)H^{1/2}\|\,\|H^{-1/2}b(y)\| .
\]
Thus every partial integral at mass \(s\) is at most
\(F_s(aH^{1/2})+F_s(H^{-1/2}b)\), since each marginal of the partial coupling selects mass \(s\) and the two scalar norms give the row and column singular laws up to zeros.
Hence \(W_s\le\Phi_s\) of [C2471](Yin_C_A2471_v1.md#leading-logarithms-and-metrics), with middle trace mass \(d\).
Apply (1) there to obtain the lower bound in (2).
For \(s>r\) a partial coupling of mass \(s\) must give positive mass to the zero set by (1) here.
This proves the assertion above rank.

At \(s=r\) the upper error vanishes.
If \(W_r\) is finite, completing a maximizing partial coupling gives a commuting operator of rank \(r\) with precisely this logarithm.
If \(W_r=-\infty\), use the commuting rank maximizer already constructed and the upper bound.
This proves (3).
Under the hypothesis of (4), the rank maximizer with bounded density has finite logarithm on the nonzero part.
For the group consequence, in the direct product the two abelian families have product law by the canonical trace.
In the free product the two families generate free algebras by the group normal form as in [C2471](Yin_C_A2471_v1.md#rectangles-and-the-free-letter).
This proves (4) and its transfer.

### Extremes and the polynomial application

For sharpness of the lower error, on each side take \(d\) atoms of equal mass \(s/d\) and a remaining atom if needed.
Set \(f\) equal to one on the \(d\) matching pairs and zero elsewhere.
Use the indicator functions of these atoms as coefficients.
Then \(r=s,\ W_s=0\).
For free copies let the corresponding projections be \(p_i,q_i\).
The terms \(p_i q_i\) have mutually orthogonal input supports and mutually orthogonal output supports as \(i\) varies.
Each has rank \(s/d\) and logarithm \(-h(s/d)/2\) by [C691 (1)–(3)](Yin_C_A0691_v1.md#projections), as applied in [C2471](Yin_C_A2471_v1.md#sharpness).
Adding gives equality at the lower end.

For a positive upper error take \(f(x,y)=1-2xy\) on two fair bits.
Then \(r=1,\ W_s=0\) at all \(s\).
For free projections \(p,q\) of trace \(1/2\), \(T=1-2pq\) has \(\mathrm t(T^*T)=1\) and \(T^*T\ne I\).
Indeed its corner from \(q\) to \(1-q\) is \(-2(1-q)pq\), and
\[
  \|(1-q)pq\|_2^2=\mathrm t(qp)-\mathrm t(qpqp)=1/4-3/16
\]
by expanding the centered alternating product of length four.
Thus some positive mass lies strictly above one, giving \(F_s(T)>0\) for sufficiently small \(s>0\).
For arbitrary tracial couplings the upper error is attained at every \(s=1/N,\ r=1\) with \(N\ge2\).
Use the standard coordinate projections and those of the Fourier basis in normalized \(M_N(\mathbb C)\), with \(f(i,j)\) the conjugate phase of the \(ij\) Fourier entry.
The matrix of \(T\) from the Fourier basis to the standard basis has all entries \(1/\sqrt N\), giving the single positive singular value \(\sqrt N\).

To see why (4) need not reverse, take the same scalar law on both sides, with mass \(1/2\) at \(1\) and masses \(2^{-j-1}\) at \(\exp(-4^j)\) for \(j\ge1\).
Use \(f=x-y\).
A coupling interchanging the atom at one with the whole remaining measure has modulus bounded below and gives \(r=1,\ W_1>-\infty\).
In the product law, ordered pairs of consecutive small atoms contribute at least \(2^{-2j-3}4^j\) each to the negative logarithmic integral, whose sum diverges.

Finally factor the numerical coefficient matrix of \(P-\lambda\) through its rank and multiply by the row and column of monomials.
This gives the separated representation with the stated width, and preserves the order of the operator products.
For the zero polynomial the kernel assertion is immediate.
For the repeated lamp \(u\) the resulting operator is \(a u b u^*\).
Its rank for \(d\le3\) equals (5) by [C2470 (3)](Yin_C_A2470_v1.md#intersection-and-product-formulas).
In particular its logarithm at full positive rank satisfies the upper estimate in (3).
The free lower estimate has only been proved here for free copies.

## Current assessment

[Selected decision](#decision-reviewed-classical-couplings)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:50 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Classical attainment of free rank, leading integrals and determinant comparison, ordered polynomial and lamp applications. |
| argument | [Argument](#argument) | Matching on directions, finite transport dual, trace Hilbert space, comparison with free metrics and examples. |
| dependency | [C2471](Yin_C_A2471_v1.md#decision-reviewed-free-products) | Rectangular rank, metric estimate with free Gram matrices, scalar projections and group inclusions. |
| dependency | [C2469](Yin_C_A2469_v1.md#duality-on-the-graph) | Maximum flow for real capacities and the finite reward dual (8). |
| dependency | [C565](Yin_C_A0565_v1.md#singular-values-and-brown-projections) | The product inequality (8). |
| dependency | [C691](Yin_C_A0691_v1.md#projections) | Free projections with equal trace, (1)–(3). |
| dependency | [C2470](Yin_C_A2470_v1.md#decision-reviewed-one-phase) | The repeated lamp in small width on torsion-free groups. |
| support | [ACSY24](../literature/pdf/ACSY24.pdf#page=3) | Published Theorem 1.1 and Proposition 5.4 on pp. 51–52 for the rank comparison. |
| support | [AJ23](../audits/literature/AJ23/readme.md#yin) | Theorem 1.1 (1.8) on p. 3 of arXiv v4 for the scalar entropy comparison. |
| support | [Gale](../audits/literature/Gal57/readme.md#yin) | Minimum Cut Theorem, pp. 1076–1077, for the finite directed graph. |

### Decision reviewed-classical-couplings

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:54 |
| status | proved |
| reason | A finite partition by directions gives a commuting rank maximizer with bounded density. The trace Hilbert space comparison bounds every coupling, and the free metric bound gives the reverse estimate up to the sharp entropy term. R2446 verifies the proof and its scope for the repeated lamp. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Classical attainment of free rank, leading integrals and determinant comparison, ordered polynomial and lamp applications. |
| argument | [Argument](#argument) | Matching on directions, finite transport dual, trace Hilbert space, comparison with free metrics and examples. |
| dependency | [C2471](Yin_C_A2471_v1.md#decision-reviewed-free-products) | Rectangular rank, metric estimate with free Gram matrices, scalar projections and group inclusions. |
| dependency | [C2469](Yin_C_A2469_v1.md#duality-on-the-graph) | Maximum flow for real capacities and the finite reward dual (8). |
| dependency | [C565](Yin_C_A0565_v1.md#singular-values-and-brown-projections) | The product inequality (8). |
| dependency | [C691](Yin_C_A0691_v1.md#projections) | Free projections with equal trace, (1)–(3). |
| dependency | [C2470](Yin_C_A2470_v1.md#decision-reviewed-one-phase) | The repeated lamp in small width on torsion-free groups. |
| support | [ACSY24](../literature/pdf/ACSY24.pdf#page=3) | Published Theorem 1.1 and Proposition 5.4 on pp. 51–52 for the rank comparison. |
| support | [AJ23](../audits/literature/AJ23/readme.md#yin) | Theorem 1.1 (1.8) on p. 3 of arXiv v4 for the scalar entropy comparison. |
| support | [Gale](../audits/literature/Gal57/readme.md#yin) | Minimum Cut Theorem, pp. 1076–1077, for the finite directed graph. |
| review | [R2446](../audits/reviews/Yin_R_A2446_v1.md#finding) | Independent review of the entire statement and proof, source scope, endpoint cases and examples. |
