---
author: Yin
---

# Uniform finite observation systems for several classes of sites

## Finding

At 2026-12-27T06:13 UTC an independent agent outside proof development reviewed the complete statement and argument of [Yin_C_F0699_v1](../../claims/Yin_C_F0699_v1.md#statement) for Yin.
This initial isolated review used the fixed candidate, the indicated minimum and specialization in Yin_C_F0693_v2 and the Axis B context.
The assignment singled out the two copies of class \(p\), dimension loss and specialization for scrutiny.
No development discussion, author defense or prior review finding was used.

**Verdict.** The proof establishes the finite system, strict inequality, normalized transfers and stated uniformity under the invertible substitution hypotheses and (1) and (2).
I found no unresolved proof obligation in this scope.
The claim leaves \(Z_o\) unrestricted as to injectivity and supplies no convergence theorem for singular evaluations.

### Minimum and dimensions

The generic variables include exactly one tuple for each original class, with \(p\) and \(o\) using the same entries.
The generic drift embeds each complex space \(R_s\) into \(Q_s\), so only finitely many dimension lists occur even for rational rows.
The full trial works since \(h_{k+1}/h_k=1+a/(k+1)\), whereas \(N=0\) would force every \(R_s=0\) by the generic first noises and cost at least \(v_o h_k\).
Shrinking one \(Q_s\) to \(N\) or, for \(o\), to \(N+S\), preserves all old noise images.
Only the drift of that type can lose rows, at most the dimension removed from \(Q_s\) because the new test factors through its quotient.
The weights of those two losses agree, so the least total dimension at the minimum forces the asserted equalities.

The sum defining \(N\) gives the trivial common kernel of the dual noise maps.
The identities \(Q=N+R_o A_{p,0}=N+S'\) give the two injections on \(\ker\pi\) by annihilation.
For the ordinary copy of \(p\),
\[
 R_p=\{w\in R_o:wA_{p,0}\in N\}.
\]
Consequently the restriction \(R_o^*\to R_p^*\) has kernel \(D_o(\ker\pi)\), by taking annihilators in finite dimensions.
For \(y\in Q^*\) and \(x\in N^*\) this restriction sends \(D_o y\) to \(D_p\pi y\) and sends each \(B_{o,j}x\) to \(B_{p,j}x\).
Thus the ordinary test counts the image after the loss under restriction.

For the observed test, put \(M=\operatorname{ann}_{Q}E_o\).
Since \(S'\subseteq M\), we have \((S+M)\cap Q=M\) and \(Q_o/(S+M)\simeq Q/M\).
This gives exactly \(\dim E_o\) lost dimensions, including when \(Q\ne Q_o\).
All other codimensions are \(\dim E_s\) by duality.
An old noise row belongs to \(N\), so membership in all the new spaces tests precisely the sum \(\sum_t\pi_t E_t\).
The old drift row lies in \(Q\) for \(o\) and in \(N\) otherwise.
The retained \(R_s\) is therefore the annihilator of the whole image sum in (3), counting any overlap just once.
The difference of objectives is (3), with equality excluded by the strictly smaller total dimension whenever some \(E_s\ne0\).

### Specialization and the order of the words

The multiplier in \(fb\) is unique over the generic variables.
Choose bases and exclude the zero sets of their finitely many denominators and of the numerator of one nonzero entry of a basis row in \(N\).
The remaining set is dense in the full parameter space.
Evaluation satisfies (4) there, and simultaneous normalization preserves all identities.
A convergent subsequence at the desired tuple preserves both (4) and maximum norm one.
The approximants need neither invertible substitutions nor (1).
The remainder applies to every normalized solution at the desired tuple.

The substitution sends the amplification of \(\ker Y_s\) into that of \(\ker Z_s\), using \(\ker Y_o\subseteq\ker Y\) for the observed noises.
Injectivity gives \(\operatorname{rank}Z_s\le\operatorname{rank}Y_s\).
If \(u=0\), the ranges of the \(Y_s\) qualify in (3) and cannot all vanish by normalization and these bounds.
Each image sum lies in the corresponding range of \(Z_s\), a contradiction.
For \(Y\ne0\) take just the ordinary ranges of \(Y\), setting \(E_o=0\).
A rank deficit at even one ordinary type \(s\) would bound (3) above by \(-v_s+l v_o<0\), since the observed sum lies in the range of \(Z_o\).
For \(Y=0\) equality of the ordinary ranks already follows from the upper bounds.

Put \(K=\ker Y\).
For each ordinary \(s\), equality of dimensions makes the amplified inclusion onto, so every block \(F_{s,ac} A_{s,j}\) with \(j>0\) preserves \(K\).
In particular, for \(x\in K\) the coordinates \(y_a\) of \(U_p^{-1}(A_{p,j}x\otimes e_c)\) belong to \(K\) by the ordinary copy of \(p\).
The observed copy gives \(Z_o A_{p,i}K=0\) for all \(i>0\).
Applying \(Z_o\otimes I\) to the substitution equation kills the right side and all noise terms on the left.
The identity auxiliary drift leaves \(Z_o A_{p,0}y_a=0\) separately for each \(a\).
Hence \(Y_o y_a\in\ker D_o\cap\ker\pi=0\), and \(u\ne0\) gives \(b y_a=0\).
This proves (8) without any inverse for \(Z_o\).
The suffix of each word in (1), including the empty suffix, preserves \(K\).
Its first factor therefore gives a row annihilating \(K\), so (1) forces \(K=0\).
The remaining injections follow from the ordinary rank equalities and \(\pi Y_o=Y\).

### Uniformity and limits

The normalized solution set over a compact admissible family is compact by the closed identities and the common norm bound.
Each asserted injection has positive minimum singular value there, with no bound needed on the orders of the auxiliary substitutions.
For any one system the finitely many integer dimension lists give a positive margin on a neighborhood of its weight, which yields the stated finite cover and uniform margin by compactness.
If the original weights are at least \(\alpha>0\) and the observable share of class \(p\) is at least \(\eta>0\), any fixed total weight \(0<v_o<\min(\alpha\eta,\alpha/(l+1))\) suffices.
For finite populations of size \(n\), rounding \(nv_o\) down works for all sufficiently large \(n\).
The weight assertion does not require an exact split of arbitrarily small populations.

**Source scope.** The two cited constructions match the uses here.
The argument verifies the several-class minimum and kernel recovery directly and needs no single-class cyclicity hypothesis or external non-elementary theorem.
I found no missing source input in this proof.
The review does not cover the separate array application in Yin_C_F0693_v2 or completion of Axis B.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0699_v1.md#statement) | All hypotheses and conclusions, including the finite list over compact weight sets. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0699_v1.md#argument) | Whole proof from the generic minimum through varying proportions. |
| [Finding](#finding) | [Common space](../../claims/Yin_C_F0699_v1.md#dual) | Restriction, drift and noise dimensions, and strict inequality. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_F0699_v1.md#specialization) | Existence, rank comparisons, both copies of the distinguished tuple, positive words and compact families. |
| [Finding](#finding) | [Two-space minimum](../../claims/Yin_C_F0693_v2.md#boundary) | Generic rows, trial bound and least total dimension at the minimum. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_F0693_v2.md#specialization) | Dense evaluation and passage to a normalized limit only. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Context of singular rational evaluations only. |
