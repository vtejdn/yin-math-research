---
author: Yin
---
# Affine covers for three character projections and the order eight case

## Finding

On 2026-12-16T16:31 UTC an isolated agent for Yin independently checked the entire statement and argument of [C806 v1](../../claims/Yin_C_A0806_v1.md#decision-initial) at Git blob 95b0d973973ce176730f20357dfc7cef94289cdc.
The reviewer took no part in developing the proof and received no development discussion or author defense.
The first findings were formed from the fixed mathematics and the scope of [A0005](../../tasks/Yin_T_A0005_v1.md#contract) before consulting Claim assessments or the earlier review of the motivating projection test.
All four assertions hold under the stated hypothesis on every finite subgroup.

### Matches and slicing

Two involutions with product of finite order generate a finite subgroup and hence commute here.
In particular, if an involution commutes with its conjugate by \(u\in F\), it commutes with \(u\) by (2).
For \(h'=ahb=h^a ab\) in \(H\), squaring gives commutation of \(ab\) with \(h^a\) and hence with \(h\).
Then \(h^a\) commutes with \(h\), so \(h'=hab\).
This proves the double coset assertion on either side and gives a unique partner class for each matched class.
For fixed representatives two matching points give \(h^{uu'}=hzz'\), which commutes with \(h\).
Thus \(uu'\in A_x\) and \(z=z'\).
Conversely \(A_x\) preserves the match.
Changing representatives multiplies the shift by the same intersection factors, so character compatibility preserves the sign.
For each label at \(u\) there are \(|H\cap F|\,|K\cap F|\) pairs of representatives, each determining a unique middle element \(huk=zu\).
This gives (4), including its normalization, and translation tests the entire support.

In (5) the relation \((XY)^{d'}=XY\) gives \(YX^{d'}=XY^{d'}\).
Consequently the commuting pair in \(K^u\) gives \((XX^g)^2=Y^{d'}Y^d\).
Conjugation by \(g\) fixes the right side and inverts the left, so \((Xg)^8=1\).
Now \(g\) centralizes both representatives, and \(Y^{d'}=Y^d\).
Since \(d\) fixes both \(X\) and \(X^{d'}\), it fixes \(YY^d\), which it also inverts.
Thus \(d,d'\) centralize \(Y\) and both representatives.
The shifts multiply, as do the signs, including for equal or zero labels.
At each point a negative sign pairs off opposite contributions by translation in the matching subspace.
Without one the sum is positive since the zero label always occurs.

The commuting product \(\widetilde W A_W\) has order \(2^{\dim W}|A_W|\), proving the rank bound.
Membership in every \(A_x A_{y_i}\) makes \(h^u\) centralize the representatives of all \(y_i\) and \(H\cap F\), so it centralizes \(h\) and (2) applies.
On a slice avoiding nonzero labels of \(W\), two matches from one class have difference in \(W\) and point product in \(A_W\), so (5) forces identical labels.
Intersecting directions with \(A_W\) is independent of the lift by \(A_x\cap A_y\le A_{x+y}\).
The common translation cancels in point products, preserving (5) without signs, and the loss of rank is exactly \(\dim W\).
Restriction or passage to the quotient therefore preserves the corresponding tight flag.
Dimensions zero and one exclude a cover directly, and in dimension two without a tight line the union has size at most \(3|F|/4\).
Inversion exchanges the outer groups.

### Four directions

Three directions in a plane would put two differently directed lines in the same plane coset, forcing intersection.
For independent directions \(D_iD_j\) meets \(A_l\), so dependence of the three labels would contradict (5).
The common kernel bounds the label rank by three.
Thus four labels sum to zero.
The product of two distinct members of \(B_j\) cannot normalize \(B_j\), since a positive power would centralize both factors while either inverts it, contradicting infinite order.
Transitivity excludes individual members as well.
If \(z_j\in A\), the two cosets in (7) show that each other \(h_i\) normalizes \(B_j\), forcing \(h_j\) to do so by the label sum.

Otherwise the shifts lift the directions and their product belongs to \(A\) by the partition of the quotient.
Moving \(g_i,g_j\) to the right in (7) gives (8) since \(g_lg_i\equiv g_jg_k\bmod A\).
Swapping \(i,l\) in \(h_lh_iX_j(k)\) gives the first line of (9).
Conjugating the indicated instances of (8) by \(g_k,g_i\) gives the two consecutive factors \(h_iX_l(j)\) and \(X_i(j)h_l\).
Both commute with \(h_j\).
The three other indices exhaust the three nonidentity cosets modulo \(A_j\), so translation gives cyclic equality of \(abc,bca,cab\) for every distinct triple in \(B_j\).
Then \(b\) fixes and inverts \((abc)^2=(bc)^2\), impossible.
The abstract example partitions the eight points, with pairwise trivial direction intersections and zero direction at sums of distinct nonzero labels with nonempty domains, so it passes the unsigned slicing conditions.

### Order eight

If \(f=8\) and \(PQR=0\), slicing forces both quotient dimensions to be three and the rank on each plane to be three.
Hence distinct simultaneous nonzero matches have trivial shifts.
After translating an overlap to the identity, a common subgroup of dimension three gives at most four negative domains through that point, covering at most five points.
In dimension two the corresponding bound is three points.
Outside this common plane \(yx=Tw\), with \(w\) centralizing \(T\) and \(T\) of infinite order since commuting outer generators would give a subgroup of order sixteen.
Each matching \(v\) inverts \(yx=x^vzx\) and thus \(T^2\).
Such elements occupy at most one coset of a proper centralizer in \(F\), giving at most four additional points.

For disjoint domains, (10) follows by conjugating the two \(H\)-labels by \(u\).
If the six exterior points have trivial shifts, the graph on the three nonzero quotient classes has neither loops nor a vertex of degree two.
Either would make an endpoint commute with its own conjugate, since the two other classes generate the quotient and \(k_i\) centralizes \(K^g\).
At most four exterior labels can occur, excluding one line and the two-line case with trivial shifts.
For (11), \(k_jg_j\) centralizes neither \(k_i\) nor \(k_j^g\) by distinct directions and (2).
Commutation with their product would give \(k_i k_i^{g_j}=(k_jk_j^g)^2\), fixed and inverted by \(k_j\).
This contradicts infinite order and proves (11).
With two lines, translating the line with nontrivial shift by the other direction gives two distinct singleton labels whose conjugates span a plane meeting the forbidden plane nontrivially.

With three lines and \(z_j=1\), the two basis expansions at a singleton imply that \(h_j^\alpha(k_j^u)^\beta\) normalizes \(B_j\).
Its two possible factors are distinct members, so both exponents vanish and only one singleton label is available.
With all three line shifts nontrivial, the second singleton differs by \(g_1g_2g_3\).
Each \(ug_i\) lies on another line, and a reversed pair would place \(ug_ig_j\) on two lines.
Thus (10) and (11) exclude all three coordinate planes for each singleton, leaving the same unique label for both.
Four lines were excluded above.

### Sources and scope

I checked [C800](../../claims/Yin_C_A0800_v1.md#coset-equations) and the corresponding [rank check](Yin_R_A0752_v1.md#cosets-and-moments) for the motivation only.
Here all character values are real and the largest finite subgroup order equals the least common multiple.
If the triple vanished, the kernel of \(QPQ+1-Q\) would contain the nonzero range of \(QR\) and be a proper subspace of the range of \(Q\) since \(PQ\ne0\), giving trace strictly between zero and \(1/f\).
C806 proves its own matching criterion and uses no external theorem requiring source verification.
I found no missing attribution or unresolved input.
This excludes the specified zero product at order eight and leaves the general matrix question open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0806_v1.md#statement) | All four assertions with the full finite subgroup hypothesis and adjacent character conditions. |
| [Finding](#finding) | [Matching equations](../../claims/Yin_C_A0806_v1.md#the-matching-equations) | Double cosets, domain and sign independence, and normalized coefficients. |
| [Finding](#finding) | [Products](../../claims/Yin_C_A0806_v1.md#products-of-matches) | Two-point implication (5), multiplication of signs and equivalence (1). |
| [Finding](#finding) | [Slicing](../../claims/Yin_C_A0806_v1.md#slicing-at-a-tight-subspace) | Both centralizer assertions, descent, flags, small dimensions and symmetry. |
| [Finding](#finding) | [Disjoint lines](../../claims/Yin_C_A0806_v1.md#disjoint-lines-and-conjugation) | Independence, normalizers, identities (6) through (9), the four-line contradiction and abstract example. |
| [Finding](#finding) | [Order eight](../../claims/Yin_C_A0806_v1.md#order-eight) | All overlap dimensions and disjoint partitions, including (10) and (11). |
| [Finding](#finding) | [C800](../../claims/Yin_C_A0800_v1.md#decision-reviewed-three-projections) | Character conventions and the small-kernel implication of (1) as motivation only. |
