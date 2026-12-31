---
author: Yin
---

# Local sums of squares and the omitted logarithm

## Finding

At 2026-12-31T06:32 UTC I found the full statement and argument of C2687 v1 valid, including the constants and both transfers of bounds.
I reviewed them as a separate agent uninvolved in their development.
The initial review used the fixed mathematical texts identified below without earlier findings on this argument, development discussions or author defenses.
The result gives equivalent tests for the lower bounds in A0006 v2 and leaves their convergence and uniform boundedness open.

**Projection and locality.**
The regular trace pairing on selfadjoint real matrices is the Euclidean pairing of the collected coefficients.
In particular, distinct products giving the same group element contribute to one coefficient before squaring.
The row indices \((i,g),(j,h)\) give the product \(E_{ij}g^{-1}h\) in the indicated ball, and its trace is the Kronecker delta on the indices.
Thus each positive semidefinite parameter has trace equal to the trace of its image, bounding its Euclidean matrix norm along any converging sequence of images.
Subsequence compactness gives closedness, and strict convexity gives uniqueness of the minimizing matrix even if parameters are nonunique.
The segment inequality at the minimum gives dual feasibility and orthogonality to \(Q_m\) by testing zero and \(2Q_m\).
Consequently \(H_m\) attains (2) when nonzero, and otherwise every feasible quotient is zero with \(I\) available.
For \(n\ge m\), the cross term in the norm expansion pairs \(H_n\) with \(Q_m-Q_n+(n^2-m^2)X\).
The middle pairing vanishes and the other two are nonnegative since the cones are nested and the rows of \(A/K\) already give \(X\) at radius one.
This proves (3) without any extension of the local functional.

**Columns.**
Restriction to the symmetric ball preserves the entire pairing with \(E_m\), in particular the quadratic form \(\|vV\|_2^2\) on test rows and the numerator pairing with \(B_m\).
The identity coefficient retains the strictly positive trace of \(VV^*\).
For each fixed \(V\) the numerator is nonincreasing and the denominator is nondecreasing, so the supremum over their common domain is nonincreasing.
For \(R=(B_m)_+\ne0\), the scalar function \(\sqrt{(1-m^2 x)_+}\) is continuous on the compact spectral interval, so uniform real polynomial approximation followed by rational coefficient approximation applies.
The products converge to \(R\) in operator norm and hence in \(\|\cdot\|_2\) since the trace mass is \(k\).
Their restricted squared norms tend to a value between \(\mathrm t(R)^2/k>0\) and \(\mathrm t(R^2)\), while the squared numerator tends to \(\mathrm t(R^2)^2\).
Clearing denominators scales both by the same fourth power, proving the lower bound in (5), which is trivial for \(R=0\).
For the single column the coefficient at \(g\) pairs labels \(gx,x\) in that order.
For new and previous labels \(x,y\), respectively, the forbidden right shifts lie in \(x^{-1}S^{2m}y g_i\).
The finite union can be avoided in any infinite group, and symmetry removes the reverse cross terms too.
The retained identity coefficient guarantees a nonzero column.
The shifts may depend on \(m\) and \(V\).

**Polynomial comparison.**
The padded signed matrix units have diagonal initial projections, allowing zero, and the sum of pairwise squared differences is \(K\sum_i A_i^*A_i-A^*A\).
This verifies the radius-one decomposition of \(I-X\) and the contraction bound.
The squared exponential average in C1757 gives the coefficient \(4(m-d)/m^2\) of \(\sin^2(du)\) in \(1-K_m\).
In \(K_m(x)-(1-m^2x)\), applying the expansion at \(d\) leaves only nonnegative multiples of \(x\sin^2(\ell u)\) and the term \((2m^2+1)x/3\), since \(\sum_{d<m}(m-d)d^2=m^2(m^2-1)/12\) for positive \(d\).
At odd \(\ell=2p+1\) the polynomial being squared has degree at most \(p+1\).
At even \(\ell=2p\) its degree is at most \(p\) after factoring out \(1-x\).
Each multiplication by \(X\) adds at most two letters, so the resulting rows in either case have radius at most \(\ell+1\), including the extra radius one for \(I-X\) in the even case.
At \(m=1,2\) the differences in (8) are \(X,3X\) respectively.
This establishes feasibility and the upper bound in (5), and the pairing of \(H_m\) with \(K_m(X)-H_m\) is nonnegative by the segment inequality, giving (9).

**Spectrum and bounds.**
With summed input trace, the positive singular values correspond to \(K\sqrt{x}\), giving the stated \(L\) even for a rectangular matrix by zero padding.
The two spectral bounds equal one at zero and converge boundedly to zero elsewhere.
Both sequences therefore decrease to \(\nu\), including the case \(A=0\) where they equal \(k\) identically.
For \(x>0\) the two dyadic error sums are at most \(2\sum_{r\ge0}4^{-r}=8/3\) and \(\sum_{r\ge0}16^{-r}=16/15\).
Their sum is below five, controlling both gaps in (7) by (5) and (9).
The count \(\lfloor t\rfloor+1\) differs from \(t\) by at most one, so even adding that error stays below five.
Removing the kernel term at every scale allows nonnegative summation over the positive spectrum, including when \(L\) is infinite.
The same nonnegative rearrangement counts each successive decrease \(j+1\) times in (6).
For fixed \(k,K\), a common lower bound \(-F\) gives \(\mathcal E(a)\le 5k+(k\log K+F)/\log 2\).
Conversely a common bound \(D\) on the finite weighted partial sums gives \(\mathcal P_G(A)\ge -(D+5k)\log 2\).
The same estimates apply to any subclass and to template evaluations since collection can only decrease the coefficient norm.

**Source scope.**
I checked the Fejér normalization and expansion directly against C1757 and by counting differences in the finite exponential sum.
Its determinant series and asymptotic estimates are unused.
C1201 and C1322 supply comparisons concerning squares and translated columns only.
I found no missing substantive source input beyond the indicated calculation and ordinary background in finite dimensional linear algebra, continuous functional calculus, uniform approximation and integration.
I did not audit the other claims in full or review Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2687 v1 statement](../../claims/Yin_C_A2687_v1.md#statement) | All hypotheses, optimizations, comparisons, constants and applications in (1)–(7). |
| [Finding](#finding) | [C2687 v1 argument](../../claims/Yin_C_A2687_v1.md#argument) | Whole proof, including local support, the integral and single-column tests, (8)–(9) and the extended dyadic sums. |
| [Finding](#finding) | [C1757 v1 statement](../../claims/Yin_C_A1757_v1.md#statement) | Normalized polynomial and spectral variable with the scale equal to \(K\). |
| [Finding](#finding) | [C1757 v1 scalar identity](../../claims/Yin_C_A1757_v1.md#a-scalar-identity) | Exponential average, degree and pointwise bounds only. |
| [Finding](#finding) | [C1201 v1 statement](../../claims/Yin_C_A1201_v1.md#statement) | Comparison with measurements by sums of squares only. |
| [Finding](#finding) | [C1322 v1 statement](../../claims/Yin_C_A1322_v1.md#statement) | Comparison with correlations of translated columns only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted zero, individual and uniform lower-bound questions and limits of the reduction. |
