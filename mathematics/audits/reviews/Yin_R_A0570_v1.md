---
author: Yin
---

# Independent review of the Schur complement comparison by finite-rank differences

## Finding

At 2026-12-14T15:10 UTC I independently reviewed for Yin the entire [C620 v1 candidate](../../claims/Yin_C_A0620_v1.md#decision-initial) dated 2026-12-14T15:06 UTC.
The unfiltered Git blob hash was `645595b95ff042ed979edb5c1bac4f6006454759`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash, review scope and source location without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the project arguments at their cited uses and the original source passages before consulting the supporting project reviews and a format example.

The proof establishes all the rules for \(w\) and both inequalities (3) and (4) under (1).
The key estimate requires the representation (6) with admissible outside factors and an admissible ambient automorphism.
The comparison supplies those factors explicitly.

### The determinant and the choice of comparison

I checked Cohn's Cambridge 2006 edition, pp. xvi–xvii and §7.10, p. 494.
His fields include division rings, and his elementary matrices include all row additions.
I accept the stated Dieudonné determinant on invertible finite matrices without a new audit of its original proof.
The homomorphism \(v\) kills commutators and the sign of a permutation.
The exception for \(\mathrm{GL}_2(\mathbb F_2)\) concerns the full abelianization of the matrix group, which is unnecessary here.
Elementary elimination and the diagonal values give addition across triangular blocks and invariance under change of basis.

If a finite-dimensional subspace contains the image of \(T-I\), the restriction of \(T\) is injective and onto, and the induced map on the quotient is the identity.
This proves invariance under enlargement, including enlargement from the zero subspace.
For two such automorphisms \(S,T\), the sum of the images of \(S-I\) and \(T-I\) contains the image of \(ST-I=(S-I)T+(T-I)\).
It is a common finite-dimensional space for computing all three values, which proves additivity.
Transporting it under an ambient isomorphism preserves the value.
For a triangular automorphism take in each output block the sum of the images of the blocks of the difference from the identity.
Their direct sum is finite dimensional and invariant, and the triangular restriction is invertible.
Each diagonal restriction is therefore invertible and computes the corresponding diagonal value, since its block acts as the identity on the quotient.
This also gives zero for finite-rank shears.

In (5) take \(H=\operatorname{im}U\).
Eliminating the identity on \(H\) leaves \(I+ZU\) on \(\mathcal E^d\), while eliminating the other identity leaves \((I+UZ)|_H\).
The latter is invertible, so both eliminations give the same finite determinant value.
This covers a noninjective \(U\) and an empty finite block.
For admissible factors the images of the standard coordinate vectors under \(ZU\) belong to \(R^d\).
Consequently (1) gives nonnegativity for an ambient isomorphism differing from the identity by such a factorization.
For a pair isomorphism with this property the inverse has it too, forcing value zero.

For two comparisons, \(P_0P_1^{-1}-I=((P-P_1)-(P-P_0))P_1^{-1}\) factors through the sum of the two finite pairs.
Thus changing comparisons leaves \(w\) unchanged.
For a composite the two summands in \(JP-J_0P_0\) each retain an admissible factorization, and the conjugation by \(J_0\) in the product formula preserves \(\delta\).
Taking a pair isomorphism as its own comparison gives value zero.
This proves invariance under separate input and output changes and reduces the form \(I\oplus D\) in C571 to the finite value \(\nu(D)\).
For a triangular system the comparison retaining each off-diagonal entry has an admissible inverse by finite substitution.
Multiplication by that inverse leaves a triangular automorphism differing from the identity by finite rank, with diagonal products \(P_iP_{i,0}^{-1}\), giving the asserted sum.

### The denominator and the Schur complement

Write \(S_m=\sum_{j=0}^{m-1}T^j\).
Then \(T^m-I=(T-I)S_m=U(D^{-1}ZS_m)\), so (5) with these two factors puts \(D^{-1}\) on the left of \(M_m=ZS_mU\).
Every \(M_m\) is over \(R\) by forward admissibility.
Invertibility of \(T^m\) gives invertibility of \(I+D^{-1}M_m=D^{-1}(D+M_m)\).
Thus (1) applies to \(D+M_m\) for every \(m\), giving \(m\delta(T)=\delta(T^m)\ge-\nu(D)\) as in (7).
The same real number \(\nu(D)\) works for all \(m\), also for a fixed finite sum after taking a block diagonal denominator.
Dividing by \(m\) and passing to the limit gives \(\delta(T)\ge0\) without any common multiple in \(R\).

In (8), \(PP_0^{-1}=I+UZP_0^{-1}\) gives the invertible finite matrix \(D=I+ZP_0^{-1}U\) by (5).
Multiplying the proposed inverse on the left by \(P\) gives the identity since \(PP_0^{-1}U=UD\).
In \(J=LQN\) the off-diagonal blocks are \(-BP_0^{-1}UZ\) and \(-UZP_0^{-1}C\).
Both factor admissibly, and the bottom right block is \(X+B'P^{-1}C'\) by expanding in that order.
The term \(B'P_0^{-1}C'\) factors admissibly.
The remaining term of \(B'P^{-1}C'\) has the two admissible outside factors \(B'P_0^{-1}U\) and \(ZP_0^{-1}C'\) with \(-D^{-1}\) between them.
Inserting the blocks, adding \(J-J_0\) and composing on the right with the pair isomorphism \(J_0^{-1}\) therefore give (6) for \(TJ_0^{-1}\).
Here \(T=\operatorname{diag}(P_0,X)\) is invertible by elimination of \(P\) in \(Q\), and admissible by the assumption on \(X\).
This proves (9).

The shears in the final factorization of \(J\) differ from the identity by finite rank because \(B'\) and \(C'\) have finite rank.
Conjugating the right shear by \(T\) gives an automorphism of the output space of value zero.
The middle factor of \(JT^{-1}\) is then \(\operatorname{diag}(PP_0^{-1},I)\).
Hence \(\delta(JT^{-1})=w(P)\), and \(JJ_0^{-1}=(JT^{-1})(TJ_0^{-1})\) gives (3) with the stated sign.
Neither \(P^{-1}\) nor these last shears need preserve the indicated submodules.

For (4) each term \(-y_i\) comes from the next input block of the full system.
Deleting \(y_0\) and the final external output puts each such term on the auxiliary diagonal with value zero, since the two intermediate pairs agree.
Reordering the direct sums uses pair isomorphisms.
The triangular values are therefore \(\sum_i w(Q_i)\) and \(\sum_i w(P_i)\), respectively.
The auxiliary equations imply \(z_i=-P_i^{-1}C_i y_{i-1}\), followed by \(y_i=X_i y_{i-1}\) at every intermediate step.
This gives the ordered product as the single Schur complement in (3), including a single factor or empty auxiliary spaces.
Only the final product must preserve the external submodule.

### Source coverage and limits

I checked the statement and proof of Cohn's Lemma 0.5.8, pp. 32–33, (11)–(12), for the inverse identity underlying (5) and (8).
In his order of composition take \(s=ZP_0^{-1}\) from the output space of \(P\) to \(\mathcal E^d\) and \(t=-U\) in the other direction.
The two operators in the lemma are \(PP_0^{-1}\) and \(D\).
This identifies the inverse formula proved locally, while the determinant equality in (5) uses the explicit shear eliminations.
Campbell's notes of 30 March 2017, §1, p. 1, give the field analogue by exterior powers.
I checked this comparison at the statement level.
The argument over a division ring uses the finite restrictions above.
I found no unresolved source or mathematical dependency for this proof.

In C569 the injection \(M^2\to M\) has finitely presented cokernel killed by the central element \(P\).
Additivity and nonnegativity would give \(2w(M)\le w(M)\), ruling out a finite strictly positive value on \(M=R/PR\).
This is the relevant restriction on the length in that example.
C620 avoids assigning a size to arbitrary algebraic subquotients.
In C572 the coefficient inequality (9) concerns \(S'\subseteq F\).
Applying C620 to a larger series ring requires (1) there and a calculation of the corresponding site values.
This review establishes neither that extension nor the individual or uniform lower bounds of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0620_v1.md#decision-initial) | The open decision of 2026-12-14T15:06 UTC and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0620_v1.md#statement) | All rules for (2) under (1), including arbitrary ambient dimensions, separate pair isomorphisms, triangular systems, (3) and (4). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0620_v1.md#argument) | Whole proof including (5)–(9), the order of factors, the fixed denominator, both shear factorizations and the two triangular systems. |
| [Finding](#finding) | [Coh06](../../literature/pdf/Coh06.pdf#page=518) | Cambridge 2006, §7.10, p. 494 and [pp. xvi–xvii](../../literature/pdf/Coh06.pdf#page=18), the division-ring determinant accepted at statement and applicability level. |
| [Finding](#finding) | [Coh06, Lemma 0.5.8](../../literature/pdf/Coh06.pdf#page=56) | Pages 32–33, (11)–(12), attribution for the interchange of factors and the inverse formula checked locally. |
| [Finding](#finding) | [Cam17](../../literature/pdf/Cam17.pdf#page=1) | Section 1, p. 1, the determinant of a finite-rank perturbation of the identity over a field, for comparison. |
| [Finding](#finding) | [C517](../../claims/Yin_C_A0517_v1.md#statement) | Determinant conventions as in [R460](Yin_R_A0460_v1.md#source-coverage). |
| [Finding](#finding) | [C571](../../claims/Yin_C_A0571_v1.md#combining-the-systems) | The product construction and the [separate reduction](../../claims/Yin_C_A0571_v1.md#statement) as in [R516](Yin_R_A0516_v1.md#finding), checked here without the filtration argument. |
| [Finding](#finding) | [C569](../../claims/Yin_C_A0569_v1.md#statement) | The obstruction to a finite positive length on the specified quotient as in [R514](Yin_R_A0514_v1.md#finding). |
| [Finding](#finding) | [C572](../../claims/Yin_C_A0572_v1.md#positive-matrices-and-their-reductions) | The coefficient and site formulas (9)–(10) as in [R517](Yin_R_A0517_v1.md#finding), for the limits of the application. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Scope of the algebraic comparison in relation to the two lower-bound questions. |
