---
author: Yin
---

# Independent review of the logarithmic obstruction for the Heisenberg relation

## Finding

At 2026-12-23T00:30 UTC I found that the full [argument](../../claims/Yin_C_A1335_v1.md#argument) establishes the [statement](../../claims/Yin_C_A1335_v1.md#statement) of [C1335 v1 as registered at 2026-12-23T00:25 UTC](../../claims/Yin_C_A1335_v1.md#decision-initial), including the clarified exponential notation.
I was the independent Codex reviewer for Yin and took no part in developing the proof.
For this initial review I received the fixed claim, its mathematical inputs, the applicable rules and the assignment, with [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
I received no proposer discussion, defense or earlier conclusion on C1335.
I checked the calculations before comparing the applicable findings on supporting results.

### The two determinant calculations

The nonvanishing hypothesis gives characteristic zero and excludes isotropic columns by right normalization at a nonzero entry.
The Dieudonné determinant conventions in [C517](../../claims/Yin_C_A0517_v1.md#statement) agree with [Cohn, §7.10, p. 494](../../literature/pdf/Coh06.pdf#page=518) and [R460](Yin_R_A0460_v1.md#source-coverage).
I used that established determinant theorem without rechecking its original proof.
Adjunction acts on the abelianized classes by checking elementary, permutation and diagonal matrices.
For an invertible Gram matrix \(P=Y^*Y\), adding a row square \(z^*z\) contributes the class of one plus the squared length of \(YP^{-1}z^*\), as in [R1277](Yin_R_A1277_v1.md#algebraic-comparison-and-partial-domain).
This proves monotonicity in the rational cone, including rectangular sums and positive rational weights.

For bounded invertibles I checked the traced derivative and polar decomposition argument retained in FK52-U001.
Cyclicity and the spectral gap along the positive segment give derivative \(\tau(M^{-1/2}HM^{-1/2})\ge0\) for \(H\ge0\), as in [R1285](Yin_R_A1285_v1.md#finding).
These facts survive multiplying the normalized block trace by the block count.
Thus the original amplification has mass one in (3), and new block sums add their logarithms.
Conjugating a shear to its inverse gives zero logarithm.
Eliminating the two identity blocks of \(\left(\begin{smallmatrix}I&U\\-V&I\end{smallmatrix}\right)\) separately gives the pivot equality in both settings.

The congruence by \(P+H\) of the inverse difference is \(H+HP^{-1}H\).
This verifies order reversal without requiring commutation.
The ratio defining \(F\) is an invertible Gram matrix by the congruence of \(M+tM^2\), and its expression in terms of \((I+tM)^{-1}\) then gives monotonicity.
For \(s=1,t\), removing \(I+sM\) and reversing the pivot factors leaves \(I+sXD_sX^*\).
The second bracket is subtracted, so \(D_1\preceq D_t\) gives the upper bound in (5), followed by \(D_1\preceq I\).
The first bracket alone gives the bound for \(h\).
Congruence by \(X\) in the two terms of \(c(X^{-1})\) gives \(b(X)\).

### The weighted rows

Evaluation on the distinct rational nodes is injective below degree \(N\), so monic orthogonalization works over the rationals with every \(d_k>0\).
The omitted terms in the Gram comparison are precisely the weighted squares of \(\epsilon V_k\) for \(1\le k<N\) and of \(V_{N-1}D_0'\).
All are positive in the required order.
The blocks of \(V_k\) are central, so the \(Z/n\) term multiplies \(V_k\) on the left.
Monicity gives coefficient \(-I\) at \(V_{k+1}\) and no higher row.
The triangular factor and its adjoint therefore contribute just \([\epsilon^2 I]\).
The sum of all \([d_k I]\) from \(VV^*\) cancels the weights except for \([d_{N-1}I]-[d_0 I]\).

Numbering the nodes from zero, the absolute interpolation denominator at index \(i\) is \(i!(N-1-i)!/n^{N-1}\).
Summing the reciprocals and using the stated factorial bound gives \(d_{N-1}/N\ge6^{-2(N-1)}/N\ge2^{-7N}\).
The comparison between these rational scalars is valid in the cone since their ratio is at least one.
The square bound \(D_j^*D_j\preceq 2Z^*Z/n^2+2u_j^2I\) costs at most \(2e\) per row in \(h\).
This verifies (6) and (7) with a single regularizing term.

### Affiliated operators and the two products

The tail comparison of [R1143](Yin_R_A1143_v1.md#rearrangement-and-multiplication) uses the finite upper cutoff on the high space to justify subtraction on the common domain.
Taking complements or one-sided limits covers the decreasing integrand and atoms.
Integrating the two bounded monotone functions thus gives the error \(2R\) times the rank of the change, including at a kernel.
Truncating both factors changes the product by rank at most the sum of the discarded masses.
For each fixed \(R\) this suffices to pass (5) for \(c\) to affiliated products.
Polar decomposition carries the singular law of a unit to the reciprocal law for its inverse.
At cutoff \(\exp(R)=1/\epsilon\) the discarded part contributes at least \((2R-\log 2)p\) to \(c(Z)\).
On the retained part the excess of \(h\) over \(c\) is at most \((1-p)\log 2\) after integration.
The resulting saving \(2NRp\) cancels the entire possible increase upon restoring the shifts, giving (8).

For the kernel projection \(q\) of \(A\), the map with blocks \(B^i q\), \(0\le i\le j\), has initial support \(\operatorname{diag}(q,\ldots,q)\).
Indeed applying \(A^k\) to a relation of highest degree \(k\) extracts \(k!\) times the last kernel vector.
The module interpretation in [R340](Yin_R_A0340_v1.md#whole-finding) applies here by the relative inverse on the support in any finite tracial algebra.
Polar decomposition bounds \((j+1)\tau(q)\) by one.
Faithfulness gives \(q=0\) and finiteness gives full final support.
The same dimension argument over the division ring bounds \((j+1)\dim\ker A\) by \(l\).
Using \(B,-A\) gives invertibility of \(B\).
Conjugation by \(A,B\) translates \(Z\) by \(+I,-I\), respectively.
The two lists in (9) exhaust the nodes without repetition, so (10) counts \(N\) copies of each cost and uses each inverse shift once.

### Constants and the integral conclusion

For \(\epsilon=n^{-n}\), (7) and (10) give \(H\ge [nI]/2-(9/2+1/N)e\), sufficient for (2).
The involution fixes \(H\), so \([a^*a]=2H\ge(m-10)l e_2\).
In [C1325 (6)](../../claims/Yin_C_A1325_v1.md#extracting-a-positive-functional-at-one-element), clearing denominators and then killing the residual torsion in the abelianization preserves the ratio, as checked in [R1278](Yin_R_A1278_v1.md#the-cone-and-the-strength-of-the-test).
Thus the ratios are unbounded for every representative, even if the cone defines only a preorder.

At \(R_n=n\log n\), (8) and (10) give \(c(A)+c(B)\ge(\log n)/2-(5+1/N)\log 2\).
Since \(\log(1+s^2)-2\log^+s\) lies in \([0,\log 2]\), subtracting its value at \(\epsilon s\) costs at most \(\log 2\) per operator.
For \(R\ge3\), \(n=\lfloor R/\log R\rfloor\) satisfies \(n\ge2\), \(R_n\le R\) and \(n\ge R/(2\log R)\).
Monotonicity gives (3) with \(C=4\log 2\) sufficient.
At each \(R\) the same pair rescaled by the chosen reciprocal scalars can be used at both cutoffs.

I checked the graph comparison in [C516 (1)](../../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) with [R459](Yin_R_A0459_v1.md#the-two-spectral-comparisons).
The [finite equations](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) for [relative inverses](../literature/JZ19/Yin_U001.md#regular-closure-definitions) permit clearing rational denominators before appending the input selection rows.
Restriction to the kernel of the equations keeps the entire kernel of the stack, so subtracting that mass gives a positive tail bound at every threshold with the same integral matrix.
The two tests apply to the original pair over \(R_{\mathbb Q}(G)\).
Their direct sum and zero padding preserve the positive counts and the summed input trace dominates the normalized one.
At threshold \(\exp(t)\), \((1+\exp(2t))^{-1/2}\le\exp(-t)\).
Integration from zero to \(R\) gives (4), with endpoint changes on null sets of thresholds.
Monotone convergence and boundedness of \(W\) give \(\mathcal P_G(W)=-\infty\).

I checked the background at [Nayak, Corollary 5.3](../../literature/pdf/Nay20--arxiv-v3.pdf#page=21) up to the factor \(i\), and [Thom and Wang, Theorem 3.2](../../literature/pdf/TW26--arxiv-v3.pdf#page=5) with the [application in Corollary C](../../literature/pdf/TW26--arxiv-v3.pdf#page=10).
These are comparisons only.
I did not re-audit the external proofs or infer existence in any group's rational regular closure.
This finding addresses C1335 alone and leaves Task completion outside its scope.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1335_v1.md#statement) | All hypotheses and conclusions (1)–(4), representatives, rescaling, rational closure and omitted zero. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1335_v1.md#argument) | Complete proof (5)–(10), both determinant calculations, affiliated extension, constants, limit and integral test. |
| [Finding](#finding) | [C1324 classes](../../claims/Yin_C_A1324_v1.md#scalar-classes) | Involution, rationalized classes and preorder. |
| [Finding](#finding) | [C1324 order](../../claims/Yin_C_A1324_v1.md#positive-matrices-and-bounded-matrices) | Gram comparison (7) and positive rational weights. |
| [Finding](#finding) | [C1325 products](../../claims/Yin_C_A1325_v1.md#a-product-identity) | Definition of the exact ratios. |
| [Finding](#finding) | [C1325 comparison](../../claims/Yin_C_A1325_v1.md#extracting-a-positive-functional-at-one-element) | Equation (6) and choice of representative. |
| [Finding](#finding) | [FK52-U001](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Products of bounded invertibles and trace scaling. |
| [Finding](#finding) | [C1332](../../claims/Yin_C_A1332_v1.md#subadditivity-and-rectangles) | Monotonicity of the traced logarithm on positive invertibles. |
| [Finding](#finding) | [C1192](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Rank comparison (5) for affiliated singular tails. |
| [Finding](#finding) | [C398](../../claims/Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut) | Support projections for right affiliated column modules. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Uniformity in the threshold, upper tail, integral coefficients and kernel subtraction. |
| [Finding](#finding) | [Nay20](../literature/Nay20/readme.md#unaudited-discovery-overview) | Qualitative statement in the type II factor setting only. |
| [Finding](#finding) | [TW26](../literature/TW26/readme.md#unaudited-discovery-overview) | Identity commutator in the affiliated algebra only. |
