---
author: Yin
---

# Independent review of relations between two linear forms in five variables

## Finding

At 2026-12-21T18:54 UTC I found that the [argument of C1138 v1](../../claims/Yin_C_A1138_v1.md#argument) proves its full [statement](../../claims/Yin_C_A1138_v1.md#statement) in the working file with Git blob hash `785ee496f96d513ec2a5e4dd819b511aef65dbe8`.
I reviewed the fixed input for Yin in a separate agent context and took no part in developing or repairing the proof.
I received the objective and scope without proposer discussion or defenses.
I formed my initial findings from the mathematics and necessary inputs before consulting assessment outcomes or earlier reviews.

The dichotomy gives the asserted Hilbert functions or bounds and the uniform degree bounds on the full minimal resolution and on the relations.
The one-factor conclusions hold on both sides.
The last test is conditional on realization of the integer data and minimality of the first kernel degree.
It leaves the existence of a single linear annihilator in arbitrary degree open.
This finding gives no Task completion verdict.

### The two alternatives and the slopes

By C1120 neither entry of a nonzero linear relation can vanish, and left dependence would give a product of two nonzero linear forms equal to zero.
The left annihilator bound of C1130 therefore makes the relation column injective on the right, even on inhomogeneous multipliers.
Its image in degree \(i\) contributes \(h_{i-2}\) to the kernel dimension.
This exhausts the allowance in C1130 (1) since the second difference of \(h_i\) is \(\binom{i+2}{2}\), including \(i=0,1\).
In the absence of a linear relation the ten degree-two columns are independent, so \(b_2=15-10=5\).

Symmetry makes orthogonality to the two generated right ideals equivalent to orthogonality to their initial columns with all further positions appended.
Thus the intersection defining the next slope test is exactly the symmetric extension.
The cuts and complements in C1120 and C1130 give (5) with integer multiplicities.
In the scalar corner \(J(1)=1\) and \(J(2)=18/5\), so a proper subspace of \(B_1\) contributes at most one unit of excess.
The full space gives two and the maximal ratio \(5/3\).
For a nonzero subspace the next ratio is bounded by \(f(t_i)\), with \(f(5/3)=11/7\), and a zero space stays zero.
On this slope interval the positive part of \(J(z)-z\) is bounded by \(10(z-1)_+/7\).
The integer parts for excesses \(0,1,2\) are respectively \(0,1,2\), giving (6).

At a maximum ratio the upper endpoint equals the mean.
At a maximum excess of least supporting dimension, removing any nonzero orthogonal summand loses strictly more than its dimension by minimality.
These give the strict lower endpoint required by C1130 in each construction with positive excess.
Along the resulting path the initial pairs of bounds \(u_1=2,\ u_2\le3\) and \(u_1=3,\ u_2\le5\) start the nonincrease of the positive integer increments.
The same integer parts then apply at each step.
In (7) the excess ratio is at most \(d_j/(1+(j-1)d_j)\), maximized at \(d_j=2\).
For equal consecutive positive maxima the preceding increment on the longer path is trapped between the two maxima.
Its space must be the whole intersection on those rows, giving (8) even if it has larger dimension than the least maximizer.
At excess two the initial slack \(b_2-a_2\) is zero, forcing every such increment to be two.

### Koszul homology and the exchange estimate

C1102 and C1116 give the bimodule maps on exterior powers and reversal of the augmentation resolution.
The lifted minimal generators are locally finite in each degree and gain at least one degree at every step because the kernel has zero reduction in the preceding free module.
Thus for fixed internal degree the double complex is finite in both directions.
Freeness gives exact augmented rows or columns, so eliminating cycles from the highest remaining index identifies the two homologies.
This justifies the Betti interpretation and length bound for the possibly infinite-dimensional quotient.
The quotient multiplication is symmetrization followed by orthogonal projection to \(B_n\).
Its adjoint is inclusion into \(\Phi(B_{n-1})\), and twisting preserves adjoints, giving the two antisymmetrizations in (9) up to nonzero scalars.

Under (10), equality of the total increment and the positive excess excludes slopes below one.
The old row multiplier intertwines both arrows after twisting by all added positions.
It preserves their ranks and carries the symmetric extension onto the new one.
Elimination before rescaling therefore gives the same integer middle homology dimension after rescaling, with the orthogonal complement taken against the range projection.
For \(m=1\) the second moment in C1109 (7) is exactly \(\mathrm t(T(P)^2)\) in summed trace, where \(T\) is the trace adjoint of the twist.
Since \(CJ_0=J_0\), subtracting \(\mathrm t(J_0)=b_{n+1}=2b_n-b_{n-1}\) from its infimum gives \(\sum_l(z_l-1)^2\).
By (7) this is at most \(2d/(2n-1)\).
No attainment is required.

The projection \(J_1\) preserves alternation on letters \(2,\ldots,k\), so its image on \(R\) lies in the source space of the first arrow.
Against \(R\) the final antisymmetrization of that arrow drops out, forcing \(J_1R=0\).
The other positions follow since permutations of the last \(k\) letters act by their signs.
The signed coset sum for full antisymmetrization vanishes on \(R\), giving \(\mathrm t(R)=\sum_i\mathrm t(R(C_i-J_i))\) since \(R\le p_0\).
In the squared norm, cyclicity leaves one \(P_k\) against \((C_i-J_i)^2\).
Appending the other letters tensors the identity Fourier coefficient of the square with identities.
The partial trace of \(P_k\) on one retained letter is \(\binom5k I/5\) by unitary invariance and its total trace.
Consequently the factors \(k^2\binom5k/5\) for \(k=2,3,4,5\) are \(8,18,16,5\).
For positive homology trace Cauchy–Schwarz and (11) would bound it by \(72/(2n-1)<1\) for \(n\ge37\), contradicting integrality.
At constant dimensions with zero excess the squared error already has infimum zero in any positive middle degree.
A zero middle space gives zero homology directly.

### Persistence and degrees

For \(q=m+5\) the middle indices \(q-k\) range from \(m\) to \(m+3\), so the five increments supply both neighbors in every required test.
The presentation handles positions zero and one.
The fifth difference then determines \(b_q\) from the five affine values, and (6) forces \(D_q=d\).
This permits iteration.

Excess two through index \(41\) supplies the first block.
In the interval of excess one from \(41\) through \(251\), the slack at \(41\) is at most \(83-42=41\).
The \(42\) disjoint blocks of five later increments cannot all incur a loss.
If \(D_{41}\le1\) and \(D_{251}=0\), then \(b_{251}\le83+210=293\).
At most \(293\) strict drops remain among the \(294\) steps through the one starting at \(544\).
At a positive equality the slopes belong to \(\{0,1\}\) since \(J(z)<z\) for \(0<z<1\).
The zero-price cut removes exactly the zero slopes, leaving a support of dimension \(b_j\) with upper endpoint at most one.
C1124 applies at equality on that support, and a zero dimension also persists.
Thus the affine range starts by \(544\) and the homology bound applies in every required middle degree for \(q\ge550\).
Local finiteness now gives finitely many generators, with shifts at most \(549\) and relation entries of degree at most \(548\).

### Single factors and the numerical test

Freeness identifies the two coordinate kernels in (1), including zero in degree zero.
A nonzero kernel element descends by one degree to a kernel for the other linear entry.
Multiplication by units on either side preserves \(\nu\), and a coefficient span of dimension at most two puts the form in a scalar two-plane over \(D\).
The commuting scalar letters give a nonzero relation carried by the inverse right basis change.
This verifies the minimality obstruction.

In (2) a quotient image of dimension at most three leaves two independent linear preimages of zero.
The degree bound on each relation makes its lifted value vanish when \(\nu(F)>e+548\).
The ideal quotient has growth \(O(i^2)=o(h_i/(i+1))\), so C1118 gives the multiplier even for \(e=0\), when its degree is negative.
The right annihilator bound of C1130 forces the residual polynomial to vanish.
With four independent forms the degree-two quotient has dimension zero or one and stays at that value by the extension rule and C1124.
For \(q\ge4\) the middle degree \(q-2\) is at least two, so the zero-space or zero-excess argument kills \(\beta_{2,q}\).
The same extension test then uses entry degrees at most two.

For (3) the rank deficit is bounded by the codimension of the sum of the two ideals.
After division by \(h_i\) it vanishes, and \(h_{i-1}/h_i\to1\) gives the same analytic rank by C1112.
In the factorization, \(Au+Bv=0\) implies \(GBv=0\), making the map with value \(Pv\) well defined.
The same implication holds when the sum lies in \(zS\) with \(Gz=0\).
For homogeneous \(z\) the preimage ideal under multiplication by \(z\) has quotient embedded in a fixed shift of \(M\), so uniqueness in C1118 forces \(Wz=0\).
Grading gives the assertion for all \(z\), and injectivity follows from the two independent right annihilators of any element of the kernel.
Reversal exchanges the sides, in particular the direction of the common multiples in the minimal-degree test.

Subtracting the rank of \(FS_{i-1}\) from the nullity of \(G\) in the data of C1130 (8) gives (12) for \(i<N\).
The threshold tends to infinity and is \(O(N^{1/3})\), so the two successive perturbation increments across \(t\) and \(t+1\) tend to zero.
The rounding therefore gives one at both indices, including an exact half at \(t\).
The dimensions at \(10,11\) are one and four, and (2) forces exactly four independent linear multiples of every nonzero class at \(10\).
The resulting \(H\) has \(\nu(H)\ge N\) by minimality.
In the map from the quotient by \(HS\) the kernel dimension exceeds the cokernel dimension by one at both \(t,t+1\).
Applying (2) to a nonzero kernel class of degree \(t-10\) gives kernel dimension at least four at the second index, hence cokernel dimension at least three as in (4).

### Sources and limits

I checked the eight selected project results at the uses below and compared their relevant arguments with the adopted findings [R1060](Yin_R_A1060_v1.md#finding), [R1066](Yin_R_A1066_v1.md#finding), [R1069](Yin_R_A1069_v1.md#finding), [R1071](Yin_R_A1071_v1.md#finding), [R1073](Yin_R_A1073_v1.md#finding), [R1074](Yin_R_A1074_v1.md#finding), [R1077](Yin_R_A1077_v1.md#finding) and [R1083](Yin_R_A1083_v1.md#finding).
Their mathematical texts agree with the reviewed inputs after accounting for the later assessment selections.
I found no missing source for an invoked result.
I relied on the accepted project results within those scopes without repeating the underlying literature audits or the bounded search.
This review makes no priority claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1138_v1.md#statement) | Both alternatives in all degrees, uniform bounds, one-factor assertions on both sides and conditional test (4). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1138_v1.md#argument) | Whole proof through (1)–(12), including the rescaled complex, integer thresholds, extension, factorization and numerical application. |
| [Finding](#finding) | [C1102](../../claims/Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Extension of unitary twists, tensor transport, adjoints, intertwiners and conjugate reversal. |
| [Finding](#finding) | [C1109](../../claims/Yin_C_A1109_v1.md#decision-reviewed-quadratic) | Projection dimensions, symmetric extensions, rescaling infimum and exchange second moment at one letter. |
| [Finding](#finding) | [C1112](../../claims/Yin_C_A1112_v1.md#decision-reviewed-sphere-sections) | Normalized homogeneous multiplication ranks and their analytic limits for \(G\) and \(GB\) in (3). |
| [Finding](#finding) | [C1116](../../claims/Yin_C_A1116_v1.md#decision-reviewed-equivariant-tables) | Compatible bimodules, bases, tensor products, exterior powers and the resolution of the augmentation module. |
| [Finding](#finding) | [C1118](../../claims/Yin_C_A1118_v1.md#decision-reviewed-graded-extension) | Homogeneous extension and uniqueness on ideals with small quotient growth, including negative degrees and shifted quotients. |
| [Finding](#finding) | [C1120](../../claims/Yin_C_A1120_v1.md#decision-reviewed-twist-descent) | Descent of extreme cuts at every price, endpoint tests, zero-price support and nonvanishing linear products. |
| [Finding](#finding) | [C1124](../../claims/Yin_C_A1124_v1.md#decision-reviewed-symmetric-growth) | Invariance of extension dimensions under row rescaling and propagation on a support of slope one. |
| [Finding](#finding) | [C1130](../../claims/Yin_C_A1130_v1.md#decision-reviewed-three-columns) | Quadratic quotient growth, both linear annihilator bounds, excess formula, strict descent and data (8). |
