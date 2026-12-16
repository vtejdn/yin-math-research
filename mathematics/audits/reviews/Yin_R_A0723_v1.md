---
author: Yin
---

# Square-zero elements in a prime image and in the regular representation

<a id="finding"></a>
## Independent review of both constructions

At 2026-12-16T11:45 UTC an isolated Codex reviewer acting for Yin found the full statement and argument of [the affine models](../../claims/Yin_C_A0771_v1.md#decision-affine-models) correct.
The inspected candidate had Git blob `bc2357efc92e40ae6a3360e49cc53fdba7af1de2`.
The reviewer took no part in proof development and formed initial findings from the candidate and the [A0002 v2 contract](../../tasks/Yin_T_A0002_v2.md#contract) before consulting the source unit and the earlier example.
No proposer dialogue, defense or prior review verdict was supplied.
The contract, Den09 unit and earlier example matched commit `7e6fa4381dd1a0051d60825e3177473f16f68ab8`.

### Group and representation

Recomputing the common nonzero kernel vectors gives \(2,1,4,3,5,7,6\) in the stated coordinate order.
Each nonidentity linear part therefore has three fixed coordinates, two with odd square translations, so one odd coordinate survives any single coordinate quotient.
Each \(x_i\) is conjugate to its inverse and each \(g_h^2\) lies in \(T\), giving finite abelianization.
The bounded shifts in the signed boxes have vanishing relative boundary, as required for amenability.
Squaring when necessary and applying sign orthogonality to a nonzero translation in \(N\) isolates \(x_i^{8v_i}\) for some \(v_i\ne0\).
Torsion-freeness of \(G/N\) then puts \(x_i\) in \(N\).

The group is fixed before the choices of \(M,E,r\).
The primitive normals are pairwise nonproportional, so a nonidentity translation contributes to at most one Haar integral.
This verifies injectivity and the choice of \(L\) for any prescribed finite \(E\).
Squaring the resulting trace values pointwise gives (3) on expanding the tensor norm.
Full support makes the trace faithful and identifies the norm with the supremum over the fibers.

Right multiplication by \(g_h\) respects the balanced tensor relation because it carries the character \(h\chi\) to \(\chi\).
On the stated loop the character is fixed and the square is \(t^{L_k}\).
The odd winding exchanges the two eigenspaces at the trivial character.
The amplified branch projection commutes with the matrix idempotent, so the product is an idempotent of constant rank even without selfadjointness.
The endpoint equalities kill every nonconstant Fourier coefficient of \(\psi\mapsto r_\psi\).
Connectedness then gives (1) with the internal trace divided by eight, both on \(X\) and on the full torus.

### Integral matrices and the finite sum

The reviewer accepted the one-variable Jensen formula from the Den09 v1 source inspection, including unit-circle zeros, without re-auditing its original proof.
After removing Laurent monomials, the nonzero leading polynomial has integrable logarithm by induction.
The bounded positive part and Jensen's lower bound control the integral of the negative part, with a null exceptional set of slices.
On each subtorus of positive generic rank the exterior power norm bounds the absolute value of a nonzero maximal minor from above and equals the product of the positive singular values almost everywhere.
This proves (2) after averaging with the given trace normalization.
At rank zero the integral over the positive spectrum is zero.
The [unmodified determinant](../literature/Den09/Yin_U001.md#fk-determinant) includes the atom at zero.

The degree bound on \(m_h\) for \(h\ne0\) leaves the coefficients \(1-14M\) and \(2\) up to a common sign, yielding all generators.
The restriction of \(f\) to \(X_0\) is a nonzero Laurent polynomial and its restrictions to all other components vanish.
Thus \(f h(f)\) and \(f h(f^*)\) vanish on \(X\) for \(h\ne0\), giving (8).
Conjugating the single nonzero diagonal entry on \(X_0\) and rescaling over the fraction field gives all diagonal units.
The coset permutations supply every matrix unit, and equivalence along sign orbits makes restriction to \(X_0\) injective on the image.
These checks justify primeness.
At \(x_i=t>1\) the sign of each summand in (9) is \((-1)^{10M+13}\), so the lift has nonzero square and (3) detects it.

Every indicated \(N\) contains a coordinate generator, so one inverse factor in (7) already gives membership in \(I_N^M\).
The coordinate ideals are principal on both sides.
After removing \((x_i-1)^M\), each remaining factor specializes to a nonzero Laurent polynomial at \(x_i=1\), giving exact order \(M\).
In a domain quotient of the image, the eight-factor relation and conjugation kill all \(m_h-1\).
The resulting finite-order group images are scalar by factorization over \(\mathbb C\).
The normalized character differences span \(K\) and map additively to \(K/K^2\), where finite abelianization forces them to vanish.
Thus \(K=K^2\) and the square-zero image lies in every power.

### Series and spectral checks

For left multiplication, \(\delta_{g_k x^v}\mapsto e_k\chi(x^v)\) intertwines the group action directly.
The inversion in Den09 arises from its right translations by inverses.
In (10) the factor \(2\pi\) cancels the circle normalization, and all phases and \(i\) belong to the indicated cyclotomic field.
The decay \(O_r(|n|^{-r})\) gives absolute summability in each variable even at \(r=2\).
The frequencies \(1,2\) and \(1+16rj\) verify generation and infinite support.
Sign reversal separates the Fourier supports, and the smooth cutoff gives actual division in \(\ell^1(T)\) by every indicated coordinate power.
Absolute convergence preserves convolution on the diagonal, where coefficient slices give exactly the claimed tensor rank distinction.

The nonzero part of the finite spectral law comes from one of eight entries, and the two intervals in each circle give mass \(4^{-7}\) in the regular case.
Cyclicity transfers both laws to \(a^*a\), and faithfulness gives the interval spectra.
The unique maximal Fourier term on \(X_0\) has modulus two, giving the bound \(28\).
For the series, polynomial pieces give logarithmic integrability on their nonzero sets, and \(2\pi(\pi/12)^2<1/2\) yields the strict negative integral for \(r\ge3\).
The scalar \(1/2\) realizes distance \(1/2\) to the kernel projection.
Any closer approximation would have a selfadjoint part with both spectral clusters and hence yield a forbidden nontrivial projection.
The defect peaks at \(t=\eta\), and splitting the positive spectrum at \(\sqrt\eta\) gives (5).
Finally \(a^2=0\) gives \(T_a^n(a)=(aa^*)^n a\).
Right multiplication of a linear relation by \(a^*\) would give \(t p(t)=0\) on the entire spectral interval, forcing the coefficient polynomial \(p\) to vanish.

In the earlier example the four distinct group labels in (16) have a nontrivial linear relation in the image.
This confirms the comparison only.
Neither construction supplies a counterexample for A0002, since the finite lift has nonzero square and the regular square-zero series has infinite support.
This finding covers the claim and its stated interfaces only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Both constructions](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Both constructions](#finding) | [Statement](../../claims/Yin_C_A0771_v1.md#statement) | Full quantified statement, including (1)–(5), generation, the two ideal tests, tensor ranks and the commutator orbit. |
| [Both constructions](#finding) | [Argument](../../claims/Yin_C_A0771_v1.md#argument) | Complete affine, algebraic, matrix, Fourier and spectral arguments for both constructions and the distinction from the group algebra. |
| [Both constructions](#finding) | [Den09, Section 1](../literature/Den09/Yin_U001.md#mahler-measure) | Jensen formula on the circle and its application by successive integration to Laurent minors. |
| [Both constructions](#finding) | [Den09, Fourier convention](../literature/Den09/Yin_U001.md#group-fourier-convention) | Haar normalization and the translation convention in the left regular model. |
| [Both constructions](#finding) | [Earlier prime examples](../../ledger/Yin_L_A0087_v1.md#route-consequence) | Group injectivity versus linear faithfulness, checked against (13) and (16) for comparison only. |
