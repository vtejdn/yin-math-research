---
author: Yin
---
# Trinomials with infinite metabelianization and the order-six cancellation

## Finding

At 2026-12-23T22:43 UTC I independently checked the full [C1495 v1 proposal](../../claims/Yin_C_A1495_v1.md#decision-initial) in an isolated agent context for Yin.
I had no role in its development and read the submitted statement and proof followed by the mathematical inputs at their cited scope, without proposer discussions, defenses or earlier findings on this submission.
The argument establishes the stated bound and injectivity in all cases.
The review covers the normalized subgroup under the stated hypothesis and makes no assessment for finite metabelianization.

If the abelianization is finite, the finite-index subgroup \(G'\) is finitely generated, so infinite \(G'/G''\) supplies a nonzero real character.
The infinite abelianization case uses \(G\) itself.
Conversely \(G'\subseteq N\) forces \(G''\subseteq [N,N]\), so a nonzero real character has infinite image already on \(N/G''\).
Right translation by an inverse label preserves the singular law and leaves a generating set because the original labels include the identity.
The ambient regular action splits into copies on right cosets.

The character in C1492 has order dividing the chosen index.
The rational conjugation action allows Galois conjugation of an eigenvector to obtain one for each unit power of the character.
The coincident case includes order one, and C1492 also covers all odd orders.
For distinct residues the score construction of C1492 and the row potentials in C1493 preserve comparisons under simultaneous right translation by the cyclic kernel.
The trace is summed over all \(d\) representatives, giving the factor \(d\) in C1493 (1).
The nongenerating and generating cases of C1493 and C1494 exhaust even orders except possibly the affine marking \(0,1,2\) at six.
Thus an index indivisible by six suffices for the first bound.
The submitted C1494 locator selects its [initial open decision](../../claims/Yin_C_A1494_v1.md#decision-initial).
The [proved decision](../../claims/Yin_C_A1494_v1.md#decision-reviewed-generating-difference) selects the same statement and argument and supplies this dependency for adoption.

At order six the sine score uses \(v_x=-i\).
The row lists of \(P,Q\) are respectively \((0,2,3,5,4,1)\) and \((1,2,3,4,0,5)\).
Optimality fixes the positive and negative sites, and the even total number of unit shifts leaves only two choices at the zeros.
Each parity cycle loses a column, so the residual paths give at most one completion per choice.
In the union the common columns contribute only identity after factoring out \(P\).
On \(0,5,3,4\) each edge from \(j\) to \(k\) has group part \(z_k^{-1}P_k^{-1}Q_jz_j\) in the induced coordinates, where \(P_k,Q_j\) denote labels.
With \(z_0=1\) the return product is \(yx y^{-1}(y^{-1}x)\), of residue zero, and the scalar product is \(b^2/(ac)\).
Three identity pivots give the minus sign in (2).
Conjugating a shear by a diagonal sign takes it to its inverse, so its logarithm vanishes.
For a nonidentity return the circle mean is nonnegative, so the permutation contribution divided by six gives the mean of the three coefficient logarithms.
If the return is the identity and \(ac\ne b^2\), the scalar \(1-b^2/(ac)\) gives exactly (1) after including \(P\).

When \(w=1\) and \(ac=b^2\), conjugating the return relation gives \(xyx=y^2\).
Consequently \(B^2=A^3=u^6y^3\), and multiplying \(T/a\) on the right by \(A\) gives the difference of the two geometric sums.
The ordered identity of C9 uses only ring operations once the inverses exist.
Here \(y,y^3,xy\) have infinite order and \(xy\ne y\), so all four binomials are logarithmic units, including at \(|u|=1\).
The determinant of \(T/a\) computed from (3) equals \(1\) for \(s\le1\) and \(s^2\) for \(s\ge1\).
This gives the first bound even when every permutation is excluded from (1).
The finite minimum covers every relabeling, and each retained Gaussian integer factor has modulus at least one.
Finiteness from below excludes any kernel by faithfulness of the trace.

I found no missing source input at the cited interfaces.
For the binomial mean, the radial estimate of C1491 dominates the absolute logarithm near the zero by a constant plus the absolute logarithm of angular distance, which is integrable.
I checked the finite tracial conventions of C513 against the [HS07 source record](../literature/HS07/Yin_U001.md#affiliated-logarithms), without a fresh audit of the original paper.
The weighted extension of C9 is verified in the submitted calculation.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1495 v1 statement](../../claims/Yin_C_A1495_v1.md#statement) | All hypotheses, equivalence, bounds, injectivity, Gaussian integers, ambient groups and index restriction. |
| [Finding](#finding) | [C1495 v1 argument](../../claims/Yin_C_A1495_v1.md#argument) | Complete reduction, optimal union, weighted cycle, ordered factorization and logarithm in every branch. |
| [Finding](#finding) | [C1492 v1](../../claims/Yin_C_A1492_v1.md#decision-reviewed-odd-abelian-covers) | Eigencharacter, unit multiples, coincident residues, odd orders and score realization. |
| [Finding](#finding) | [C1493 v1](../../claims/Yin_C_A1493_v1.md#decision-reviewed-optimal-permutations) | Union inequality, trace factor and unique optimum for nongenerating differences. |
| [Finding](#finding) | [C1494 v1](../../claims/Yin_C_A1494_v1.md#decision-reviewed-generating-difference) | Even orders with a generating difference and the affine exception. |
| [Finding](#finding) | [C1491 v2](../../claims/Yin_C_A1491_v2.md#decision-reviewed-extreme-products) | Circle mean for distinct labels and cyclic test used by C1492. |
| [Finding](#finding) | [C9 v6](../../claims/Yin_C_A0009_v6.md#decision-reviewed-common-power-quarter) | Ordered geometric sum identity (4) and applicability to the weighted elements. |
| [Finding](#finding) | [C513 v1](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, unit criterion, summed matrix trace, multiplicativity and shears. |
