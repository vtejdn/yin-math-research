---
author: Yin
---
# Independent review of negative relations and cyclic returns in C2877

## Finding

At 2027-01-01T05:15 UTC a separate agent for Yin independently checked the full statement and argument of C2877 v1.
The reviewer had no part in proof development and received the fixed mathematical inputs listed below without prior findings, assessments, development discussion or author defenses.
The argument supports (1)–(4) and the stated refinements.
There is a local cross-reference slip in the inspected text of [Circle characters](../../claims/Yin_C_A2877_v1.md#circle-characters).
The limit of the correlation lower bounds gives (3), whereas the last sentence of the paragraph defining \(u_N\) refers to (2).
The derivation of (2) is independent of that limit.

The sign comparison on a tree of diameter \(D\) uses at most \(D\) letters for coincident lifts and \(D+1\) for adjacent images.
For each fixed letter the tree edges pair subsets of the two fibers bijectively, so the product of the fiber norms dominates their total weight.
At degree four the neighbor sums are \(27,18,9,3\) at the four depths.
At degree eight a negative edge must join opposite leaves, with unique lifts since any other lift would give a negative return of length at most three or duplicate a label at one center.
With \(r\) such edges the image form of \(X\) is at most \(-6+2r\).
Injectivity forces \(r\ge4\), and the negative edge identifies the return through the prescribed oriented central edge uniquely.

I checked the reduced products before evaluation in the group, including complete cancellation of the shorter factor.
The degree \(d\ge10\) test gives \(-\tau P_3>d(d-9)/3\).
At degree six the constant \(36\) and nonnegative lower return counts force \(-\tau P_5>36\), with at most ten words per class.
At degree four, excluding relations of either sign through length five, I recovered the coefficients \(648,96,44,12,4\) in degrees \(0,6,7,8,9\).
Torsion-freeness would make a proper root of such a return a relation of length at most four, and reflection would force a self-inverse letter or adjacent cancellation.
The orbit sizes \(2i\) and two possible outer conjugating letters in lengths eight and nine give coefficients \(1440,728,192,72\) before division by four.
If the first negative length is eight, three negative classes by length nine contribute at most \(144\) to (2).

For (3) the lower bound per normalized correlation is \((2N/\sqrt3)/(1+4N/3)\), tending to \(\sqrt3/2\).
The comparison is needed only when both signed real parts are positive.
The coprime height test includes a zero height, and at sum six the derivative is \((t-l)\sin(\pi/6)\ne0\).
For (4) the cyclic approximation at \(z=\sigma\) gives the overlap \(\sigma^k(1-|k|/N)_+\) for each fixed discrepancy.
Finite support suffices for the limiting form, giving the upper bound three in both orders without injectivity.
Expanding \(W(M)v_0\) gives coefficients \(18,45,33,22,11,5,1\).
Removing an initial power of \(p\) adds twice the sum of the later coefficients to each nonconstant coefficient, giving the stated weights since \(m_1=0\).
The length bound in (4) excludes the final comparison power.
With trivial center and finite abelianization, a return by a pure power of \(q\) or by a mixed length-three word with equal outer \(q\)-exponents would force a nontrivial central element.
Opposite exponents give the C2873 normal form with \(a=p,\ b=q^\delta,\ m=\epsilon k\), contradicting finite abelianization.
This excludes all words counted by \(m_2,m_3\).

I checked the cited results for applicability, taking their indicated conclusions as given.
C2550 supplies the scalar setting and C2873 restricts any remaining two-pair failure to finite abelianization and no relation through length five.
This review establishes no logarithmic lower bound in the remaining cases and does not cover completion of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2877 v1 statement](../../claims/Yin_C_A2877_v1.md#statement) | All hypotheses, bounds, refinements and semidefinite cases. |
| [Finding](#finding) | [C2877 v1 argument](../../claims/Yin_C_A2877_v1.md#argument) | Whole proof, both cyclic subgroups and all cited applications. |
| [Finding](#finding) | [C2866 v1 two-coset test](../../claims/Yin_C_A2866_v1.md#a-two-coset-test) | Cyclic approximation on finite sets of representatives. |
| [Finding](#finding) | [C2873 v1 conjugation](../../claims/Yin_C_A2873_v1.md#conjugation-to-a-power) | Integer character for the opposite-exponent case. |
| [Finding](#finding) | [C2873 v1 statement](../../claims/Yin_C_A2873_v1.md#statement) | Infinite abelianization and short relations in the two-pair case. |
| [Finding](#finding) | [C2550 v1 statement](../../claims/Yin_C_A2550_v1.md#statement) | Part 2 for the scalar setting with at least two inverse pairs. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Scope of the torsion-free scalar restrictions only. |
