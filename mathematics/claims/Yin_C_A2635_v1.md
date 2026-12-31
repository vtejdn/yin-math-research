---
author: Yin
---

# Uniform bounds for the logarithmic potential after removing graph atoms

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I ask what remains uniform as the energy in C2634 moves.
A vertex coefficient of the scalar determinant can approach zero and the support of the determinant can shrink at the limiting energy.
The key is to subtract precisely the contribution of the atom before deforming the matrix.

## Statement

Take a fixed finite graph, weights and diagonal potential as in C2634 (1).
Assume the closed walk trace condition C2634 (2) on the unitaries.
Write \(\mu_U\) for the spectral measure of \(H(U)\) with the summed trace \(\mathrm t\).
Let \(\mu_{U,c}\) be the measure left after removing all atoms.
There is a finite \(C\) depending only on the finite weighted graph, including the potential, such that
\[
           \boxed{\quad
       \sup_U\sup_{\lambda\in\mathbb R}
             \int \log^-\!|t-\lambda|\,d\mu_{U,c}(t)\le C .
           \quad}                                                     \tag{1}
\]
Here the supremum is over all admissible unitary families in all finite von Neumann algebras with faithful normal tracial state, and over every real energy.
We use \(\log^- x=\max(0,-\log x)\) for \(x>0\), with value \(+\infty\) at zero.
This bounds the integrals and does not assert a uniform rate of decay for the integral beyond a growing cutoff.

More precisely, at any real center \(\lambda_0\) let \(d\) be the **summed** mass of its atom, including \(d=0\) if absent.
It is independent of \(U\).
There exist \(a>0\) and a finite \(C_0\), independent of the lift, such that
\[
      \ell(H(U)-(\lambda_0+\delta)I)\ \ge\ d\log|\delta|-C_0
                               \qquad(0<|\delta|<a).
                                                                    \tag{2}
\]
At the center \(\mathcal P(H(U)-\lambda_0 I)\ge-C_0\).
The full logarithm \(\ell\) counts a nonzero kernel as negative infinity, while \(\mathcal P\) omits zero.

Consequently for any interval \(I\) with \(0<|I|<1\),
\[
                  \mu_{U,c}(I)\le\frac{C}{\log(2/|I|)}.                \tag{3}
\]
For the connected normal covers above the maximal abelian cover this gives the same estimate for the difference between the masses of the interval on **any two** such covers, now with constant \(C/n\) in the normalized convention for \(n>0\) vertices.
The conclusion includes the maximal abelian cover.
It gives exponent one with a constant uniform in the cover in the setting of [BLT26, Theorem 1.1](../literature/pdf/BLT26--arxiv-v1.pdf#page=2).

For arbitrary unitaries without the trace condition, (1)–(3) hold for the measure averaged over independent circle twists of the edges, removing the atoms of this averaged measure in (1) and (3).
In (2) one uses its logarithmic integral.
For real algebraic potentials and weights with algebraic real and imaginary parts one can compute a finite upper bound for \(C\).
In particular for integral data on these covers one can take a computable constant depending only on the matrix order and a bound for the sum of absolute coefficients of the collected integral group matrix.

## Argument

### Scaling at an arbitrary center

Write \(B=H-\lambda_0 I\) in the scalar and operator models.
Use the proof of C2634 at this center.
Let \(Y\) be the support of the generic scalar kernel, \(m\) its number of tree components and \(R\) its set of adjacent outside vertices, of size \(r\).
Then \(d=m-r\), by (4) and the equality of ranks in that claim.
Take \(m=r=0\) if the generic kernel is zero.
Gauge the tree edges to identity and split the null line from each tree by the same scalar unitary choices as there.
On the null lines, the boundary \(R\), and all other coordinates in that order, the matrix at the center becomes
\[
                          \begin{pmatrix}
                            0&D^*&0\\
                            D&E&L\\
                            0&L^*&J
                          \end{pmatrix}.                              \tag{4}
\]
Here \(J=T\oplus B'\), with \(T\) the fixed invertible scalar restriction of the trees to the complements of their null lines.
The matrix \(B'\) is the original restriction to the vertices outside \(Y\cup R\).

In the scalar evaluation \(D\) has full row rank for generic phases.
Also \(B'\) is generically invertible.
Indeed if \(v\ne0\) were a null vector there at generic phases, extend it by zero on the tree complements and the boundary.
The boundary equation can be solved for the remaining tree coordinates since \(D\) is onto.
This would give a kernel vector of the original matrix with support outside \(Y\), which is impossible.

For \(\delta\ne0\) put \(a_\delta=\sqrt{|\delta|}\) and \(\sigma=\operatorname{sign}\delta\).
After subtracting \(\delta I\) in (4), multiply on both sides by the positive invertible scalar matrix
\[
           P_\delta=\operatorname{diag}(a_\delta^{-1} I_m,a_\delta I_r,I).
\]
Call the product \(M_\delta\).
For a boundedly invertible matrix \(Z\), applying the trace derivative in C2634 to \(P_\delta^t ZP_\delta^t\) adds \(2\mathrm t\log P_\delta\) to its logarithm at \(t=1\).
We need the following implication for the full logarithm.
\[
  \ell(M_\delta)>-\infty\quad\Longrightarrow\quad
      \ell(H(U)-(\lambda_0+\delta)I)=\ell(M_\delta)+d\log|\delta|.        \tag{5}
\]
Indeed \(2\mathrm t\log P_\delta=(-m+r)\log|\delta|\).
Invertibility of the multipliers preserves injectivity.
Write the injective \(Z\) in its polar decomposition \(Z=V|Z|\) with \(V\) unitary by finiteness.
For left multiplication by an invertible \(P\), compare the strictly positive forms
\[
            PZZ^*P^*+\eta PP^*,\qquad PZZ^*P^*+\eta I .
\]
The first comes from \(P V(|Z|^2+\eta I)^{1/2}\) times its adjoint.
For \(P=P_\delta\) its half trace logarithm is \(\mathrm t\log P+\tfrac12\mathrm t\log(|Z|^2+\eta I)\) by the invertible path calculation.
Since \(PP^*\) is bounded above and below by positive multiples of the identity, the two forms give the same limit for their half trace logarithms.
The right multiplication formula follows by adjoints.
This proves (5).

In the chosen coordinates we have
\[
  M_\delta=
   \begin{pmatrix}
      -\sigma I_m&D^*&0\\
      D&|\delta|(E-\delta I)&a_\delta L\\
      0&a_\delta L^*&J-\delta I
   \end{pmatrix},
  \qquad
  M_{0,\sigma}=
     \begin{pmatrix}
       -\sigma I_m&D^*\\ D&0
     \end{pmatrix}
           \oplus T\oplus B'.                                        \tag{6}
\]
The second expression is the one-sided limit in norm uniformly in all unitary evaluations.

### One radius in the disk suffices

The first summand of \(M_{0,\sigma}\) is itself a graph matrix.
At a boundary vertex \(j\) and tree \(i\), its entry \(D_{ji}\) sums the contributions from edges between them, each a nonzero scalar times a unitary.
The scalar includes the nonzero null vector coordinate on its tree.
The unitary is the oriented edge unitary times the tree gauge at its endpoint.
For scalars these effective phases can be varied independently by varying just the corresponding boundary edges with all tree variables fixed.
The determinant of this graph is not identically zero, since the Schur complement of \(-\sigma I_m\) is \(\sigma DD^*\), generically invertible.
The finite graph of \(B'\) uses disjoint variables and its determinant too is not identically zero.

Use C2634, part 3, at any vertex of each of these two determinant polynomials.
This uses no trace condition on the effective unitaries.
Make the resulting edge changes by powers \(z^{-1},z\) on the original boundary edges of the indicated terms and on the selected edges of \(B'\), with no changes to tree edges.
Perform these changes before gauging, so the tree gauge and the subsequent scalar basis changes stay fixed.
After (6) multiply the indicated rows by \(z\), with no change on \(T\).
At the limit this gives a polynomial \(F_0(z)\), block diagonal, with
\[
                   \|F_0(0)^{-1}\|\le A,\qquad A\ge1
\]
independent of the unitary evaluation.
Here and in the deformation argument the sign \(\sigma\) is fixed.
Empty factors require no changes or estimates.

At nonzero \(\delta\) let \(F_\delta(z)\) be the result of the same operations.
It is a Laurent polynomial with no power below \(-1\), because the original operator uses each edge linearly and the gauge involves no deformed edge.
Reverse entries receive the reciprocal power also off the unit circle.
For \(|z|=1\) we have
\[
           \ell_\epsilon(zF_\delta(z))=\ell_\epsilon(M_\delta),
        \qquad
           \ell_\epsilon(X)=\tfrac12\mathrm t\log(X^*X+\epsilon^2 I).    \tag{7}
\]
To see this, row multipliers are unitary there.
One must also account for the basis and scaling on the two sides of the original matrix.
Undo the combined gauge and scalar basis change on both the input and the output, after dropping the row multipliers.
This puts the scaling in the original coordinates.
There it is a linear combination of diagonal vertex projections and the individual tree null projections transported by the tree gauges.
Each entry of a transported projection on a tree is a scalar times the unitary product along the path between the two vertices, since the common portion of the two root paths cancels.
Thus in every trace moment of the squared singular operator, the nonconstant terms are traces of products along closed walks of the original graph, including these tree paths.
Condition (2) of C2634 kills every term with a nonzero signed count.
All other terms have phase factor one, proving moment equality.
Polynomial approximation on the common bounded spectral interval for this fixed \(\delta\) gives (7).

First choose a fixed \(s\in(0,1)\) small enough that
\(\|F_0(s)-F_0(0)\|\le1/(4A)\) for every evaluation.
This is possible since the polynomial coefficients are finite sums of fixed scalars times words in unitaries.
Next take \(0<|\delta|<a\le1\) with the prescribed sign and \(a\) small enough that \(\|F_\delta(s)-F_0(s)\|\le1/(4A)\).
Indeed at fixed \(s\) the terms of this difference in (6) are bounded by a fixed constant times \(\sqrt{|\delta|}\).
Consequently \(\|F_\delta(s)^{-1}\|\le2A\) by the geometric series.

Apply the subharmonic trace calculation of C512 to the **polynomial** \(zF_\delta(z)\), with regularization \(\epsilon^2 I\).
The boundary values in (7) are constant, so the maximum principle at \(s\) gives
\[
             \ell_\epsilon(M_\delta)
               \ \ge\ \ell_\epsilon(sF_\delta(s))
               \ \ge\ n\log(s/(2A)).
\]
Pass down to the full logarithm, and use (5).
Take the smaller radius in \(\delta\) and larger cost for the two choices of sign.
At the exact center C2634 (3) gives a finite lower bound independent of \(U\).
Enlarging the cost to include that bound proves (2).

### Subtracting the atoms

The possible atoms are a finite set.
Indeed each is a real zero of every coefficient of \(\det(H(x)-\lambda I)\) in the phase variables, since its generic nullity is positive.
The coefficient of exponent zero has leading term \((-\lambda)^n\).
All atomic masses are common by C2634.
Put \(K=1+\max_i|b_i|+2\sum_e|w_e|\) for \(n>0\), so that the spectrum lies in \([-K+1,K-1]\).
The empty case is immediate.

For \(|\lambda|\le K\) the positive part of the logarithm on this support is at most \(\log(2K)\).
In (2) at a nearby energy \(\lambda=\lambda_0+\delta\), subtract exactly \(d\log|\delta|\), the contribution of the atom at \(\lambda_0\).
At the center omission has already done this.
All remaining positive contributions together cost at most \(n\log(2K)\).
The integral in (1) is therefore at most \(C_0+n\log(2K)\) in this neighborhood.
Take a finite subcover of \([-K,K]\).
Outside that interval the negative part vanishes.
This proves (1).

At the midpoint of \(I\) the negative part is at least \(\log(2/|I|)\) on \(I\), giving (3).
The atomic measures cancel on comparing two covers, and the difference of the two remaining nonnegative masses is bounded in absolute value by the larger.
The division by \(n\) converts the summed trace to the normalized graph convention.

For arbitrary \(U\), tensor the finite algebra with the bounded functions on the product of independent Haar circles, with the product trace.
Replace \(U_e\) by its product with the \(e\)-th coordinate.
Every unbalanced closed word acquires zero trace by integration, so C2634 (2) holds.
The resulting spectral measure is the stated average by polynomial approximation.
This says nothing about a particular exceptional specialization of the phases.

### Obtaining finite constants

Suppose the real and imaginary data are real algebraic, specified exactly.
Expand the scalar determinant as finitely many Laurent coefficients \(c_\alpha(\lambda)\).
List all real roots of the nonzero coefficient polynomials, discarding identically zero coefficients.
For a complex coefficient one can use the sum of squares of its real and imaginary parts.
Only elementary arithmetic, comparison and univariate real root isolation over real algebraic numbers are needed.
For instance one can isolate the roots recursively using the derivative, checking the critical points for equality and bisecting on intervals of strict monotonicity within a root bound.
Arithmetic and comparison on isolated real algebraic numbers can use annihilating polynomials and refinement of isolating intervals.
For sums and products such polynomials are obtained by taking all pairwise sums or products of roots, whose elementary symmetric functions are computable from the two input polynomials.
Zero is recognized by isolating it from all nonzero roots.

At each listed energy the construction of the local bound uses finite algebraic choices.
The generic support is found by rational row reduction in the variables.
The tree changes of basis use one-dimensional kernels and finite scalar orthonormalization, and every vertex needed can be chosen by maximizing a linear functional separating the finite set of exponents.
For instance integer powers of a sufficiently large base separate them.
The proof of C2634 constructs the inverse at zero by smaller graphs, triangular substitution and scalar inversions.
Use sums of absolute coefficients to bound \(A\), the nonconstant terms of \(F_0\) and the difference for \(F_\delta\).
In the latter difference take out \(\sqrt{|\delta|}\) first and bound remaining powers of \(\sqrt{|\delta|}\) by one.
These finite bounds give suitable positive rational \(s,a\) by halving.
The center estimate needs only a nonzero vertex coefficient of a maximal principal minor.

Remove the resulting open intervals around all listed energies from \([-K,K]\).
On the compact remainder every retained coefficient has modulus bounded below by a common positive number when the remainder is nonempty.
Compute such a lower bound using endpoints and critical points of the squared moduli, using just endpoints for constants and for isolated points.
The full scalar determinant is not identically zero at any remaining energy.
Use (3) of C2634 there for the full matrix.
Together with the finitely many local estimates this supplies a finite upper bound in (1), rounding logarithms upwards where needed, for example by powers of two.

Finally, in a voltage graph satisfying the closed walk condition for the group trace, no two distinct oriented edges between a given ordered pair can carry the same group element.
Otherwise one followed by the reverse of the other is an unbalanced closed walk of identity label.
This includes the two directions of one loop.
No loop can carry the identity either.
Thus for integral data every edge contributes twice the absolute value of its weight to the collected coefficient sum, and each diagonal potential contributes its own absolute value.
At fixed order and coefficient bound there are only finitely many weighted graphs and potentials to test up to relabelling.
The maximum of the computed bounds suffices.

The [comparison of conventions](../audits/literature/BLT26/Yin_U001.md#comparison-with-the-main-result) specifies the cover result used for context.
Here no estimate from that paper is required.
The deformation uses the freedom of the boundary edge phases in the scalar model, together with the closed walk condition in the trace.
The proof gives no uniform bound at arbitrary specializations of an integral group matrix.

## Current assessment

[Selected decision](#decision-reviewed-uniform-graph-potential)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T00:15 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The negative logarithm on the continuous part at every real energy, uniformity in all lifts, subtraction at a rank drop, the interval and averaged consequences and effective bounds. |
| argument | [Argument](#argument) | Rescale the null lines and boundary, deform at one fixed radius, recover the original logarithm with the precise atom removed and keep quantitative estimates on the real axis. |
| dependency | [C2634](Yin_C_A2634_v1.md#decision-reviewed-magnetic-coefficients) | Generic forest and boundary, inverse construction, phase deformation of every nonsingular principal graph, equal ranks and coefficient bound. |
| dependency | [C512](Yin_C_A0512_v1.md#removing-edges-by-a-phase-comparison) | Subharmonicity of the regularized trace logarithm and the trace differentiation rule. |
| support | [BLT26 U001](../audits/literature/BLT26/Yin_U001.md#comparison-with-the-main-result) | Setting, normalization and comparison with the interval conclusion of Theorem 1.1. |

### Decision reviewed-uniform-graph-potential

| Field | Value |
| --- | --- |
| date | 2026-12-31T00:21 |
| status | proved |
| reason | The scaling removes exactly the common atom. At a fixed positive radius the deformed limit is uniformly invertible for every lift. The independent check verified the full estimate, including uniformity across both signs of the energy change and the algebraic bounds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The negative logarithm on the continuous part at every real energy, uniformity in all lifts, subtraction at a rank drop, the interval and averaged consequences and effective bounds. |
| argument | [Argument](#argument) | Rescale the null lines and boundary, deform at one fixed radius, recover the original logarithm with the precise atom removed and keep quantitative estimates on the real axis. |
| dependency | [C2634](Yin_C_A2634_v1.md#decision-reviewed-magnetic-coefficients) | Generic forest and boundary, inverse construction, phase deformation of every nonsingular principal graph, equal ranks and coefficient bound. |
| dependency | [C512](Yin_C_A0512_v1.md#removing-edges-by-a-phase-comparison) | Subharmonicity of the regularized trace logarithm and the trace differentiation rule. |
| support | [BLT26 U001](../audits/literature/BLT26/Yin_U001.md#comparison-with-the-main-result) | Setting, normalization and comparison with the interval conclusion of Theorem 1.1. |
| review | [R2617](../audits/reviews/Yin_R_A2617_v1.md#finding) | The entire proof of (1)–(3), both graph blocks, trace comparison after scaling, atom removal, constants and applications. |
