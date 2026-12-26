---
author: Yin
---

# One sparse conditional direction in the separated case

<a id="statement"></a>
## No condition on the action of the marked coefficients

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take [the full affine flag and independent Hermitian arrays](Yin_C_F0628_v1.md#statement) with (L-off), (D-trunc), arbitrary couplings over sizes and injective \(Q(s)\).
Set
\[
           M_z=\begin{pmatrix}D_{\rm out}-z&C\\ B&Q\end{pmatrix},
                      \qquad R=D_{\rm out}-C Q^\dagger B .
\]
Use [the pairwise separation condition](Yin_C_F0647_v1.md#statement) on the nonconstant strict types of the numerator, including equal pairs.
Allow any fixed multiplicities, constant factors, triangular extensions and fixed coefficients of the denominator.
There is no further phase or rank condition on the constant layers.

For each nonconstant type choose one active marked letter.
At all but \(o(n^2)\) strict upper positions of that letter assume its normalized entry law dominates one component of mass at least \(a_n/n\), with \(a_n\to\infty\).
In this component assume
\[
      c+\omega_{il}T,\qquad |\omega_{il}|=1,\quad T\in\mathbb R,\qquad
           \sup_t\Pr\{|T-t|\le e^{-b_n}\mid c\}\le q_n              \tag{1}
\]
as in [the conditional direction criterion](Yin_C_F0668_v1.md#statement), with \(b_n\to\infty,\ b_n=o(n)\).
The directions are deterministic and may vary arbitrarily with the marked position, letter and size.
The offsets may be random.
There is neither an angle assumption nor a second component requirement.
Use a deterministic set of tested positions at each size.

If \(\sum_n q_n<\infty\), then almost surely
\[
               \mu_{R(W)}\Longrightarrow
                   \mu^{\rm Br}_{D_{\rm out}(s)-C(s)Q(s)^{-1}B(s)} .   \tag{2}
\]
For \(q_n\to0\), (2) holds in probability.
These statements include the mean weak convergence and the centered potential conclusions of the conditional direction criterion.
Use the same normalizations by algebraic multiplicity and normalized free trace, and the affiliated inverse.
In particular any deterministic subsequence obeying these assumptions is allowed.
Although the required positions fill the strict upper triangle up to \(o(n^2)\), the component mass at each of them may be \(a_n/n\) with arbitrarily slow divergence of \(a_n\).

<a id="argument"></a>
<a id="sampling"></a>
## Reaching all but a small fixed fraction of entries

Use exactly [the three-group initial inverse and polynomial tests](Yin_C_F0668_v1.md#transfer) in the unrestricted common bases, marking the chosen letter in the final basis change of [the designated pairing (13)](Yin_C_F0628_v1.md#units) for each type.
Denote by \(A\) the physical coefficient of the selected letter.
At one regular level fix a monomial coefficient in the shared probe variables of a polynomial derivative.
Use its representation
\[
              U_{il}=\sum_\nu a_\nu y_\nu(i)^{\mathsf T}A x_\nu(l)
\]
there with bounded list length, involving right and transpose solutions for coordinate sources.
All coefficients \(a_\nu\) may depend on the whole sample and the level.
For ordered pairs write \(p_{il}=\bar\omega_{il}/\omega_{il}\) for \(i<l\) and \(p_{li}=1/p_{il}\).
Use arbitrary unit phases on missing entries.
There are at most \(n\) deterministic phase lists in \(l\) for one marked letter.

On each compact regular region we can require that, for every fixed \(\eta>0\), off area tending to zero in the specified mode, the scalar inequality
\[
             |U_{il}+p_{il}U_{li}|
                          \le e^{b_n}n^C\|p\|_X                       \tag{3}
\]
holds on all but at most \(\eta n^2\) ordered pairs of ordinary nonreserved sites for each monomial coefficient.
The polynomial itself is denoted by \(p\), with initial matrix \(X\) and its original shared-probe norm.
The exceptional pairs may depend on the coefficient.
Indeed the [sparse sampling proof](Yin_C_F0668_v1.md#sample) applies to any fixed positive lower fraction in place of \(1/4\).
For a fraction \(\eta'>0\) take the constant block length so that \((1-\eta')^{L_0}\le1/(2M)\) in [the separated word estimate](Yin_C_F0629_v1.md#sample).
The number of variables is still \(O(n)\) and the degrees are bounded by four.
Choose the fixed sample mass constant \(a_*(\eta')\) accordingly and use just \(a_*(\eta')/n\) of each component, allowed eventually by divergence of \(a_n\).
The [conditional bound and integration](Yin_C_F0668_v1.md#conditional) cost \(O_{\eta'}(q_n)\) in expected area for the test of a positive fraction of sampled failures.
Before the sampling implication pad by zero at omitted or reserved sites, as there.
After the implication take \(\eta'<\eta/4\) and discard the \(o(n^2)\) positions without components.
Reversing the ordered pair multiplies the observed combination by a unit scalar.
This proves (3), enlarging the fixed polynomial factor for the coefficient and sampling losses.
The argument uses no quantitative lower bound on \(\eta\) across different regions.

<a id="transfer"></a>
## Using the actual solutions on the second site

Write \(H\) for the unbordered physical pencil.
Take \(A,B\) in [the joint observation (2)](Yin_C_F0670_v1.md#statement) there to be \(H,H^{\mathsf T}\), respectively, with the coefficient called \(A\) in the present proof being \(H_*\).
On the first side stack all the right columns \(x_\nu\), and on the second side all the transpose columns \(y_\nu\).
By the unbordered equations with the coordinate sources their ordinary forces are supported on bounded numbers of sites in \(O_1\) modulo the indicated omitted columns in each orientation.
The nonconstant diagonal types of \(H\) are just those of \(M_z\), as both other groups have constant tuples.
The separation required in that result for the chosen type \(a\) is precisely the one here, and all its phase lists are permitted.
Use the compact exhaustion for the corresponding positive fraction \(\beta\).

At each fixed first site \(i\) use the row on the first stack with components \(a_\nu y_\nu(i)^{\mathsf T}A\), and on the second the row with components \(a_\nu x_\nu(i)^{\mathsf T}A^{\mathsf T}\).
The observation in \(l\) is exactly the left expression in (3) before taking absolute values.
For \(\eta<\beta/10\) and large \(n\), at least \(n/2\) ordinary nonreserved first sites have fewer than \(\beta n\) exceptions in the second sites.
Thus (3) and that joint observation imply at these first sites, for all \(l\in O\) and all the needed stable input multipliers \(T\) in the selected ideal of type \(a\),
\[
             \left|\sum_\nu a_\nu y_\nu(i)^{\mathsf T} A T x_\nu(l)\right|
                         \le e^{b_n+C'(\log n)^3}\|p\|_X .             \tag{4}
\]
Indeed if the left expression for any one basis element and site were above the right side with \(C'\) sufficiently large, at least \(\beta n\) second sites would violate (3).
Use bounded linear combinations over the fixed basis for the finite list of multipliers.
This shows why it is important to use the scale of the actual columns in the joint estimate.
The magnitudes of the given sparse coordinate sources alone would not give (4).

Fix \(l\) and apply [the stable scalar estimate](Yin_C_F0668_v1.md#scalar) in the transpose orientation to the \(n/2\) sites in (4), with rows \(a_\nu(A T x_\nu(l))^{\mathsf T}\).
It gives the same bound after a fixed increase of \(C'\), for all ordinary first sites and with \(L A T\) in place of \(A T\) for any required stable output multiplier \(L\).
The selected common matrix units on the right and left of the designated pairing meet these hypotheses.
The scalar in that identity has bounded reciprocal on the regular region.
Consequently (4) with another fixed increase applies to every coordinate coefficient of the derivative in any single-type common coordinate insertion.
The implication holds also at \(\|p\|_X=0\).

Expanding in the polynomially many monomials and physical coordinates gives the [relative conclusion (7)](Yin_C_F0668_v1.md#conditional) with exponent \(b_n+O((\log n)^3)=o(n)\).
Use the same [fixed-rank argument](Yin_C_F0668_v1.md#conclusion) on the original samples, with unrestricted common perturbations on each type.
All the claimed modes follow, using a countable compact exhaustion and a further almost sure subsequence in the probability case.
For the empty list the original common comparison suffices.

## Current assessment

[Selected decision](#decision-direction-reviewed)

## Assessment history

### Decision direction-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T21:41 |
| status | open |
| reason | The measured monomials use a single direction at each tested position. The transfer from the actual columns and its almost sure use await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A single direction](#statement) | All fixed multiplicities, the two convergence modes and the one-component condition on almost all positions of the selected letters. |
| argument | [Sampling](#argument) | Whole proof for deterministic line data with no angle restrictions. |
| support | [The actual columns](#transfer) | Two-site propagation using the joint observation before the individual one. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation in Axis B. |
| dependency | [the full affine flag and independent Hermitian arrays](Yin_C_F0628_v1.md#statement) | Realization, free hypothesis and joint determinant conventions. |
| dependency | [the pairwise separation condition](Yin_C_F0647_v1.md#statement) | Separation only on nonconstant strict factors. |
| dependency | [the conditional direction criterion](Yin_C_F0668_v1.md#statement) | Conditional real components and the weak and centered convergence statements. |
| dependency | [the three-group initial inverse and polynomial tests](Yin_C_F0668_v1.md#transfer) | Coordinate decomposition of a derivative for the unprojected three-group inverse. |
| dependency | [the designated pairing (13)](Yin_C_F0628_v1.md#units) | Products of stable units giving the common insertion. |
| dependency | [sparse sampling proof](Yin_C_F0668_v1.md#sample) | Sparse sampling in a fixed population of tests. |
| dependency | [the separated word estimate](Yin_C_F0629_v1.md#sample) | Choosing a fixed block size for any prescribed population fraction. |
| dependency | [relative conclusion (7)](Yin_C_F0668_v1.md#conditional) | Area losses at each fixed sampling mass and relative bound. |
| dependency | [the joint observation (2)](Yin_C_F0670_v1.md#statement) | Control of stable images at any actual site of the first list in a phase-weighted observation. |
| dependency | [the stable scalar estimate](Yin_C_F0668_v1.md#scalar) | Applying the transposed trace quotient to the selected first sites. |
| dependency | [fixed-rank argument](Yin_C_F0668_v1.md#conclusion) | Two tails, derivative criterion and ordinary potential comparison. |

### Decision direction-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T21:52 |
| status | proved |
| reason | The independent review confirms simultaneous sampling, recovery in the selected input ideal and the transposed scalar propagation, with the indicated modes of convergence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A single direction](#statement) | All fixed multiplicities, the two convergence modes and the one-component condition on almost all positions of the selected letters. |
| argument | [Sampling](#argument) | Whole proof for deterministic line data with no angle restrictions. |
| support | [The actual columns](#transfer) | Two-site propagation using the joint observation before the individual one. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation in Axis B. |
| dependency | [the full affine flag and independent Hermitian arrays](Yin_C_F0628_v1.md#statement) | Realization, free hypothesis and joint determinant conventions. |
| dependency | [the pairwise separation condition](Yin_C_F0647_v1.md#statement) | Separation only on nonconstant strict factors. |
| dependency | [the conditional direction criterion](Yin_C_F0668_v1.md#statement) | Conditional real components and the weak and centered convergence statements. |
| dependency | [the three-group initial inverse and polynomial tests](Yin_C_F0668_v1.md#transfer) | Coordinate decomposition of a derivative for the unprojected three-group inverse. |
| dependency | [the designated pairing (13)](Yin_C_F0628_v1.md#units) | Products of stable units giving the common insertion. |
| dependency | [sparse sampling proof](Yin_C_F0668_v1.md#sample) | Sparse sampling in a fixed population of tests. |
| dependency | [the separated word estimate](Yin_C_F0629_v1.md#sample) | Choosing a fixed block size for any prescribed population fraction. |
| dependency | [relative conclusion (7)](Yin_C_F0668_v1.md#conditional) | Area losses at each fixed sampling mass and relative bound. |
| dependency | [the joint observation (2)](Yin_C_F0670_v1.md#statement) | Control of stable images at any actual site of the first list in a phase-weighted observation. |
| dependency | [the stable scalar estimate](Yin_C_F0668_v1.md#scalar) | Applying the transposed trace quotient to the selected first sites. |
| dependency | [fixed-rank argument](Yin_C_F0668_v1.md#conclusion) | Two tails, derivative criterion and ordinary potential comparison. |
| review | [Independent review](../audits/reviews/Yin_R_F0677_v1.md#finding) | Independent review of the single conditional direction for separated nonconstant types. |
