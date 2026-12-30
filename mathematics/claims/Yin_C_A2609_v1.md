---
author: Yin
---

# Scalar integer polynomials test all tensor logarithms with independent continuous laws

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) at the polynomial potential test of [C1525](Yin_C_A1525_v1.md#statement).
Its hypothesis is pointwise in the complex test parameter.
Here one needs only integral inequalities against the actual nonzero integer polynomials in a single variable.
They give the same cost per degree and per unit of rank even for rectangular group matrices, independent laws that may differ, and Gaussian integer coefficients.
The approximation input is the complex analogue of Smith's theorem by Orloski and Sardari.
Their [Theorem 1.8](../literature/pdf/OS23--arxiv-v2.pdf#page=6) covers the scalar zero-cost case for independent copies of one compactly supported law.

## Statement

Let \(\mu_i\), \(1\le i\le b\), be Borel probabilities on \(\mathbb C\), invariant under complex conjugation, with
\(\int\log(1+|z|)\,d\mu_i(z)<\infty\).
Let \(c_i\ge0\) be finite.
Assume
\[
           \int\log|q(z)|\,d\mu_i(z)\ge -c_i\deg q
                  \qquad(0\ne q\in\mathbb Z[z]).                     \tag{1}
\]
This test includes the zeros, with \(\log0=-\infty\).
Then the measures are atomless.

Let \(H\) be a discrete group satisfying \(D(H)\), nonnegativity of the omitted-zero logarithmic Fuglede–Kadison determinant \(\mathcal P\) for all square matrices over \(\mathbb ZH\).
Use the regular trace summed on matrix diagonals.
Let \(P\) be any rectangular matrix polynomial over \((\mathbb Z[\mathrm i])H\) in \(b\) central variables of respective degrees at most \(d_i\), and set
\[
         \mu=\bigotimes_i\mu_i,\qquad
         \rho=\max_{z\in\mathbb C^b}\operatorname{rk}P(z).
\]
Here rank is the trace of the projection onto the closure of the range.
Then
\[
 \operatorname{rk}P(z)=\rho\quad\text{for }\mu\text{-almost every }z,
 \qquad
       \int\mathcal P(P(z))\,d\mu(z)\ge-\rho\sum_i d_i c_i .           \tag{2}
\]
This gives the same rank and lower bound in the tensor product with normal multiplication by the independent coordinates, allowing unbounded coordinates.
Also for commuting **bounded** operators \(T_i\) in an independent tracial von Neumann algebra with a tracial state and joint Brown probability \(\mu\), one has
\[
          \operatorname{rk}P(T)=\rho,\qquad
             \mathcal P(P(T))\ge-\rho\sum_i d_i c_i .                  \tag{3}
\]
Use faithful normal traces and product traces throughout.

Conversely, for atomless measures, (2) for the trivial group and scalar polynomials in each separate coordinate implies (1).
Thus the optimal nonnegative constants in this universal matrix estimate are already tested separately by the scalar polynomials in (1).
For example the two laws in \(b=2\) obey
\[
                   \iint\log|z-w|\,d\mu_1(z)d\mu_2(w)
                                  \ge -c_1-c_2.                      \tag{4}
\]
The two laws may coincide.
The sign assumption in (2) cannot be dropped even for constant matrices.

## Argument

### Atoms and rank

Fix one measure.
An atom at an algebraic number contradicts (1) with its primitive polynomial.
For an atom of mass \(a>0\) at a transcendental \(\lambda\), fix \(n\) with \(a(n+1)>2\).
Evaluate the \((N+1)^{n+1}\) polynomials of degree at most \(n\) and coefficients in \(\{0,\ldots,N\}\) there.
These distinct values lie in a disk of radius \(C_{\lambda,n}N\).
Partition a containing square into fewer than that many squares of side \(O_{\lambda,n}(N^{1-(n+1)/2})\), by taking \(\lfloor(N+1)^{(n+1)/2}/2\rfloor\) subdivisions per axis for large \(N\).
A difference \(q\ne0\) then has this order of upper bound on its absolute value at \(\lambda\).
Elsewhere \(|q(z)|\le(n+1)N(1+|z|)^n\).
Integrating gives an upper bound \((1-a(n+1)/2)\log N+O(1)\), contradicting (1).

A product of these atomless laws charges no proper algebraic hypersurface.
Use induction, excluding the common zero set of the nontrivial coefficients in the last variable and then its finite root sets.
[C1512 (1)–(2)](Yin_C_A1512_v1.md#statement) therefore gives all the rank assertions.
The normal product interpretation of (2) follows by spectral integration of the positive and negative logarithms separately.
The functions of \(z\) used here are Borel by continuous spectral approximation on bounded sets.
For the positive parts, the polynomial bound
\[
        \log^+\|P(z)\|\le C_P+\sum_i d_i\log(1+|z_i|)
\]
gives integrability, with \(\log^+0=0\).
For (3) the equal-rank comparison [C1521 (2)](Yin_C_A1521_v1.md#statement) applies, so it remains to prove the integral lower bound in (2).

### Bounded approximating orbits

For the moment let \(\sigma\) be one compactly supported conjugation-invariant probability satisfying (1) with zero cost.
We need monic irreducible integer polynomials \(p_l\) of strictly increasing degrees with all roots in a common compact disk such that the uniform root probabilities converge weakly to \(\sigma\).
This is a consequence of [Orloski and Sardari, arXiv v2, Definition 1.1 and Theorem 1.2, pp. 2–3](../literature/pdf/OS23--arxiv-v2.pdf#page=2).
For the present conclusion I give a reduction directly to their [Theorem 1.5, p. 4](../literature/pdf/OS23--arxiv-v2.pdf#page=4), accepted at the [recorded scope](../audits/literature/OS23/readme.md#yin).
We use only its assertion on compact sets of empty interior with connected complement and transfinite diameter greater than one.
For a conjugation-invariant Hölder probability supported there satisfying the zero-cost tests, it gives monic irreducible integer polynomials of all sufficiently large degrees whose roots lie in any prescribed open neighborhood and become equidistributed for that probability.
Here Hölder means an upper bound by a constant times a positive power of the longer side for the mass of each axis-parallel rectangle.
The integrality and irreducibility refer to \(h_n\) in the construction on p. 27.
In the Eisenstein sentence there the polynomial is named \(w\), but the displayed \(h_n\) has all nonleading coefficients even and constant coefficient two modulo four, exactly as required.

First convolve \(\sigma\) with normalized area on a disk of radius \(s\in(0,1)\) about zero.
The result \(\sigma_s\) has bounded density and still satisfies the zero-cost tests.
Indeed circle averaging \(\log|z-w|\) gives the logarithm of the larger of the initial distance and the radius by the circle mean formula, and disk averaging is a mixture of these averages.
Apply this to each root.
For fixed \(s\), round the imaginary part to the nearest multiple of \(1/m\), symmetrically, keeping the real part.
The resulting probability \(\sigma_{s,m}\) is supported on finitely many horizontal segments in a fixed disk and has the same real marginal as \(\sigma_s\).
That marginal has bounded density depending on \(s\), so the two probabilities assign \(O_s(r)\) mass to every disk of radius \(r\).
This also gives the required Hölder bound for rectangles.

Their logarithmic potentials differ by \(o_s(1)\) uniformly on the whole plane as \(m\to\infty\) with \(s\) fixed.
In fact replacing \(\log|z-w|\) by \(\log\max(r,|z-w|)\) costs at most
\(\int_0^r O_s(t)\,dt/t=O_s(r)\) in each integral.
The truncated functions are \(1/r\)-Lipschitz, so rounding costs at most \(1/(mr)\).
Take \(r=m^{-1/2}\).
Calling a nonnegative bound on the difference \(\epsilon_{s,m}\to0\), the rounded probability thus meets (1) at cost \(\epsilon_{s,m}\).

Add \(\epsilon_{s,m}\) times uniform probability on \([-8,8]\) and divide by \(1+\epsilon_{s,m}\).
The logarithmic potential with positive \(\log\) sign of this interval probability is at least \(\log 8-1>1\) everywhere.
Projecting \(w\) onto the real axis decreases the distances, and on the axis the integral is minimized at zero by symmetry and monotonicity of the masses of centered intervals as the center moves away from zero.
Integration at zero gives the stated value.
This added probability pays for each root, with the log of the absolute leading coefficient nonnegative.
The new probability passes the zero-cost tests.

Use as compact set the union of the horizontal segments, their reflections about the real axis and \([-8,8]\).
It has empty interior and connected complement, since a point off the segments may move a little to an unoccupied height and then horizontally past all segments.
Its transfinite diameter is greater than one by the definition on p. 1 of the paper.
Indeed the average of the pairwise log distances of any number of independent uniform points of \([-8,8]\) has expectation at least \(\log8-1\).
Thus the maximum geometric mean of the pairwise distances is at least \(8/e\) at every order.

Let \(s\) decrease to zero, choosing \(m\) at each step so that both the rounding distance and \(\epsilon_{s,m}\) tend to zero.
The new probabilities converge weakly to \(\sigma\), and all compact sets used are contained in one open bounded disk.
Use Theorem 1.5 with this disk for the open neighborhood and choose a diagonal sequence with strictly increasing degrees.
For example impose accuracy tending to zero on successively longer prefixes of a countable dense list of continuous functions on the closed disk.
This gives the required orbits.

### Substituting arithmetic probabilities in the directional estimate

We give the change needed in [C1524](Yin_C_A1524_v1.md#statement).
For a monic irreducible integer polynomial \(p\) of positive degree \(d(p)\), use its measures \(\lambda_{p,t}\) from C1524 (1), uniform on the fibers \(p(z)=e^{-t}\xi\) with multiplicity and then averaged in the Haar phase \(\xi\).
Use the **whole** set of these polynomials as available tests in each coordinate.
Take a Borel function \(F\) bounded above on compact sets whose one-coordinate slices are as in [C1519 (1)](Yin_C_A1519_v1.md#statement), including the identically minus infinite case, with fixed finite mass bounds \(D_i\).
Suppose the directional hypotheses of C1524 hold for each individual test tuple.
Thus with \(f_{\mathbf p}(s)=\int F\,d\bigotimes_i\lambda_{p_i,s_i}\), we have finite nonnegative \(f_{\mathbf p}(0)\) and, for every nonzero \(v\in\mathbb Z_{\ge0}^b\),
\[
        a_{\mathbf p}(v)=-\lim_{t\to\infty} f_{\mathbf p}(tv)/t
                        \ \text{finite},\qquad
                   f_{\mathbf p}(tv)\ge-t a_{\mathbf p}(v)
                           \quad(t\ge0).                              \tag{5}
\]
Then \(\int F\,d\bigotimes_i\sigma_i\ge0\) for any compact probabilities as in the preceding section.

First consider a one-coordinate potential with finite constant,
\[
           u(z)=C+\int(\log|z-w|-\log^+|w|)\,d\eta(w)
\]
for a finite positive measure \(\eta\).
By [C1524 (5)–(6)](Yin_C_A1524_v1.md#means-of-one-potential) the adjusted limit is
\[
  L_p(u)=\lim_{t\to\infty}
      \left(\int u\,d\lambda_{p,t}+
                  t\frac{\eta\{w:p(w)=0\}}{d(p)}\right)
    = C+\int\left(\frac{\log^\#|p(w)|}{d(p)}-\log^+|w|\right)d\eta(w)
\]
where \(\log^\#0=0\) and \(\log^\#=\log\) off zero.
For an approximating sequence \(p_l\) of \(\sigma\), each \(w\) is a zero for at most one \(l\) by irreducibility.
Hence
\[
          \limsup_l \frac{\log^\#|p_l(w)|}{d(p_l)}
                         \le\int\log|z-w|\,d\sigma(z).
\]
Indeed the left side uses the logarithm integrated over the root probabilities, apart from the possible single exception.
Truncation from below and weak convergence on the common compact disk give the upper bound.
After subtracting \(\log^+|w|\) the integrands on the left have a uniform upper bound, since all roots lie in that disk.
The same upper bound permits the exchange of the two integrations on the right, even for an infinite negative part.
Consequently
\[
                        \int u\,d\sigma\ge\limsup_l L_{p_l}(u).        \tag{6}
\]

Here are the details ensuring that the successive limits used with (6) do apply to this family of tests.
Induct from the empty list of coordinates, where the assertion is the assumed sign at time zero.
For each fixed first test \(p\), use [C1524 (8)–(10)](Yin_C_A1524_v1.md#successive-limits).
The slope \(q=a_{(p,\mathbf p')}(1,0,\ldots,0)\) is independent of the remaining tests by comparing their means at time zero.
Those comparisons are pairwise, with a finite constant allowed to depend on each pair.
In particular one may compare any tuple with one fixed reference tuple.
The functions
\[
               y\longmapsto\int F(z,y)\,d\lambda_{p,t}(z)+tq
\]
decrease to a function \(G_p(y)\) in the same slice classes in the remaining variables, with the same upper-bound property on compact sets.
For every remaining tuple the hypotheses (5) and the sign and finiteness at zero pass to \(G_p\).
These parts of C1524 use only the selected tuple, comparisons at zero and the extension of (5) from integral to real directions for that tuple.
In particular (10) of C1524 gives the remaining slope by taking the supremum of \(a_{(p,\mathbf p')}(s,v')-qs\) over \(s\ge0\), finite by its Lipschitz bound in \(v'\).
No domination by the target probabilities or uniform estimate over all polynomials enters this step.

Induction gives \(\int G_p\,d\sigma'\ge0\), where \(\sigma'\) is the product of the remaining target probabilities.
This integral is finite by compact support.
Now \(u(z)=\int F(z,y)\,d\sigma'(y)\) belongs to the first slice class by C1519.
By monotone convergence with a common upper bound on the support of \(\sigma'\), the means of \(u\) adjusted by \(tq\) converge to that finite integral.
Thus \(u\) has finite constant, and \(q\) must equal \(\eta\{p=0\}/d(p)\) by the limiting slope formula in C1524.
This gives \(L_p(u)\ge0\) for every \(p\).
Apply (6) using the first target probability to finish the induction.

### Matrix coefficients

Take compact zero-cost probabilities first.
For a polynomial \(B=eBf\) coefficientwise over the Gaussian integer group ring, use the setting of [C1525, the square corner](Yin_C_A1525_v1.md#a-square-corner-with-integral-rectangular-coefficients).
Here \(e,f\) are projections of equal trace \(h>0\), \(V\) is a partial isometry with \(V^*V=e,\ VV^*=f\), and \(BV\) attains rank \(h\) at some scalar substitution.
The full logarithm \(F(z)=\ell_e(B(z)V)\), including any zero singular mass, satisfies the slice hypotheses with \(D_i=h\deg_i B\).
For every chosen tuple of monic irreducible integer polynomials the finiteness, sign at zero and (5) are proved in [C1525 (4) and its derivation](Yin_C_A1525_v1.md#realizing-one-integral-direction).
Only the polynomial choices there are needed.
The fiber multiplication matrices have integral coefficients in the added variables and the triangular sections have nonnegative omitted logarithm by \(D(H)\) and cyclic permanence.
That argument precedes the use of the target-law potential bound in C1525.
Thus the preceding induction gives \(\int F\,d\mu\ge0\).

For completeness apply [the corner removal of C1525](Yin_C_A1525_v1.md#removing-the-corner) at zero cost.
If \(\rho=0\), (2) is immediate.
Otherwise adjoin an independent central Haar tuple \(u\) by replacing \(H\) by \(H\times\mathbb Z^b\), preserving its sign by [C1515](Yin_C_A1515_v1.md#statement).
Use \(A=P(u)=V|A|\), \(e=V^*V\), \(f=VV^*\), with trace \(\rho\) by C1512.
Write \(P^\sharp(w)=\sum_\alpha P_\alpha^* w^\alpha\) for \(P(z)=\sum_\alpha P_\alpha z^\alpha\).
For \(j\ge1\) set
\[
                B(z,w)=A^*(P(z)P^\sharp(w))^j P(z)A^* .
\]
Then \(B=eBf\) and \(BV\) attains full corner rank at the commuting substitution \(z=u,\ w=u^*\), hence has full maximum scalar rank by the upper rank assertion of C1512.
Apply the corner inequality to the product of two independent copies \(Z,W\) of the normal multiplication tuple.
The full corner logarithm is nonnegative, so \(B(Z,W)\) has rank \(\rho\) and the same omitted logarithm, since multiplying by \(V\) preserves the output Gram matrix.
All the factors also have rank \(\rho\), and \(P^\sharp(W)\) has the positive singular law of \(P(Z)\) by conjugation symmetry.
The equal-rank product bound [C1523 (2)](Yin_C_A1523_v1.md#products-of-equal-rank) yields
\[
               0\le 2\mathcal P(A)+(2j+1)\mathcal P(P(Z)).
\]
The right side has finite positive parts, so division and passage to the limit prove (2) at zero cost.

### Allowing a deficit and removing the compactness assumption

For compactly supported \(\mu_i\) satisfying (1), let \(\rho_L\) be Haar probability on the circle of radius \(e^L,\ L>0\).
By the circle mean, \(\int\log|q|\,d\rho_L\ge L\deg q\) for each nonzero integer polynomial \(q\).
Thus the probabilities
\[
                        \frac{\mu_i+(c_i/L)\rho_L}{1+c_i/L}
\]
satisfy (1) at zero cost and are conjugation invariant.
Apply (2) to these probabilities and clear all normalizing factors.
The integral against the original product occurs with coefficient one.
For any nonempty subset \(S\) of coordinates replaced by \(\rho_L\), the integral before multiplying by \(\prod_{i\in S}(c_i/L)\) is at most
\[
                   \rho\left(C+\sum_{i\in S}d_i L\right)
\]
for \(L\ge1\), by the norm bound, the rank bound and compactness of the remaining supports.
Terms with zero coefficient may be omitted.
An infinite negative part in any positive-weight term would already contradict the established bound for the product of the mixtures.
As \(L\to\infty\), the upper bounds with \(|S|\ge2\) vanish after multiplication, and the sum of those with one element tends to \(\rho\sum_i d_i c_i\).
This gives (2) at the stated costs.

Finally replace the part of \(\mu_i\) on \(|z|>R\) by its mass times Haar probability on the unit circle.
For each \(w\in\mathbb C\), the discarded value \(\log|z-w|\) is at most \(\log(1+|z|)+\log^+|w|\), and the replacement average is \(\log^+|w|\).
By polynomial factorization the compact probabilities satisfy (1) at respective costs
\[
                 c_i+\int_{|z|>R}\log(1+|z|)\,d\mu_i(z)
                             \longrightarrow c_i .
\]
On a common probability space replace each independent coordinate outside the disk by an independent Haar point.
The tuple then agrees eventually almost surely with the original tuple, and the same integrable bound for positive logarithms works for every \(R\ge1\).
The upper Fatou inequality proves (2).
For the converse an atomless law gives measure zero to the roots of every nonzero scalar polynomial, so the omitted-zero convention has no effect, and its maximum rank is one.
Using the scalar polynomial \(z-w\) gives (4).

## Current assessment

[Selected decision](#decision-reviewed-scalar-transfer)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T21:00 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full scalar tests (1), ranks, omitted-logarithm estimates (2)–(4) for all sizes and degrees, necessity on atomless laws and optimality. |
| argument | [Argument](#argument) | Bounded orbit approximation, passage to potentials with point exceptions, direction induction, alternating products and truncation of the marginal tails. |
| dependency | [OS23](../audits/literature/OS23/readme.md#yin) | Theorem 1.5 of arXiv v2 on the indicated Hölder measures, including the integer polynomial conclusion of its construction. Theorem 1.2 identifies the general approximation result, and Theorem 1.8 gives the comparison for scalar tests. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Generic rank for product measures and upper rank for commuting substitutions. |
| dependency | [C1515](Yin_C_A1515_v1.md#decision-reviewed-square-test) | Permanence of the integral sign under adjoining central independent Haar variables. |
| dependency | [C1519](Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | One-coordinate class, closure under monotone limits and averages. |
| dependency | [C1521](Yin_C_A1521_v1.md#decision-reviewed-directional-sections) | Equal-rank comparison (2) for independent tensor factors and commuting bounded tuples. |
| dependency | [C1523](Yin_C_A1523_v1.md#decision-reviewed-alternating-products) | Product estimate at common rank in the proof of (2). |
| dependency | [C1524](Yin_C_A1524_v1.md#decision-reviewed-polynomial-means) | Potential formulas (5)–(6) and successive limits (8)–(10) used before integration against the target probabilities. |
| dependency | [C1525](Yin_C_A1525_v1.md#decision-reviewed-polynomial-tests) | Full logarithm slices and the arithmetic directional hypotheses for each fixed test tuple over a group satisfying the sign, followed by removal of the corner. |

### Decision reviewed-scalar-transfer

| Field | Value |
| --- | --- |
| date | 2026-12-30T21:05 |
| status | proved |
| reason | I accept the proof after checking R2589. The upper limit of the orbit potentials misses only one possible zero per point. The induction needs no bounds uniform over the chosen tests. Truncation pays only for the discarded positive logarithmic moment and the rank factor is preserved. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full scalar tests (1), ranks, omitted-logarithm estimates (2)–(4) for all sizes and degrees, necessity on atomless laws and optimality. |
| argument | [Argument](#argument) | Bounded orbit approximation, passage to potentials with point exceptions, direction induction, alternating products and truncation of the marginal tails. |
| dependency | [OS23](../audits/literature/OS23/readme.md#yin) | Theorem 1.5 of arXiv v2 on the indicated Hölder measures, including the integer polynomial conclusion of its construction. Theorem 1.2 identifies the general approximation result, and Theorem 1.8 gives the comparison for scalar tests. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Generic rank for product measures and upper rank for commuting substitutions. |
| dependency | [C1515](Yin_C_A1515_v1.md#decision-reviewed-square-test) | Permanence of the integral sign under adjoining central independent Haar variables. |
| dependency | [C1519](Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | One-coordinate class, closure under monotone limits and averages. |
| dependency | [C1521](Yin_C_A1521_v1.md#decision-reviewed-directional-sections) | Equal-rank comparison (2) for independent tensor factors and commuting bounded tuples. |
| dependency | [C1523](Yin_C_A1523_v1.md#decision-reviewed-alternating-products) | Product estimate at common rank in the proof of (2). |
| dependency | [C1524](Yin_C_A1524_v1.md#decision-reviewed-polynomial-means) | Potential formulas (5)–(6) and successive limits (8)–(10) used before integration against the target probabilities. |
| dependency | [C1525](Yin_C_A1525_v1.md#decision-reviewed-polynomial-tests) | Full logarithm slices and the arithmetic directional hypotheses for each fixed test tuple over a group satisfying the sign, followed by removal of the corner. |
| review | [R2589](../audits/reviews/Yin_R_A2589_v1.md#finding) | Independent full review of the normal and Brown substitutions, necessity, the test family, the approximation input and the per-degree costs. |
