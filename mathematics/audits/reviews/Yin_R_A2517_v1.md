---
author: Yin
---
# Independent review of the two local null equations on hyperbolic groups

## Finding

At 2026-12-30T11:34 UTC I independently reviewed the full statement and mathematical argument of C2538 v1, including the examples and limitations.
I was the isolated reviewing agent and took no part in developing the proof.
I received the fixed mathematical texts of C2538, C2144 and C1162 and the A0006 v2 contract, without prior findings or development discussions.
I found the estimates and their stated implications valid.
They concern a fixed injective square matrix on a word-hyperbolic group, allowing torsion, and do not decide the general lower bounds in the contract.

### Weighted equations and spectral mass

The right action on the Cayley graph is free on vertices even in the presence of torsion.
The block Hilbert–Schmidt norms of a projection have squared orbit norm equal to its summed trace \(p\).
Thus the output-sphere restriction in C1162 (4) gives \(C_0(1+m)\sqrt p\), and the exponential square sum gives (4).
The ramp estimate in C1162 (9) absorbs both weights in (2) because \(2a<\alpha\).
Fixed right translations cost at most fixed exponential factors.
For (3) the finite row corresponding to \(\xi\) in C2144 (2) has weighted image norm \(\|DB^*\xi\|_2\) at \(t=a\).
The adjoint is injective by the finite trace and polar decomposition, so this applies on both sides.
The annihilator of all \(DB^*\xi\) is exactly the image under \(D^{-1}\) of the weighted kernel, by testing one site at a time.
Duality gives (3) with the smaller of the two positive exponents.

I checked (5) with the strict low cut, which allows an atom at the chosen quantile.
The dyadic intervals below that quantile charge each negative logarithm with weight at least \(q_n/4\).
The low projections for \(A,A^*\) have equal trace.
For \(p\ge q_n\), discarding the low part of \(|U^*|\) costs at most \(q_n/2\) in trace against \(P\), without requiring commutation.
The largest column therefore gives evaluation at least \(b_n/\sqrt{2k}\) after normalization to ordinary norm \(1/\sqrt p\).
The same choice on the other side is independent.
Projection to the two kernels costs at most \(C\lambda/\sqrt p\) per vector in weighted norm and increases the pairing bound \(2\lambda/p\) by at most \(2MC\lambda/\sqrt p\).
When \(\theta_n>0\), a single sufficiently small \(c_0\) preserves the evaluations and makes the sum of these bounds strictly smaller than \(\theta_n\) at the threshold in (7).
This also rules out \(p\ge q_n\) when the feasible set is empty.
For (12) the extra ordinary norm cost is at most \(Ce^{a m_n}\lambda/\sqrt p\), covered by the additional threshold factor in (13).
Integration on \([q_n,2q_n]\) now costs only the stated logarithmic series, the summable dyadic depth term and, in (13), the summable \(a q_n m_n\).
The rest of the quantile interval is bounded away from zero by injectivity.
C2144 (16)–(17) apply with squared graph norm \(k\) and give the claimed uniform integral without a uniform division constant as \(t\) tends to zero.

For a finite list, compression costs at most \(M^2\) times the largest discarded norm.
Weak limits preserve all fixed local constraints, and compactness of each weighted operator makes its pairing continuous on the bounded weakly compact product.
This proves convergence of the infima, eventual emptiness when appropriate and finite witnessing of any strict loss in separation.
In (8) the finite rank operator between the projections is the bounded outer product of \(DV\delta_{e,i}\) and \(DU\delta_{e,j}\).
This interpretation uses finite support and requires no domain condition on \(DP_R\).
The two largest components give product at least \(c^2b_n^2/k\), so half survives the prescribed operator error.
The coefficient bound gives the claimed cost even for \(\log L_n=O(n^h)\) with any fixed \(h>0\).

### Obstructions and the cyclic test

By (9) the differences \(BL-FB\) and \(B^*F-RB^*\) act from \(\mathcal H_{-a}\) to its dual \(\mathcal H_a\).
The two factors \(B\) therefore kill the respective fields after expanding the pairing.
If \(b_n\to0\), two nonzero evaluations on the weighted kernel would contradict positivity along any unbounded subsequence.
An annihilating evaluation puts all its weighted columns in the closure from (3).
C2144 (2) gives Cauchy preimages in a positive exponential norm and C1162 (5) makes their translates a bounded convolution, establishing (10).
If \(\limsup b_n=b_*>0\), (5) forces both lower spectral bounds \(b_*\).
For \(B\) without a lower bound, the row block of \(BP\) has norm at most \(\lambda\sqrt p\) in Hilbert–Schmidt norm.
On the normalized columns this gives residual at most \(\lambda\) at every site, independently of \(\lambda/\sqrt p\).
The sphere bounds yield (11) by a subsequence and the prescribed evaluations are at least \(b_*/\sqrt k\), sufficient for every large \(n\).
For \(B\) bounded below the geometric inverse has exponential square tails by its linear propagation bound.
In the spectral comparison after (10), the projection onto the low space of \(|U^*|\) is injective on the indicated low space of \(|B|\).
Indeed a nonzero vector in its kernel there would violate the form inequality strictly.
Only this injection is used for trace comparison, with no assertion of surjectivity.

For \(H^2\) the fourth power of the modulus of the normalized geometric sum has degree at most \(2N\) in \(x\) and \(x^2p_N(x)\le N^{-4}\).
The truncation leaves the inner \(2Nr\) ball unchanged after filtering, and exponential weighting controls the outer error.
The product of the ordinary norm and residual estimates is \(O(N^{2\sigma-3})\), tending to zero precisely in the required strict range.
Boundedness of \(K\) suffices for passage to the limit.
A separating functional for the weighted sum of sphere norms gives sphere representatives of growth \(O((1+m)^\sigma)\) solving the adjoint equation, which here is \(Hv=0\).
The two failures of approximation would thus contradict positivity.
Selecting the same side along a subsequence increasing to \(3/2\) gives that side for every smaller exponent, and C1162 (4) gives operator norm approximation without a bound on the preimages.

On the cyclic axis \([I-S,f]\) carries \(\delta_{-1}\) to \(\delta_0\).
All terms with \(j\ge1\) contain at least \(d\) adjoint differences on the left.
The surviving right difference is constant on the axis, giving exactly the two evaluations in the argument.
The circle estimate following C2144 (21) gives the claimed scale \(2^{-(d-1)n}\), including the identity case \(d=1\).

### Finite balls and positive kernels

Restriction makes both local maxima nonincreasing.
The squared evaluation norm is the largest eigenvalue of the positive root block, so its trace lies between that norm squared and \(k\) times that value.
Independent constraint rows and the injective least squares problems give rational systems for integral inputs.
For (14) the residual is the projection onto the local kernel, and the fitted image has norm at most one.
C2144 (2) at arbitrarily small fixed weights gives \(\ell_m=o(m)\) even for the running maximum.
At depth \(\ell_m\) the fitted part contributes at most \(1/m\) per column after the spectral projection.
Taking the better side gives (15).
Conversely the degree \(N-1\) filter sees only the prescribed zero equations at the root because \((2j-1)r\le m-r\).
Its squared spectral bound sums against \(1/m\) to \(O(1+\log^-x)\) by splitting at \(4rL/x\), simultaneously for both sides.
Summation by parts controls the depth errors and gives the two stated sufficient tests for linear and logarithmic upper bounds on \(\ell_m\).
The abstract example has last summand asymptotic to \(1/(m\log m)\), while the cyclic constant field already prevents crude summability.

The path metric comparison of C1162 holds at \(2\log b\le\alpha\).
It makes the prescribed functions Lipschitz on the smaller ball, and the minimum extension preserves their values.
Every discarded neighbor has product at least \(l-r\), giving the uniform norm error (16).
The vertex constraints suffice because \(J_f\) is linear in the prescribed values, and \(2(x|y)_e\) is integral.
For (18) the adjoint of the local equation has its entire image inside the larger ball.
Its lower singular bound gives the correction \(\lambda N_m\), and the initial unit columns have root norms at least \(\sqrt{p/k}\) for \(p>0\).
For \(p=0\) both bounds are immediate.
The translated pairings cost at most \(2\lambda+Cb^{-2l}+4\|A\|\lambda N_m\), uniformly since \(l+\lfloor m/4\rfloor\le m\).
At the first depth \(N_m=O(b^{m/4})\) by C2144, and at the second \(\lambda N_m\le m^{-4}\).
These give the two tolerances and squared errors in (18).
Both depth sequences tend to infinity and the second grows sublinearly, so the integrated errors are finite.
Divergence forces the indicated large terms infinitely often for each fixed \(\delta>0\), justifying the separate root rescalings.

For the simultaneous kernels the projected root matrices divided by \(p\) have squared Hilbert–Schmidt norm \(1/p\) and root trace one.
Applying the sphere estimate a second time to \(PE\) or \(QE\) cancels the normalization, and the row estimate from (11) bounds the site residuals by \(\lambda\).
The common sphere bounds imply strong weighted convergence on a single subsequence, preserving positivity on every finite set.
For each fixed pair of translations and each bounded test the prelimit pairing is at most \(2\lambda/p\), so this same subsequence works for all tests.
Unbounded mass divided by \(\lambda\) would supply such a sequence.
At the divergent depths the column corrections together cost at most \(\lambda N_m/\sqrt p\), eventually at most \(b^{-m/2}\).
Products of two points of the smaller ball with the second inverted lie in \(B_m\).
This gives entrywise proximity to positive arrays and the rescaled simultaneous pairing bounds, without requiring positivity after correction.

### Automatic smallness and examples

For (20) a local \(B\)-solution solves the Gram equation through \(m-2r_B\).
Both translated \(B\)-images vanish on \(B_l\) for large \(m\), leaving only the three uniform compression errors of order \(b^{-2l}\).
For (21) the filter differs from one by a multiple of \(x^d\), has propagation at most \(m/8\) after substitution and has residual \(O(N^{-2d})\).
It preserves every entry needed on the translated smaller balls because \(3m/4+m/8\le m-r\) eventually.
Hence the tolerance \(m^{-2}\) imposes no further restriction for \(d\ge2\).

On the usual integer axis the half step gives the product bound \(2z\) for the first difference.
For the square the two shift sums leave precisely the two endpoint differences shown, of total modulus at most \(b^{-2(l-1)}\).
The constant unit fields defeat the first series.
With propagation bound two, affine behavior on the central interval gives \(O(1/m)\) for the squared root, and two summations from an endpoint give \(N_m=O(m^2)\), sufficient for the second series.

On the ten-regular tree the oriented edge inequality gives \(9/3+3=6\) per vertex, with equality forcing unchanged squared mass in successive descendant generations.
The truncated radial vectors have bounded residual from the root and the two boundary levels, proving lack of a lower bound.
For the square with propagation bound two, levels \(2\) through \(m-2\) give the full fourth differences on indices \(0\) through \(m\).
The root equation reduces to \(16a_0-20a_1+40a_3=0\).
The positive limiting Gram matrix and sphere counts then give \(|a_0|^2=O(m^{-3})\) for unit fields.
Under (12) this becomes \(O(q_n^{-1}m_n^{-3})=O(\sqrt{q_n})\), excluding (6) at \(b_n=1\) while \(\sum q_nm_n\) converges.

I checked the cited project estimates at their actual uses and found no missing substantive proof input.
The search discussion is background.
I did not audit the literature search, external source history or any Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2538 statement](../../claims/Yin_C_A2538_v1.md#statement) | Entire statement, hypotheses, quantifiers, conclusions and limits. |
| [Finding](#finding) | [C2538 argument](../../claims/Yin_C_A2538_v1.md#argument) | Whole mathematical argument, including (1)–(21), simultaneous positivity, examples and direct dependency uses. |
| [Finding](#finding) | [C2144 statement](../../claims/Yin_C_A2144_v1.md#statement) | Graph normalization, weighted division and adjoint applicability. |
| [Finding](#finding) | [C2144 argument](../../claims/Yin_C_A2144_v1.md#argument) | Column and ball forms of (2), uniform integral in (16)–(17) and circle estimate following (21). |
| [Finding](#finding) | [C1162 statement](../../claims/Yin_C_A1162_v1.md#statement) | Free right action, untwisted Cayley graph and summed trace. |
| [Finding](#finding) | [C1162 argument](../../claims/Yin_C_A1162_v1.md#argument) | Shell and convolution estimates (4)–(5) and path metric and separator bounds (9). |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of normalization and scope only. |
