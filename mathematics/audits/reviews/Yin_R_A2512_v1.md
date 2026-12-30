---
author: Yin
---
# The two conditional determinant conclusions in C2532 v2

## Finding

On 2026-12-30T10:32 UTC the isolated agent who conducted R2510 performed a targeted independent recheck for Yin.
The reviewer participated in neither the original proof development nor the revision.
I first reread [R2510](Yin_R_A2510_v1.md#finding), including its unresolved implication, then read the whole revised statement and argument against v1 and rechecked the affected chain against C413, C1108 and the A0006 v2 contract.
I received no author defense or development discussion.

**The entire statement and argument of C2532 v2 pass at the revised scope.**
The sole mathematical change separates the two consequences for torsion-free groups in the statement and their justifications in the argument.
The earlier objection remains valid for the stronger conjunction in v1.

### Unchanged coverage

I reuse the independent checks in R2510 of the fixed matrix and its group, the eigenspace identification, the rank comparison and the obstruction for coincident eigenspaces, including their unchanged project inputs at the scopes bound there.
In particular \(4(r_8-r_7)\le3\) forces equal ranks if both are integers.
In that case a real square root would split a regular eigenspace of odd trace dimension into conjugate spaces of equal dimension.
Otherwise a stacked integral matrix already has noninteger nullity.
The separate real coinvariant calculation of dimension \(9+12=21\) rules out a root when all three top eigenspaces coincide, including \(H_0=H_1\).
These arguments still allow arbitrary embeddings, \(z=e\) and a real predecessor without normality or sign restrictions.

### From the rank failure to the two examples

Assume (1) holds and \(G\) is torsion-free.
The two named copies of \(J\) remain embedded in the recursive torsion-free quotient because their composites with the map to \(G\) are the given embeddings.
The finitely many label equalities suffice for both identities, since the total coefficient on each identified class vanishes in the difference.
Thus the rank comparison works anew in the quotient.
The universal embedding of C413 and right coset decomposition then give a complex noninteger nullity on a finitely presented torsion-free group.
This passage requires no assertion that taking a quotient preserves a nullity.

The finitely presented implication of C1108 now gives failure of individual determinant class on a finitely presented torsion-free universal group.
With the contract's quantifiers this supplies one square integral matrix \(X\) with \(\mathcal P(X)=-\infty\).
The positive spectral measure of \(X^*X=|X|^2\) is the pushforward of that of \(|X|\) by \(t\mapsto t^2\) on \((0,\infty)\), with the same summed trace.
The positive logarithmic part is finite by boundedness and finite total trace, so \(\mathcal P(X^*X)=2\mathcal P(X)=-\infty\) also in this extended case.
This gives the first integral Gram matrix and leaves its kernel unrestricted.

The same complex nullity failure also witnesses failure in the class of all torsion-free groups.
The other conditional conclusion of C1108 supplies an injective positive integral Gram matrix of determinant zero on a finitely generated torsion-free group.
Its logarithm is \(-\infty\).
The two groups need not agree, and the second application requires no recursive presentation of the group carrying the injective example.

### Scope

The cited project statements suffice for the revised applications.
I checked these applications without a new audit of the underlying proofs of C413 and C1108 or the background searches.
Neither existence of a predecessor for different embeddings nor an unconditional answer to the torsion-free questions of A0006 v2 follows here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2532 v2 statement](../../claims/Yin_C_A2532_v2.md#statement) | All quantifiers, obstruction and separate conditional conclusions. |
| [Finding](#finding) | [C2532 v2 argument](../../claims/Yin_C_A2532_v2.md#argument) | Whole argument by comparison and reuse of unchanged independent coverage, with the affected chain rechecked. |
| [Finding](#finding) | [R2510](Yin_R_A2510_v1.md#finding) | Prior gap and independent coverage of unchanged mathematics and direct applications only. |
| [Finding](#finding) | [C2532 v1 statement](../../claims/Yin_C_A2532_v1.md#statement) | Comparison of the original and revised conclusions. |
| [Finding](#finding) | [C2532 v1 argument](../../claims/Yin_C_A2532_v1.md#argument) | Identification of the unchanged proof and the replaced implication. |
| [Finding](#finding) | [C413 quotient and embedding](../../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Passage to finitely presented torsion-free failure. |
| [Finding](#finding) | [C1108 statement](../../claims/Yin_C_A1108_v1.md#statement) | Distinct hypotheses and conclusions for the two witnesses. |
| [Finding](#finding) | [C1108 consequences](../../claims/Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences) | Scope of the two conditional implications. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Individual finiteness, integral matrices, omitted zero and group classes. |
