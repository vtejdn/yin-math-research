---
author: Yin
---

# Independent review of finite sections and iterated kernel and image decompositions

## Finding

At 2026-12-15T19:45 UTC I independently reviewed for Yin the entire [C675 v1 candidate](../../claims/Yin_C_A0675_v1.md#decision-initial) at Git blob `0c284eb1d2fda6a3ddcba3a9d27ac804dd0d5fdc`.
I worked in a separate agent context and took no part in development or repair.
I received the fixed input and scope without the proposer's discussions, defenses or prior verdicts.
I formed my findings from the candidate, the [A0008 v2 question](../../tasks/Yin_T_A0008_v2.md#original-question) and the necessary mathematical inputs before consulting the independent findings on C516 and C513.

The proof establishes (1) and (2) under the stated subspace hypotheses, the finite limit (3) and product rule (4) for all the indicated series, and (6) uniformly over the allowed polynomials.
It assumes \(D(G)\) on one discrete group with the summed matrix trace and zero omitted.
It gives no general extension to projections outside the specified regular closure and resolves neither direct-product permanence nor the modular or converse questions of A0008.
This is a proof review of the Claim only.

### Subspaces and logarithms

Padding a rectangular integral matrix by zeros preserves its positive singular law, and boundedness controls its positive logarithm.
Thus \(D(G)\) supplies integral determinant class.
Clearing denominators gives rational determinant class since scaling by a positive integer adds only the rank times the logarithm of that integer.
For \(K=\mathbb Q\), C516 (1) then controls both logarithmic tails for every finite matrix over \(R\).
In particular this applies afresh at each finite section, including restrictions and the inverses on supports.
Each preimage condition is a kernel condition obtained by projecting away from the desired image space.
Relative inverses give exact images of affiliated columns even when a bounded Hilbert space image needs closure.

For composable isomorphisms \(X=u|X|\) and \(Y=v|Y|\), the isometric identifications by \(u\) and \(vu\) reduce their product to \((u^*|Y|u)|X|\) on the initial corner of \(X\).
Traciality transports the singular laws, and both factors have full support there.
The ordinary determinant product formula therefore gives the sum of the two omitted-zero logarithms after multiplying by the original corner trace mass.
The zero corner contributes zero separately.
Sign conjugation takes a shear to its inverse, so its finite logarithm vanishes.
This proves the triangular rule by factoring out the diagonal isomorphisms.

### The two corrections in a finite section

Multiplying a congruence by the inverse of \(S\) lowers its order by at most \(d_S\).
In particular \(S_n x\) supported in the last \(h\) positions forces \(x\) to vanish below \(n-h-d_S\).
Conversely the inverse takes every output of order at least \(d_S\) to a power series, which can be truncated before multiplying by \(S\).
Consequently \(K=\ker T_n\) lies in \(J=\operatorname{im}S_n\) for \(n>d_S+d_T\).

Write \(I\) for the initial projection of \(S_n\) and \(M\) for the image of \(T_n\).
Within \(I\) let \(W\) be the preimage of \(K\) under \(S_n\), and within \(M\) let \(W'\) be the preimage of \(F^{\oplus n}-J\) under \(T_n^*\).
The kernel of the product is the orthogonal sum of \(\ker S_n\) and \(W\).
The map \((J-K)S_n\) from \(I-W\) onto \(J-K\) is an isomorphism since \(S_n\) maps \(I\) isomorphically to \(J\) and \(W\) precisely to \(K\).
For \(y\in M\), orthogonality to the image of \(T_n(J-K)\) means that \(T_n^*y\) is perpendicular to \(J-K\).
It is already perpendicular to \(K\), so this condition is exactly \(y\in W'\).
The second retained block is therefore \(T_n:J-K\to M-W'\), the adjoint of the retained diagonal block for \(T_n^*\).
The two retained blocks compose to \(T_n S_n\) on \(I-W\).
The dropped diagonal blocks map \(W\) to \(K\) and \(W'\) to \(F^{\oplus n}-J\), accounting for both minus signs in (5).

Put \(d=d_S+d_T\).
All preimages of \(K\) lie in the last \(d\) positions, where the restrictions of both sections are translated length-\(d\) sections.
This fixes the first correction including the orthogonality to \(\ker S_n\).
Reversal turns the adjoints into sections of coefficientwise adjoints, with the same inverse bounds since the variable is central and taking adjoints reverses products.
The first correction for that reversed pair is the second correction here, since \(\ker S_n^*=F^{\oplus n}-J\) and the initial space of \(T_n^*\) is \(M\).
Both corrections vanish when \(d=0\).
Thus division by \(n\) gives additivity whenever both factor limits exist.

For existence, if \(d_S>0\), the coefficient at \(-d_S\) of the inverse has image in \(\ker S(0)=E_1\) within \(E\).
Right division by \(E_0+tE_1\) keeps \(S'\) a power series and left multiplication of the inverse by this factor removes that lowest possible coefficient.
Each section of this factor is a partial isometry.
When \(d_S=0\), taking constant terms gives mutual inverses and triangularity gives \(\mathcal P(S_n)=n\mathcal P(S(0))\).
Induction now gives (3) without assuming the product limit in advance.

### Compression and repetition

C516 (3) applied to the projection \(P\) gives the full affiliated image \(P\) under the output selector \(J\).
Clearing denominators affects only the equations.
Removing \(L\) gives the isomorphism \(C\) even with nonunique auxiliary lifts.
The coefficients in (7) and their adjoints annihilate \(\ker D^*\oplus L\), so removing this summand preserves the omitted-zero logarithm in every section.
The displayed leading inverse multiplies to the identity on both sides and its lower right block is zero.
Hence the cross term in the Schur complement vanishes.
The polynomial elimination shears have value zero, and exchanging the two leading output summands is isometric.
The diagonal blocks then give \(2\mathcal P(D)\), while the remaining block gives \(2\mathcal P(C)+\lambda(PZP)\) by (4).
All factors on these supports admit Laurent inverses.
Each unreduced section is square and integral over the original group, so \(D(G)\) bounds this sum below by zero with \(D,J,C\) fixed independently of \(Z\).

At step \(j\), right multiplication by \(D_j^{-1}\) lowers order by at most \(e_j\).
The preceding remainder starts at order \(2e_j\) or higher, and \(A P_1=0\) leaves exactly \(H_0+t^{e_j}B P_0\) from the inclusion term.
The orthogonal ranges sum to \(P\), so \(C_j(0)=H_0\) is an isomorphism with \(\mathcal P(H_0)=\mathcal P(AP_0)+\mathcal P(BP_1)\).
The complementary remainder has order at least \(e_j\) after multiplication by the power series \(C_j^{-1}\).
This suffices at the next step and final compression removes the last remainder.
In the stated order each \(C_jD_j\) contributes \(\mathcal P(H_0)\), irrespective of \(B P_0\).
Applying (6) separately for each \(s\) and then dividing by \(s\) proves (1) without interchanging limits.

For (2) the kernel on the padded input is exactly the sum of the \(K_i\), since the common summand uses the identity.
The ambient copies are isometric on these kernels.
The coordinate permutation preserves the orthogonality of their output blocks to the \(V_i\) and the common summand and identifies their total with \(P\).
Only the \(T_i W_i\) contribute to (1), including zero contributions for zero supports.

### Sources and prior coverage

I checked [JZ19, journal pp. 476–479](../../literature/pdf/JZ19.pdf#page=13), in particular Propositions 3.2 and 3.4 and the matrix regularity discussion.
These ring statements apply to the actual affiliated algebra and its regular subring with the inherited positive definite involution.
They require no countability restriction on \(G\) or comparison with a rank completion.
I checked [HS07, author edition pp. 3–7](../../literature/pdf/HS07--author.pdf#page=3), Definition 2.1, Lemmas 2.3–2.4 and Propositions 2.5–2.6, including the fraction argument.
The preceding equality on p. 6 gives \(-2\log\Delta(B)\), and Lemma 2.4 supplies the fractions for \(S,T\in M^\Delta\) in the addition proof on p. 7, as recorded in the source unit.
I accept these inputs on the stated finite tracial corners without re-auditing the foundational construction of affiliated operators or the bounded determinant theorem.
I found no missing substantive attribution at this scope.

The statements and arguments preceding the assessment sections of C516 v1 and C513 v1 agree with the candidate blobs recorded in [R459](Yin_R_A0459_v1.md#finding) and [R456](Yin_R_A0456_v1.md#finding), respectively.
I reuse those independent checks for the graph and two tails in C516 and the logarithmic ring and shears in C513 only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0675_v1.md#decision-initial) | Fixed proposal and all declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0675_v1.md#statement) | All hypotheses and conclusions of (1)–(4) and (6) with the indicated subspaces, formal inverses and uniformity. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0675_v1.md#argument) | Whole proof including (5), both boundary terms, existence, (7), the ordered product and simultaneous padding. |
| [Finding](#finding) | [C516 v1](../../claims/Yin_C_A0516_v1.md#statement) | Both logarithmic tails on finite matrices over the actual rational group algebra's regular closure. |
| [Finding](#finding) | [C516 (3)](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Graph realization with integral equations and possibly nonunique auxiliary variables. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regular matrices, support projections and relative inverses in the affiliated algebra. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and determinant multiplicativity after normalizing a nonzero finite corner. |
| [Finding](#finding) | [C513 v1](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Inverses, trace scaling and the sign conjugation for shears. |
