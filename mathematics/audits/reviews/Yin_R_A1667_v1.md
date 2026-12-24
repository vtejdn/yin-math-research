---
author: Yin
---

# Independent review of the determinant formula for one dense inverse domain

## Finding

At 2026-12-24T16:24 UTC I found the full statement and argument of [C1707 v1](../../claims/Yin_C_A1707_v1.md#decision-initial) correct, including the endpoint and the symmetric formula.
I performed this initial review for Yin as an isolated agent with no role in developing the proof.
I read the proposal through its initial decision and checked the mathematical inputs below without proposer discussions, defenses or prior findings on the proposal.
This review covers the claim alone.

### Factorization and integrability

I checked the two applications of the subgroup decomposition in C1703.
The rows off a subgroup act separately on each final subgroup coordinate, so the nonidentity slices in C1706 expand in the opposite orthonormal columns.
This gives centered \(a,b\) with square summable coefficients and both recursions.
On \(Xu=Zv\), the two solution slices agree at the identity and are disjoint elsewhere.
The squared norm of the joined vector dominates both \(\|u\|^2\) and \(\|v\|^2\).
Thus \(P(u,-v)^{\mathsf T}=0\) forces \(u=v=0\) by injectivity of \(T\), justifying the choice of \(K\).

For \(r=n\), the lower block of \(P\binom I b\) is \(Y-Wb=B(X+Zb)\).
Applying \(K\) gives \(DL=I,\ CL=b\).
Finiteness makes this square inverse two-sided, fixing \(D,C\) independently of \(K\).
The identity \(W-AZ=Ma\) gives the asserted order \(TL=M(I-ab)\).
The injective square \(M\) has an affiliated inverse, and \(D-aC\) and \(V\) give the two square integrable changes of basis since \(C\) is bounded.
Projection onto \(H\) retains exactly \(L=X+Zb\) from \(V\).
Hence \(2\ell(L)\le\|L\|_2^2-n\le0\), while \(|L|\ge\|D\|^{-1}I\) ensures finiteness.
For \(s=0\), \(V=X\) is unitary, \(F=0\) and \(\ell(D)=0\).
In the example \(T=1-g\) from C1706, the bilateral shift for \(g\) of infinite order gives dense range on \(G\), while square summability forces both constant tails of a solution on each orbit meeting \(H\) to vanish.
This gives precisely \(r=1,\ s=0\).

### The middle determinant

For each fixed number of alternating syllables, the suffix determines all its factors uniquely, even with a prefix from \(V\) ending in \(H\) or empty.
The squared coefficient sum is bounded by the product of the squared Hilbert norms by matrix norm submultiplicativity.
Fourier truncations therefore converge in \(L^2\) to the concatenation, and continuity of multiplication in measure identifies the affiliated product.
In \(V=L+VF\) the iterates \(LF^j\) occupy disjoint pairs of lengths, with the remainder strictly beyond them.
Left multiplication by \(D\) consequently gives (4).

The powers \(F^j\) themselves have distinct lengths \(2j\).
Thus (4) gives convergence through \(t=1\), vanishing residual \(t^{k+1}F^{k+1}\) on both sides, and
\[
  \mathrm t(FR_t^{-1})=0,\qquad
  \|FR_t^{-1}\|_2^2\le\sum_{j\ge1}\|F^j\|_2^2.
\]
The trace of the linear term in the squared modulus of \(R_uR_t^{-1}\) vanishes.
Applying the logarithm bound in both orders and summing over \(m\) equal intervals bounds the absolute endpoint difference by \(\sum_{j\ge1}\|F^j\|_2^2/(2m)\).
This proves the zero contribution without any continuity assumption on determinants.

### Symmetry and sources

When \(r=s=n\), matching \(Xu=Zv\) gives at least \(n\) independent constant data by the injectivity above.
The column test then gives \(T^{-1}\in L^2\) entrywise and C1703 gives the same for \(M^{-1},N^{-1}\).
The lower blocks after the two shears are \(Y-BX-Nb=0\) and \(-N\).
Each shear used, including the upper one with entry \(DZ\), is square integrable and conjugate to its inverse by a constant sign matrix.
The diagonal blocks therefore give \(\log|\det P|=\ell(L)+\ell(N)\) with the summed trace, yielding (3).

I found the substantive citations sufficient.
I used the existing HS07 source inspection of Propositions 2.5–2.6, without reauditing the original proof.
The normalized matrix trace on the group von Neumann algebra is a faithful normal tracial state, and multiplying back by the matrix size restores the stated convention.
All bounded or square integrable factors have integrable positive logarithm.
Extended multiplicativity therefore also gives (2) when \(\ell(M)=-\infty\).
The introductory comparisons supply no proof input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1707 statement](../../claims/Yin_C_A1707_v1.md#statement) | All hypotheses and conclusions (1)–(3), including integrability, sign and finiteness. |
| [Finding](#finding) | [C1707 argument](../../claims/Yin_C_A1707_v1.md#argument) | Whole proof, including the empty intermediate space, the endpoint inverse series and block reduction. |
| [Finding](#finding) | [C1703](../../claims/Yin_C_A1703_v1.md#decision-reviewed-factor-domain) | Subgroup slices, injectivity, orthonormal columns and the inverse column test on both factors. |
| [Finding](#finding) | [C1706](../../claims/Yin_C_A1706_v1.md#decision-initial) | Supports, recursions, full column rank, the implication from two dense domains and the one-sided example. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Applicability of the affiliated logarithm ring and determinant product law, including zero determinant and matrix normalization. |
