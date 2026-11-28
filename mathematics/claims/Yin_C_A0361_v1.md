---
author: Yin
---

# A positive matrix of extra relators for a complete traceless system

## Statement

Fix a free group \(F\) on a finite ordered marking and a quotient \(F\twoheadrightarrow G\) supporting a complete traceless system of size two.
Choose finite local relation spaces for the three commutator equations on their common bounded biorthogonal vectors \(x_i,y_i\).
Use their [two affine matrices and endpoint coordinates](Yin_C_A0254_v1.md#the-original-group-ring-matrices), written \(A,B,\alpha_i,\beta_i\) over \(\mathbb CF\), with constant endpoint columns \(\alpha_i\) and rows \(\beta_i\).
Consider the two pairs
\[
  (K,L)=(A,[\alpha_1,\alpha_2]),\qquad
  (K,L)=(B^*,[\beta_1^*,\beta_2^*]).
\]
Given a marked quotient \(\Gamma\) of \(F\), write \(\pi_\Gamma:F\to\Gamma\) for evaluation and \(\mathbb E_\Gamma\) for the canonical group trace applied entrywise after evaluation.
Use unnormalized coordinate traces for regular ranks.

For every intermediate marked quotient \(F\twoheadrightarrow Q\twoheadrightarrow G\) that is torsion-free and satisfies complex strong Atiyah integrality, at least one of the two pairs has the following property.
Take \(C>0\) such that \(C\ge(\sum_w\|K_w\|)^2\) for the numerical coefficients of \(K\).
Expand over the free group
\[
 L^*(I-KK^*/C)^nL=\sum_{w\in F} h_n(w)w .
\]
There is an explicit positive definite numerical matrix \(Z^{-1}\) from the witness vectors on that side.
For all \(n\) with \(\|\mathbb E_Q(L^*(I-KK^*/C)^nL)\|\le\lambda_{\min}(Z^{-1})/2\),
\[
 \sum_{w\in\ker\pi_G\setminus\ker\pi_Q} h_n(w)
           \ \succeq\ \tfrac12\lambda_{\min}(Z^{-1}) I_2 .        \tag{1}
\]
Every sufficiently large \(n\) satisfies this stopping test.
Only words of length at most \(2n\) occur.
The same finite order and signed sum work for all linear combinations of the two endpoint directions.

There is also a finite radius depending only on the fixed marked polynomial matrix \(A\) and its fixed first column \(\alpha_1\).
Every marked group realizing the prescribed half-rank increment for that column differs within this radius from every locally indicable marked group.
Moreover each such group contains a nontrivial subgroup on a bounded list of marked words, with finite abelianization certified by bounded relators in these generators.
These bounds from compactness have no explicit numerical value here; both the coefficient data and the marking are fixed.

## Two dual columns and the finite matrix bound

The [division-ring dichotomy](Yin_C_A0254_v1.md#numerical-labels-and-the-free-inner-rank-loss) uses zero off-diagonal products and equality of the two diagonal products, obtained by applying right- and left-compatible local maps on the two legs.
Apply it in the division closure of \(\mathbb CQ\) in its affiliated algebra, which is a division ring by the strong Atiyah hypothesis.
Thus either both right endpoint columns add zero rank to \(A_Q\) or both left endpoint rows add zero rank to \(B_Q\).
Over the division ring this means that the selected two columns \(L\) lie in the image of \(K_Q\), also in the adjoint formulation for the second pair.
Consequently \(P_QL=0\) for the orthogonal projection onto \(\ker K_Q^*\).

Let \(P_G\) project onto \(\ker K_G^*\).
For the first pair take \(v\) to be the basis row of the first local space, so \(vA_G=0\) and \(v\alpha_i=x_i\).
Take \(d_j=v^*y_j\) and \(b_i=P_G\alpha_i\).
The entries of \(d_j\) lie in \(L^2(\mathcal N(G))\) since \(y_j\) is bounded.
In the affiliated algebra \(vP_G=v\), because \(I-P_G=A_G A_G^\dagger\) with \(\dagger\) the relative inverse.
The Hilbert-space pairings of these two pairs of columns are
\[
       \tau_G(d_j^*b_i)=\tau_G(y_j^* x_i)=\delta_{ji}.
\]
For the second pair use the basis column \(v'\) of the second local space with \(B_G v'=0\) and \(\beta_i v'=y_i^*\).
Use \(d_j=v'x_j\) and \(b_i=P_G\beta_i^*\); the same pairings are now \(\tau_G(x_j^*y_i)=\delta_{ji}\).
Here pairing two columns includes summation of their coordinate products.
On either side the Gram matrix \(Z=(\tau_G(d_j^*d_i))_{j,i}\) is positive definite by the pairings.
The joint Hilbert-space Gram matrix of the two pairs is positive with off-diagonal block \(I_2\).
Taking its Schur complement at \(Z\) proves
\[
        \mathbb E_G(L^*P_G L)=\bigl(\tau_G(b_j^*b_i)\bigr)_{j,i}
                        \succeq Z^{-1}.
\]
The positive contractions \((I-K_\Gamma K_\Gamma^*/C)^n\) decrease strongly to \(P_\Gamma\).
Their compressions therefore dominate the last bound on \(G\) and converge after the two-coordinate trace map \(\mathbb E_Q\) to zero in numerical matrix norm on \(Q\), since \(P_Q L=0\).
Taking the difference of these two traced polynomials sums precisely over the extra relators in (1).
Terms occur together with their adjoints at inverse words, giving a Hermitian sum.
A finite order is available from upper bounds on \(Z\) and finite coefficient calculations in the reference group.
This argument uses no small-spectrum estimate on \(G\).

## A uniform finite ball and a finite abelianization certificate

For fixed \(A,\alpha_1,F\), consider the locus \(X\) of all marked groups at which \(\operatorname{rk}[A,\alpha_1]-\operatorname{rk}A=1/2\).
A complete system with these first local data belongs to \(X\) by the [original-group rank increment](Yin_C_A0254_v1.md#the-original-group-ring-matrices).
In the compact space of marked quotients of \(F\), the closure of \(X\) contains no locally indicable group \(Q\).
Indeed the [marked approximation theorem](../audits/literature/JZLA20/Yin_U001.md#approximation-proof) gives convergence of both fixed complex matrix ranks along every sequence of marked groups converging to \(Q\).
Their limiting difference is an integer by the [complex strong Atiyah theorem for locally indicable groups](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof).

At any marked group in that closure choose a nontrivial finitely generated subgroup with no infinite cyclic quotient.
Write \(u_1,\ldots,u_k\in F\) for words giving its generators, including one whose evaluation is nonidentity.
Its abelianization is finitely generated and finite, so the exponent vectors of its relators span \(\mathbb Q^k\).
Choose \(k\) such relators with independent exponent vectors.
The resulting finite word data consist of these \(k\) equalities after substitution of the \(u_i\) and one specified generator inequality.
They persist throughout a clopen neighborhood of the group.
In every group in that neighborhood the generated subgroup is nontrivial and the order of its abelianization divides the absolute determinant of the selected exponent matrix.
In particular the neighborhood contains no locally indicable group.

A finite subcover of the compact closure of \(X\) gives uniform bounds on the number of subgroup generators, their ambient lengths, the lengths of the selected relations both before and after substitution, and these determinants.
Taking the largest ambient length of all the tested words gives the asserted radius of disagreement.
For a torsion-free member of \(X\), the certified subgroup requires at least two generators, since a nontrivial cyclic torsion-free group maps onto \(\mathbb Z\).
The exponent vectors here are relative to the displayed subgroup generators.
Their images in the abelianization of the ambient free marking can be dependent.

For an intermediate locally indicable quotient \(Q\) mapping onto the given \(G\in X\), any word selected to survive in \(G\) also survives in \(Q\).
Consequently at least one of the bounded relators from the subgroup certificate must survive in \(Q\) while dying in \(G\).
In particular, given a nontrivial relation of a torsion-free \(G\), cyclically reduce its maximal root up to conjugacy and denote the result by \(r\).
The word \(r\) still dies in \(G\).
The group \(F/\langle\!\langle r\rangle\!\rangle\) is locally indicable by Howie's theorem on staggered presentations with no proper-power relator, applied to a single relator on the marking bouquet. [Howie, Theorem 3.1](https://ddd.uab.cat/pub/pubmat/pubmat_a2000v44n2/pubmat_a2000v44n2p641.pdf#page=3)
Thus one of the bounded original relations lies outside \(\langle\!\langle r\rangle\!\rangle\).
The same reasoning applies to a finite staggered list of cyclically reduced relators none of which is a proper power.
Neither the compactness radius nor the heat stopping time is asserted uniform across changes of the local coefficient matrices.

## Assessment history

### Decision matrix-return-bounds-and-uniform-separation-of-markings

| Field | Value |
| --- | --- |
| date | 2026-11-28T13:56 |
| status | proved |
| reason | The two dual anchor columns give a positive Gram lower bound. Rank continuity at locally indicable marked groups and a finite abelianization test give the uniform separation for fixed coefficients. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Positive matrix return weights and separation for fixed coefficients. |
| argument | [Two dual columns and the finite matrix bound](#two-dual-columns-and-the-finite-matrix-bound) | The dual Gram lower bound, reference trace and all endpoint directions. |
| argument | [A uniform finite ball and a finite abelianization certificate](#a-uniform-finite-ball-and-a-finite-abelianization-certificate) | Marked-rank continuity and a finite presentation of the required subgroup constraints. |
| dependency | [The original group-ring matrices](Yin_C_A0254_v1.md#the-original-group-ring-matrices) | The individual half-rank increment on the original group. |
| dependency | [Numerical labels and the free inner rank loss](Yin_C_A0254_v1.md#numerical-labels-and-the-free-inner-rank-loss) | One pair of local anchor values vanishes in the reference skew field. |
| dependency | [jzla20-u001](../audits/literature/JZLA20/Yin_U001.md#jzla20-u001) | Complex integer ranks for locally indicable groups and marked approximation of both fixed matrix ranks. |
| review | [Matrix return bounds and uniform separation of markings](../audits/reviews/Yin_R_A0246_v1.md#matrix-return-bounds-and-uniform-separation-of-markings) | Independent review of the fixed argument and its used interfaces. |

## Current assessment

[Selected decision](#decision-matrix-return-bounds-and-uniform-separation-of-markings)
