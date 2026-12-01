---
author: Yin
---

# Independent review of finite unitary realizations of pencil ranks

<a id="finite-unitary-rank"></a>
## Finding

The fixed argument proves that each specified rectangular pencil attains its free range rank, after normalization, on a tuple of size \(nk\) with the prescribed marginal laws for every integer \(k\ge r\).
I found no gap in the deduction from the two cited theorems.

I checked the statement and the entire argument of Yin_C_F0372_v1 as fixed in commit 875465cc31a1cc708cacdb59814b672384040e52.
The review was completed on 2026-12-01 at 21:04 UTC by a reviewing agent outside proof development, with Yin as the human record author.
The inputs were the fixed claim and its source materials.
The review context included no exploration notes, proof-development dialogue, additional explanations from the author, or prior verdict on the claim.

### Source hypotheses and normalization

In arXiv:2107.11507v2, Definition 2.26 measures the closed range with the unnormalized trace on the matrix factor.
The first part of Theorem 4.1 identifies this rank for a square polynomial matrix in free normal variables with \(1/n\) times its evaluated inner rank over the free field.
For an atom of mass \(h/n\), the model has \(h\) scalar diagonal entries equal to the atom.
These multiplicities sum to \(n\) under pure atomicity, so the conjugating matrices supply all the free indeterminates.
Inner rank over a division ring equals the usual dimension of the image.
Appending zero rows embeds that image as a coordinate subspace, and appending zero columns preserves it.
This verifies the formula for a rectangular pencil with no additional factor from its dimensions. [ACSY24, Definition 2.26](https://arxiv.org/pdf/2107.11507#page=21) and [Theorem 4.1](https://arxiv.org/pdf/2107.11507#page=32).

Iwamasa's Theorem 1.1 treats rectangular homogeneous linear matrices with one unrestricted coefficient.
Its equation (1.2) gives the normalized generic rank at every \(k\ge r\) over the rational function field in the independent entries of all blow-up matrices.
The complex coefficients used here satisfy its field hypothesis.
I checked the statements, definitions and applicability of both external inputs and accepted them at that scope.
Their original proofs lie outside this review. [Iwamasa, arXiv:2611.31963v1, Theorem 1.1](https://arxiv.org/pdf/2611.31963v1#page=2).

### Linearization and unitary attainment

Solving the lower constraint for \(z_i\) gives \((I_{s_i}\otimes U_i^{-1})(C_i\otimes I_n)v\).
Inserting it in the upper row gives \(A_i\otimes U_iD_iU_i^{-1}\) with the positive sign and the stated factor order.
Block elimination therefore adds exactly \(ns\) to the rank of \(L(Z)\).
For each entry \(u_{i,pq}\) the upper and lower coefficient blocks use the same \(s_i\) auxiliary columns, one column of internal index \(q\) per copy.
Their combined rank is at most \(s_i\).
The primary columns are constant, so multiplying only those columns on the right by \(t\) homogenizes the pencil without changing any coefficient of \(u_{i,pq}\).
The diagonal column operation is invertible in the enlarged free field, and likewise after substitution of a generic invertible \(k\times k\) matrix for \(t\).
These identities justify applying Iwamasa's theorem with the coefficient of \(t\) as its unrestricted coefficient.

The \(n^2\) independent \(k\times k\) blocks for each \(i\) fill all entries of \(G_i\), and \(\det G_i\) is a nonzero polynomial.
The second elimination consequently subtracts exactly \(nks\) from the generic blow-up rank.
This leaves \(k\operatorname{rank}_{\mathbb F}L(Z)=nk\operatorname{rk}_{\tau}L(X)\).
Every larger minor vanishes identically on the general linear group product.
A minor of this rank is nonzero somewhere there, including the rank-zero case with the empty minor.
The exponential coordinates used in the fixed proof have invertible complex derivative at the identity because the skew-Hermitian matrices are a real form of \(M_N(\mathbb C)\).
The identity theorem in these coordinates and connectedness give Zariski density of the unitary product, so it meets the open set of that minor.
There inversion is the adjoint, and an atom of mass \(h/n\) has multiplicity \(kh\) in size \(kn\).
For a constant pencil the tensor with \(I_{kn}\) directly gives the claimed rank after division by \(kn\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finite-unitary-rank) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finite-unitary-rank) | [Statement](../../claims/Yin_C_F0372_v1.md#statement) | All hypotheses, the marginal laws and the per-pencil equality at every specified size. |
| [Finding](#finite-unitary-rank) | [Argument](../../claims/Yin_C_F0372_v1.md#argument) | Whole deduction, including both source interfaces, both Schur complements, homogenization and unitary attainment. |
