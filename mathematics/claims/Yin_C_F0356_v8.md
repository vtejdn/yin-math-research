---
author: Yin
---

# Ordinary determinants of Hermitian Wigner pencils outside finitely many real energies

<a id="statement"></a>
## Positive diagonal support and a logarithmically weighted fourth upper moment

Use the [F0013 input laws](../tasks/Yin_T_F0013_v1.md#input-model) and Hermitian coefficient matrices \(A_0,\ldots,A_g\) of fixed size \(m\).
Assume \(\mathbb E|\xi_j|^4\log^{12}(e+|\xi_j|)<\infty\) for the strict upper coordinates and the original finite second moments for the diagonals.
In particular any fixed \(4+\delta\) upper moment suffices, and real and imaginary parts within an entry may be dependent.
On each of finitely many common orthogonal reducing blocks assume the joint physical diagonal law has support points \(x_\ell^+,x_\ell^-\) with \(\sum_j(x_{j,\ell}^+-x_{j,\ell}^-)A_{j,\ell}>0\).
The partition, the two points and the positive lower bound may differ between blocks.
Let \(H_N=A_0\otimes I_N+\sum_j A_j\otimes W_j\), \(H_\infty=A_0+\sum_j A_j\otimes s_j\) with free standard semicirculars, and \(\tau_m=\operatorname{tr}_m\otimes\tau\).

There is a finite set \(F\subset\mathbb R\) depending only on the coefficient blocks such that at each fixed \(E\in\mathbb R\setminus F\)
\[
 \Pr\{s_{\min}(H_N-EI)\le N^{-3}\}\le C_E N^{-1/4}+b_N,\qquad
 b_N\longrightarrow0,\quad\sum_{j\ge1} b_{2^j}<\infty .
\]
Consequently the ordinary logarithm \((mN)^{-1}\log|\det(H_N-EI)|\) converges in probability to the finite \(u_E=\log\Delta_{\tau_m}(H_\infty-E)\).
Under every allowed coupling it converges almost surely to \(u_E\) along the dyadic dimensions, and its almost-sure limsup through all dimensions equals \(u_E\).
The event can depend on \(E\).
At an individual exceptional energy the same conclusions hold if each block's physical Dyson boundary value is finite, invertible and isolated among the complex zero-height solutions.
In the [block-scalar drift and sum-of-squares class](Yin_C_F0356_v5.md#dyson-roots), refinement to the common irreducible variable blocks verifies this additional statement at every real energy.
In the edge-isolation argument there only exclusion of a common anticommuting direction needs positivity, and the actual positive diagonal support difference excludes it.
No claim about arbitrary nonselfadjoint coefficients follows from this support hypothesis.
In particular the usual off-diagonal Hermitization of a nonselfadjoint pencil has no positive diagonal support difference on the whole doubled space.

<a id="argument"></a>
<a id="algebraic"></a>
## The finite exceptional set for arbitrary fixed Hermitian coefficients

Work on one reducing block and use its coefficients throughout.
For \(\operatorname{Im}z>0\) put \(T(z)=(\operatorname{id}\otimes\tau)((H_\infty-zI)^{-1})\) and \(\mathcal S(B)=\sum_j A_j B A_j\).
This analytic function has positive definite imaginary part.
The operator-valued semicircular Wick recursion gives \(T=(A_0-zI-\mathcal S(T))^{-1}\): expand the resolvent at infinity and pair the first semicircular letter with its mate to obtain the quadratic identity, then continue analytically in the upper half-plane. [Operator-valued semicircular formula](../audits/literature/MS17/Yin_U001.md#ms17-u001)
For completeness this is the unique positive-imaginary solution.
For any two such solutions \(T_1,T_2\), their difference satisfies \(T_1-T_2=T_1\mathcal S(T_1-T_2)T_2\).
Set \(V_j=\operatorname{Im}T_j>0\) and \(D=V_1^{-1/2}(T_1-T_2)V_2^{-1/2}\).
Writing \(D=\sum_i L_i D R_i\) gives \(L_i=V_1^{-1/2}T_1 A_i V_1^{1/2}\) and \(R_i=V_2^{1/2}A_i T_2 V_2^{-1/2}\).
From both imaginary-part identities of the inverse equation,
\[
 \sum_i L_i L_i^*=I-(\operatorname{Im}z)V_1^{-1/2}T_1 T_1^*V_1^{-1/2}<I,\qquad
 \sum_i R_i^*R_i=I-(\operatorname{Im}z)V_2^{-1/2}T_2^*T_2 V_2^{-1/2}<I.
\]
Bounding the row and column operator norms in the sum gives \(D=0\).

Consider the \(m'^2\) ordinary complex coordinate polynomials of
\[
 P(z,T)=(A_0-zI-\mathcal S(T))T-I
\]
on this block of size \(m'\), with \(J(z,T)\) their Jacobian in the \(m'^2\) entries of \(T\).
The germ of \(T(z)\) near infinity has \(T=-z^{-1}I+O(z^{-2})\).
The differential sends \(V\) to \((A_0-zI-\mathcal S(T))V-\mathcal S(V)T\), so \(\det J(z,T(z))\) is not the zero germ.
Here is an algebraic argument that each physical matrix entry is algebraic over \(\mathbb C(z)\).
In the field of meromorphic germs let \(K=\mathbb C(z)\) and let \(L\) be generated over \(K\) by the entries of this solution.
Any \(K\)-derivation of \(L\) annihilates all its generators, since applying it to \(P=0\) gives \(J\,\partial T=0\) and this Jacobian is invertible in \(L\).
If \(L/K\) had positive transcendence degree, differentiation in one element of a transcendence basis would give a nonzero derivation of the rational-function field on that basis.
It extends through a finite tower of separable simple algebraic extensions to \(L\): for a primitive element with minimal polynomial \(p\), prescribe \(\partial\alpha=-(\partial p)(\alpha)/p'(\alpha)\).
Here \(\partial p\) differentiates coefficients, and this prescription kills the defining relation, so it extends to the quotient field.
The contradiction proves algebraicity, also for the nonzero germ \(j(z)=\det J(z,T(z))\).

Clear denominators in the minimal polynomials over \(K\) of the physical entries.
Their leading coefficients and discriminants have only finitely many zeros, since minimal polynomials in characteristic zero are separable.
Exclude those real zeros and the real zeros of the leading and constant coefficients of a polynomial obtained by clearing denominators in the minimal polynomial of \(j(z)\).
Its constant coefficient is not identically zero because \(j\ne0\) in \(L\).
The polynomial identities persist throughout the upper half-plane.
At any remaining real point take a small disk on which the coordinate roots are finite and distinct.
They are locally holomorphic branches, and the physical entry on the upper part of this disk is one of them by continuity.
All entries have finite limits there.
The polynomial matrix identity makes the limiting \(T\) invertible, and the chosen condition on \(j\) makes its Jacobian nonsingular.
The complex inverse function theorem thus isolates this solution at the real energy in the full matrix space.
Taking the union of the finite sets for the finitely many blocks proves the stated choice of \(F\).
This construction can exclude energies where the estimated conclusion actually holds.

<a id="floor"></a>
## Passing from censored resolvents to the ordinary determinant

Use the two cutoffs in the [physical resolvent theorem](Yin_C_F0374_v1.md#statement), chosen simultaneously over the fixed colors.
The diagonal normalized cutoff tends to zero sufficiently slowly that the raw cutoff tends to infinity; if necessary enlarge the raw cutoff to \(N^{1/4}\), which preserves both tail bounds while keeping the normalized cutoff vanishing.
In the augmented [two-endpoint sampling](Yin_C_F0356_v6.md#endpoints), apply both censoring maps after drawing the original inputs and auxiliary variables.
The two disjoint bounded neighborhoods of the chosen support points are unchanged for all sufficiently large \(N\).
Their equal positive masses, uniform independent binary labels, central count costs and lower and upper bounds on a realized flip persist exactly.
The row variables outside the diagonal remain independent of these labels.
For the censored model the [simultaneous block bound](Yin_C_F0374_v1.md#continuation) with arbitrarily high polynomial probability applies both to the full random matrix and to its diagonal-noise-free counterpart, at the same energy.
In the latter model it applies directly on the very same strict upper sample.
The Dyson root and the physical estimates in that theorem permit the general drift \(A_0-EI\); no scalar sum of squares is used after the isolated root is supplied.

Use \(a=N^{-31/32}\), \(b=N^{-1/3}\) and batch length \(\lceil N^{1/8}\rceil\).
The [finite-variance diagonal leakage argument](Yin_C_F0356_v7.md#energy-leakage) uses only the two bounds just supplied and the second moment of the original diagonal tuples.
Explicitly the sum of squared sizes of all possible site drifts along the central path, normalized by \(N\) in raw units, is at most \(N^{1/4}\) outside one \(O(N^{-1/4})\) exception by Markov.
The active endpoints are bounded and the inactive tuples have bounded second moments before and after censoring.
A unit vector in the \(2a\)-window has site masses at most \(Ca\), hence applying the removed diagonal to it has norm at most \(C\sqrt a\,N^{1/8}\).
Its leakage outside the diagonal-free \(b\)-window is at most \((2a+C\sqrt a\,N^{1/8})/b=o(1)\).
The arbitrarily small polynomial local and Bernoulli selector exceptions transfer through the central counts as in that proof.
The path-energy failure is charged once under the original augmented sampling before that division.
The eligible-index estimate uses the original high-probability endpoint counts and positive increments, independently of this path-energy cutoff.
The [conditional uniform-site and inertia arguments](Yin_C_F0356_v7.md#return) now give \(O_E(N^{-1/4})\) for the floor failure on the censored model.
The constants can depend on the block and its pair of support points.

Pay the probability of modifying any upper entry or any actual diagonal once, using the [full and dyadic tail comparisons](Yin_C_F0374_v1.md#censor).
A finite union over coefficient blocks, all evaluated on the same original inputs, proves the claimed floor with the stated \(b_N\).
For finiteness of the free target, on each block the scalar substitution \(x_j=t(x_j^+-x_j^-)\) makes \(A_0-EI+\sum_jA_j x_j\) invertible for sufficiently large \(t\), so the affine matrix is full.
The [free power bound](Yin_C_F0352_v1.md#statement) gives a finite logarithmic integral at zero.
Apply the [polynomially clipped logarithm theorem](Yin_C_F0186_v40.md#determinant) to each original centered block at \(N^{-3}\).
The floor implies ordinary convergence in probability at all dimensions and almost-sure convergence along the dyadics by the first Borel--Cantelli lemma, with no restriction on the cross-size coupling.
The ordinary value is bounded above by its clipped value at every dimension, so the full limsup has the same value.
The blockwise normalized logarithms combine with the channel dimension weights.
Götze, Naumov and Tikhomirov prove a related [fourth-moment scalar Stieltjes-transform theorem](https://doi.org/10.1007/s10959-019-00907-y) for real symmetric Wigner matrices.

## Current assessment
[Selected decision](#decision-finite-exception-reviewed)

## Assessment history

### Decision finite-exception-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:40 |
| status | open |
| reason | Algebraic continuation of the physical matrix entries gives regular zero-height roots outside finitely many energies. The censored resolvent and diagonal energy estimates supply a candidate original-law determinant theorem there. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Real energies outside a finite set](#statement) | Arbitrary fixed Hermitian coefficient blocks with an actual positive diagonal support difference and the stated upper and diagonal moments. |
| argument | [Algebraic roots and original-law assembly](#argument) | Positive-height uniqueness, algebraicity by derivations, noncritical boundary values, sign flow and dyadic transfer. |
| dependency | [Censored physical resolvents](Yin_C_F0374_v1.md#statement) | Censored upper and diagonal entries, arbitrary polynomial failure before the tail comparison. |
| dependency | [Diagonal energy and sampling](Yin_C_F0356_v7.md#energy-leakage) | Finite second diagonal moments and one path-wide leakage exception. |
| dependency | [Clipped logarithm](Yin_C_F0186_v40.md#determinant) | The centered original model at the prescribed real energy. |

### Decision finite-exception-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:43 |
| status | proved |
| reason | Algebraicity and a nonvanishing channel Jacobian give isolated finite boundary roots outside a finite coefficient-dependent set. The original-law comparison gives the determinant limsup under a positive diagonal support difference. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Hermitian coefficient pencils](#statement) | The indicated moments, a positive diagonal support difference on each reducing block, all but finitely many real energies, and any separately verified isolated root. |
| argument | [Finite-exception and ordinary determinant proof](#argument) | Positive-height uniqueness, algebraicity by derivations, noncritical boundary values, conditional site sampling and the full and dyadic probability statements. |
| dependency | [Censored physical resolvents](Yin_C_F0374_v1.md#statement) | Censored original complex upper entries and real diagonal entries at the stated moments. |
| dependency | [Finite-variance diagonal leakage](Yin_C_F0356_v7.md#energy-leakage) | One path-wide energy guard and stable conditional site selection. |
| review | [Independent full proof](../audits/reviews/Yin_R_F0364_v8.md#finite-exception-whole-proof) | Arbitrary Hermitian blocks, finite exceptional set, normalization and every-coupling consequences. |
