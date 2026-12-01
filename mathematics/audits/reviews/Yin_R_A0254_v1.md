---
author: Yin
---

# Independent review of the observable inverse Gram for three affine identities

Review performed at 2026-12-01T18:07 UTC for Yin.
The target is the entire [Statement](../../claims/Yin_C_A0369_v3.md#statement) and [Argument](../../claims/Yin_C_A0369_v3.md#argument) of C_A0369 v3 as present at this time.
The reviewer did not participate in development of v3 and received no draft, proof-generation discussion or proposing-agent mathematical explanation.
The initial read excluded assessment history, and initial mathematical findings were formed from the fixed statement and proof before the candidate's open assessment was subsequently exposed during a scoped read.
No previous review of v3 was consulted.
The reviewer had earlier independently inspected v2; that context concerns only the comparison with the earlier finite scalar test and supplies no acceptance of the new argument.

## Three identities and the observable inverse Gram

The complete argument supports the stated finite estimates, optimality, fixed-parameter limiting implication and analytic example at their stated scopes.
No mathematical correction is required for acceptance of those conclusions.
The argument does not establish sublinear growth, exclude a complete system, or produce a group counterexample.
The decisive checks are recorded below.

### All three heat estimates and trace normalization

The coordinate inclusions \(E,F\) are isometries, and the common strict heat scale makes \(P_n,Q_n\) positive contractions.
Multiplying the formal identity by \(P_n,Q_n\), followed by \(E^*P_n\), gives precisely \(Z_nH_\ell Y_n\), with the exponent \(2n\) on the left block and exponent \(n\) in the right row map.
There is no replacement of the actual left witness by an independently chosen positive matrix at this step.
For \(t\in[0,L]\), \(t(1-t/L)^{2n}\le L/(2n+1)\), so the operator-norm estimates for \(P_nA\) and \(BQ_n\) have the stated constant.
Multiplication by contractions on either side cannot increase a matrix \(L^2\) norm.
A numerical coefficient matrix has its ordinary Hilbert--Schmidt norm under the unnormalized coordinate trace composed with \(\tau\), explaining the absence of a coordinate-dimension factor in (2).
Squaring the separate bounds and summing with the positive weights proves (3).
Each nonzero coordinate anchor identity has at least one nonzero numerical multiplier; hence \(D_\omega>0\).

### Direction and entries of the combined Gram

For each index, cyclicity gives
\[
 \|ZH_\ell Y_n\|_2^2
 = (\operatorname{Tr}_2\otimes\tau)(Z^*Z H_\ell K_nH_\ell^*).
\]
Thus the Gram acts by right multiplication on the two-by-two input matrix.
It is not left multiplication, and no transpose of the noncommutative entries is introduced.
Direct multiplication gives
\[
 H_{12}K_nH_{12}^*=\operatorname{diag}(q_2,0),\qquad
 H_{21}K_nH_{21}^*=\operatorname{diag}(0,q_1),\qquad
 H_0K_nH_0^*=\begin{pmatrix}q_1&-c_n\\-c_n^*&q_2\end{pmatrix}.
\]
These identities verify both (4) and (5), including the signs and the positions of \(c_n,c_n^*\).
Right multiplication by a positive matrix is positive for the matrix tracial Hilbert-space inner product.
The inequality \(K_n\ge\rho_n I_2\) follows from the isometric coordinate compression of \(Q_{2n}\); summing \(\omega_\ell H_\ell H_\ell^*\) gives exactly the diagonal lower bound (6).
All its diagonal constants are strictly positive.

The full-support condition puts the actual block \(Z_n\) in the selected finite coefficient space.
Keeping every product endpoint makes the coefficient matrix of the combined map exact, rather than a truncation of its output.
Its Gram is consequently the compression of the preceding positive right-multiplication operator and is positive definite.
This does not require the coefficient windows to be nested.
A diagonal-only window would not supply this inclusion of the actual input.

### Optimal constant and limiting quantifiers

For the injective finite matrix \(T\), the inverse on its range is \(T^\dagger=(T^*T)^{-1}T^*\), and \(T^\dagger(T^\dagger)^*=G^{-1}\).
Equivalently, writing \(w=G^{1/2}Z\), the exact quotient to optimize is
\[
 \frac{\|\mathcal L Z\|^2}{\|TZ\|^2}
 =\frac{\|\mathcal L G^{-1/2}w\|^2}{\|w\|^2}.
\]
Its supremum is \(\lambda_{\max}(\mathcal L G^{-1}\mathcal L^*)\), with attainment in the finite-dimensional space when the map is nonzero.
If the coefficient map vanishes on the selected window, both the optimal constant and its numerator are zero.
The least-norm solution formulation in the candidate agrees with this calculation.
It establishes optimality on the full complex coefficient space, not on the smaller set of positive Hermitian blocks or on the single actual block \(Z_n\).
Applying that inequality to (3) proves (7).

For fixed pencils and scale, bounded spectral convergence gives matrix \(L^2\) convergence \(P_{2n}\to P\).
For the fixed finite list, multiplication by the fixed unitary \(h^{-1}\) and pairing against each \(f_j\in L^2\) are continuous.
Hence \(p_n\to p_\infty\), independently of the choice of full-support window at each order.
Since the positive weights and numerical multipliers are fixed, (7) yields the pointwise lower bound \(\Gamma_{n,\omega}/(2n+1)\ge p_n/D_\omega\), and therefore (8).
The same bound applies on any unbounded subsequence.
It cannot give a positive limiting lower bound when \(p_\infty=0\).
The discussion correctly leaves a parameter-dependent optimization in terms of \(D_{\omega(n)}\Gamma_{n,\omega(n)}\).
In particular simultaneous scalar rescaling of the weights multiplies \(D\) by that scalar and divides \(\Gamma\) by it, giving no gain in their product.

### The common nonzero coefficient for a complete system

The invocation of C_A0359 was checked at its actual complete-system local-pencil hypotheses, with the original output directions used as coordinate anchors.
The local-map and individual-rank interfaces in C_A0254 supply the complementary half supports required there.
With C_A0359's notation, the compressed diagonal identity gives \(U_{11}V_{11}=U_{12}V_{21}\).
Both positive factors on the left have the same nonzero support \(p_1\), so their product has strictly positive trace.
On the right, Fourier expansion is absolutely summable by Cauchy--Schwarz and \(V_{21}=V_{12}^*\), giving
\[
 \tau(U_{12}V_{21})
 =\sum_{g\in G}\widehat U_{12}(g)\,\overline{\widehat V_{12}(g)}>0.
\]
There is therefore one label with both off-diagonal coefficients nonzero, not merely a label belonging to both path sets.
The heat-path support assertion in the same section identifies it as a common open label.
The constant coefficient \(f_1=1\) is bounded, central and normalized in every relevant subgroup algebra, so it selects exactly that nonzero left coefficient and gives \(p_\infty>0\).
This conclusion uses the complete-system input; the finite estimates (2)--(7) alone do not assert that every nonzero positive block has a common open coefficient.
The original system-to-local-pencil construction and its established support identities are retained inputs, not a new whole-proof review of the reconstruction theory.

### Canonical-trace projection example and its boundary

The retained group \(F(a,b,t)\rtimes\langle c\rangle\) is torsion-free: a finite-order element projects trivially to the infinite cyclic quotient and then lies in the torsion-free free kernel.
The infinite-order element \(t\) has Haar distribution under the canonical group trace.
Thus the upper-semicircle projection satisfies \(\tau(p)=1/2\), and inversion by \(c\) gives \(cpc^{-1}=q\) up to the null endpoints of the semicircle.
For \(v_0=pc\), this proves both partial-isometry identities and the four support identities used in (9).

With the permitted choice \(v=1\), the isometry in C_A0367 has squared coordinate norm \(3sp+q=p+q\), since \(s=1/3\).
Its first two coordinate inner products are both \(sp\) on the diagonal and zero off the diagonal.
These verify the three full compressed traceless equations, not just equations for numerical traces.
Its anchor entries are the displayed \(Z_\infty=K_\infty\).
For the vertical stack of the two projection columns, the product with its adjoint in the scalar intermediate space is \(D_1+D_2=sI\); the horizontal concatenation has the same scalar Gram.
Both analytic ranks are therefore one.
Direct multiplication gives the four zero entries in \(Z_\infty S_\infty\), whereas \(\tau(sv_0c^{-1})=s\tau(p)=s/2\).
The right-multiplication Gram has a nonzero \(L^2\) kernel vector despite the scalar bound \(q_1+q_2=sI\).

For the non-realizability assertion, \(\operatorname{rk}_G(Pe_1)=\tau(p)=1/2\).
If this were a finite group-ring kernel projection with the indicated coordinate anchor, adjoining that coordinate to its complementary range matrix would increase regular rank by one half.
Theorem 1.5 of Linnell, in the torsion-free specialization recorded in Lin93 U001, makes both finite group-ring ranks integers for this free-by-cyclic group.
Its hypotheses apply because the normal subgroup is free, the quotient is infinite cyclic and hence elementary amenable, and there is no torsion.
This is the established theorem retained through that inspected source unit; its original proof was not re-audited here.
The half-rank contradiction verifies the asserted obstruction to finite realization.

The finite comparison family in C_A0367 retains the diagonal formal identity and the two rank increments under its stated parameter choices.
Its off-diagonal compressed norms are positive, with squared norm \(s^2\tau(x(1-x))\), so neither exact off-diagonal formal identity can hold.
The retained constant multiplier calculation for the diagonal identity and the full scalar supports of its positive anchor diagonals verify those particular assertions.
This comparison supplies no finite realization satisfying all three formal identities and is not used to prove (3)--(8).
The new argument reuses the example and its obstruction; it does not extend the finite family's reference-cover, surplus or moment claims.

### Outcome and remaining scope

The finite calculations and the inverse-Gram optimality were checked directly, including the normalization and matrix direction.
The complete-system coefficient interface and the retained example were checked at the exact scopes above.
The cited earlier v1 and v2 estimates supply notation and comparison, not a missing coercivity assumption.
No unresolved source attribution was found in the used interfaces; Linnell's theorem remains a stated accepted external input at its recorded source-inspection depth.
No numerical computation, formal verification or new proof of sublinear inverse-Gram growth is claimed.
The substantive next obligation remains a quantitative estimate using finite group-ring realization and the common formal multipliers, or a stronger estimate restricted to the actual positive Hermitian blocks.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Three identities and the observable inverse Gram](#three-identities-and-the-observable-inverse-gram) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Three identities and the observable inverse Gram](#three-identities-and-the-observable-inverse-gram) | [Statement](../../claims/Yin_C_A0369_v3.md#statement) | Entire stated finite, optimality, limiting and example conclusions with their scope limitations. |
| [Three identities and the observable inverse Gram](#three-identities-and-the-observable-inverse-gram) | [Argument](../../claims/Yin_C_A0369_v3.md#argument) | Whole argument, all three identities, right-multiplication Gram, exact finite observation map, limiting quantifiers and example boundary. |
| [Three identities and the observable inverse Gram](#three-identities-and-the-observable-inverse-gram) | [Complete affine input](../../claims/Yin_C_A0358_v1.md#statement) | Formal constant multiplier identities, anchor dimensions and both original regular rank increments. |
| [Three identities and the observable inverse Gram](#three-identities-and-the-observable-inverse-gram) | [Constant multiplier construction](../../claims/Yin_C_A0358_v1.md#lifting-the-three-witnessed-tensors) | Actual simultaneous multiplier interface for the three formal equations. |
| [Three identities and the observable inverse Gram](#three-identities-and-the-observable-inverse-gram) | [Common heat input](../../claims/Yin_C_A0369_v1.md#a-finite-upper-bound-from-the-two-opposing-rows) | Common strict heat scale, coordinate anchors and full coefficient windows. |
| [Three identities and the observable inverse Gram](#three-identities-and-the-observable-inverse-gram) | [Coefficient list](../../claims/Yin_C_A0369_v1.md#several-open-coefficients-against-the-same-negative-sum) | Bounded orthonormal central tests and the constant coefficient as an admissible test. |
| [Three identities and the observable inverse Gram](#three-identities-and-the-observable-inverse-gram) | [Earlier finite slack](../../claims/Yin_C_A0369_v2.md#statement) | Comparison only with the earlier strict scalar slack and insufficiency of a right-rank lower bound. |
| [Three identities and the observable inverse Gram](#three-identities-and-the-observable-inverse-gram) | [Common nonzero label](../../claims/Yin_C_A0359_v1.md#the-diagonal-difference-pairs-opposite-paths) | Positive trace pairing, nonzero Fourier coefficients on both graphs and their common path label for complete-system local pencils. |
| [Three identities and the observable inverse Gram](#three-identities-and-the-observable-inverse-gram) | [Local output supports](../../claims/Yin_C_A0254_v1.md#what-local-maps-can-do-on-the-two-output-directions) | Established complementary half-support and local-map interface used by C_A0359. |
| [Three identities and the observable inverse Gram](#three-identities-and-the-observable-inverse-gram) | [Individual anchor ranks](../../claims/Yin_C_A0254_v1.md#the-original-group-ring-matrices) | Matching local-pencil construction and individual/joint half-rank statements used by the common-label interface. |
| [Three identities and the observable inverse Gram](#three-identities-and-the-observable-inverse-gram) | [Exact projection example](../../claims/Yin_C_A0367_v1.md#exact-compression-at-the-same-endpoints) | The permitted v equal to one, full compressed equations, anchor blocks, canonical trace and half-rank obstruction to finite realization. |
| [Three identities and the observable inverse Gram](#three-identities-and-the-observable-inverse-gram) | [Finite comparison family](../../claims/Yin_C_A0367_v1.md#finite-matrices-with-strict-surplus-and-arbitrarily-small-errors) | Only the retained diagonal formal identity, full stacked ranks and nonzero off-diagonal defects; no new review of its unused reference-cover and moment conclusions. |
| [Three identities and the observable inverse Gram](#three-identities-and-the-observable-inverse-gram) | [Linnell theorem and group class](../literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) | Reuse of Theorem 1.5 at the torsion-free free-by-cyclic hypotheses for integral regular ranks; original proof not re-audited. |
