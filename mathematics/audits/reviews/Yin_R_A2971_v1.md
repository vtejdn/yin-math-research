---
author: Yin
---

# Review of the spectral estimate for moving Gram matrices

## Finding

At 2027-01-01T23:24 UTC a separate agent for Yin, uninvolved in development, independently checked the full [statement](../../claims/Yin_C_A2980_v1.md#statement) and [argument](../../claims/Yin_C_A2980_v1.md#argument) of C2980 v1.
The initial review used the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope and the cited mathematical inputs below, without development discussions, assessments or earlier reviews.

The spectral estimate (5), tail (6), injectivity and all the asserted moments follow under (1)–(4).
The exclusion in (7) holds for \(U,V\in M_k(\mathcal N(G))\), the size used in [C2977](../../claims/Yin_C_A2977_v1.md#a-necessary-infinite-orbit-with-many-repetitions) and [C2979](../../claims/Yin_C_A2979_v1.md#testing-the-actual-action).
**The size of \(U,V\) needs to be explicit.**
The statement specifies a rectangular \(A\) and leaves the widths of \(U,V\) unstated.
The equations alone permit rectangular factors, for which the exclusion is false.
Take \(G\) and the action trivial, \(m=k=1,\ w=2,\ g_1=e\) and
\[
 A=A_1=U=(1,0),\qquad V=(e^{-d},\sqrt{1-e^{-2d}}),\qquad d>0.
\]
Then \(S\) is empty, (1) holds for \(J=\Gamma\), (2) is vacuous and \(X=UU^*=VV^*=e^dUV^*=1\).
In particular allowing \(U,V\) the same size as \(A\) would invalidate the last step of the argument.
This limitation leaves the spectral estimate unaffected.
The estimate depends on the fixed data and the two ratio tests, so it settles neither general question in the contract.

### Subgroup order and averaging

Intersecting in the middle subgroup gives \([H:H\cap W\cap U]\le [H:H\cap W][W:W\cap U]\) when both indices are finite.
This proves transitivity, and a common finite-index intersection gives multiplicativity of \(r\).
Replacing a group by a commensurable one preserves the antecedent in (1) in either direction, and the two extra factors of \(r\) cancel by conjugacy.
Thus intersection with the finite-index kernel \(\Gamma_0\) is legitimate.
A cycle of strict comparisons would compose to a strict comparison with a conjugate.
For (8), after fixing the first group, any two qualifying conjugates of the same second group are commensurable with each other and have ratio one.
Finitely many pairs of list members therefore suffice even with unbounded individual indices.

The subgroup \(K_H\) contains \(K\), so projection onto \(\ell^2(K_H)\) commutes entrywise with the coefficient factors on either side of a ratio.
A ratio outside \(K_H\) sends this subspace into its orthogonal complement.
This verifies the pair selection for bounded coefficients without normality or finite Fourier support.
Square summability removes infinite orbits from invariant trace vectors, and the retained operators have finite orbit because their coefficient tuples and retained ratios do.
This proves (9).
The least-norm point of the closed convex hull of the simultaneous translates of the triple is fixed and preserves every inner product with a fixed vector.
It therefore gives the three projections with common approximating weights, even for nonamenable \(H\).
Summation on \(Q(\delta_e\otimes e_j)\) gives \(\mathrm t(QYQ)=\mathrm t(QY)\) for each translated matrix \(Y\).
Cauchy–Schwarz for this sum and for the common convex weights, followed by the continuity estimate \(|\omega(Y)|\le p^{-1/2}\|Y\|_2\), gives (10) with the stated convention at zero.

### Induction and counting

For finite-index \(H\), finite \(H\)-orbits are precisely finite \(\Gamma\)-orbits.
Compression to each right \(K\)-coset and summation preserve (3) for \(P_0\) by Cauchy–Schwarz and invariance of \(K\).
Applying (10) at the inverse steps costs at most \(2d\) in the iterated lower estimate for \(F_0(gh)\).
The positive average in (4) supplies one term at least \(\beta\) after translation by every \(g\).
This bounds \(F_0\) uniformly and passes to (9), including when \(S\) is empty.

For \(H\prec W\), passage from \(J_T\) to \(J_{T_0}\) intersects finitely many finite-index stabilizers.
Each new \(W_1\) has finite index in \(W\), hence \(H\prec W_1\), and for every \(g\) in the piece one has \(g^{-1}W_1g=J_{T_0}\).
Thus the partition, the \(D_C\) and the \(V_C\) are constant there.
The retained diagonal sum equals the \(W_1\)-average because every term is fixed.
Its trace against \(Q\) gives \(p e^{-L}\le m_0\le p\), and its operator bound gives \(\|V_C\|\le1\).
Since \(H\cap W_1\) has finite index in \(H\), \(K_{W_1}\subseteq K_H\).
The extra retained terms join whole blocks, and their sum against \(Q\) must have modulus at least \(m_0/2\) in (11).
There are at most \(m^2\) ordered cross terms, giving (13) with the stated order of the ratio.

For fixed blocks the phases align the correlations, so \(\|V_C\|_2\le\sqrt{m_0}\) gives \(\|ZV_{C'}\|_2\ge 2\delta\sqrt{m_0}\).
The low part costs at most \(\delta\sqrt{m_0}\).
For \(E=\mathbf1_{(\delta,\infty)}(|Z|)\), cyclicity across the rectangular factors and \(V_{C'}V_{C'}^*\le I_w\) bound the squared high part by \((w/k)\tau_G(E)\).
Consequently \(c n^\epsilon\le L+\log(1/p)+\log(16m^4wC/k)\) for every finite choice of distinct admissible images.
This bounds their total number polynomially in \(1+\log(1/p)\).
The fiber through \(g_2\) is the right coset of \(W_1\cap\operatorname{Stab}(y)\) in the argument.
It preserves \(H\preceq W_2\) since \(y\in K_H\), and adds a ratio outside \(T_0\).
The bounded depth and the finite list of splitting indices give a uniform polynomial bound for the cover.

On each \(Hg\) the finite permutation quotient for (9) can be refined by the kernels of the actions on the finite coset sets of \(H\cap W\).
Nonnegativity and the strict threshold \(e^{-L}/4\) give a fraction greater than half satisfying (11).
Each terminal coset meets \([W:W\cap H]\) cosets of \(H\) and contributes the fraction \(1/[H:W\cap H]\) in each.
By (8) the summed fractions are at most \(C_3\) per terminal coset, so \(N\) is at most \(2C_3\) times the size of the cover even with overlaps.

### Spectral and product conclusions

The [finite support computation of C2978](../../claims/Yin_C_A2978_v1.md#a-dirichlet-estimate-on-the-acting-group) uses permutations for the energy identity and the zero sum of \((I-T)f\).
Capping preserves (10), and taking the shifted positive part gives the lower bound \(-(d+M)\) on that difference.
Its support has size at most \(3N\), so the energy is at most \(12t(d+M)N\).
An exit path from a maximum on the infinite connected coset graph uses at most \(N\) edges without repetition.
Thus \(t\le48(d+M)N^2\) whenever a value reaches \(t>2M\), excluding infinite values as well.
The conjugate of \(J_S\) fixes all terms of \(gP\).
For the spectral projection in (6), (5) yields \(p\le \exp(1-(t/C_1)^{1/D})\), which excludes a kernel by faithfulness and gives every positive logarithmic moment by integration.

In the [normalization of C2977](../../claims/Yin_C_A2977_v1.md#factoring-out-an-invariant-form) with [inverse words as in C2979](../../claims/Yin_C_A2979_v1.md#common-smallness-for-the-finite-list), the inverse letters generate the finite permutation image as a monoid.
The full uniform list containing the identity gives invariant injective \(R\) by compression of \(X\).
For each factor \(D\) with \(DD^*\le R^2\), the contraction \(R\xi\mapsto D^*\xi\) extends uniquely by density and commutes with right translations.
This works on the subgroup for each \(A_i\), and uniqueness preserves the finite tuple orbit.
Cancelling \(R\) on both sides gives equality in (4) with \(\beta=1/(m|I|)\) and the normalized product equation, which gives (3).

For square factors the resulting injectivity of \(P\) makes \(U',V'\) and their adjoints injective by equality of support traces.
Their singular laws are those of \(P^{1/2}\).
As in [C2948](../../claims/Yin_C_A2948_v1.md#applying-the-two-product-laws), [C1327 (4)–(5)](../../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) compares \(U'(V')^*=e^{-d}P\) with \(P^{1/2}P^{1/2}\).
Using \(t/2\) for each marginal and \(\tau=\mathrm t/k\) yields \(\liminf_{t\to\infty}t\,\tau\mathbf1_{[0,e^{-t}]}(P)\ge d\) as in C2978 (5), even for finite \(\Gamma\).
This contradicts (6).
For wider factors the injectivity inference fails on the larger domain.

The cited local inputs suffice at the square-factor scope just described.
I checked their applicability and the local extensions, taking the upstream product inequality as given.
This review did not re-audit the upstream proofs, repeat the literature search or assess novelty.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2980 v1 statement](../../claims/Yin_C_A2980_v1.md#statement) | All hypotheses and conclusions, including the missing width specification in (7) and the counterexample for rectangular factors. |
| [Finding](#finding) | [C2980 v1 argument](../../claims/Yin_C_A2980_v1.md#argument) | Whole proof and cited interfaces, with (5)–(6) verified and the final product contradiction valid for square factors. |
