---
author: Yin
---

# Independent review of the radius-nine obstruction in C2905

## Finding

At 2027-01-01T10:46 UTC I independently checked both conclusions and the full argument of C2905 v1 for Yin, including the integer witnesses.
I had no role in developing the proof or programs.
This initial review used the fixed mathematical inputs and J21 files listed below, without the development discussion, assessments or prior findings.
The argument establishes the stated necessary conditions for either sign on every discrete quotient under the sole operator hypothesis \(3-\bar A\ge0\).
I found no mathematical gap.

### Group and operator checks

Writing \(x_j=t^jxt^{-j}\), I obtained \(x_2x_1=x_0\) in rank two and \(x_2=x_0x_3\) in rank three.
The two inverse substitutions send \(x\) to \(yx\) and \(yz^{-1}\), respectively, and shift the other generators back one place.
Composition in each order fixes every generator.
The defining relations therefore give the required conjugations in the original groups, and the converse substitutions recover \(a,b\) as well as all the free generators and \(t\).
This justifies distinct reduced pairs and the torsion argument by projection to the infinite cyclic group.
Moving \(t\) across the free word gives both sets of right steps, including the exponent \(j-h\) in the first formula for \(b^{-1}\).
Inversion of basis labels preserves the adjacency since inverse steps have equal signs.

For the spectral estimate I used left shifts in relator order.
The words \(a^2b^2a^{-1}b^{-1}\) and \(a^2bab^{-2}\) each use three letters of each type, so both signed products equal \(-I\) even after projection.
Unitary cancellation in successive differences gives three times the quadratic form of \(4-A\).
The sixth roots of \(-1\) give the minimum squared difference \(2-2\cos(\pi/6)=2-\sqrt3\), hence \(A\le2\sqrt3\) and the opposite sign gives the lower endpoint.
Thus \(97+28\bar A\ge97-56\sqrt3>0\), since \(97^2-3\cdot56^2=1\).
Multiplication by the commuting positive factor \(3-\bar A\) gives exactly (1).

### Finite verification

I ran both commands in J21 with assertions enabled and checked their code against the recurrences.
Breadth-first expansion processes each new level once, through all four edges of each of the 3653 inner vertices.
The second labeling checks repeated endpoints and separates all 8435 vertices.
The verifier shares the witness generator and also computes the quadratic form by summing the pointwise products.

I separately recomputed the tables in integer arithmetic without importing J21.
For the orbit of \(x\) I used \(x_{j+2}=x_jx_{j+1}^{-1}\) or \(x_{j+3}=x_j^{-1}x_{j+2}\), solving the same equations backwards for negative indices.
I formed each new sphere by removing all earlier vertices from the neighbor set, then used the signed edges in both directions for \(Ax\) and \(RAz\).
The sphere sizes were \(1,4,12,30,72,168,390,900,2076,4782\) in both cases.
Over the 250 rounds the minimum center was \(16800000\) in each case.
Clipping affected only the auxiliary outer entries from round 160 onward, with rounds numbered from zero.
For the final unmodified action I recovered all three inner products and the following strict margins for both signs.

| Rank | \(\Delta\) | \(k\) | \(\Delta-28W_{k-1}\) | \(28W_k-\Delta\) |
| --- | ---: | ---: | ---: | ---: |
| 2 | 8807711520 | 48 | 90380800 | 69023088 |
| 3 | 29956790340 | 255 | 56713252 | 19886796 |

Every step reverses height parity, so twisting the input and output on the original group accounts for the opposite sign before any identification.
No convergence or descent of parity to the quotient is needed.

### Quotient and source scope

Summation on finite supports intertwines each translation, including repeated images of different letters.
Injectivity on \(B_9\) would preserve the three inner products, contradicting (2).
If the kernel has no nonidentity element through length seventeen, no point of \(B_8\) can share its image with a different point of \(B_9\), since \(8+9=17\).
Only nonsingleton fibers on \(S_9\) can then lower the squared output norm, by at most their original squared mass.
The strict margins force at least \(48\) or \(255\) affected sites.
For two distinct sites \(p,q\) in one fiber the element \(p^{-1}q\) has length exactly eighteen.
A common first letter would shorten it to at most sixteen, so each fiber has at most four sites and the required counts are at least \(12\) and \(64\).
There is no count of independent relations here.

I found no missing substantive source for this proof.
After the stated changes of generators and signs, each exceptional relation in C2904 gives a surjection from the corresponding \(\Gamma_i\) onto the generated subgroup.
C2877 concerns signed returns, C1773 tests simultaneous identities in a bipartite graph, and C1858 treats a central quotient for a common cube and square.
These comparisons supply no premise of the inequality.
I checked their cited uses only and made no new assessment of their proofs.
The obstruction supplies neither a logarithmic determinant estimate for the remaining quotients nor completion of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2905 statement](../../claims/Yin_C_A2905_v1.md#statement) | Both groups, both signs, all quotient and length conditions. |
| [Finding](#finding) | [C2905 argument](../../claims/Yin_C_A2905_v1.md#argument) | Full proof, all finite data, applications and limits. |
| [Finding](#finding) | [J21](../../computations/programs/Yin_J_A0021/readme.md) | Reproduction, parameters, reported integer results and limits. |
| [Finding](#finding) | [Enumeration and witness](../../computations/programs/Yin_J_A0021/words.py) | Normal form, graph, iteration and exact sums. |
| [Finding](#finding) | [Verification](../../computations/programs/Yin_J_A0021/verify.py) | Second coordinates, incoming edges, signs, energy and thresholds. |
| [Finding](#finding) | [C2904 statement](../../claims/Yin_C_A2904_v1.md#statement) | Exceptional relations and signs in part 2. |
| [Finding](#finding) | [C2904 markings](../../claims/Yin_C_A2904_v1.md#the-remaining-negative-words-of-length-six) | Changes of generators in the two-run cases. |
| [Finding](#finding) | [C2877](../../claims/Yin_C_A2877_v1.md#two-pairs-without-a-relation-through-length-five) | Comparison of signed returns only. |
| [Finding](#finding) | [C1773](../../claims/Yin_C_A1773_v1.md#simultaneous-tests-on-identities) | Comparison of finite path tests only. |
| [Finding](#finding) | [C1858](../../claims/Yin_C_A1858_v1.md#a-finite-list-of-relations) | Comparison of quotient relations only. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Original determinant questions for scope comparison only. |
