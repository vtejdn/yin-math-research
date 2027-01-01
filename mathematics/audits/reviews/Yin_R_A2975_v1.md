---
author: Yin
---

# Independent review of the inverse estimate in C2981 v2

## Finding

At 2027-01-01T23:33 UTC an isolated agent for Yin independently checked the full [statement](../../claims/Yin_C_A2981_v2.md#statement) and [argument](../../claims/Yin_C_A2981_v2.md#argument).
The reviewer had no part in development or revision and received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the review instructions and the necessary upstream inputs.
No earlier version, assessment, review or development discussion was consulted.
The argument establishes both assertions at the stated scope.
The necessary condition concerns an exact identity with positive residual loss \(d-\eta\) under the stabilizer test.
It does not decide the determinant bounds in the contract.

### Rank and subgroup averages

I checked the [subgroup order](../../claims/Yin_C_A2980_v2.md#subgroups-and-the-order-for-the-induction) with just the [first ratio test](../../claims/Yin_C_A2980_v2.md#two-tests-on-the-ratios).
Passing to finite-index subgroups preserves both directions of almost inclusion.
In the index ratio for commensurable conjugates the factors for replacing a group and its conjugate cancel.
A chain repeating a list member up to conjugacy would compare that member strictly with a conjugate, contradicting the test.
Every infinite-index member lies strictly below the finite-index member for the empty subset.
Conjugating a whole chain to align its endpoint allows a strict step to be appended, while replacing its endpoint by a commensurable member preserves its length.
Thus the ranks used in the induction are well defined and at most \(r\).

In [C2980 v2 (9)–(10)](../../claims/Yin_C_A2980_v2.md#averaging-over-a-subgroup) invariant Fourier vectors vanish on infinite orbits, and the retained ratios and coefficients have finite orbits.
This gives the finite average without any estimate on singular mass.
Testing the translated quadratic inequality against the coordinate vectors projected by \(Q\), then using common convex weights for the three translates, gives (10) by Cauchy–Schwarz even at zero expectation.
For finite-index subgroups the retained sum is the diagonal sum.
Compression to right cosets preserves the quadratic inequality by Cauchy–Schwarz.
The [inverse-word iteration](../../claims/Yin_C_A2980_v2.md#the-induction-and-its-first-step) gives \(F_0(gh)\ge 2^{-|h|}F_0(g)-2d\), and some word has expectation at least \(\beta\).
This bounds rank zero uniformly.

### Normalization and counting

The function \(N\) is nonincreasing and finite by orthogonality of distinct labels, with the stipulated fallback even for empty \(S\).
For \(i<j\) we have \(B_i(s/2)\le B_j(s)\), so \(L\) bounds all preceding ranks for projections of trace at least \(s/2\).
The mean below \(e^{-L}/8\) puts more than half of the representatives below \(e^{-L}/4\).
In each [preliminary piece](../../claims/Yin_C_A2980_v2.md#covering-the-representatives) the subgroup fixing the finite-orbit ratios has bounded index.
It also fixes the translated coefficient tuple, so the block factors \(D_C\) are constant.
Here \(H\prec W_1\) gives both the earlier rank and \(K_{W_1}\subseteq K_H\).
Thus \(Y=E^{W_1}(gP)\) is fixed on the piece and the \(K_H\) partition joins whole blocks.
If the low spectral projection of the compression in \(Q\) had trace at least \(p/2\), its mean against \(Y\) would be strictly below \(e^{-L}\), contrary to the earlier rank bound.

On the retained projection \(R Y R=Q'\) and \(R^2\le e^L Q\).
Positivity and cyclicity bound the trace of the normalized retained sum by \(p/4\), while the diagonal contributes \(p'\ge p/2\).
One of at most \(m^2\) ordered cross terms has modulus at least \(p'/(2m^2)\).
For a fixed pair the operators \(V_C,V_{C'}\) are constant, so phase alignment and Cauchy–Schwarz give \(\|ZV_{C'}\|_2\ge 2\delta\sqrt{p'}\).
The low part costs at most \(\delta\sqrt{p'}\).
The high part has squared norm at most \((w/k)\tau_G\mathbf1_{(\delta,\infty)}(|Z|)\) because \(V_{C'}V_{C'}^*\le I_w\) and the matrix divisor stays \(k\).
This gives \(k s/(32m^4w)\) as a lower bound for scalar mass, hence at most \(B_j(s)\) distinct images per pair.

Each selected image lies in \(K_H\) and has infinite \(W_1\)-orbit.
Intersecting \(W_1\) with its stabilizer therefore preserves almost containment of \(H\) and strictly increases rank.
Finite-index splits preserve rank, so at most \(j\) selections occur on a branch.
For a terminal coset the [fractional count](../../claims/Yin_C_A2980_v2.md#counting-cosets-and-estimating-the-maximum) sums to \([W:W\cap H]/[H:W\cap H]\), uniformly bounded by (8).
Intersecting the finite permutation kernels on each vertex makes this count compatible with (9).
The number \(q\) of vertices above \(M\) is consequently \(O(B_j(s)^j)\).
The [finite support calculation](../../claims/Yin_C_A2978_v1.md#a-dirichlet-estimate-on-the-acting-group) uses only permutation steps and a path out of the support here.
If \(F_H\) reaches or exceeds \(t>2M\), take \(f=(\min(F_H,t)-M)_+\) and let \(T\) average the two forward steps.
The difference \((I-T)f\) has zero sum, support of size at most \(3q\) and lower bound \(-(d+M)\) by (10).
The energy is at most \(12t(d+M)q\), and a path of length at most \(q\) gives \(t^2/4\le12t(d+M)q^2\).
This excludes infinite values and yields exponent \((j-1)j+2j=j(j+1)\).

The subgroup \(gJ_Sg^{-1}\) fixes \(gP\) term by term, giving (1) at \(s=p\) since \(j(gJ_Sg^{-1})\le r\).
The kernel and small spectral projections then give injectivity and the rank-zero gap.
For \(r>0\), (2) bounds the right side by \(O(p^{-D/A})\), yielding the stated tail and all moments strictly below \(A/D\) by integration.
The second moment \(1/n\) supplies \(A=1\).

### Rectangular factors and exact sizes

I checked the [normalization](../../claims/Yin_C_A2980_v2.md#applying-the-estimate-to-7) using [C2977's factorization](../../claims/Yin_C_A2977_v1.md#factoring-out-an-invariant-form) and [C2979's inverse words](../../claims/Yin_C_A2979_v1.md#common-smallness-for-the-finite-list).
The finite permutation image admits a uniform list of inverse words containing the identity.
The invariant \(R^2\) dominates \(X,aX,bX\) and each \(A_iA_i^*\), and is injective by compression of \(X\).
Extending \(R\xi\mapsto Z^*\xi\) for each factor \(Z\) works at either width, including on the subgroup space for \(A_i\).
Uniqueness preserves the coefficient orbit, and cancellation gives (4) of C2980 with \(\beta=1/(m|I|)\) and the normalized identity, hence its quadratic inequality.
Injectivity of \(P\) now follows from C2981 (1) without C2980's concentration hypothesis.
Each product factor retains its kernel under this normalization, and both old and new polar factors are coisometries.
Thus \(W_{U'}W_U^*\) and \(W_{V'}W_V^*\) are unitaries, preserving the singular law of the middle product under left and right multiplication.
Equal initial projections make the product unitary, and square coisometries have full initial projection by faithfulness of the finite trace.

For [C2980 v2 (7a)](../../claims/Yin_C_A2980_v2.md#loss-from-two-rectangular-factors), [C1327 (3)](../../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) applies to three square contractions with normalized trace, allowing a kernel in the middle.
The two outer losses at cutoff \(v\) are each \(L_{2v}(P)/2\).
The lower split \(s/2,M,s/2\) gives \(L_M(T)\le d+L_{s+M-d}(P)-L_s(P)\), whose right side tends to \(d\) at fixed \(M\) by injectivity.
The upper bound at \(s=t+d,M=0\) gives \(\rho\le(t+2d)p(t)\).
This excludes \(r=0\) and also \(A>D\) at the original threshold \(\delta\).

For every sufficiently large integer \(n\), taking \(t=Cn^D\) gives \(N(\kappa\rho/(2t))\ge n>1\), so an actual maximizing average exists.
Uniform sampling without replacement preserves its mean and yields some \(n\)-term choice with squared norm on \(E\) at least \(\delta^2\tau_G E\).
Tracing \(|Z|^2\le(\delta/2)^2 I+\mathbf1_{(\delta/2,\infty)}(|Z|)\) against \(E\) needs no commutation.
It gives (3) with \(c_0=3\delta^2\kappa\rho/(8C)\).

### Source scope

The linked fixed passages supply the cited inputs at their uses.
I found no missing substantive citation in the inspected argument.
This review takes the upstream results at the indicated scopes and checks their applicability and the adaptations above.
It supplies no separate whole-proof verdict on those claims or their underlying literature.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2981 v2 statement](../../claims/Yin_C_A2981_v2.md#statement) | All hypotheses, the inverse estimate and spectral consequences, and the necessary condition at every sufficiently large size. |
| [Finding](#finding) | [C2981 v2 argument](../../claims/Yin_C_A2981_v2.md#argument) | Entire proof including the cited subgroup and cutoff arguments, rectangular normalization and sampling. |
