---
author: Yin
---

# Independent review of the eigenvalue \(1/3\) and determinants \(3^{-m}\)

## Finding

I independently reviewed the whole [candidate](../../claims/Yin_C_A0465_v1.md#decision-rational-eigenvalue) for Yin at 2026-12-13T17:05 UTC.
The unfiltered file had Git blob hash `780271a84596e63dc7652565d134806428cd4939`.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed input and scope without the proposers' dialogue, defenses or previous findings.
I formed my first findings from the candidate, the Task contract and the mathematical inputs before consulting the earlier assessment and review of C463.

**Mathematical verdict.** The proof establishes both statements for every admissible input to C463.
The cited characteristic-three results give existence at the stated scope.
The eigenvalue \(1/3\) has von Neumann multiplicity exactly one over the extension, and the injective matrices on the original group have finite logarithmic determinants \(-m\log 3\).
Both families have unbounded coefficient norm.
These results leave the individual finiteness and bounded-complexity questions in A0006 v2 open.

### Input, groups and the relators

I checked the input to C463 against Mghirbi and Douglas, arXiv:2611.04599v1, version 1.0.3.
At \(p=3\) the two colours supply the sign and only the exceptional root paired with itself contributes the extra unit in the intersection count.
The roots are fixed before sampling.
Proposition 7.9(c) allows any fixed triple of bounds after fixing the positive tolerance.
Thus rounding the upper bounds up, choosing \(1/u\) below that tolerance and recomputing the triple preserves the existence argument of Corollary 7.10.
Each test is finite by the length bound and the computable constants of (2) in that paper.
Theorem B applies to any passing graph, giving root protection and a finite aspherical complex with the presentation of §3.1, hence torsion-freeness as in the proof of Theorem C.
The second root component has another vertex by the degree and girth bounds.
Its non-root labels are nonidentity, with repetitions allowed.
Reversing a common step cancels the opposite signs while preserving \(g_xh_y^{-1}\), giving \(XZ=0\) and \(-XY+1=0\) modulo three.

In C463 each retraction exponent on the indicated subgroup exists since \(s_i\) has infinite order.
It vanishes on \(t\), so opposite central twists are inverse automorphisms even for repeated \(s_i\).
The HNN embeddings preserve \(H\times\langle t\rangle\).
Starting with \(CZ=Z\), the two mixed products in the recursion vanish by \(aw=fb=0\), and \(ab=1\) gives the new product \(z_i fwz_i^{-1}-tfw\).
The commuting differences kill every listed term of \(Z-1\).
The remaining power of \(1-t\), increased to exponent \(n\), equals \(1-t^n\) in characteristic three.
The recursion for \(f\) stays in the ideal of \(C\) throughout.
This verifies (3) and \(c\in(C)\) without using the determinant conclusion of C463.

In \(K\), conjugating a square to its inverse also makes the inverse conjugation invert that square.
The relators give \((ba)^2(ab)^2=b a^{-1}b^2 a b=1\), so conjugation by either generator inverts \((ab)^2\).
The three commuting squares generate a normal subgroup of index at most four.
Their affine translations are independent, and the four distinct linear parts separate the cosets.
The odd displacement along each nontrivial linear part's fixed axis survives addition of an even translation, so the square of each such element is a nonidentity translation.
This checks faithfulness and torsion-freeness.

In (5) both pairs of cyclic maps are isomorphisms onto infinite cyclic subgroups, including the maps onto \(\langle x^2\rangle\).
The HNN normal form of Diekert and Weiß, arXiv:1307.8297v3, applies successively to each extension in C463 and (5).
Choose a reduced representative of minimum stable-letter length in its conjugacy class.
If the minimum is positive, a pinch between successive copies would shorten the representative after cyclic rotation.
All positive powers then keep positive reduced length, excluding new torsion.
The intervening direct product preserves torsion-freeness and the required commutation of \(H\) with \(K'\).
Only finitely many generators and relations are used.

The right suffixes of \(ba^2b^{-1}a^2\) give the first column of (4), with the negative letter contributing \(-b^{-1}a^2\) to the lower entry.
Exchanging \(a,b\) and the two rows gives the second column.
Thus the row product vanishes and augmentation gives \(4I_2\).
On cyclic cosets the multipliers \(1\pm z\) have null zero sets.
Consequently the row has dense range and kernel dimension one, while \(W_{11}\) is injective since both \(a\) and \(b^{-1}a^2\) have infinite order.
The first column therefore has rank one by polar decomposition, attaining the upper bound for \(W\) in the final group.

### Two-sided multiplication and lifting

Right multiplication removes the group units from the two off-diagonal entries.
Conjugating by the inverse stable letters then puts \(a-1,b-1\) in \(J\), so \(W_{11}\) represents \(4=1\) in the quotient and \(J\) is the whole ring.
Inserting this expression for the unit into \(C^2=C\) gives (6) because its coefficients lie in the commuting factor.
Separately, conjugating \(c\) by the last two stable letters puts \(1-a,1-b\) in \(\mathcal I\).
Thus (6) can be substituted into each entry of \(I_2-W\).
These finite ideal computations yield word sums by expanding products and differences of words, using \(g^{-1}-1=-g^{-1}(g-1)\).

In the term with indices \(h,k\) the inner coefficient is \(CX^h W_{i_h j_k}Y^k C\).
Only \(W_{i_h j_k}\) needs to commute with \(X,Y,C\).
Cancellation of \(XY\) leaves a positive power against \(XC=0\) or \(CY=0\) for distinct indices and gives \(CW_{i_h j_h}C\) for equal indices.
The same strict inequality \(h<N\) kills each mixed term with the leading powers.
The exterior factors \(\alpha_h,\beta_k\) stay in order, and the leading product restores \(W\).
This proves \(PWQ=I_2\) even if matrix positions repeat.

The sums of absolute coefficients before collecting words dominate the operator norms, so the specified scalar shifts preserve the residues and give inverse norms at most \(1/2\).
The lifts therefore preserve rank by surjectivity on the right and polar decomposition on the left.
Since \(S^*S\equiv I_2\), the division giving \(T\) is integral.
For this and the later division of \(D\), enumeration of proved equalities terminates once every class sum is divisible by three, a condition preserved by further mergers.
The equality \(\langle S^*S\xi,\xi\rangle=\|S\xi\|^2\) gives the asserted eigenspace and its dimension \(2-1\).
Clearing denominators at \(1/3\) in a monic polynomial of degree \(d\) would give \(1=0\) modulo three after multiplying by \(3^d\).
The same vectors give eigenvalue \(3^{-m}\) for the powers.
An integral nonzero column gives \(\|W\|\ge1\), so \(\|S\|\ge4\) and selfadjointness gives \(\|T^m\|_{\ell^1}\ge\|T\|^m\ge5^m\).

### Determinants on the original group

Here \(c\) is central in \(\mathbb Z[G_0]\).
The four entries of \(LR\) reduce to \(c,0,0,c\) in row order.
Thus \(D/3\) is integral and telescoping gives \(LRQ_m=c^m I_2-D^m\), including the case \(m=1\) when the sum reduces to \(I_2\).
Left elimination by the lower shear with entry \(-3^{-m}L\) and right elimination by the upper shear with entry \(-3^{-m}RQ_m\) give diagonal blocks \(3^m\) and \(-3^{-m}c^m I_2\).
The nonconstant Fourier moments of \(t^n\) vanish by infinite order.
Its Haar law gives injectivity of \(c\), and the single unit-circle root of \(1-z\) gives integrable logarithm of mean zero.
This proves injectivity of the diagonal operator and hence of \(A_m\).

I checked the bounded multiplicativity argument in FK52-U001, including the positive sandwich approximation for operators without bounded inverse.
It applies in the finite matrix algebra with its normalized trace, and multiplying logarithms by three gives the sum trace.
Each shear is conjugate to its inverse by a diagonal sign and has positive determinant, hence determinant one as in HS07.
The two equal scalar blocks of the complement therefore contribute \(-2m\log 3\) against \(m\log 3\) from the pivot.
Injectivity makes omission of zero immaterial, and the pivot contributes \(3^m\) to the coefficient norm.

### Source coverage and limits

I found no missing substantive source input.
I checked the cited HNN and graph statements and accept them at the scope used above.
I compared the Promislow presentation with Gardam's right-conjugation convention and the local calculations with C252 and C434.
Neither stronger rank results nor a rational realization theorem from those claims is needed.
I used the bounded analytic source units, checking also HS07 (2.60)–(2.62) and Luc22 (1.2) in the indicated editions.
I did not re-audit the complete external proofs, verify a formalization or execute the graph search.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0465_v1.md#statement) | Every admissible input, existence, (1), (2), and both coefficient growth claims. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0465_v1.md#argument) | Whole proof from the modular input through rank, integrality, growth, injectivity and determinants. |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0465_v1.md#decision-rational-eigenvalue) | Exact candidate and selected inputs before adoption. |
| [Finding](#finding) | [Task contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, norm and limits of the result for both lower-bound questions. |
| [Finding](#finding) | [C463](../../claims/Yin_C_A0463_v1.md#decision-reviewed-fixed-prime) | Hypotheses, existence of data, presentation, central infinite-order coordinate, (4)–(5) and exact division. |
| [Finding](#finding) | [Graph selection](../../claims/Yin_C_A0463_v1.md#obtaining-the-initial-data) | Rounding, termination, root protection and signed identities. |
| [Finding](#finding) | [R405](Yin_R_A0405_v1.md#finding) | Compared the earlier finding on the unchanged graph, group and recursion after initial findings. |
| [Finding](#finding) | [Graph criterion](../../literature/pdf/MD26.pdf#page=5) | MD26 v1, Theorem B and §§3.1–3.2, pp. 5, 9–10. |
| [Finding](#finding) | [Characteristic three](../../literature/pdf/MD26.pdf#page=28) | MD26 v1, pp. 18, 24, 28–30, Lemmas 6.1 and 7.2, Proposition 7.9, Corollary 7.10 and Proposition 7.11. |
| [Finding](#finding) | [HNN normal form](../../literature/pdf/DW13--arxiv-v3.pdf#page=24) | DW13 v3, pp. 22–25, Proposition 3.3, Corollary 3.9, Example 3.12 and Remark 3.13(ii) for embeddings and reduced powers. |
| [Finding](#finding) | [Bounded multiplicativity](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Finite tracial adaptation including bounded injective inputs without bounded inverse. |
| [Finding](#finding) | [Triangular factorization](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Invertible block shears and their determinants. |
| [Finding](#finding) | [Shear calculation](../../literature/pdf/HS07--author.pdf#page=22) | Author edition, Proposition 2.24, pp. 22–23, bounded case. |
| [Finding](#finding) | [Circle formula](../literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) | Integrability and agreement of the two conventions on injective inputs. |
| [Finding](#finding) | [Jensen formula](../../literature/pdf/Luc22.pdf#page=3) | ArXiv v2, (1.2) for the root at one. |
| [Finding](#finding) | [C252](../../claims/Yin_C_A0252_v1.md#the-promislow-group-and-the-index-four-subgroup) | Promislow presentation and rank discrepancy with the reversed conjugations checked directly. |
| [Finding](#finding) | [Right coefficients](../../claims/Yin_C_A0252_v1.md#relator-columns-and-a-single-cyclic-pivot) | Ordered suffixes and row relation. |
| [Finding](#finding) | [Gardam](../../literature/pdf/Gar21--arxiv-v4.pdf#page=4) | ArXiv v4, §3.1, presentation and index-four subgroup for comparison. |
| [Finding](#finding) | [C434](../../claims/Yin_C_A0434_v1.md#from-a-one-sided-inverse-to-a-single-intermediate-column) | One-sided cancellation identities and their use on both sides of \(W\). |
