---
author: Yin
---

# Independent review of determinant signs from finite subgroup images

## Finding

At 2026-12-29T20:08 UTC an isolated agent outside proof development checked the whole statement and argument of [C2438 v1 at its initial decision](../../claims/Yin_C_A2438_v1.md#decision-initial) for Yin.
The reviewer received the fixed proposal and checked the cited mathematical inputs at their uses, without development dialogue, author defenses or prior review findings.
All three parts pass.

**Separation and the sign.**
The bounded-index intersections in the finitely generated normal subgroup are characteristic and of finite index by the finite permutation actions.
Residual finiteness excludes every nonidentity difference of a prescribed finite set at a common stage.
For each fixed homomorphism a coset of either orientation has image of size at most the maximum of the finite subgroup image sizes.
Thus even moving covers give the bounded subsequence required in C2038 (15), with equal kernels for the positive Gram image.
C2042 (1) supplies the required cover for all powers in its torsion-free abelian-coset setting with the test length for the Gram matrix.
The homomorphism may depend on the polynomial test of C466 (2)–(3).
It suffices to separate the identity from the other labels in that test, since its trace reads only the identity coefficients.
The original absolute coefficient bound works in every image.
The decreasing majorants vanish at zero, so zero padding is harmless and monotone convergence of their differences recovers the omitted logarithm even before finiteness is known.
The Gram operation doubles this logarithm.

**Powers and the first power.**
The finite abelian image \(B\) has index at most \(a\) in the image of \(H\).
Left character projection gives one dimension per right \(B\)-coset per coordinate, whether or not \(B\) is normal.
The first dependence among the \(d+1\) row iterates gives an invariant span of dimension at most \(d=amk\) inside the same support cover.
The projected rows sum to the original rows, so all powers have bounded support in this image.
Taking the product of the factors prime to \(t\) keeps the common zero exponent at most \(d\).
The resulting row identities give the matrix identity \(X^dQ(X)=0\), valid also for left convolution.
Bézout gives \(\ker X^{2u}\subseteq\ker X^d\subseteq\ker X^u\) for \(u\ge d\), as needed for C2038 applied to \(X^u\).
The sign passes back separately for each \(u\).

In the original group the stable kernel gives decreasing final supports of equal trace, hence identical range closures by faithfulness.
This is the sense of “same closed range” used here.
Actual ranges need not be closed, as for \(1-g\) with \(g\) generating the infinite cyclic group.
For the polar isometry \(v\) from \(p\) onto \(q\), the identified product in the \(p\)-corner consists of \(u\) copies of \(|X|\) restricted to \(p\) separated by \(u-1\) contractions \(pv\).
The identified product and single restricted factor are injective there, so their ordinary logarithms recover the omitted ones after restoring the corner trace weight.
FK52 U001 permits zero determinants, giving the claimed upper bound without division.
The zero corner is immediate.
The square-zero example preserves exactly the nonzero singular measure of the upper right block from C1108 (1), and only the identity and first power require cosets.

**Matrix words.**
Expansion in whole variables keeps every Gram power in the fixed union, including constant terms.
In C559's permutation argument the norm bound comes from the fixed expression before increasing the matrix size.
Each normalized permutation word trace tends to its identity indicator, leaving the original summed matrix trace on the other coordinates.
This applies separately to every majorant.
In (3) the \(X_i\) are commuting selfadjoint integral matrices and each \(A_i\) commutes with them all.
C2434 (3) therefore gives the stated simultaneous blocks.
Centrality lets one reduce all exponents with coefficients on the left in \(\mathbb CH\), so the finite list of reduced products supplies a single finite right-coset cover even for nonmonic \(P_i\).
The words themselves remain integral.
The finitely generated abelian normal subgroup is residually finite, so separation applies inside each \(K\).
Diagonal conjugation commutes with the independent coefficients, and the identity coset gives the same regular trace upon inclusion into \(G\).
The block logarithms add.

**Sources and limits.**
The declared locators cover the substantive inputs used here.
The bounded product formula uses the finite-tracial adaptation recorded in FK52 U001, including its extension to zero determinant.
This inspection accepts the cited Claim results and the retained source argument at those interfaces.
It does not re-audit their full proofs, reopen the original article or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2438_v1.md#statement) | All three parts, including the moving covers, finite tests, kernel hypothesis, polynomial preimages and independent coefficients. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2438_v1.md#argument) | Whole proof, including all seven declared input interfaces and the singular example. |
