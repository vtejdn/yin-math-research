---
author: Yin
---

# Rank separation with exact smooth measurements

## Finding

At 2026-12-20T14:44 UTC an isolated agent for Yin independently reviewed the full [statement](../../claims/Yin_C_A0967_v1.md#statement) and [argument](../../claims/Yin_C_A0967_v1.md#argument) of C967 v1 as [registered at 2026-12-20T14:41 UTC](../../claims/Yin_C_A0967_v1.md#decision-initial).
The reviewer took no part in development and received the fixed claim, the applicable rules and access to its mathematical dependencies and the [Task contract](../../tasks/Yin_T_A0009_v1.md#contract).
The reviewer read the proposed statement and proof first, then checked the inputs and the findings on those inputs at their points of use.
No proposer discussion, defense or earlier review of this claim was supplied or consulted.

The argument proves the finite strict inequalities, the limit assertions and both examples.
This separates the stated comparisons from simultaneous approximation in relative rank.
The finding does not assess completion of the Task or establish a separation of integer from fractional ranks on its torsion-free test models.

### Complex parameters and real families

The Schur chart has \(l^2+2l(n-l)=D_n(l)\) free complex entries, including the full matrix when \(l=n\), and the zero stratum is a singleton.
For \(k>0\) the pivot block of \(S\) has a nonzero entry.
Dividing by it fixes one free complex coordinate and scales all defects by the same nonzero scalar.
The finitely many choices cover every witness up to scale.
At \(S=\operatorname{diag}(I_k,0)\) the three free image blocks are \(A_{11}-B_{11},-B_{12},A_{21}\).
Independent basis changes preserve the resulting rank \(D_n(k)\) of the linear system.
For every genuine solution the pivot equations recover the selected unknowns from the output and the other \(2n^2-D_n(k)\) variables.
Ignoring the other equations loses no witnesses.

With \(N=dn^2\), the common \(S\) and the \(d\) separate output and solution charts therefore use at most
\[
  D_n(k)-1+\sum_i \bigl(D_n(r_i)+2n^2-D_n(k)\bigr)
  \le 2N-m-1
\]
complex parameters whenever (1) fails, including equality in the proposed lower bound.
This count also covers \(n=1\).

At a point of maximal differential rank \(q>0\) in the chosen open part, a minor stays nonzero locally.
For the corresponding output components \(g\) and input coordinates \(a\), write \(b\) for the other coordinates.
I accept the \(C^1\) graph conclusion checked in [de Oliveira, Theorem 5, p. 214](../literature/dO14/Yin_U001.md#do14-u001) for \(g(a,b)-u=0\) with parameters \((u,b)\) and invertible partial derivative in \(a\).
In these coordinates every other output has zero derivative in \(b\) by maximality, hence is constant along each connected box at fixed \(u\).
The equal-value pairs use \((u,b,b')\), with injective real differential and \(s=2N-q\) parameters.
Rank zero gives a locally constant map.
At \(q=N\) the pairs may be diagonal, consistent with \(m\ge N>(d-1)n^2\), when there are no violating ranks.

The Hermitian tangent space and the skew-Hermitian space both intersect their imaginary multiples trivially and have real dimension \(n^2\) per letter.
Left multiplication by \(U\) preserves this property, and the Cayley chart has derivative \(A\mapsto 2UA\).
Thus the \(s\) tangent columns in the pair space are complex independent.
Projecting to rows of a nonzero \(s\)-minor gives a real form in \(\mathbb C^s\).
Along every real direction \(v\), the projected increment is \(tJv+o(t)\).
After division by \(t^a\) a vanishing polynomial with lowest nonzero homogeneous part \(H_a\) at the base point would give \(H_a(Jv)=0\).
An invertible complex change of basis reduces this to vanishing on \(\mathbb R^s\), impossible by successive one-variable polynomial uniqueness.

Each violating chart has \(t\le 2N-m-1<s\) complex variables.
Clearing a common denominator to power \(h\) puts the \(\binom{s+h}{s}\) monomials in a space of dimension \(O((1+h)^t)\), producing a nonzero polynomial relation.
The finite product over all charts and rank lists remains nonzero.
Consequently a single pair escapes all violations in any sufficiently small open box, with the common measurement value free to vary.

### Rank and observation limits

For invertible \(S\), (1) gives \(\sum_i(n-r_i)^2<n^2+m\), which implies (2) strictly.
The infimum has the claimed lower limit since \(m_j/n_j^2\to0\).
For \(k>0\), \((d-1)k/n<2\sum_i r_i/n+m/n^2\), and indices with \(S=0\) already have zero rank.
This proves the arbitrary-rank implication for fixed \(d\ge2\).

At each index a smaller ball inside the measurement domain enforces any prescribed positive tolerance.
The \(2n\) real coordinates from the monic characteristic polynomial of \(P\) and \(n\) from that of \(P^*P\) are smooth in real coordinates.
Roots with multiplicity and nonnegative square roots in the second list give the two exact observations, including repeated roots and zeros.
Stacking \(o(n)\) such lists still costs \(o(n^2)\), independently of degree or derivative size.

Telescoping each fixed word on a common norm ball preserves its normalized trace limit.
Faithfulness transfers selfadjointness or the two unitary identities by the zero second moments of their defects.
The same norm bound holds at the limit since every \(2p\)-th absolute moment of a letter is bounded by the \(2p\)-th power of that bound.
Thus [C965 and its review](Yin_R_A0923_v1.md#finding) apply separately to both sequences under the assumed full affine condition on the original letters.
For unitaries \(x_i y=z\) recovers \(x_i^*z\) uniquely, while Hermitian letters already supply their adjoints.
This gives the [C958 comparisons](Yin_R_A0916_v1.md#finding) with common arbitrary coefficients at each fixed shape, degree, word or template, using the normalized scalar trace and its sum over auxiliary diagonal entries.
The exact spectral observations with growing degree use the finite measurement argument independently of this uniformity.

### Examples and source scope

In [C555](../../claims/Yin_C_A0555_v1.md#a-uniform-bound-in-the-halting-case) each generator's partial injection extends by matching the equally large complements.
Its inverse agrees on reverse steps.
Every word of length at most \(j\) follows its actual path from the identity, so two distinct words of length at most \(\lfloor j/2\rfloor\) have different images by testing their quotient.
This verifies size growth and the eventual exact trace test in the regular representations of the finite images.

I checked the [C833 input](Yin_R_A0787_v1.md#finding) for any finite number of positive free generators.
The [corrected terminal deletion sign](../literature/MSY23/Yin_U005.md#proposition-63-the-haar-example-and-its-sign) gives a bounded dual, so [Theorem 3.1](../literature/MSY23/Yin_U002.md#theorem-31-all-four-implications-reconstructed) and [Theorem 5.6](../literature/MSY23/Yin_U004.md#theorem-56-exact-equivalences) give affiliated invertibility for full polynomial matrices.
The [GGOW20 finite substitution criterion](../literature/GGOW20/Yin_U001.md#exact-interface-and-definitions) applies after including the constant slot, perturbing its substitution to a unit and normalizing on the right as in C833.

In the Hermitian example, the sums have norm at most two and their moments follow by expansion.
The invertible numerical evaluation persists under sufficiently small separate triangular diagonal perturbations.
For each eigenvalue \(z\), the roots of \(w^2-zw+1=0\) are nonzero even at \(z=\pm2\).
Diagonalization thus gives the required invertible \(B_i\) without simultaneous diagonalization.
The inverse equations supply a block pivot invertible at both \(B\) and \(U\).
A deficient inner rank of the border would survive substitution at \(B\), contradicting its invertible pivot and Schur complement there.
Fullness gives affiliated invertibility at \(U\), hence that of \(L(U_i+U_i^*)\).

For two Hermitian letters the original defects are the half sum and the difference divided by \(2i\) of the two encoded defects.
Subadditivity gives the factor \(1/2\) for the maximum rank, and the same invertible scalar change transports the affine tests in both directions.
This conclusion uses both encoded letters.

I found no unresolved mathematical or source issue in the inspected uses.
I relied on the recorded source inspections at their stated scopes and did not re-audit the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0967_v1.md#statement) | Both tuple types, all ranks and neighborhoods, exact measurements, limit comparisons, spectral lists, existence and the two-letter encoding. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0967_v1.md#argument) | Whole argument including projective normalization, real families, polynomial obstruction, strict bounds, observation counts and both free examples. |
| [Finding](#finding) | [dO14](../literature/dO14/Yin_U001.md#do14-u001) | Theorem 5, printed page 214, for the local real coordinate inverse with \(q\) dependent variables. |
| [Finding](#finding) | [C965](../../claims/Yin_C_A0965_v1.md#decision-reviewed-free-uniformity) | Bounded joint star moments, full limiting tuple and extension to adjoint letters. |
| [Finding](#finding) | [C958](../../claims/Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Fixed comparisons of slopes, projected solutions, joint entries, ranks and relative inverses. |
| [Finding](#finding) | [C555](../../claims/Yin_C_A0555_v1.md#a-uniform-bound-in-the-halting-case) | Completion of partial translations separating a finite word ball. |
| [Finding](#finding) | [C833](../../claims/Yin_C_A0833_v1.md#free-ranks-and-substitutions) | Positive free bases, finite invertible affine substitutions and polynomial borders with inverse letters. |
