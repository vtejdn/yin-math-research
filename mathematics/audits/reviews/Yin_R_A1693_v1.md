---
author: Yin
---
# Perfect kernels, short relations and the marked motion lift

## Finding

At 2026-12-24T18:06 UTC I independently checked the full [initial proposal](../../claims/Yin_C_A1733_v1.md#decision-initial) and found the proof valid, including the marked application.
I reviewed it in an isolated agent context with no role in its development.
I received the fixed proposal, access to the necessary mathematical inputs and the governing rules, without development dialogue, defenses or prior findings on the proposal.

### Kernel and actions

Finite index of \(D\) and torsion-freeness of \(F\) give a nonidentity element of \(L\), including when \(b=1\).
In a conjugation \(t d s d^{-1}t^{-1}\) the connector \(d\) need only avoid the inverse last letter of \(t\), the inverse first letter of \(s\) and the last letter of \(s\).
Four available letters suffice.
Both \(v\) and \(v^{-1}\) start with \(c\) and end with \(c^{-1}\), so all joins in the commutator survive.
Conjugation preserves \([L,L]\) and inserts the entire reduced test string.

Each signed batch sums to zero, so \(R_j\equiv u_j\bmod [L,L]\) and \(P\le N\).
The images of the \(u_j\) lie in \([K,K]\), which is normal in \(Q\), and their normal closure is \(K\).
This argument allows redundant normal generators.
Every action of degree at most \(b\) extends by fixed points to degree \(b\), so its pullback kills \(D\) and therefore identifies \(R_j\) with \(u_j\).
In a coset action this puts \(K\) in the core of the subgroup.
The quotient correspondence preserves index, and the same perfect kernel has trivial image under every homomorphism of that subgroup to a solvable group.

### Graph and source check

I verified the cited statements and their applicability against Gruber, arXiv:1210.0178v2, matching the edition in [U001](../literature/Gru15/Yin_U001.md#gru15-u001).
I accept these external results at the scopes below without a fresh audit of their proofs.
I found no missing source for the steps used here.

Under Definitions 1.1–1.3, a reduced path containing a displayed run with both flanks fixes its occurrence even across different circles and reversed readings.
The flanks force maximality, the magnitude identifies the run, and the sign fixes its direction.
Meeting three displayed runs forces both flanks of the middle one, also across the circular join.
Thus any piece in a simple cycle \(\gamma\) has length at most \(2.5D_0<|\gamma|/6\).
Lemma 2.3 gives \(C(7)\) before identifying maps by automorphisms.
Finiteness and \(Gr(7)\) give hyperbolicity by Theorem 2.16.
Theorem 2.18 and Corollary 2.19 use \(C(6)\), which follows directly from \(C(7)\), and the aspherical complex uses one cyclically reduced loop generator per component.

Lemma 4.1 on pp. 25–26 uses ambiguous graph notation, but its application in the proof of Theorem 4.3 on p. 26 explicitly maps each component into the Cayley graph of the full union.
Only injection within one circle is needed.
Every test string lies on a proper arc and hence survives, including the length-four commutator even for \(r<4\).
This excludes both exceptions in Theorem 3.1.

### Marked quotient

I checked the [specific motion pair](../../claims/Yin_C_A1732_v1.md#an-explicit-target-for-a-marked-quotient) directly.
The squares give the even signs and the underlying permutations generate \(S_3\).
The fourth powers translate by \(4e_0,4e_2\), and their conjugates generate \(4\mathbb Z^3\) inside the translation lattice.
The finite multiplication and conjugation tables therefore collect words to a unique lattice element and quotient representative, including inverses.
Changing to the generating pair preserves finite presentability, and the commutator of fourth powers is nontrivial in the free group and trivial in \(M\).

A nonzero character on a finite-index subgroup restricts nontrivially to its full-rank translation lattice.
The resulting covector has orbit size at least \(24/4=6\) by the cyclic stabilizer bound.
An infinite planar linear image would give a character at index at most two.
For a finite planar linear image with infinite translations, the linear kernel would fix a nonzero covector.
Normality and irreducibility then force its image in the signed rotation group to be trivial, making that group a quotient of a finite planar linear group, impossible by the same order bound.
For \(b\ge5\) the subgroup correspondence and perfect kernel transfer the character exclusion, and solvability of the planar isometry group transfers the planar exclusion.

The third translation pairs to \(2\) with the fixed vector of \(Y^{-1}X\), so all three motions have infinite order.
The linear orders \(4,4,3\) leave only B6 in the [C1728 dichotomy](../../claims/Yin_C_A1728_v1.md#statement) after normalization.
There the third score has first half \((1,1,0)\), summing to zero around \((0,4,5)\) and its antipode, forcing finite third order.
Normalization preserves the unordered motion orders.
Thus the torsion-free lift has the first outcome, giving injectivity and the lower bound \(\log 1=0\) for the logarithmic determinant of the marked trinomial.
I used the established C1728 dichotomy and its consequences without rerunning its computation or reviewing unrelated cases of C1732.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1733_v1.md#statement) | All ranks, lists and bounds as stated, including the marked two-generator conclusion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1733_v1.md#argument) | Whole construction, cancellation, applications of Gruber and transfer through the motion quotient. |
| [Finding](#finding) | [Motion input](../../claims/Yin_C_A1732_v1.md#decision-initial) | Explicit target, character and planar exclusions, and all-infinite selection for this marking. |
| [Finding](#finding) | [C1728](../../claims/Yin_C_A1728_v1.md#decision-reviewed-solid-motions) | Application of the irreducible dichotomy, B6 scores and first outcome. |
| [Finding](#finding) | [U001](../literature/Gru15/Yin_U001.md#gru15-u001) | Graphical conditions and per-component injection, checked against Definitions 1.1–1.3 and Lemmas 2.3 and 4.1. |
| [Finding](#finding) | [Gruber, p. 15](../../literature/pdf/Gru15--arxiv-v2.pdf#page=15) | Theorem 2.16 for a finite graph. |
| [Finding](#finding) | [Gruber, p. 16](../../literature/pdf/Gru15--arxiv-v2.pdf#page=16) | Theorem 2.18 and Corollary 2.19 for the circle presentation. |
| [Finding](#finding) | [Gruber, p. 20](../../literature/pdf/Gru15--arxiv-v2.pdf#page=20) | Theorem 3.1 with the two exceptions excluded. |
