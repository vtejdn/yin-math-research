---
author: Yin
---

# Independent review of the coefficient formula for free Haar pencils

## Finding

At 2026-12-25T00:55 UTC I found the full [C1817 proposal](../../claims/Yin_C_A1817_v1.md#decision-initial) correct, including recovery of the singular law, the support assertion and both entropy bounds.
I reviewed the fixed statement and proof for Yin in an isolated agent context, outside proof development, with the cited mathematical inputs at their uses.
I received no proposer discussion, defense or earlier review of this submission.
After forming my findings I checked the adopted review of the product formula in C1816.
This inspection covers the pencil result only.

### Diagonal expectation and scaling

The diagonal expectation takes the free group trace entrywise on the diagonal, so it preserves the summed trace and is invariant under conjugation by \(U\).
In a centered alternating product every conjugated step contributes \(u_i u_j^*\) with \(i\ne j\).
Between two such steps the zero diagonal of the intermediate matrix forces the next positive letter to have index different from \(j\).
Thus no adjacent letters cancel, even if a path returns to its starting index.
This verifies freeness over the diagonal base, including the vacuous centered case for \(d=1\).
Conjugation fixes all base coefficients in mixed moments of a single copy, giving the required equality of laws when \(X=Y\).

For \(A=s^{-1/2}P^{1/2}UY^*\) one has \(A^*A=s^{-2}H^*H\) and \(AA^*=P^{1/2}QP^{1/2}\).
The rectangular Gram interchange preserves the integral of \(\log(1+t)\) since the nonzero spectral measures agree under the summed traces and the integrand vanishes at zero.
In the first trial term the row is \(s^{-1/2}XB^{-1/2}G^{1/2}\), and in the second it is \(s^{-1/2}YB^{1/2}G^{1/2}\) after removing \(U\).
This keeps the indicated factor order even when \(G_i\) and \(B_i\) do not commute.
Each term subtracts \(\tau(I)\log s\) from its \(D_s\), while the diagonal penalties already have the required sum.
The identical law case gives the outer minimizer \(I_d\) without any assumption of inner attainment.

The regular representation of \(J\times F_d\) splits as the tensor product of the two regular representations with product trace, so the matrix example uses precisely this setup.
For \(s>\|H\|\), the norm convergent expansion after removing \(2\tau(I)\log s\) gives coefficients \((-1)^{k+1}\tau((H^*H)^k)/k\) of \(s^{-2k}\) for \(k\ge1\).
Together with the mass \(\tau(I)\) they determine the measure on a compact interval by polynomial approximation, and taking square roots recovers the singular measure including its atom at zero.

### Passage to zero

For \(e\ne0\), \(ZZ^*=e\) makes \(T\) contractive in the corner.
The complementary trace contributes \(\tau(I-e)\log s\) on each side of the halved formula, leaving the full penalties in (4).
The identity trial gives the lower bound \(n\log(1+s)-d\tau(I)\log(2)/2\).
Monotone spectral integration as \(s\downarrow0\) gives a finite logarithm and full right support there.
The left support has the same trace by polar decomposition and hence is also \(e\).

The supremum at zero is bounded above by that at \(s\).
In the reverse direction the cost of raising the bottom of every trial to \(\delta I\) and then deleting \(se\) is at most
\[
    \tfrac12 d\tau(I)\log(1+\delta^2)+n\log(1+s/\delta).
\]
The first estimate uses monotonicity of the first logarithm and the second uses \(ZGZ^*\ge\delta e\) after clipping.
This uniform bound justifies the two successive limits without a maximizing trial.
For \(e=0\) the pencil vanishes and scalar trials tending to zero give the required supremum zero.

On the nonzero corner both \(S^{1/2}\) and \(T\) are injective with dense range, as is their product in either order.
The same applies to the two congruences by \(S^{1/2}\) in the proof, since each \(ZGZ^*\) is boundedly invertible there.
Thus full and omitted-zero logarithms agree there.
Bounded determinant multiplicativity adds \(\ell_e(S)\) in both formulas even if it is \(-\infty\), while \(\mathcal P(T)\) is finite and nonpositive.
This proves (2), the upper bound and the determinant class equivalence.

### Entropy and endpoint cases

The Schur complement gives \(Z(G+tI)^{-1}Z^*\ge(ZGZ^*+te)^{-1}\).
The minus sign in the resolvent integral for the logarithm gives the claimed compression inequality.
The derivative in \(\log g\) of the scalar objective is \(v-g^2/(1+g^2)\).
The trial \(1\) and \(g^v\le\max(1,g)\) bound the clipped maxima between \(-\log(2)/2\) and zero.
They increase to \(-h(v)/2\), including at \(v=0,1\).
Bounded convergence in the finite spectral measures therefore gives the lower bound.

Since \(\ker(S^{1/2}z_i)=\ker z_i\), polar decomposition identifies the trace of the support of \(b_i\) with that of \(a_i\).
Removing the zero atoms leaves the entropy integrals unchanged and gives total mass \(R\ge n\) and first moment \(n\).
Concavity thus gives the announced penalty bound, including zero penalty for \(R=n\).
This bounds the finite correction even when \(\ell_e(S)=-\infty\), without subtracting two infinite logarithms.

### Source scope

The cited inputs suffice.
The [accepted C1816 decision](../../claims/Yin_C_A1816_v1.md#decision-reviewed-general-base) and [R1779](Yin_R_A1779_v1.md#finding) cover the same product and trial formulas as the initial C1816 text used here.
I checked that the interior subordination argument allows the general diagonal base and that common positive regularization preserves freeness and equality of laws, with norm continuity of \(m\) at singular inputs.
For FK52 I used the recorded bounded extension through zero determinant, including the positive sandwich argument on pp. 528–529.
Normalizing a nonzero corner trace to a state and multiplying its logarithmic identities by \(n\) gives the stated trace convention.
I relied on the recorded source inspections without re-auditing the original papers.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1817 statement](../../claims/Yin_C_A1817_v1.md#statement) | All hypotheses and conclusions of (1)–(3), both supports, the group algebra case and singular measure recovery. |
| [Finding](#finding) | [C1817 argument](../../claims/Yin_C_A1817_v1.md#argument) | Whole proof including diagonal freeness, both Gram interchanges, (4), the uniform limiting estimate, corner products and the entropy bounds. |
| [Finding](#finding) | [C1816 proposal](../../claims/Yin_C_A1816_v1.md#decision-initial) | Trial representation (1), product (3) and equality of laws for possibly singular inputs. |
| [Finding](#finding) | [C1816 accepted decision](../../claims/Yin_C_A1816_v1.md#decision-reviewed-general-base) | Same statement and proof for the product formula over an arbitrary tracial base. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity in the finite corner, including bounded injective factors of zero determinant. |
