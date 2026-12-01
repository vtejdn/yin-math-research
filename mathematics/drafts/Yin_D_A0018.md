---
author: Yin
---

# Mixed repeated labels with an isolated character

This is a bounded strategy comparison and a short new derivation for [A0003](../tasks/Yin_T_A0003_v3.md#contract).
It is not a formal independent proof review.
The proposed next investigation keeps the original regular group algebra, actual complex witness ranks and all simultaneous endpoint data.
The derivations below have not received independent review.

## Selected next question

Select the mixed list \((g,g,k)\), with a genuine character
\[
 \chi:\langle h,g,k\rangle\longrightarrow C_2,\qquad
 \chi(h)=\chi(g)=0,\quad\chi(k)=1.                    \tag{1}
\]
Let \(G\) be torsion-free, \(H=\langle h\rangle\) with \(h\ne e\), \(B=\mathbb C(h)\), \(U=U_G\), and \(D=D_G\).
Retain the C193 binomial-unit assumptions for both occupied external labels \(g,k\).
The original finite-rank equation has arbitrary finite rank on \(h\), rank at most two on \(g\), and rank at most one on \(k\).
The question is whether these assumptions force its detected element \(u\) into \(D\).

This is a restricted original-witness question, not a purported reduction of every rational scalar kernel to rank three.
The first investigation should retain the two nonunit differences sharing the same \(k\)-fraction and their common original endpoint relations, and test the pair of exact two-sheet defects described below.
It must not replace the two differences by independently chosen units with the same marginal spectral data.

## Why this allocation differs from the completed mechanisms

The [one-sided finite-coset theorem](../claims/Yin_C_A0373_v3.md#statement) now characterizes precisely \(D_H\mathbb CG\) at its chosen subgroup.
The next question imposes no finite-coset condition on the restored legs and does not ask to make that condition necessary for every rational element.
No further enlargement of its already stated subgroup/Ore scope is needed.

The [full three-term coefficient theorem](../claims/Yin_C_A0193_v8.md#statement) assumes all three external labels equal.
Its common normalization of all three terms does not apply to \((g,g,k)\).
Where its four intrinsic coefficient spans are all three-dimensional, more searches within that same legal coefficient orbit cannot change its endpoint-intersection conclusion.

The [direct kernel-projection construction](../claims/Yin_C_A0157_v2.md#statement) constructs a cross-corner tuple and its adjoint with an exact factor of two in the rank.
Under its stated external binomial assumptions, a nontrivial kernel projection has constructed external rank at least four.
It supplies neither an original rank-three reduction nor the missing rational separator.
The proof review in [R278](../audits/reviews/Yin_R_A0278_v1.md#inputs-and-scope) covers that construction, not a general kernel-rationality conclusion.

The [finite-character pencil estimate](../claims/Yin_C_A0167_v2.md#statement) additionally assumes integer ranks for all shortened-list pencils.
The [half-rank graph/norm test](../claims/Yin_C_A0168_v2.md#statement) also uses those shortened-list ranks.
They cannot be applied by assuming that the even subgroup or \(\langle h,g\rangle\) has division closure a division ring: that case is already settled by [C193 v3](../claims/Yin_C_A0193_v3.md#pair-subgroup-division-already-suffices-without-an-intersection-assumption).
The selected question leaves precisely that input unavailable.

Moment or jet estimates still need an actual bounded-complexity rational annihilator construction, as in [C160](../claims/Yin_C_A0160_v1.md#statement).
Universal finite-height attainment is stronger than the required rationality and already carries the full Atiyah difficulty in [C136](../claims/Yin_C_A0136_v1.md#statement).
These are alternatives to reconsider only when an original-group construction supplies their missing input, not substitutes for the mixed-label investigation.

## A short calibration: an infinite separating character already gives recovery

The infinite-character version of the selected question has a direct affirmative argument.
Suppose there is instead an actual character
\[
 \widetilde\chi:\langle h,g,k\rangle\to\mathbb Z,\qquad
 \widetilde\chi(h)=\widetilde\chi(g)=0,\quad
 \widetilde\chi(k)\ne0.                              \tag{2}
\]
No division property of a larger subgroup is assumed.

Assume for contradiction that \(u\notin D\).
The [three-boundary reduction](../claims/Yin_C_A0193_v2.md#the-remaining-differences-of-two-subgroup-fractions) produces simultaneous fractions
\[
 f_1,f_2\in D_{\langle h,g\rangle}\setminus B,\qquad
 f_3=(d_0+kd_1)^{-1}(n_0+kn_1)\notin B,
 \qquad d_j,n_j\in B,                               \tag{3}
\]
such that every pairwise difference is a nonunit.
For \(i=1,2\), write \(f_i=d_i'^{-1}n_i'\), with \(d_i',n_i'\in B+gB\) right \(B\)-independent.

For every \(b\in B\),
\[
                         f_i-b=d_i'^{-1}(n_i'-d_i'b)
\]
is an affiliated unit.
The second factor is a nonzero element of \(B+gB\), because \(f_i\notin B\), so the assertion follows from the actual binomial hypothesis.
Consequently every nonzero expression \(a f_i-b\), \(a,b\in B\), is a unit.
If \(a\ne0\), factor it as \(a(f_i-a^{-1}b)\); if \(a=0\), use \(b\ne0\).

Set
\[
 A_i=d_0f_i-n_0,\qquad B_i=d_1f_i-n_1.
\]
Both coefficient pairs \((d_0,n_0)\), \((d_1,n_1)\) are nonzero.
If either vanished, the numerator and denominator of \(f_3\) would be right \(B\)-dependent and \(f_3\) would lie in \(B\).
Thus \(A_i,B_i\) are units, and
\[
 (d_0+kd_1)(f_i-f_3)
       =A_i+kB_i=(1+kB_iA_i^{-1})A_i.               \tag{4}
\]
All \(A_i,B_i\) are affiliated to \(L=\langle h,g\rangle\), and their actual inverses remain in \(U_L\).

The trace-preserving character action associated with (2) fixes \(U_L\) and multiplies \(k\) by every phase on the unit circle.
It acts on \(U_{\langle h,g,k\rangle}\); no extension of the character to the ambient \(G\) is needed, since all the fraction differences lie in this subgroup algebra and its unit inverses are preserved in \(U_G\).
For \(V_i=kB_iA_i^{-1}\), this action therefore rotates \(V_i\) through all phases.
The right kernels of \(V_i-\lambda\) at finitely many distinct scalars \(\lambda\) form a direct sum: polynomial interpolation isolates each term of an algebraic relation among their right modules.
Their dimensions have sum at most one.
The character action makes all kernel dimensions at nonzero scalars of equal modulus equal.
An arbitrarily large finite set of such scalars then forces each dimension to be zero.
In particular \(1+V_i\) is injective and hence a unit in the finite affiliated ring.
Equation (4) makes \(f_i-f_3\) a unit, contradicting (3).

This proves recovery for the infinite separating character.
It is a new short application of the retained fraction geometry and character rotation, not an assumption that all characters in (1) lift to \(\mathbb Z\).

## The exact two-sheet objects for the finite-character case

Now retain only (1).
Set \(K=\langle h,g,k\rangle\), \(K_0=\ker\chi\), \(L=\langle h,g\rangle\le K_0\), and \(a=k^2\in K_0\).
Use the same simultaneously constructed fractions and the same four coefficients \(d_0,d_1,n_0,n_1\) from (3).
The preceding algebra still proves that \(A_i,B_i\) are units.
Put
\[
 C_i=B_iA_i^{-1}\in D_L^\times,\qquad
 V_i=kC_i,\qquad \sigma(X)=kXk^{-1}\quad(X\in U_{K_0}).
                                                               \tag{5}
\]
The finite character sends \(V_i\) to \(-V_i\).
It gives only
\[
            \dim_K\ker(1+V_i)
             =\dim_K\ker(1-V_i)\le\tfrac12,           \tag{6}
\]
not injectivity.

There is an exact original-group two-sheet expression.
Using \(\ell^2(K)=\ell^2(K_0)\oplus k\ell^2(K_0)\), left multiplication by \(V_i=kC_i\) has affiliated matrix
\[
                         \begin{pmatrix}
                           0&\sigma(C_i)a\\ C_i&0
                         \end{pmatrix}.             \tag{7}
\]
Indeed \(kC_i(k\xi)=\sigma(C_i)a\,\xi\) in the even coordinate and \(kC_i\xi\) has odd coordinate \(C_i\xi\).
The kernel equations for \(1+V_i\) are
\[
 x+\sigma(C_i)a\,y=0,\qquad C_ix+y=0.
\]
Eliminating \(y=-C_ix\) gives the actual norm-type defect
\[
             N_i=1-\sigma(C_i)a C_i\in D_{K_0},\qquad
 \dim_K\ker(1+V_i)=\tfrac12\dim_{K_0}\ker N_i.         \tag{8}
\]
The normalization factor is one half because the subgroup index is two.
The kernel correspondence is an affiliated right-module isomorphism \(x\mapsto(x,-C_ix)\); the dimensions agree with those of the corresponding closed Hilbert kernels.
Equation (4) preserves the scalar kernel dimensions when its outer units are removed.
Thus the two nonunit conditions at the shared third fraction force two nonzero kernels in (8).

Equations (5)--(8) are a supporting calculation, not the new conclusion being sought.
The coefficients \(C_1,C_2\) must retain their common third-fraction coefficients and the original simultaneous basis construction for \(f_1,f_2\).
They are not arbitrary independent units of \(D_{K_0}\).
Neither a scalar bound of \(1/2\) nor the existence of the two-sheet matrix alone supplies a contradiction.

## One bounded next investigation and a stopping condition

Investigate whether the simultaneous endpoint relations in C193 v2, for the actual mixed list \((g,g,k)\), force at least one of the two operators \(N_1,N_2\) in (8) to be injective.
Keep both first- and second-factor endpoint spaces and all three nonunit differences from the same original witness.
A positive result gives \(f_i-f_3\) a unit and proves the finite-character recovery case.
It adds an original-witness class beyond C193 v8 without altering the universal A0003 contract.

The first check is to express the common-basis relations directly in the two-sheet coordinates and test whether they impose a joint restriction on the two defect kernels beyond (6).
Do not normalize the two \(C_i\) independently, replace a partial-support coefficient by a unit, assume shortened-list integrality, or invoke division of \(D_{K_0}\) or \(D_L\).
Each of those changes would erase the unproved part or return to an already settled sufficient case.

End this bounded method test if the only output is the separate bound (6), the norm equations (8), or another restatement of the general rational-separator condition.
An unfavorable outcome should identify the exact unused original-group coupling, or exhibit a countermodel to a proposed coupling with its representation scope clearly stated.
It does not refute the actual torsion-free problem.
A continuation is justified only by a new joint constraint, a legal witness change, or a specific original-group obstruction that distinguishes the coupled defects.

This is a narrow positive-direction probe, not a claim that the finite-character case is generally easier than Atiyah.
The universal kernel-projection problem and arbitrary witness ranks remain open.
The present comparison recommends deferring the exhausted finite-coset necessity and all-three-same-label coefficient-orbit searches, not pausing the Task.
