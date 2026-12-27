---
author: Yin
---

# Independent review of the repeated block determinant test

## Finding

At 2026-12-27T03:55 UTC I found the full statement and argument of [C2014 v1 as submitted at 03:53 UTC](../../claims/Yin_C_A2014_v1.md#decision-initial) correct for Yin.
I worked as an isolated agent outside proof development.
I formed my findings from the fixed mathematics, the relevant Task contract and the cited inputs before checking their selected decisions and review coverage.
I received no proposer discussion, defense or earlier verdict on this claim.

### Construction and kernels

There are \(h\) scalar coordinates and \(\sum_{j=1}^h(j-1)\) auxiliary coordinates, hence \(b\) inputs and \(\sum_j j=b\) outputs.
The multiplier \(qJ\) equals
\[
 (hW)^*\bigl(A^*A\oplus D^2 I_{h-k}\bigr)(hW).
\]
The middle coefficient sum is at most \((1+h-k)D^2\).
Each occurrence expands with weight at most \(h^4\) by the two row sums of \(hW\) in C1693.
The \(h\) compressions together cost at most \(h^5(1+h)D^2\), and multiplying a column by \(v\) preserves the count.
The \(h-1\) internal links, at most one incoming or outgoing link per column or row, and the final two entries fit the stated bound.
Repetition uses the same labels, independently of any spectral data.
For \(h=1\) the auxiliary spaces are empty and \(C=q\).
For torsion-free \(G\), a torsion element in the wreath product has zero shift and hence trivial entries in every coordinate, since the base factor is torsion-free by free product normal form.
The last free extension preserves this property.

Write \(\delta=\dim\ker A\) in summed trace.
The padded operator has rank \(h-\delta\), unchanged by unitary conjugation or passage to the larger regular representations by right cosets.
When \(\delta\ge1\), the rank of \(B\) is at most \((b-h)+(h-\delta)\).
The direct sum of the two first-block kernels therefore retains dimension at least \(2\delta-1>0\) after imposing the coupling row.
This includes \(A=0\).
When \(\delta<1\), C1695 applies with \(r=h-\delta>h-1\) and last index \(h-1\) in its numbering.
It gives all necessary leading inverses and final pivot support \(1-\delta\).
Eliminating the top rows of (4) gives (5) with the shift on the right, and the minimum of the positive quadratic form lies between zero and the last diagonal form, at most the identity.

For \(m=Nh\) move the shifts to the left to write
\[
 Y^N=v^m\prod_{\ell=1}^{m}v^{-\ell}s_{1+((\ell-1)\bmod h)}v^\ell .
\]
The factors after \(v^m\) are commuting positive contractions at distinct sites, so their product is \(\lvert Y^N\rvert\).
The first \(m\) factors persist when \(N\) increases.
The site traces factor by direct sum normal form and separate normality, also for the spectral projections.
Thus the support has trace \((1-\delta)^N\).
If \(0<\delta<1\), for large \(N\) the kernel and its translate intersect in trace at least \(1-2(1-\delta)^N>0\).
Taking a nonzero \(x\) in this intersection and \(ux\) as the other initial value satisfies both terminal conditions and the coupling.
Thus \(F_N^*F_N\) fails to be invertible for all sufficiently large \(N\), which suffices for the stated quantifier.

### Quantiles and uniformity

For \(\delta=0\) the common site realization gives independent identically distributed block increments for \(-\log\lvert Y^N\rvert\).
Each is finite almost surely and nonnegative.
Both entropy corrections in C1695 (2) vanish at \(r=h\), so the mean is \(L\) in summed trace, including infinity.
The negative logarithm of the lower norm of \(F_N\) is \(a_N\), with the stated extension to zero lower norm.
The strict upper tail in (6) corresponds to the strict lower spectral cut at \(e^{-t}\).
For tail mass above \(1/2\) the intersection argument gives a unit \(x\) with both terminal norms at most \(e^{-t}\).
The initial pair already has norm \(\sqrt2\), so the lower norm is at most \(q e^{-t}\).

For tail mass at most \(1/4\) the complementary closed cut \(P\) has trace at least \(3/4\).
Centered alternating products from the two conjugate copies of the group algebra have zero trace by reduction in the free product, extending one factor at a time in trace square norm.
In C1342 (6) the two initial-letter subspaces are orthogonal, so the off-diagonal error in the Euclidean norm is at most \(\sqrt{1-b'}\), where \(b'\) is the sum of the squared initial components weighted by the two projection traces.
With total trace \(p\ge3/2\) the lower bound is \(\sqrt{p-b'}-\sqrt{1-b'}\ge\sqrt p-1\ge c\), giving \(P+u^*Pu\ge c^2 I\).
The spectral inequality \(\lvert Y^N\rvert^2\ge e^{-2t}P\) gives (7).
For residual norm \(\rho\) at one step the top equations perturb \(w_j\) by at most \(K\rho/q\), and substitution in the last equation adds at most \((1+K)\rho/q\) to the scalar propagation error.
Set \(E=(1+K)\sqrt m\,\eta\) and \(M=c^{-1}e^t E\).
The sum of the scalar errors in either list is at most \(E\) by Cauchy–Schwarz.
The terminal zeros imply \(\|Y^N x\|\le E\) and \(\|Y^N ux\|\le E+\eta\) using \(\|x'-ux\|\le\eta\).
Thus (7) gives \(\|x\|\le\sqrt5 M\), and every scalar input has norm at most \(5M\).
Each auxiliary vector has norm at most \(6KM\), so the total norm is at most
\[
 \sqrt{2m(25+36K^2)}\,M\le20 c^{-1} e^t m(1+K)^2\eta .
\]
This proves (6) and gives a positive lower norm at each fixed \(N\) by taking \(t\) large.

For a finite mean increment \(X\), summing \(n_i\) over \(n_i<X\) and \(X^2/n_i\) over \(n_i\ge X\) costs at most a constant depending on \(a\) times \(X\), since \(a^i\le n_i\le2a^i\).
These bounds control both the truncation probability and the variance of the truncated average in summable series.
The truncated means tend to \(L\), so almost sure convergence along \(n_i\) follows.
Monotonicity bounds the intervening lower and upper limits by \(L/a\) and \(aL\) respectively, and countably many \(a\downarrow1\) suffice.
For infinite mean the lower limits dominate every \(\mathbb E\min(X,j)\).
At \(t=N\lambda\) the tail tends to one for \(0\le\lambda<L\) and to zero for \(\lambda>L\).
Consequently (6) gives (2) for positive or infinite \(L\) since its additive errors divided by \(N\) vanish for fixed input.
At \(L=0\) the uniform row and column bounds give \(a_N\ge-\log\|F_N\|\) with a constant lower bound.

For finite \(L>0\) Markov's inequality at \(4NL\) gives the upper quantile for \(S_N\), and at \(2L\) it bounds the discarded summed trace for \(-\log J\) by \(1/2\).
For \(L=0\) the losses vanish almost surely.
The retained normalized trace exceeds \(j/h\) by at least \(1/(2h)\) for \(j<h\).
C1693 supplies freeness and C1694 (4) then gives (8), also consistent with \(K=1\) for \(h=1\).
Thus bounded \(L\) controls all \(a_N/N\) at fixed \(k,D\), and taking the limit for each input gives the reverse implication.

### Radius and scope

Coefficient comparison imposes precisely \(BZ_i=CZ_{i+1}\) and \(Cf(0)=qe_b x\ne0\).
Every nonzero \(x\) determines the sequence by (5), and the \(h\) scalar and auxiliary pairs in coefficient \(n\) have norms bounded individually by \((1+K)\|Y^n x\|\).
Its first coordinate gives the matching lower bound \(\|Y^n x\|\).
For finite \(L\), normality and faithfulness transfer almost sure convergence to each vector measure, so the cut at \(e^{-n(L+\epsilon)}\) retains norm tending to \(\|x\|\).
This gives \(\liminf_n\|Y^n x\|^{1/n}\ge e^{-L}\).
The discarded sets in the uniform convergence argument have total trace at most \(1/2\).
On the remaining projection \(Q\), \(\|\lvert Y^n\rvert Q\|^{1/n}\to e^{-L}\), so any nonzero \(x\) in its range attains the claimed radius by the root test, also when \(e^{-L}=0\).
Only the absolute values need commute with \(Q\).
This works in both regular representations.

For injective inputs the normalization gives \(L=2k\log D-2\mathcal P_G(A)\).
In C1697 (1) with injective \(J_0'\), both \(q_0\) and the coefficient sum of \(q_0J_0'\) are at most the system's coefficient sum.
Its coordinate logarithm is bounded below by \(2\mathcal P(q_0J_0')-2n\log q_0-\log2\) by C1697 (5).
Taking finite maxima over smaller integer sums preserves uniformity.
C1697 transfers the individual and uniform tests across the torsion-free class, obtaining rank integrality before the uniform treatment of singular inputs.
The converse uses the hypothesis on the full class of injective inputs.

I checked the five direct uses against the fixed arguments and their selected findings [R1653](Yin_R_A1653_v1.md#finding), [R1655](Yin_R_A1655_v1.md#finding), [R1295](Yin_R_A1295_v1.md#finding), [R1654](Yin_R_A1654_v1.md#finding) and [R1657](Yin_R_A1657_v1.md#finding).
I found no missing source input or unresolved attribution at these uses.
C1989 supplies the size comparison only.
This finding covers the reduction, without a new audit of all transitive prerequisites or a lower bound resolving A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2014 statement](../../claims/Yin_C_A2014_v1.md#statement) | All groups and sizes, block bounds, injectivity, limit, uniformity, both maximal radii and torsion-free equivalences. |
| [Finding](#finding) | [C2014 argument](../../claims/Yin_C_A2014_v1.md#argument) | Whole proof including both kernel cases, common site laws, (6)–(8), almost sure limits, attainment and singular transfer. |
| [Finding](#finding) | [C1693](../../claims/Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Dyadic integral word counts and freeness from coordinate projections in normalized trace. |
| [Finding](#finding) | [C1695](../../claims/Yin_C_A1695_v1.md#decision-reviewed-logarithmic-pivots) | Leading inverses for \(r>h-1\), last support and summed logarithms at full rank. |
| [Finding](#finding) | [C1342](../../claims/Yin_C_A1342_v1.md#decision-reviewed-free-geometric-sums) | Inequality (6) for the closed cut and its free conjugate with total trace at least 3/2. |
| [Finding](#finding) | [C1694](../../claims/Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | Compression estimate (4) for the high spectral cut of the padded conjugate and each proper leading corner. |
| [Finding](#finding) | [C1697](../../claims/Yin_C_A1697_v1.md#decision-reviewed-surjective-coordinate) | Lower inequality in (5) and both class-wide determinant equivalences including fractional rank and singular inputs. |
| [Finding](#finding) | [C1989](../../claims/Yin_C_A1989_v1.md#statement) | Comparison with the earlier single inverse of size \(n b_m^n\) only. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Summed omitted-zero convention and individual and uniform questions across torsion-free groups. |
