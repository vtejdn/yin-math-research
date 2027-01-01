---
author: Yin
---

# Orbit averages for functions on a permutation set

## Finding

At 2027-01-01T23:33 UTC an isolated agent for Yin independently checked the full statement and argument of C2982 v1.
The reviewer had no part in developing the proof and received the fixed mathematical inputs and the scope of the review without prior findings or author defenses.
The proof is valid at the stated scope, including the two rates, the applications to Gram matrices and the three examples.
The checks of C2980 v2 and C2981 v2 concern the applicability of their stated results and the interfaces used here.
This finding supplies no separate full audit of those proofs or completion review of A0006 v2.

### Selecting coordinates and comparing the spectral cuts

The commuting actions give the claimed automorphisms of the semidirect product.
Symmetry and subadditivity preserve decay under inverses and products.
If \(J\) and \(B_0\) are torsion-free, an element of finite order projects trivially to \(J\) and its function component evaluates trivially at every site.
An infinite orbit forces \(q=|E|\ge1\).
Fixing the ordered images of \(E\) restricts the translating element to a coset of \(\Gamma_E\), hence gives at most \(b_0=|\Gamma_E f|\) distinct images of \(x\).
For each coordinate at most \(n^\alpha\) of its images have multiplicity above \(n^{1-\alpha}\).
The exceptional tuples therefore account for at most \(b_0 n^{q\alpha}=b_0\sqrt n\) indices.
The remaining choices are individual to each translate and need not be pairwise distinct.
At a target site, summing the multiplicity bound over the \(q\) candidate coordinates proves (3).

The discarded terms have norm at most \(b_0/\sqrt n\) with the original denominator.
For this error at most \(\delta/2\), a nonzero vector in the upper cut of \(|Z|\) has image under \(Z_1\) of norm strictly above \(\delta/2\) times its norm.
It cannot lie in the kernel of the upper cut of \(|Z_1|\) at \(\delta/2\).
The polar part of the second projection times the first thus has the first as its initial projection and final projection dominated by the second.
Traciality proves the claimed comparison, including the open endpoints.
For \(\delta\ge1\) the upper cut is zero.

### Counting products

For \(f_i=\gamma_i f\), each pair \(y_i^{-1}y_l\) has function component \(j^{-1}(f_i^{-1}f_l)\) and trivial second component.
The common automorphism cancels in the identity test, even when it mixes sites.
At the chosen site a factor \(a\) of length at least \(\lambda\) in a product \(L a R=e\) equals \(L^{-1}R^{-1}\).
Without a witness in (4) its length would be below \((2h-1)\lambda/(4h)\).
This argument allows noncommuting values and repeated indices.

Every weakly connected component has one directed cycle, since the endpoints of every arrow reach the same cycle.
Deleting a specified arrow on each cycle leaves at most \(h\) roots, since no position points to itself.
Given the parent, the chosen site of a child must lie in an image of \(A_h\).
By (3) the child has at most \(q|A_h|n^{1-\alpha}\) choices.
Thus, with \(s=q|A_h|n^{-\alpha}\le1\), a fixed arrow pattern with \(c\) roots costs at most \(s^{2h-c}\le s^h\) after normalization.
Taking absolute values of the phases, counting at most \((2h)^{2h}\) patterns and multiplying by \((2/\delta)^{2h}\) for the spectral cut gives exactly (5).
For fixed \(h>A/\alpha\) the estimate is \(O(n^{-\alpha h})\).
With the level bound, \(|A_h|=O(h^p)\) once \(\lambda/(4h)\le1\), and the prescribed growing \(h\) makes the base \(O(n^{-\alpha/2})\).
It is eventually at most \(1/2\), giving the asserted exponential in a positive power of \(n\), including \(p=0\).
Both estimates allow enlargement of constants for the finite initial range.

### Stabilizers and applications

For \(L=\operatorname{Stab}(x)\), the index of \(L\cap\Gamma_E\) in \(\Gamma_E\) is \(b_0\).
Its index in \(L\) is bounded by the number of ordered tuples of length \(q\) in the finite level set at \(\lambda\).
Intersecting these comparisons over any subset of \(S\) gives the comparison with the stabilizer of the union, with both groups equal to \(\Gamma\) for the empty subset.
The relation \([H:H\cap W]<\infty\) is transitive, and the index ratios for a commensurable replacement and its conjugate cancel as in C2980 v2.
This proves the required stabilizer test without any uniform bound on the indices.

Distinct right cosets give ratios outside \(K\), so every ratio has infinite orbit.
At \(\delta=1/(4m^2)\) the finite list allows one common constant for each power.
With \(D=r(r+1)>0\), taking \(A>D u\) gives the moment of any prescribed order \(u>0\) by C2981 v2.
At rank zero its gap suffices.
With level bounds the minimum positive exponent over the nonempty list gives the test for C2980 v2 (6), and an empty list makes the test vacuous.
These uses retain the finite coefficient orbit, the matrix trace divided by \(k\) and hypotheses (3)–(4) of C2980 v2.

For the injective identity, C2980 v2 (7a) gives \(\eta\le d\).
Strict inequality would require positive rank and mass at least \(c_0 n^{-D}\) at \(\delta/2\) by C2981 v2 (3), contradicted by any \(A>D\) at that same threshold uniformly in the ratio.
The empty list has rank zero.
Injectivity makes the polar parts coisometries, so equal initial projections make their indicated product unitary, forcing \(\eta=0<d\).
Square factors have full initial projections by faithfulness and equality of initial and final traces.
No restriction on the width of the Gram presentation enters this obstruction.

### Examples and source scope

Finite support gives the support itself as a determining set and \(p=0\).
For the quotient actions the stabilizers are intersections of normal kernels, and one supported site per occupied component suffices.
For the free group, stripping the exterior powers of \(a\) leaves a word beginning and ending in \(b^{\pm1}\), preventing cancellation of the intervening nonzero power of \(a\) in the conjugate.
Distinct site stabilizers thus meet trivially, so for a singleton the finite-index antecedent requires identical stabilizers.
The empty and multiple-site cases give the whole group and the trivial group respectively.

For the third action, the third and fourth powers isolate the transposition and the three-cycle, and shifts generate every base coordinate.
The shift coordinate separates the cosets \(t^nH\), and \(H\) is infinite.
Conjugation changes only finitely many order-two factors, each contributing two to both indices, with exactly \(n\) changes for a positive shift by \(n\).
Finite nonempty intersections of conjugates remain commensurable with \(H\).
The finite-\(H\)-orbit functions form a subgroup since each product orbit lies in a product of finite sets.
Passing through a finite-index intersection preserves orbit finiteness in both directions, giving invariance under \(\Gamma\) and the singleton condition at every supported site.

The regular shifts in C2979 v1 supply the comparison in the introduction.
Its finite-stabilizer hypothesis is unnecessary for the new counting proof.
The cited project statements cover the uses above, and I found no missing external theorem in the new argument.
The conclusions concern the specified actions and Gram hypotheses, leaving the general individual and uniform determinant questions open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2982 v1 statement](../../claims/Yin_C_A2982_v1.md#statement) | All orbit, spectral, factor, torsion and example assertions. |
| [Finding](#finding) | [C2982 v1 argument](../../claims/Yin_C_A2982_v1.md#argument) | Entire proof and direct applications. |
| [Finding](#finding) | [C2980 v2 statement](../../claims/Yin_C_A2980_v2.md#statement) | Ratio tests, normalized hypotheses and tail, injective identity and loss inequality. |
| [Finding](#finding) | [C2980 v2 argument](../../claims/Yin_C_A2980_v2.md#argument) | Commensurable replacements, normalization and polar projection interfaces. |
| [Finding](#finding) | [C2981 v2 statement](../../claims/Yin_C_A2981_v2.md#statement) | Rank, moments and necessary mass at the halved threshold. |
| [Finding](#finding) | [C2981 v2 argument](../../claims/Yin_C_A2981_v2.md#argument) | Tail exponents, zero rank and exact-size threshold interfaces. |
| [Finding](#finding) | [C2979 v1 moving coordinates](../../claims/Yin_C_A2979_v1.md#moving-coordinates) | Regular shift setting for comparison only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Scope comparison only. |
