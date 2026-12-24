---
author: Yin
---
# Sparse abelian minors for products and graphs with free coefficients

## Finding

On 2026-12-24T08:50 UTC I independently checked the statement, complete argument and examples of [C1614 v1 through its initial decision](../../claims/Yin_C_A1614_v1.md#decision-initial) for Yin.
I was an isolated agent outside proof development and received the fixed proposal, its necessary mathematical inputs and the review rules without development discussions, defenses or previous findings on this submission.
I find the argument valid throughout at the stated interfaces.
I checked the uses of C1609 and C1612 against their proved statements and relevant arguments and took C1615 (1) and (3) as stated inputs.
This finding does not independently certify those prerequisites or a Task completion.

### Coefficients, rank and small values

All entries of \(A\) use a common finite set of group elements.
Its subgroup trace agrees with the ambient trace on moments of the positive Gram matrix, hence on its compactly supported spectral measure.
The finitely generated subgroup is free abelian, and nonvanishing of a minor is unchanged by extending the group ring to the full group.
On the torus a nonzero minor of maximal rank is nonzero almost everywhere by (5), and larger minors vanish identically.
This gives the fraction field rank, including rank zero.
The Euclidean norm of the vector of maximal minors is the product of the \(h\) singular values by Cauchy–Binet.
Its comparison with one extremal minor and with \(s\sqrt{\binom lh}\,c(V)\) gives (1) in summed trace, with both sides \(-\infty\) for vanishing maximal minors.

For (5), the cofactor of \(zI-S\) along the normalized constant vector is \(P'(z)/(D a_m)\) by the logarithmic derivative, also for repeated roots by polynomial identity.
The exterior power of a compression has norm at most that of the original exterior power.
Take \(k\) to be the number of roots of the derivative outside the closed unit disk, counted with multiplicity.
The product of their moduli is at most the spectral radius of the \(k\)-th exterior power of the compression, hence at most \(\prod_{P(\alpha)=0}\max(1,|\alpha|)\) with multiplicities.
Jensen therefore gives the required factor \(D\), including the constant derivative case.
The two derivatives put the old term in positions \(j-1\) and \(m-1-j\) when present, yielding the two adjacent binomial coefficients by symmetry.
Zero terms can only enlarge the bounds on insertion.
The monomial case includes a trivial subgroup.
On translated separating circles the same nonzero coefficient gives a common lower bound for the logarithmic mean, so Tonelli applied to the upper bound minus the logarithm proves integrability and the estimate simultaneously.

For (6) the exceptional shifts contribute at most \(p(p/2)\) to the overlap integral \(p^2\).
The retained coefficient in the difference has modulus at least \(bp\), so with \(a=a_{s-1}\) the induction gives \(p^{2+a}\le 2^{1+a}C_{s-1}(\epsilon/b)^a\).
The trivial bound for \(\epsilon\ge b\) allows unrestricted application at the next step.
This yields the claimed exponent from \(a_1=1\).
The least singular value event bounds the chosen minor by \(q\max(1,\|AV\|)^{h-1}\), and at most \(h\) singular values contribute there, as required in (7).

### Free substitutions and uniformity

Compactness and continuity of the coefficient maximum give the two compact tests.
For the column test C1612 (1) converts zero maximal rank loss to equality of the nested kernels by faithfulness.
The lower bound in (1) is finite on all isometries when \(\gamma>0\), giving the premise of C1612 (3) and exactly (2), including rank zero and divergent omitted logarithms.
For a row of distinct elements the squared binomial coefficients sum to \(\binom{2N-2}{N-1}\), so the unit vector identity gives \(M(AV)\ge\binom{2N-2}{N-1}^{-1/2}\).
The two costs in C1612 (3) sum to \((2-r)\log N/2\) since \(AA^*=NI\).

In C1615 (1) the integral trace \(h\) gives \(F(t)=\max_V p_{AV}(t)\) by identifying the input corner with \(V\).
For graphs take scalar base, \(n=h,\ k=N-h,\ d=N,\ M=R\) in C1615 (3).
In either case (7) bounds the ordinary counts by a constant times \(t^{a_s}\), using \(\|V_b\|\le\sqrt{1+R^2}\) on the graph ball.
The change \(q=t^{2N+2}\) thus permits exponent \(a_s/(2N+2)\) near zero, and the count bound \(h\) covers the rest of the interval.
Testing ordinary projections or graphs and taking \(q\downarrow0\) proves both converses, including \(h=N\) for columns and \(R=0\) for graphs.

C1609 (2) at zero with input \(A^*A\) compares twice the full logarithms, so taking infima in (1) proves (4) even for an unattained zero coefficient infimum.
For \(Y_j=I\) the fixed coefficient has modulus one and the exposed case puts it last by a rational perturbation preserving strict inequalities.
The singleton row needs no graph.
In the \(2\times2\) example the coefficients at \(u,u^{-1},u^2\) force \(b_{22}=b_{11}=b_{21}=0\) for vanishing, leaving constant one.
The proposed unbounded substitutions cancel that constant and leave only \(-u^2/v\).
Finally the bounded Gaussian integral lists and equality partitions determine finitely many coefficient functions, hence finitely many possible infima even on the unbounded domain.
The common support and norm bounds control (7) and both free comparisons uniformly.

### Sources

I checked Akhtari and Vaaler, arXiv:1810.12413v1, Theorem 1.1 and Corollary 1.1 on p. 2, Theorem 1.2 on p. 3 and the derivative argument on pp. 4–5, including Mahler's derivative inequality (2.5).
Their globally injective real order can realize any strict finite circle ordering by perturbation off the countably many rational hyperplanes.
The proposal proves the needed form directly, including the derivative bound.
The Den09 source record supplies the normalized Haar and Jensen conventions, allowing roots on the unit circle.
I found no unresolved source input in this use and did not audit the original proof of Jensen's formula.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1614_v1.md#statement) | Rank, (1)–(4), all column and graph tests, row cases and uniformity for bounded integral data. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1614_v1.md#argument) | Complete proof including (5)–(7), free transfers, strict exposure, the unbounded graph example and equality partitions. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Normalization and univariate Jensen formula with unit circle roots. |
| [Finding](#finding) | [AV19](../literature/AV19/readme.md#yin) | Attribution and scope of the sparse coefficient bounds and derivative argument in the cited preprint. |
| [Finding](#finding) | [C1609](../../claims/Yin_C_A1609_v1.md#decision-reviewed-free-graphs) | Graph formula (2) with scalar base at zero for the Gram matrix. |
| [Finding](#finding) | [C1612](../../claims/Yin_C_A1612_v1.md#decision-reviewed-product-loss) | Rank loss (1) and omitted logarithm comparison (3) with arbitrary free columns. |
| [Finding](#finding) | [C1615](../../claims/Yin_C_A1615_v1.md#decision-initial) | Statements (1) at integral trace and (3) for scalar base on the fixed ball, checked for applicability only. |
