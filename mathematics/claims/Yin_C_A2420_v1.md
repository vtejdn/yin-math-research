---
author: Yin
---

# Extreme points in the relative interior of every finite observation

In the comparison of scalar ranks and tracial observations in [A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) the number of free letters matters even for finite lists of matrices.
On 29 December 2026 UTC I tested [S116](../strategies/Yin_S_A0116.md#route) by asking whether a point can be extreme globally while avoiding **every** proper supporting hyperplane given by finitely many observations.
There is an exact cardinality criterion.
In the tracial version we can have a faithful factor representation of the full group \(C^*\)-algebra at the same time.

## Statement

### Finite observations of ranks and traces

For an algebraic space take \(R=k\langle I,S^{-1}\rangle\) with the conventions of [C2417](Yin_C_A2417_v1.md#detecting-invertibility).
Here \(k\) is a field, \(2\le |I|\) and \(S\subseteq I\) prescribes the free letters to invert.
Use the space \(P(R)\) of normalized Sylvester matrix ranks with the matrix values as coordinates.

For a tracial space use instead \(S=I\), a subfield \(k\subseteq\mathbb C\), and all tracial states of the full \(C^*(F_I)\).
Use the following real coordinates simultaneously.

* Take the real and imaginary parts of all word moments, including inverse words.
* Take the matrix ranks over \(kF_I\) in the tracial representation, using the sum of the traces of the diagonal entries of the range projection.
  We specify no conjugation requirement on \(k\).

Use pointwise convergence of the indicated coordinates.
Both spaces are convex in their coordinates.
The tracial space with these coordinates need not be taken compact.
For a finite list \(L\) of coordinates denote the projection by \(p_L\) and its range by \(C_L\).
Take the ordinary relative interior in the affine hull of the range.

In **either** space, there exists an extreme point \(x\) with
\[
                       p_L(x)\in\operatorname{ri}(C_L)
                      \qquad\text{for every finite }L
 \tag{1}
\]
if and only if \(I\) is infinite and \(k\) is countable.
Whenever such points exist they are dense.
For tracial observations they can be taken simultaneously with all the following properties.

* The state is faithful on the full \(C^*(F_I)\) and its generated von Neumann algebra is a \(\mathrm{II}_1\) factor.
* The induced rank is extreme among **all** normalized Sylvester ranks on \(\mathbb C F_I\) and on the group algebras of all subfields of \(\mathbb C\).
  The condition (1) here refers to tracial observations over the designated countable field, not to the full Sylvester rank space.

For the algebraic space (1) forces faithfulness and detection of all noninvertible square matrices at a single point by the finite witnesses of C2417.
For finitely many letters that consequence can hold at an extreme point over a countable field even though (1) cannot.

### Prescribing a tracial component on every finite set of letters

Suppose \(I\) is infinite.
Given any tracial law \(\sigma\) and any subset of letters with infinite complement, there is a tracial law \(\rho\) agreeing with \(\sigma\) on this subset and having the following properties.

1. Its representation generates a \(\mathrm{II}_1\) factor and its ranks are extreme as above for all coefficient subfields.
2. On each finite alphabet \(J\subset I\) the trace is a convex combination containing the restriction of \(\sigma\) with **strictly positive weight**.
   The other term is the restriction of a global tracial law, and the same combination holds on all matrices with complex coefficients over this alphabet.

The weights are allowed to depend on \(J\).
No faithfulness hypothesis is needed here.

## Argument

### The two obstructions

Condition (1) is equivalent to strict positivity at \(x\) of each affine function of finitely many coordinates which is nonnegative everywhere and positive somewhere.
This is the supporting hyperplane criterion in the finite dimensional affine hull.
It also holds for a nonclosed range, since the relative interior of a convex set agrees with that of its closure.
Indeed an interior point of the closure in this hull is enclosed in the interior of a simplex there, which may be perturbed into the set.
In dimension zero the test is automatic.

If \(I\) is finite, take the two distinct scalar representations sending all letters to one, or just one of them to a different scalar where allowed.
When \(k\) has only two elements and all letters are units, use instead an irreducible two-dimensional module obtained by letting one letter act by a root of \(t^2+t+1\) on the quadratic extension and the others by one.
For any noninvertible letter the value zero is permitted.
The weights of the two algebraic modules are affine functions of finitely many coordinates by [C990](Yin_C_A0990_v1.md#a-weight-exposed-by-finitely-many-matrices).
They are both required to be positive.
A positive weight at an extreme rank forces that rank to be the module rank itself, which has zero weight on the other module.
For traces take the two scalar characters with values in \(\{1,-1\}\) obtained by changing the first letter.
For either one, the joint eigenspace projection is obtained by stacking the letter differences, so its trace is one minus a matrix rank.
It commutes with the tuple and belongs to the generated von Neumann algebra, hence is central.
In an extreme trace each such projection is zero or one and they cannot both be one.

For uncountable \(k\), in the algebraic case use the nonnegative functions \(1-x(a-\lambda)\) for one letter \(a\) and each \(0\ne\lambda\in k\).
Each is positive somewhere but only countably many can be positive at a single rank by [C2417](Yin_C_A2417_v1.md#how-many-tests-are-needed).
For tracial observations we do not need the unit circle in \(k\) itself to be uncountable.
Use two letters \(a,b\) and matrices of size one
\[
                        a+b-\lambda,\qquad
                   \lambda\in k,\quad |\lambda|<2.
\]
There are uncountably many such scalars by dividing by positive integers.
Each is a sum of two circle scalars and so gives full nullity at some character.
As in C2417, finite sums of the nullities are at most one by interpolation on \(a+b\) and the dimension formula of [C982](Yin_C_A0982_v1.md#dimensions-of-projected-equations).
Normality of this sum of unitaries is unnecessary.
This proves both obstructions.

### Moving the free letter in a trace

For a tracial state we use its generated von Neumann algebra in the tracial representation, with faithful normal trace.
Rank evaluation respects finite or countable convex sums of tracial states, by taking block diagonal representatives with the given weights.
Indeed in the generated subalgebra the same support projections are obtained by spectral calculus, with the restricted trace.

Given the subset with infinite complement choose distinct \(u_1,u_2,\ldots\) in the complement.
Let \(I_m\) omit just the \(u_j\) with \(j\ge m\).
Use the construction of [C2417](Yin_C_A2417_v1.md#infinite-sets-of-letters) at the level of traces.
Start with \(\rho_0=\sigma\).
For \(m\ge1\) set
\[
      \rho_m|_{I_m}
               =((1-t_m)\rho_{m-1}+t_m\sigma)|_{I_m},
       \quad 0<t_m<1,\quad \sum_m t_m<\infty .
\]
Extend this law by adjoining the remaining letters as free Haar unitaries free from it.
Each finite collection uses the scalar free product of [C839](Yin_C_A0839_v1.md#statement), and the compatible laws give a state on the full algebra by the universal norm.

The word moments converge since all later changes of a fixed word are summably bounded.
They determine a tracial state \(\rho\), by density and the state bound.
More precisely on \(I_m\) the resulting law is
\[
                     b_m\rho_{m-1}+(1-b_m)\sigma,\qquad
                     b_m=\prod_{j\ge m}(1-t_j)<1 ,
 \tag{2}
\]
by restricting the subsequent mixtures.
In particular it agrees with \(\sigma\) on \(I_1\).
This formula also proves pointwise convergence of all the matrix rank values to the ranks of the limit law.
No general continuity of kernel mass under moment convergence is needed.

For a fixed matrix \(X\) with \(q\ge1\) columns, the moving tests of [C988](Yin_C_A0988_v1.md#testing-every-rational-threshold) stack \(h\) rows of distinct positive powers \(u_m^{2^j}\) under \(l\) diagonal repetitions of \(X\).
Once \(X\) is over \(I_m\), their ranks at \(\rho_m\) are
\[
                  \min\{lq,l\operatorname{rk}_{\rho_m}(X)+h\}.
\]
Indeed [C977](Yin_C_A0977_v1.md#greatest-rank-with-the-coefficient-algebra-fixed) gives the greatest extension by free Haar unitaries.
If the coefficient representation has a kernel, that kernel has rank zero in every competing extension, so the competitors factor through the same image on the coefficient algebra.
The two tests themselves use only \(X\) and \(u_m\).
By (2) with index \(m+1\), the error on each moving test in passing to \(\rho\) is bounded by \(lq(1-b_{m+1})\), tending to zero.
Both expressions in the minimum are upper bounds for every rank over the field of the matrix.
In a proper convex decomposition each bound with vanishing gap must still have vanishing gap in both components.
For \(h/l\) above the limiting nullity of \(X\) this gives that upper bound on each component nullity, and below it gives the lower bound.
This forces equality at every \(X\) over **any** of the asserted subfields.

Finally, for each fixed word polynomial \(P\) we have
\[
                   \rho(P^*u_m P u_m^*)\longrightarrow|\rho(P)|^2 .
 \tag{3}
\]
Indeed freeness gives equality with \(\rho_m\) on both sides for all sufficiently large \(m\), and (2) controls the moving word as well.
By trace Hilbert space approximation (3) holds also for central elements in the generated algebra, since conjugation preserves the Hilbert space norm.
For such an element the left side is constant equal to the squared Hilbert space norm.
Thus the center is scalar.
A matrix factor is impossible since the unitaries \(u_m\) converge weakly to zero in trace Hilbert space by freeness at stage \(m\) against each fixed word and the same estimate, while their norms there are one.
Therefore the factor is of type \(\mathrm{II}_1\).
The trace is extreme also by (3) directly.
A tracial component bounded by a multiple of the trace gives a bounded functional in the trace Hilbert norm by Cauchy–Schwarz.
Its representing vector is fixed by all the conjugations.
The same approximation in (3) shows every such vector is scalar, forcing equality of the states.

### Simultaneous interior points

Suppose now \(k\) is countable and \(I\) infinite.
First construct a point \(\sigma\) satisfying (1) without demanding extremality.
For each finite alphabet with the two letter types present in \(I\) in any available finite numbers, its corresponding space of ranks or tracial laws has a countable dense subset in the indicated coordinates.
Indeed it lies in a countable product of real lines.
Use abstract alphabets, with one for each such pair of sizes, including enough letters of every type present to permit substitution.

For each member of each dense subset make a global point by assigning each letter independently and uniformly to the finite alphabet of its own type.
For the tracial case use a single type.
Average each finite observation over the resulting substitutions on its support.
The rank axioms and tracial state identities hold by finite averaging on joint supports.
For the trace, on each finite alphabet we obtain an actual finite mixture, hence the matrix values are its actual ranks.
Now take a convex sum of the resulting global points with strictly positive weights.
There are only countably many.

Any affine test of finitely many observations positive somewhere and nonnegative everywhere is nonnegative also for every point on its alphabet, since assignment of the remaining letters to one extends such points.
It is positive at some member of a chosen dense subset after renaming its letters and extending to a larger finite alphabet if needed.
That particular assignment on the support has strictly positive probability.
Thus the mixture passes the strict test.
This proves (1).

In the tracial case the element \(\sigma\) so obtained is faithful on the full algebra.
On each finite alphabet its law dominates positive multiples of the whole corresponding dense list by the assignment just used.
The list is dense also in word moments, hence detects every positive element detectable by some trace on that full algebra.
Finite dimensional representations separate elements there.
To see this, for a word polynomial and a unit vector in any representation retain the finite dimensional span of the vector and every intermediate vector in evaluating the polynomial.
Each letter acts on the required subspace by a partial isometry, including the reversed steps for its inverse, and this prescription extends to a unitary on the span.
Thus finite dimensional representations norm the polynomials, and hence by approximation the full algebra.
Their normalized traces separate positive elements.
This proves faithfulness of \(\sigma\) on each finite alphabet.

Mix this \(\sigma\) into any proposed point with arbitrarily small positive weight.
It retains every strict test.
For the algebraic case use C2417, part 3, and for the tracial case use (2), keeping a specified finite alphabet fixed to achieve the desired approximation.
Every finite observation retains the strict tests since on its alphabet the final point still has a positive share of the mixture.
In the tracial case this makes the final trace faithful on every finite alphabet.
The full algebra of each finite subset embeds by the retraction sending unused generators to one.
The tracial representation is therefore isometric on their dense union, hence faithful on the full algebra, and its normal trace is faithful on the image.
This proves the density and completes the criterion.

## Current assessment

[Selected decision](#decision-reviewed-local-interiors)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:08 |
| status | open |
| reason | The simultaneous relative interior assertions and construction of tracial components await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Countability criterion, density, extreme traces with extreme ranks over every subfield and local tracial components. |
| argument | [Argument](#argument) | Supporting hyperplanes, two finite obstructions, free Haar extensions, limiting correlations, finite substitutions and norming the full algebra. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Tracial free products with their reduced laws on finite sets of inputs. |
| dependency | [C977](Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Greatest rank at free Haar unitaries over a prescribed complex coefficient representation. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Addition of eigenspace dimensions for distinct scalar shifts. |
| dependency | [C988](Yin_C_A0988_v1.md#decision-reviewed-free-extremes) | The rational threshold tests using positive powers of one new letter. |
| dependency | [C990](Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Continuous finite matrix weights at indecomposables for finitely generated algebras. |
| dependency | [C2417](Yin_C_A2417_v1.md#decision-reviewed-free-detection) | Local convex components at extreme ranks, the moving test proof and the invertibility witnesses. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Supporting hyperplanes in finite dimensions and basic Hilbert space duality. |

### Decision reviewed-local-interiors

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:16 |
| status | proved |
| reason | I accept the proof of the two cardinality criteria, simultaneous extremality and local tracial prescription. The sources identified by R2390 give the finite dimensional separation precedent and the finite alphabet comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Countability criterion, density, extreme traces with extreme ranks over every subfield and local tracial components. |
| argument | [Argument](#argument) | Supporting hyperplanes, two finite obstructions, free Haar extensions, limiting correlations, finite substitutions and norming the full algebra. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Tracial free products with their reduced laws on finite sets of inputs. |
| dependency | [C977](Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Greatest rank at free Haar unitaries over a prescribed complex coefficient representation. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Addition of eigenspace dimensions for distinct scalar shifts. |
| dependency | [C988](Yin_C_A0988_v1.md#decision-reviewed-free-extremes) | The rational threshold tests using positive powers of one new letter. |
| dependency | [C990](Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Continuous finite matrix weights at indecomposables for finitely generated algebras. |
| dependency | [C2417](Yin_C_A2417_v1.md#decision-reviewed-free-detection) | Local convex components at extreme ranks, the moving test proof and the invertibility witnesses. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Supporting hyperplanes in finite dimensions and basic Hilbert space duality. |
| support | [Cho80b](../audits/literature/Cho80b/readme.md#yin) | Choi's Theorem 7 on finite dimensional separation for the full algebra on two free generators. |
| support | [FNT14](../audits/literature/FNT14/readme.md#yin) | Lemma 2.7 in arXiv v2 for the related word ball argument on finite alphabets. |
| review | [R2390](../audits/reviews/Yin_R_A2390_v1.md#finding) | Independent verification of the full statement, both obstructions, density and the simultaneous prescription. I checked and recorded both attributions requested in the finding. |
