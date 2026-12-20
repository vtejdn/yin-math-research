---
author: Yin
---

# Independent review of the differential of a rank-one boundary

## Finding

At 2026-12-20T11:47 UTC I completed an initial independent review for Yin of the full [statement](../../claims/Yin_C_A0936_v1.md#statement) and [argument](../../claims/Yin_C_A0936_v1.md#argument) under the [open decision](../../claims/Yin_C_A0936_v1.md#decision-initial) of 2026-12-20T11:43 UTC.
I worked in a separate agent context and took no part in proof development.
I formed my findings from the claim, its mathematical inputs and the relevant contract scopes without proposer dialogue, author defenses or prior findings on C936.
I then compared the unchanged dependency checks in [R893](Yin_R_A0893_v1.md#finding), [R791](Yin_R_A0791_v1.md#finding), [R718](Yin_R_A0718_v1.md#finding) and [R172](Yin_R_A0172_v1.md#rank-one-separation) at their recorded scopes.

**Mathematical conclusion.**
The argument proves the two isometries, the rank and support assertions, the boundary equivalences and the conditional application to complex strong Atiyah.
I found no unresolved implication.
The conclusion leaves existence of the constrained solution in (7) open.
It gives no general integrality result for the matrices of [A0004](../../tasks/Yin_T_A0004_v2.md#contract) or [A0005](../../tasks/Yin_T_A0005_v1.md#contract), and this review makes no Task completion assessment.

### Isometries and affiliated supports

The map \(k\mapsto hk^{-1}\) is bijective, so each Gaussian series converges in square mean with the given variance.
Reindexing the independent coordinates by \(k\mapsto kg\) shifts \(h\) to \(hg\) in the samples.
This gives the [covariant algebra and trace](../../claims/Yin_C_A0930_v1.md#the-integral-error) and the [tracial inclusions](../../claims/Yin_C_A0836_v1.md#inclusions) for the group algebra and the doubled probability space.
The identity column identifies \(L^2(M)\) with \(H\), and the columns \(L_a\delta_k=\rho_k a\) have closed span \(A\).
A left projection fixes \(L_a\) exactly when it fixes its identity column, giving left support \(P\), and likewise \(Q\) for \(L_b\).

For the first entry, diagonal truncation at height \(N\) incurs squared column error
\(\|a\|_2^2\mathbb E(|y_e|^2 1_{\{|y_e|>N\}})\to0\).
The measure limit is the closed product by [C766](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices).
With inner products linear in the first variable the column pairing gives
\(\sum_h a(h)\overline{a'(h)}\,\mathbb E[Y(b)_h\overline{Y(b')_h}]=\langle a,a'\rangle\langle b,b'\rangle\).
The second entry gives the same pairing with the factors interchanged.
Thus each entry extends isometrically, including zero inputs, and the squared row norm is twice the squared tensor norm.
Left translation replaces \(h\) by \(g^{-1}h\) in both fields and in the rows of the convolutions, proving (2).
For finitely supported increments the ordinary sitewise product rule gives (1).

Writing \(C=\operatorname{diag}(L_a,L_b)\), we have \(CC^\dagger=P\oplus Q\), \(C^\dagger C=E\), \(F=F_0 C\) and \(FC^\dagger=F_0\).
Thus the output supports agree even for nonclosed Hilbert space ranges.
By [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns), the trace of the right support of \(F_0\) is \(r-{\rm tr}(K)\).
The right support of \(F\) lies under \(E\), whose summed trace is \(r\).

### Arbitrary convolution columns and finite levels

I checked the change from projection columns in [C935](../../claims/Yin_C_A0935_v1.md#a-random-row-of-operators) separately.
For \(d=P\delta_j\), the sum of \(\|d(L_b\delta_k)\|_2^2\) over \(k\) is \(\|d\|_2^2\|b\|_2^2\).
Consequently \(yd\) is a square mean limit in \(A\cdot B\), as is \(x(Q\delta_j)\) by exchange.
The projection onto the closed sample column span is measurable and covariant by countability and is the least projection fixing \(F_0\) by the tracial column identity.
This proves \(T\le L\).
Right multiplication of \(F_0\) by a bounded kernel projection acts on its square-integrable rows, so the column substitutions require no sample domain assertion for an arbitrary vector.

The [rotation](../../claims/Yin_C_A0935_v1.md#rotating-an-independent-copy) still acts on the independent coordinates before either convolution.
It fixes \(P,Q\), gives \(F_t=\cos(t)F_0+\sin(t)F'_0\) and moves \(K\) continuously in tracial square norm.
After cancelling \(\sin(t)\), bounded approximation of \(F'_0\) with error at most \(2\|F'_0-B\|_2\) in the difference of products gives \((I-T)F'_0 K=0\).
The common meet loses at most \(2\mathbb P(|x_e|^2+|y_e|^2<\epsilon^2)\) in trace by the rank of the discarded projection on \(K\).
This tends to zero since the site variances are positive.
For a cut column the conditional second moment of \(y'u+x'v\) in \(H\) is \(\|b\|_2^2\|u\|_2^2+\|a\|_2^2\|v\|_2^2\).
Testing against the conjugate primed coordinates therefore gives (8) in the fixed sample range, and density gives \(uB,vA\) there.

The retained scalar kernel has direction \((x,-y)\) of length at least \(\epsilon\), so its coefficient \(h\) is square summable.
Multiplication by \(h\) sends the sample columns to \(-v(P\delta_j)\) and \(u(Q\delta_j)\).
The [normal Hilbert–Schmidt calculation](../../claims/Yin_C_A0935_v1.md#coordinate-blocks) therefore gives commutation with \(T_\omega\) for every finite nonzero level.
Bilinear orthogonality annihilates the sums of both displayed products, giving \(\bar h\perp\operatorname{im}T_\omega\).
Restricting to a nonzero level \(S\) gives a nonzero scalar multiple of \(1_S\) in that orthogonal complement.

For each fixed finite \(S\) the commutation and orthogonality events are measurable.
On the first event \((I-L)1_S y(P\delta_j)=0\), and on the second \(\sum_{g\in S} y_g(P\delta_j)(g)=0\).
Each scalar identity on a positive probability event holds almost surely by its unconditional Gaussian law.
Testing against \(\overline{\eta_k}\) recovers the restrictions and sums of \((P\delta_j)(L_b\delta_k)\), whose span is dense in \(A\cdot B\).
Thus almost surely every selected level reduces \(L\) and is orthogonal to its range as a vector.
Countability covers the finite sets, columns and cuts simultaneously.
When \(L=I\) orthogonality forbids a nonempty level.
Otherwise \(L\ne0\) by the positive identity diagonal \(\tau(P)\tau(Q)\) of the compression in C935.
In a torsion-free group the nontrivial support subgroup of \(L\delta_e\) is then infinite and its right cosets cannot fit in a finite level.
This proves \(K=0\) in both cases, and faithfulness gives \(s_r(F)=E\).

### Complementary spaces

Orthogonality and \(r=1\) give \(Q=I-\bar P\).
The diagonal compression has coefficient \(\tau(P)\delta_{g,e}-|p_g|^2\) at \(g\).
The coefficients \(|p_g|^2\) are symmetric and sum to \(\tau(P)\), verifying the norm-convergent sum of squares with factor \(1/2\).
Its zero space consists of functions constant on each \(Jk\) and vanishes for infinite \(J\).
For finite \(J\), the projection onto that space averages on each coset.
The nontriviality of \(P\) excludes \(|J|=1\), so \(L\delta_e\) generates \(J\).
Each cut column is consequently in the sum of the lines through \((x,-y)\) on these cosets.
Each line has ordinary trace one almost surely, and stationarity divides this by \(|J|\) at the identity, as in the [block count](../../claims/Yin_C_A0935_v1.md#a-random-block-is-a-deterministic-constraint).
The opposite bound follows from \(T\le L\), giving (4).
For infinite \(J\) the output has full trace, hence \(FF^\dagger=I\), with no estimate of the inverse norm.

### Finite tensors and phases

Inverting both matrix indices is complex linear.
A rank factorization gives a tensor decomposition of the same length, and each simple tensor gives at most rank one by conjugating its second factor in the bra.
Right composition by \(\rho_s\) preserves rank.
For \(V=T_s\rho_s\), conjugating \(V\) by \(\rho_s\) replaces \((h,k)\) in its inverted matrix by \((sh,sk)\), yielding the two left actions of \(s^{-1}\).
Subtracting \(V\) gives precisely \([\rho_s,T_s]\).
The inverted rank-one matrix is \(a\otimes b\).
This verifies both directions of (5)–(6) by equivariance and injectivity with algebraic tensors.
Testing the ordinary trace after left translation gives \(\langle\lambda_g\zeta,\gamma\rangle=0\) for every \(g\).
Inversion takes the left spans to \(A,\bar B\), giving the bilinear pairing and, under joint spanning, complementarity.

The two right support projections act by bounded right multiplications on \(L^2(M)\).
Their tensor product commutes with the simultaneous left shifts, fixes \(a\otimes b\) and preserves finite sums.
After this cut each row satisfies \(D_sE=D_s\).
Hence \(Z_s=D_sF^\dagger\) has \(Z_sF=D_s\) and gives the divergence identity, while multiplying (7) by \(F\) recovers (6).
For phases \((\alpha,\beta)\) every paired row transforms on the right by \(U=\operatorname{diag}(\beta,\alpha)\).
Since \((FU)^\dagger=U^*F^\dagger\), the identity \(Z_s=(Z_sF)F^\dagger\) forces invariance for every solution of (7) in the affiliated algebra.

### Sources and the fixed marking

The source interfaces are adequate at these uses.
I checked the [finite-trace measure topology](../literature/FK86/Yin_U001.md#measure-topology-interface) and the [relative inverse](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and [epimorphism](../literature/JZ19/Yin_U001.md#epic-rank-linearization) inputs through their source audits.
In [C157](../../claims/Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one), a nonzero nonunit of the division closure has nonzero proper kernel projection in the regular closure by finite trace and division closedness.
The [balanced identity](../../claims/Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank) holds on any fixed finite generating set by telescoping, including inverses.
The [positive-factor construction](../../claims/Yin_C_A0157_v1.md#rank-one-commutator-sums-on-one-fixed-marking) clears both sides by an injective \(c\) commuting with \(p\).
Compressing \([cP_ec,p]\) on the left by \(1-p\) and on the right by \(p\) gives complementary nonzero factors and the required sign.
Conversely a rank-one boundary would annihilate a simple tensor of two nonzero vectors after balancing over a division ring, which is impossible by choosing coordinates in bases.

I checked [LL18 v3, pp. 9–10](../../literature/pdf/LL18--arxiv-v3.pdf#page=9), including Definition 2.2 and Theorem 2.3(3), for the [criterion used by C131](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected).
One prose list on p. 9 reverses the closure names, but the definition, inclusion diagram and theorem identify \(D\) as the division closure in the affiliated algebra.
For complex coefficients, adjoint takes the row kernel of right multiplication by a matrix to the column kernel of left multiplication by its adjoint, preserving the summed projection trace.
Inversion of the group basis interchanges the right and left regular conventions.
The theorem applies for torsion-free groups, with finite generation used for the fixed marking in C157.
I accepted the established source statements at these scopes without re-auditing their original proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C936 statement](../../claims/Yin_C_A0936_v1.md#statement) | Both entry isometries, equivariance, exact ranks and supports, the finite-rank and algebraic tensor correspondences, constrained divergence, necessary phases and conditional strong Atiyah application. |
| [Finding](#finding) | [C936 argument](../../claims/Yin_C_A0936_v1.md#argument) | Whole argument including (1)–(8), arbitrary convolution columns, finite levels, complementary projections, both shift directions and the support cut. |
| [Finding](#finding) | [C935](../../claims/Yin_C_A0935_v1.md#decision-reviewed-regular-kneser) | Diagonal compression, covariant sample columns, independent rotation, kernel cut, deterministic blocks and finite subgroup trace at the uses in C936. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Affiliated column images, support inverses and dimensions. |
| [Finding](#finding) | [C766](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Truncations and product convergence in measure in a fixed finite tracial algebra. |
| [Finding](#finding) | [C157](../../claims/Yin_C_A0157_v1.md#decision-rank-one-separation) | Orthogonality, construction at a regular projection on the given marking, rank-one exclusion and division closure criterion. |
