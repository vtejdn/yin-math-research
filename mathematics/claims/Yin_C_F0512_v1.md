---
author: Yin
---

# A finite word test for almost-sure convergence of a signed pencil

<a id="statement"></a>
## Rank-one coefficients with negative transpose sign

Use [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off), (D-trunc) and any coupling across sizes.
Consider
\[
      M(z)=I-\sum_{j=1}^g B_j(z)\otimes W_j
\]
with \(q\)-square matrices rational in \(z\).
Write \(B_v=B_{v_1}\cdots B_{v_a}\) for a word, \(B_\varnothing=I\), \(v^R\) for reversal, and \(\sigma_v=\prod_i\sigma_{v_i}\) for fixed signs \(\sigma_j\).
Choose a subset \(J\) of the letters with \(\operatorname{rank} B_j=1\) over the field and \(\sigma_j=-1\) for each \(j\in J\).
Use the following tests on ordinary, unnormalized traces.

1. For every \(j\in J\) and \(|v|\le 2q-1\),
\[
            \operatorname{Tr}(B_j B_v)
                      =-\sigma_v\operatorname{Tr}(B_j B_{v^R}).        \tag{1}
\]
2. For words of length at most \(2q^2\) using no letter of \(J\), \(\operatorname{Tr}(B_v)\) is independent of \(z\).

Almost surely along the sizes with \(M\) invertible over \(\mathbb C(z)\) and with some diagonal unitary \(U\) satisfying
\[
                (U W_j U^{-1})^{\mathsf T}=\sigma_j U W_j U^{-1}
                   \quad \text{for all active letters},                \tag{2}
\]
there are real scalars \(a_n\), independent of level, such that
\[
          \frac1n\log|\det M(z)|-a_n\longrightarrow
            q\,l\left(I-\sum_j B_j(z)\otimes s_j\right)                \tag{3}
\]
in every finite local planar \(L^v\), \(1\le v<\infty\).
Here \(l\) uses the normalized channel trace and the free standard semicircular tuple \(s\).
The unitary may depend on the sample.
There is no assertion of nonvanishing over the field.

In particular take the numerator \(L_z\) of [an affine realization with injective free denominator](Yin_C_F0510_v1.md#statement).
If the drift \(L_z(0)\) is generically invertible, apply the tests to \(M=L_z(0)^{-1}L_z\).
Then on the indicated sizes the projective probabilities converge almost surely to the corresponding Brown measure, with ordinary weak convergence on the plane on exact sizes.
This supplies a coefficient test for [the almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="extension"></a>
## Why the lists of words suffice

Write \(B_j=c a\) over the field for a marked letter \(j\), with \(c\) a column and \(a\) a row.
Then the left side minus the right side of (1) is
\[
      [a,\ c^{\mathsf T}]
                      \left(\prod_{\ell\text{ in }v}
                             (B_\ell\oplus\sigma_\ell B_\ell^{\mathsf T})\right)
                         \binom{c}{a^{\mathsf T}}.
\]
Indeed the second product transposes the reversed word.
Starting with that nonzero column, the spans generated through successive word lengths grow until stable, since adding one letter on the left then leaves the span invariant.
So length \(2q-1\) suffices, and (1) holds at every length.
For the second test take a regular numerical evaluation of the unmarked tuple and use its direct sum with the unmarked tuple over the field.
The spans of the word matrices are in a block diagonal space of dimension \(2q^2\).
They start at dimension one and are again invariant after stabilization.
Testing the trace difference on the list thus proves constancy for all unmarked words.

Use a [composition flag over a finite extension](Yin_C_F0423_v1.md#flag).
The diagonal tuples specialize to irreducible ones on every sheet off a fixed finite set.
Each associated monic block is strictly expanding, since the drift already contains the input subspace in the image span and equality would mean invariance.
For a marked \(j\), at most one diagonal block can have a nonzero coefficient there.
Indeed in a block upper triangular matrix the sum of the diagonal ranks does not exceed the full rank, by using row and column lists of maximal minors in each diagonal block together.
The coefficient in such a block has rank one.

<a id="form"></a>
## Constructing the alternating form from the marked traces

Consider any block with a nonzero marked coefficient and denote its tuple by \(T_i\).
Factor \(T_j=c a\) in this block, using new vectors in the extension.
For every word \(v\), \(\operatorname{Tr}(B_j B_v)=a T_v c\) since every other diagonal contribution vanishes.
Irreducibility gives
\[
        \operatorname{span}\{T_v c\}=\text{the full column space},
              \qquad\bigcap_v\ker(a T_v)=0 .
\]
Indeed the span and the intersection are invariant and the empty word suffices for their respective nontriviality and properness.
These facts hold over the field by the flag construction or by one regular specialization with full ranks.

On spanning columns define a bilinear form with matrix \(K\) by
\[
                (T_u c)^{\mathsf T}K(T_v c)
                                =\sigma_u a T_{u^R}T_v c .             \tag{4}
\]
It respects every relation in the second input.
Equation (1) for \(u^R v\) makes the right side change sign on interchanging \(u,v\), hence gives consistency also in the first.
The common kernel test makes the form nonsingular.
It satisfies
\[
       K^{\mathsf T}=-K,\qquad T_i^{\mathsf T}K=\sigma_i K T_i
\]
by prepending the letter \(i\) to the first word in (4).
Thus the block meets the [exact skew conditions](Yin_C_F0511_v1.md#statement) for drift \(I\) and noise coefficients \(-T_i\), using (2).
Its least active rank is one.
It gives (3) in that block with an offset independent of level and sheet.

<a id="constant"></a>
## The remaining diagonal blocks

For any block with all marked coefficients zero, restriction to the unmarked tuple preserves its irreducibility.
At every regular evaluation it is a simple factor of the entire unmarked tuple, by refining the restricted flag on the other diagonal blocks.
The full unmarked tuple has the same word traces as one fixed numerical evaluation.
By [the finite tuple trace argument](Yin_C_F0394_v2.md#rank) the list of simple classes is thus constant.
Indeed on one representative per distinct simple class from two lists, linear combinations of words attain arbitrary matrices simultaneously.
Testing a matrix unit of trace one in a single class therefore recovers its multiplicity.

Every unmarked block trace for a given word now takes only finitely many values, hence is constant over the field by [the zero test for algebraic functions](Yin_C_F0423_v1.md#curve), applied to the product of differences from that list.
Thus at every regular evaluation the block is similar to a fixed tuple by the same trace argument.
Both its finite determinant and its free log are independent of the level.
For the free assertion, and to sum the blocks, apply [fixed-law determinant limits](Yin_C_F0385_v17.md#statement) at each fixed regular level to auxiliary GUE evaluations.
All monic pencils have no shrunk subspace, and the planar Gaussian upper laws preclude any obstruction.
The exact determinant equalities under similarity and for upper triangular matrices therefore pass to free log determinants with the channel weights.
The blocks are invertible over the extension on all the sizes under consideration, by factorization.
Adding their conclusions proves (3).

For the last assertion, restoring the drift multiplies the finite determinant by \(\det(L_z(0))^n\).
The same additive log term per site occurs on the free side, by the same Gaussian comparison at invertible drift.
The [affine block identity](Yin_C_F0510_v1.md#comparison) now gives convergence of the difference of potentials up to a scalar, so the [centered kernel argument](Yin_C_F0510_v1.md#centering) proves the claimed limits.

## Current assessment

[Selected decision](#decision-words-reviewed)

## Assessment history

### Decision words-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:31 |
| status | open |
| reason | Traces through one rank-one coefficient determine an alternating form on its simple factor. The remaining factors are fixed by the unmarked traces. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Word tests](#statement) | Two finite tests, the signed arrays, determinant comparison and projective application. |
| argument | [Length bounds and rank](#extension) | Proof beginning with stabilization and the unique possible diagonal occurrence. |
| support | [Alternating form](#form) | Nondegeneracy and exact skew comparison for each marked block. |
| support | [Remaining blocks](#constant) | Constant classes, full log identity and Brown limit. |
| support | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array hypotheses. |
| dependency | [An affine realization with injective free denominator](Yin_C_F0510_v1.md#statement) | Affine notation and domain. |
| support | [The almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Almost-sure question. |
| dependency | [Composition flag over a finite extension](Yin_C_F0423_v1.md#flag) | Algebraic flag with irreducible specializations. |
| dependency | [Exact skew conditions](Yin_C_F0511_v1.md#statement) | Skew pairing with a rank-one active coefficient. |
| dependency | [The finite tuple trace argument](Yin_C_F0394_v2.md#rank) | Multiplicities of simple classes from all word traces. |
| dependency | [The zero test for algebraic functions](Yin_C_F0423_v1.md#curve) | Finite zeros of a nonzero element of the extension. |
| dependency | [Fixed-law determinant limits](Yin_C_F0385_v17.md#statement) | Free determinant identities by fixed-level Gaussian evaluation. |
| dependency | [Affine block identity](Yin_C_F0510_v1.md#comparison) | Restoring the affine numerator. |
| dependency | [Centered kernel argument](Yin_C_F0510_v1.md#centering) | Passage from potentials modulo constants to weak convergence. |

### Decision words-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:41 |
| status | proved |
| reason | The two stabilization tests give an alternating form on every marked simple block and constant classes elsewhere. Independent review checked the sign and simultaneous gauge conventions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Word tests](#statement) | Two finite tests, the signed arrays, determinant comparison and projective application. |
| argument | [Length bounds and rank](#extension) | Proof beginning with stabilization and the unique possible diagonal occurrence. |
| support | [Alternating form](#form) | Nondegeneracy and exact skew comparison for each marked block. |
| support | [Remaining blocks](#constant) | Constant classes, full log identity and Brown limit. |
| support | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array hypotheses. |
| dependency | [An affine realization with injective free denominator](Yin_C_F0510_v1.md#statement) | Affine notation and domain. |
| support | [The almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Almost-sure question. |
| dependency | [Composition flag over a finite extension](Yin_C_F0423_v1.md#flag) | Algebraic flag with irreducible specializations. |
| dependency | [Exact skew conditions](Yin_C_F0511_v1.md#statement) | Skew pairing with a rank-one active coefficient. |
| dependency | [The finite tuple trace argument](Yin_C_F0394_v2.md#rank) | Multiplicities of simple classes from all word traces. |
| dependency | [The zero test for algebraic functions](Yin_C_F0423_v1.md#curve) | Finite zeros of a nonzero element of the extension. |
| dependency | [Fixed-law determinant limits](Yin_C_F0385_v17.md#statement) | Free determinant identities by fixed-level Gaussian evaluation. |
| dependency | [Affine block identity](Yin_C_F0510_v1.md#comparison) | Restoring the affine numerator. |
| dependency | [Centered kernel argument](Yin_C_F0510_v1.md#centering) | Passage from potentials modulo constants to weak convergence. |
| review | [Independent review](../audits/reviews/Yin_R_F0516_v1.md#finding) | All length bounds, active blocks and projective conclusions. |
