---
author: Yin
---
# Separating the arithmetic groups from the triangle lift and testing one column

## Finding

On 2026-12-31T05:48 UTC I independently reviewed the whole statement and argument of [C2681 v1](../../claims/Yin_C_A2681_v1.md#statement) for Yin.
I had no part in developing the proof.
I read the claim, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs cited below in isolation, without prior findings or development discussions.
The construction and the conditional implication hold at the stated scope.

### A single choice for all scales

The [enumeration in C1222](../../claims/Yin_C_A1222_v1.md#one-fixed-pair-of-generators) uses component words, so deleting the arithmetic factors computes the projected list without testing equality in a quotient.
Both bases are torsion-free and recursively presentable.
In a reduced word in the \(u_i\), collecting consecutive equal indices leaves nontrivial \(w_i^{-1}w_j\) between successive nonzero powers of \(b_3\).
Projection to the free factor therefore proves freeness of both target lists even with repeated or trivial projected coefficients.
The HNN normal form embeds the bases and the tree action rules out torsion.
The map on the bases respects every stable-letter relation and fixes the embedded triangle lift, where \(a^2\) has infinite order by [C560](../../claims/Yin_C_A0560_v1.md#a-relator-matrix-with-unimodular-augmentation).

The universal group in [C413](../../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) covers both recursive presentations.
The first coordinate of the map into \(U\times U\) gives injectivity, and the second realizes exactly \(i'p_0\).
The product is finitely presented by adding the finitely many commutations between generating lists, and its first factor preserves the required universality.
Projecting the entire marking preserves its length and hence all exponents in [C561 (4)](../../claims/Yin_C_A0561_v1.md#the-two-lists).
Each marked term \(g_i h\) becomes its projected counterpart, and all auxiliary terms agree.
Thus the map descends through the amalgam, whose vertex embeddings preserve injectivity on the triangle lift.
The [finite presentation and torsion conclusions](../../claims/Yin_C_A0561_v1.md#statement) apply on both sides and persist on adjoining the free factor by the identity.
This proves the simultaneous assertion for the chosen embeddings.

The words \(v_0^{-1}u_i v_0u_i^{-1}\) remain balanced under any fixed substitution, with length \(O(1+\log i)\).
The polynomial index bound thus preserves the \(O(\log P)\) cost per label at scale \(P\).
Right cosets give copies of each original convolution operator and preserve its trace law at the identity.
The pencil size bound and the summed trace estimates of [C1222](../../claims/Yin_C_A1222_v1.md#prescribing-all-depths-together) therefore still apply.
In [C1484](../../claims/Yin_C_A1484_v1.md#effect-on-the-whole-list) the same \(M/(DL)=O(L^{-\eta})\) and \(l_g=O(L^{\eta/4})\) give \(N l_g/(DL)=O(L^{-\eta/2})\).
The [C2006 input lift](../../claims/Yin_C_A2006_v1.md#the-finite-input-columns) tensors the original unit entry with the triangle column and keeps its first coordinate \(a-1\) through the auxiliary equations.

### The scalar implication

Use the [section of C2575](../../claims/Yin_C_A2575_v1.md#the-full-section) with distinct input positions and finite rational group sums.
If two displacements agree, any \(y\in P\) lies in \(F x^{-1}y\) for some \(x\in F\) different from \(y\).
The two parallel edges there form a closed walk forcing equality of the label values at \(y\).
Consequently distinct collected terms of \(Y\) have distinct projections in \(P\).
The coordinatewise map commutes with shifts and fixes these projections, so \(Y\) survives.
At the distinguished position the image of \(X\) contains a translate of the nonzero difference \(\rho(a)-1\), with no other input at that position.
Both free letters in \(h=2-\zeta_1-\zeta_2\) map to the identity, so \(h^m\) maps to zero for every positive integer \(m\).
This gives two nonzero rational factors with zero product in a torsion-free group, since any torsion element projects trivially in \(P\) and then has all coordinates trivial.
Neither injectivity of \(Y\) nor estimates on \(E\) enter this argument.

The proof uses only (1) for the larger coordinate group.
In the subgroup case the path products in C2575 place the representatives in \(J=H_0^P\rtimes P\).
Since \(Y,X\in\mathbb QJ\) and \(h\) is supported in \(J\), restricting coefficients to \(J\) sends \(Eh^m\) to \((E|_J)h^m\) even if \(J\) is not normal.
The map on \(H_0\) suffices.

The nonzero left factor has a nonzero kernel containing the range of the nonzero right factor and has positive rank itself.
Faithfulness gives nullity strictly between zero and one, so the [determinant implication of C2680](../../claims/Yin_C_A2680_v1.md#independent-coordinates) applies.
An integral matrix with logarithmic integral \(-\infty\) on a possibly different torsion-free group also violates a uniform bound at its own finite complexity and for its formal template.
No occurrence of the divisibility or resolution of the contract follows here.

The cited project inputs cover the required results at the indicated interfaces.
I found no missing direct source and did not re-audit external sources or the proofs underlying those inputs, including the passage from failure of strong Atiyah to divergence used in C2680.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2681_v1.md#statement) | All quantifiers, simultaneous choice, circuit estimates, single-column implication and both extensions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2681_v1.md#argument) | Entire proof and direct input applications, including the conditional determinant consequence. |
