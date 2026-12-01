---
author: Yin
---

# Ordinary Wigner determinants from variation of individual real coordinates

<a id="statement"></a>
## Smooth coordinates that detect eigenvectors

Use the [original F0013 input laws](../tasks/Yin_T_F0013_v1.md#input-model) and the normalized matrix trace.
The following two sufficient conditions give full-sequence almost-sure convergence of the ordinary normalized logarithm to the free logarithmic determinant at the prescribed center under every coupling across dimensions.
The value may be interpreted in the extended sense.
All original upper and diagonal laws only need the moments in the contract.
The additional coordinate assumptions are stated separately.

1. For a Hermitian pencil \(H_N\) and fixed real \(E\), suppose some colors \(c\in J\) have real diagonal densities in \(L^p(\mathbb R)\) for some \(p>1\), allowing \(p=\infty\), and their Hermitian channel coefficients satisfy
\[
       \inf_{\|w\|=1}\max_{c\in J}|w^*A_c w|>0 .                       \tag{1}
\]
Use complex unit vectors here, or real unit vectors if the entire pencil is real symmetric.
The strict upper laws of every color can be atomic, nonsymmetric, or complex with dependent real and imaginary parts, subject to the Hermitian or real model being used.
2. For a general complex pencil \(L_N=A_0\otimes I_N+\sum A_c\otimes W_{c,N}\) at any prescribed complex center \(z\), suppose a subset of colors \(J\) are real symmetric with both raw upper and diagonal densities in \(L^p(\mathbb R)\) for some \(p>1\).
Their complex coefficient matrices satisfy, for a fixed \(c_0>0\),
\[
 \sum_{c\in J}\big(\operatorname{Re}\operatorname{Tr}(A_c Z)\big)^2
       \ge c_0\|Z\|_{\rm HS}^2\qquad(\operatorname{rank}_{\mathbb C}Z\le2).
                                                                        \tag{2}
\]
All other colors may have any of the original complex Hermitian laws.
In (2) the trace on the constant channel matrices is unnormalized.

In fact in each case for any \(D>0\) one can choose a fixed \(K_D<\infty\) such that the probability of a physical singular value at most \(N^{-K_D}\) is \(O_D(N^{-D})\).
The full-sequence ordinary conclusion is pointwise in the specified pencil and center.

<a id="argument"></a>
## A real coordinate and its eigenvalue velocities

Condition on all raw variables other than one selected real variable \(t\), and apply the following deterministic observation to \(M(t)=M_0+tD_0\), Hermitian of size \(n\), with \(\operatorname{rank}D_0\le r\).
Let \(\lambda_j(t)\) be its ordered eigenvalues.
For any real interval \(I\) and \(\gamma>0\), the Lebesgue measure of the set of \(t\) where some differentiable \(\lambda_j\) belongs to \(I\) and \(|\lambda'_j(t)|\ge\gamma\) is at most \(r|I|/\gamma\).
Indeed the polynomial \(\det(M_0+tD_0-u)\) has degree at most \(r\) in \(t\), by diagonalizing the range of \(D_0\).
For \(u\) outside the finite spectrum of \(M_0\) this polynomial is not identically zero.
At any solution \(t_0\), its root multiplicity in \(t\) is at least the nullity at \(t_0\), by multilinearity in a basis adapted to the nullspace of \(M(t_0)-u\).
Consequently there are at most \(r\) inverse images, counting the eligible ordered indices, for almost every level \(u\).
The one-dimensional area formula on the Lipschitz eigenvalue functions bounds \(\sum_j\int_{\{\lambda_j\in I\}}|\lambda'_j(t)|\,dt\) by \(r|I|\); one may first restrict \(t\) to finite intervals and then increase them.
Lipschitz continuity follows directly from min--max.
The asserted length bound follows.
If the conditional law of \(t\) has density \(f\in L^p\), its probability on that set is at most \(\|f\|_p(r|I|/\gamma)^{1-1/p}\).

There is no simplicity hypothesis in this observation or its use below.
For each chosen coordinate all ordered eigenvalues are differentiable for almost every \(t\); conditional absolute continuity gives simultaneous differentiability almost surely over the finite list of coordinates and eigenvalues.
At such a point the restriction of the coordinate derivative matrix to any repeated eigenspace is scalar.
Indeed the right slopes of the ordered eigenvalues splitting that eigenspace are the ordered eigenvalues of its Hermitian derivative compression, while the left slopes have the reverse order.
For completeness, project the nearby eigenvector equations onto the old eigenspace and take a converging subsequence of an orthonormal cluster frame: the slope limits are precisely the eigenvalues of the compression, with multiplicity; sorting in positive and negative time gives those two orders.
Two-sided differentiability of all the ordered eigenvalues forces those numbers to coincide.
Thus any unit eigenvector in that space can be used to calculate the derivative in each selected direction.

<a id="sites"></a>
## A Hermitian pencil with arbitrary upper laws

Take any unit eigenvector \(w=(w_i)_{i=1}^N\) in the target interval.
In the real case choose a real eigenvector.
Some site has \(\|w_i\|^2\ge1/N\).
At that site (1) gives a selected scalar diagonal coordinate whose derivative in absolute value is at least \(cN^{-3/2}\), since its physical channel increment has the \(1/\sqrt N\) normalization.
Its rank is at most \(m\).
Apply the preceding coordinate bound with \(I=[E-\eta,E+\eta]\), and sum over at most \(|J|N\) eligible coordinates, each originally independent of the others conditioned on.
The probability that the spectrum enters \(I\) is at most \(C N(\eta N^{3/2})^{1-1/p}\).
This argument does not require the same direction at different sites or even the same sign of a direction on different vectors.
For example the three Pauli directions in two complex channels satisfy (1), since the sum of squares of their expectations in a pure state is one.
In the fully real model the two real Pauli directions already give this identity on real unit vectors.
Their nonzero real span is traceless and contains no positive definite matrix.

<a id="general"></a>
## A nonselfadjoint pencil with reflected selected coordinates

Put \(T=L_N-zI\) and take the Hermitian dilation with off-diagonal blocks \(T,T^*\).
At a nonzero eigenvalue any unit eigenvector has the form \((u,v)/\sqrt2\) with both \(u,v\) unit vectors, by the two eigenequations.
At zero, since \(T\) is square, its left and right kernels have the same dimension; if nonempty, use any unit vector in each to obtain an eigenvector of exactly that balanced form.
The quadratic expectation of a coordinate derivative at this eigenvector is \(\operatorname{Re}(u^*(\partial T)v)\), also for degenerate eigenvalues on the simultaneous differentiability event.
Write \(u_i,v_i\in\mathbb C^m\) for the site components.
The actual single-coordinate directions of a selected real symmetric color yield the matrices
\[
 Z_{ij}=v_j u_i^*+v_i u_j^*\quad(i<j),\qquad Z_{ii}=v_i u_i^*.
\]
Their ranks are at most two and the derivative is \(N^{-1/2}\operatorname{Re}\operatorname{Tr}(A_cZ_{ij})\).
The two terms with \(i<j\) use the same reflected raw variable.

For fixed channel indices the full ordered array of entries of \(v_j u_i^*\) is a complex rank-one physical matrix \(xy^{\mathsf T}\), allowing a zero matrix.
Its symmetric part has squared Hilbert--Schmidt norm \((\|x\|^2\|y\|^2+|\langle x,y\rangle|^2)/2\).
Consequently summing over the channel indices and observing that an unordered strict edge uses the entire sum in \(Z_{ij}\), while the diagonal is counted once, gives
\[
                  \sum_{i\le j}\|Z_{ij}\|_{\rm HS}^2\ge1/2 .
\]
By (2) the sum of the squares of all selected coordinate derivatives is at least \(c_0/(2N)\).
Among \(O(N^2)\) actual scalar coordinates at least one therefore has absolute derivative at least \(c N^{-3/2}\).
A single coordinate has rank at most \(4m\) in the dilation.
The same coordinate length bound with \(I=[-\eta,\eta]\) and the union over these coordinates gives
\[
                \Pr(s_{\min}(T)\le\eta)\le C N^2(\eta N^{3/2})^{1-1/p}.
\]
It includes exact zero even when some of the other input laws have atoms.

Condition (2) holds if the smooth coefficient matrices span \(M_m(\mathbb C)\) as a real vector space.
A proper example for \(m\ge3\) is the space of all complex traceless matrices taken with a real basis.
Its annihilator under the real trace pairing consists of the complex scalar matrices; every nonzero such matrix has rank \(m>2\).
Compactness of the unit Hilbert--Schmidt sphere restricted to rank at most two gives the strictly positive constant in (2).
Arbitrary further rough colors and an arbitrary constant drift can be included in this example.

<a id="ordinary"></a>
## Returning to the original logarithm

In each bound take \(\eta=N^{-K_D}\) with \(K_D>3/2+(D+2)/(1-1/p)\).
The displayed failure estimate is \(O_D(N^{-D})\).
For \(D>1\) these marginal failures are summable across *all* sizes, so under every coupling the physical logarithm eventually agrees with the log clipped below at \(N^{-K_D}\).
For finite free value the [polynomially clipped logarithm](Yin_C_F0186_v40.md#determinant) converges almost surely to that value under the original second moments.
For free value minus infinity the [regularized upper bound](Yin_C_F0186_v4.md#log-statistics) gives convergence in the extended sense.
In the nonselfadjoint case the dilation is used to test a singular value; the ordinary and free logarithms in the conclusion retain the original \(m\)-channel normalization.

## Current assessment
[Selected decision](#decision-coordinate-velocity-reviewed)

## Assessment history

### Decision coordinate-velocity-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:00 |
| status | open |
| reason | Integrating ordered eigenvalue velocities in individual original coordinates gives a summable least-value estimate under the two stated channel conditions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordinary determinant classes](#statement) | Hermitian site observation with smooth diagonals only, or a complex pencil with real symmetric smooth detecting colors, under original second moments. |
| argument | [Coordinate length bound](#argument) | Low-rank affine variation, a real level-count and repeated eigenvalues at differentiability points. |
| support | [Hermitian diagonal directions](#sites) | Pure-state numerical-range condition, arbitrary upper laws and an indefinite Pauli case. |
| support | [Nonselfadjoint coordinate gradients](#general) | Balanced dilation vectors, shared reflected variables, rank-two trace separation and proper complex channel spaces. |
| support | [Ordinary logarithms](#ordinary) | Polynomial floor of arbitrary failure order and almost-sure convergence through all sizes. |

### Decision coordinate-velocity-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:02 |
| status | proved |
| reason | Coarea along the independent real coordinates detects any near eigenvalue under the respective channel tests, giving a polynomial floor with arbitrary polynomial failure. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original second-moment determinants](#statement) | Hermitian site detection or nonselfadjoint rank-two detection, with only the stated coordinate densities and full-sequence almost-sure convergence. |
| argument | [One-coordinate coarea](#argument) | Rank-degree bound, multiplicities and simultaneous differentiability along the selected coordinates. |
| support | [Hermitian diagonals](#sites) | Pure-state observation with no upper smoothness and examples without positive diagonal directions. |
| support | [Dilation derivatives](#general) | Balanced eigenvectors, original reflected edge gradients, and real trace-pair separation on rank at most two. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0384_v1.md#coordinate-velocity) | Both original-law classes, their distinct hypotheses and the full-sequence ordinary logarithm. |
