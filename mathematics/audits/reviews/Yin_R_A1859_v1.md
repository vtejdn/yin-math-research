---
author: Yin
---

# Inverse moments for a full kernel and outside exceptional scales

## Finding

At 2026-12-26T03:06 UTC I completed an independent review for Yin of the [C1895 v1 proposal of 2026-12-26T03:03 UTC](../../claims/Yin_C_A1895_v1.md#decision-initial).
I worked in an isolated agent context and took no part in developing the proof.
I formed my finding from the statement, argument, direct mathematical inputs and the two determinant questions, without development discussion, an author defense or a prior verdict on C1895.
I then checked the dependency selections and the relevant prior coverage in [R1559](Yin_R_A1559_v1.md#finding), [R1857](Yin_R_A1857_v1.md#finding), [R1434](Yin_R_A1434_v1.md#finding) and [R391](Yin_R_A0391_v1.md#products-with-the-limit).
I find the full argument valid for both estimates and the stated reductions.

### The spectral estimate

For the subgroup restriction, trace preservation and the bimodule property give \(\|B^{1/2}P_H\|_2^2=\mathrm t(P_H B_H)=0\), hence \(P_H\le P_0\).
Each omitted triple contributes the signed quantity \(-\operatorname{Re}(P_e\overline{B_e})\le h\), since a larger value in any position would retain that label everywhere.
This gives (3) without commutation of \(P\) and \(B_H\).
For \(B=0\) the same identities hold directly.

For \(u>0\) and \(R'=\mathbf1_{[0,u]}(K)\) of positive trace \(b\), the state in C1893 gives \(\tau(R'K)/b\le u\).
The trace surplus is nonnegative, so C1893 (6) bounds the displacement energy by \(2u\), including for a nonprojective \(Q\).
Each generator in \(U(P,h)\) has a coefficient of modulus greater than \(h/L\) in \(P\).
The triangle inequality for the distance between line projections therefore puts the word ball of radius \(\lfloor h/(2L\sqrt{2u})\rfloor\) inside \(d\le1/2\), where Parseval bounds its size by \(2/b\).

When \(H\) is not virtually nilpotent, Gromov's theorem rules out polynomial growth.
Its Cayley graph for the symmetrization of \(U(P,h)\) is connected, locally finite and vertex-transitive, with the identity dispensable.
The contrapositive of TT20 Theorem 1.12(ii) bounds every ball of integer radius \(j\ge1\) from below by \(\epsilon_{d_0}j^{d_0+1}\) independently of the degree.
When the unrounded radius is at least two, rounding loses at most a factor two.
Otherwise \(L^2u/h^2>1/32\) and \(b\le1\) suffices.
Thus (5) holds down to zero by normality, excluding a kernel.
For \(X=L^2K/h^2\), integration against \(p u^{-p-1}\,du\) gives \(\tau(X^{-p})\le 1+C_{d_0}p/((d_0+1)/2-p)\) whenever \(d_0+1>2p\).
Rescaling gives precisely (4).

### Uniformity at complex coefficients

For a fixed displacement bound \(l>0\), a ratio of ball sizes at \(j+l,j\) eventually bounded below by \(1+\delta\) for some \(\delta>0\) would give exponential growth by iteration.
Along a subsequence the ratio tends to one, so the number of column sites divided by the number of row sites in C1477 tends to one as well.
This includes finite groups and \(l=0\).
For an integral section the product of the positive Gram eigenvalues is the absolute value of the lowest nonzero coefficient of its characteristic polynomial.
Hence the logarithmic integral of the singular values off zero is nonnegative.
Its upper part at the predicted rank has at least the same average, even if an atom is split.
Rank zero gives zero.
C1477 (3) now yields nonnegativity in the group, so the positive logarithm bound \(n\log L_Y\) controls the negative part and gives (6).

Word tests give weak convergence on a common compact spectral interval by polynomial approximation on the squared singular spectrum.
For each fixed \(i,a,b\), the marked product \(G_i\times J^a\times\mathbb Z^b\) is a limit of \(G_i\times G_k^a\times\mathbb Z^b\) as \(k\to\infty\).
The latter have polynomial growth, and the coefficient bound of any fixed integral test is independent of \(i,k\).
The open interval \((0,r')\) in the limit has mass at most the lower limit of the approximating masses.
Taking \(r'\downarrow r\) from above yields (6) for \((0,r]\) uniformly in \(i\).
Continuous cutoffs at zero now prove nullity convergence as \(i\to\infty\) for every product required by C449 (1), even if \(J\) lacks polynomial growth.
C449 gives complex nullity convergence on the original sequence.
After extracting a marked limit, a positive mass bounded away from zero at shrinking positive thresholds would add that mass to the limiting atom at zero by the same cutoffs, contradicting this convergence.

### The two applications

A torsion-free virtually nilpotent \(H\) is elementary amenable, and its trivial normal subgroup has integral complex nullities.
Sch00 Corollary 3.2 applies over \(\mathbb C\), giving integral \(\mathrm t(P_H)\) by the right coset decomposition.
Since \(P_H\le P_0\), this leaves \(\mathrm t(P_0-P_H)\ge\nu-\lfloor\nu\rfloor\).
The finite coefficient list admits only finitely many collections and deletions when the surviving labels are marked separately.
Their common \(r\) therefore leaves mass at least \(a/2\) above \(r\) in the measure weighted by \(P_0-P_H\).
This measure vanishes at zero and is dominated by the unweighted measure by positivity of the trace pairing.
Its first moment is at least \(ra/2\), whereas (3) gives at most \(s_0h=ra/4\).
This proves (1) without a gap from the next higher integer.
The Gram matrix of a rectangular input has the same kernel, with \(A^\dagger A\) the initial support.
For the interval subprojection when \(B=0\), the symbol in C1893 equals the distance to zero near zero, so its reciprocal fails to be integrable.

The finitely many label tests are measurable by spectral calculus, making \(E\) measurable independently of \(p,Q\).
Off \(E\), (4) gives the claimed bound with \(L\le R\).
On \(E\), \(F_vP_H=0\) excludes a zero atom and (3) bounds the first moment by \(ne^{-v}+Re^{-\eta v}\).
Splitting at \(e^{-\eta v/2}\) gives the stated upper tail by division and bounds the lower tail by the unweighted positive mass.
Each of at most \(2^R\) restrictions contributes at most \(2n\log R/\eta\) after integration by Tonelli, while the other term contributes at most \(2(n+R)/\eta\).
The bound includes the zero matrix and allows endpoint atoms.
The omitted-zero negative log integral equals \(\int q_v\,dv\), and the positive part is at most \(n\log R\).
Passing to \(A^*A\) doubles both parts and at most squares the coefficient sum.
Thus the complement of \(E\) suffices for individual finiteness and for uniform bounds at bounded size and coefficient sum in the [torsion-free questions](../../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions).
The argument leaves finiteness of that remaining integral open and resolves neither Task.

### Source scope

The source identification and hypotheses suffice for these uses.
I checked TT20 arXiv v3, pp. 5–6, directly and used the recorded statement inspections of Löh's author draft and Schick's corrected arXiv v4, including the normality restriction.
I accept those theorem statements without auditing their source proofs.
Coverage of the earlier project Claims is limited to the interfaces used here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1895_v1.md#statement) | All hypotheses, (1) and (2), rectangular inputs, both determinant reductions and their limits. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1895_v1.md#argument) | Whole proof, including (3)–(6), the interval example, product limits, uniformity, measurability and integration. |
| [Finding](#finding) | [C1599](../../claims/Yin_C_A1599_v1.md#decision-reviewed-negative-arrows) | Subgroup compression, kernel inclusion and signed omitted coefficients in (6). |
| [Finding](#finding) | [C1893](../../claims/Yin_C_A1893_v1.md#decision-reviewed-diagonal-products) | Diagonal map, (1), (5)–(6), displacement and the interval example. |
| [Finding](#finding) | [TT20](../literature/TT20/readme.md#growth-at-one-scale) | Theorem 1.12(ii) for all integer radii and degree-independent constants. |
| [Finding](#finding) | [Gromov's theorem](../literature/Loh17/readme.md#yin) | Both implications of Theorem 6.3.1 for finitely generated groups. |
| [Finding](#finding) | [C1477](../../claims/Yin_C_A1477_v1.md#decision-reviewed-sharp-sections) | Predicted-rank limit (3) over the trivial subgroup for bounded integral matrices. |
| [Finding](#finding) | [C449](../../claims/Yin_C_A0449_v1.md#decision-reviewed-products-with-the-limit) | Transfer to complex matrices using all mixed marked products in (1). |
| [Finding](#finding) | [Sch00](../literature/Sch00/Yin_U001.md#normal-torsion-free-elementary-amenable-extensions) | Corollary 3.2 with trivial normal subgroup and complex coefficients. |
