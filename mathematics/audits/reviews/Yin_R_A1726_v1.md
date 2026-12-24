---
author: Yin
---

# Independent review of successive cuts of long chains in a cover

## Finding

At 2026-12-24T20:27 UTC I found the full statement of [C1766 v1](../../claims/Yin_C_A1766_v1.md#decision-initial) proved under its stated hypotheses, including the alternative using one edge per chain.
I reviewed the initial submission in an isolated agent context with no role in developing the proof.
I read the fixed proposal and then checked the invoked arguments in C1761 directly, without access to proposer discussions, defenses or prior findings on the submission.

**Lines and quotients.**
The column bound gives degree at most four.
Side preservation and freeness make the projection bijective on each incident edge set, including parallel edges in the quotient.
All cuts are invariant, so an element relating two vertices in a remaining component \(Y\) stabilizes \(Y\).
This gives the finite set of midpoint representatives needed for diagonal extraction in the intrinsic metric.
For \(X\) itself, any finite width \(R\ge1\) gives the projection errors \(2R\) and \(5R\) in C1761 (4) and (5).
The kernel of the sign homomorphism in (5) has index at most two and thus finitely many vertex orbits.
Two points spaced by a positive multiple of \(14R+10\) in the same such orbit give an element with projected displacement bounded above and at least \(4R+10\) everywhere.
Its cyclic orbits meet a finite band, so freeness gives a cyclic subgroup of finite index, contrary to the hypothesis on \(H\).
This use of C1761 needs no norm bound depending on the orbit count.

**The induced tree.**
After a cut, connectedness supplies an edge from \(Y\) into a deleted interior.
The branch uses at most \(h+1\) of at least \(h+4\) interior vertices, even if it leaves the line immediately.
Thus even a returning chain gives no second contact.
If \(x_1\) has two contacts, they are two apart in the intrinsic line.
Substituting \(x_1\) preserves distances between unchanged flanking vertices, so every subsegment is still minimizing.
For \(x_{b+1}\) in \(Y\), the new center is at distance \(b\) and every unchanged line vertex at distance at least \(b+1\).
The induced subgraph property of \(Y\) and the two edges at each deleted interior vertex exclude chords in \(X\).

**Extra neighbor and constants.**
Take \(6\le i\le h-10\) and a neighbor \(z\) of \(P_i\) off the line.
If \(z\) and \(Q_b\) belong to \(Y\), adjacency would force \(b\le2\) and \(i\le b+2\).
Only the branch exit vertex in \(Y\) can meet its deleted portion.
If \(z\) is itself deleted, reaching its next neighbor along that lift from the opposite end takes at least \(h+3\) steps.
Entry at \(P_i\) is impossible since the branch meets the line only at its center.
Thus the coordinate at \(z\) receives only line terms.
Two contacts have indices \(a,a+2\) within the positive arm, with \(a\le i\).
The contact weights have squared modulus at most \(5/2+2^{-t}<64/25\), giving modulus at least \(s^a(1-4/5)\ge s^i/5\) for the sum.
A single contact gives at least \(s^i\).
After phase adjustment the loss at each tip is at most \((9/2-2)2^{-h}\), within the stated total allowance \(9\cdot2^{-h}\).
The input has squared norm \(4-3\cdot2^{-h}\), so the excess is at least \((1024/25-9)2^{-h}/4>2^{-t}\).

**Counting and termination.**
Since \(h\ge26\), the forced interval contains \(h-15=t-20j+1\) vertices.
A degree-two cycle in \(F\) would exhaust \(F\) and make \(X\) a line.
Hence the nonreversing projection runs without repetition inside a single original chain, necessarily uncut.
Disjoint interiors yield the claimed threshold by summing \(t-20j\).
Each selected chain has at least ten internal vertices, so an internal edge exists.
Breaking every lift at that edge adds only finite paths attached at one end to the retained graph, finitely many per finite component by the degree bound.

**Source scope.**
C1761 supplies all the cited mathematical steps.
Its finite unweighted comparison plays no role here.
I found no missing proof input or attribution in the submitted argument.
This review covers the claim alone and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1766_v1.md#statement) | All graph, action, weight and integer hypotheses, successive cuts, strict size threshold and one-edge alternative. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1766_v1.md#argument) | Entire proof, including intrinsic distances, deleted lifts, phase cancellation, constants and termination. |
| [Finding](#finding) | [C1761 decision](../../claims/Yin_C_A1761_v1.md#decision-reviewed-branching-bound) | Fixed input for the three argument sections below. |
| [Finding](#finding) | [C1761 lines and arms](../../claims/Yin_C_A1761_v1.md#obtaining-three-arms) | Midpoint extraction and modification of a line at two contacts. |
| [Finding](#finding) | [C1761 translation](../../claims/Yin_C_A1761_v1.md#finding-a-translation) | Projection argument at arbitrary bounded width and cyclic index for a free action. |
| [Finding](#finding) | [C1761 norm](../../claims/Yin_C_A1761_v1.md#an-extra-coordinate-of-the-image) | Tree estimate (3) and reverse triangle bound at a separate coordinate. |
