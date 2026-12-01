---
author: Yin
---

# Ordinary determinants off both axes for the critical integer-tail Wigner product

<a id="statement"></a>
## The original law at a prescribed off-axis point

Use the [critical scalar polynomial](Yin_C_F0373_v13.md#statement) \(P=(2+X)(XY+YX+ZYZ)\).
Thus \(X\) is real symmetric with zero diagonal and independent strict upper entries \(M/(\sigma\sqrt N)\), where the integer law is symmetric, \(\Pr(|M|=k)=k^{-4}/\zeta(4)\), and \(\sigma=\sqrt{15}/\pi\).
The independent real symmetric \(Y,Z\) have fair signs divided by \(\sqrt N\) on and above the diagonals.
For each fixed \(z\) with \(\operatorname{Re}z\ne0\) and \(\operatorname{Im}z\ne0\), let \(u(z)\) be the free logarithmic potential at the same polynomial on three independent standard semicirculars.
Then the original uncut \(N^{-1}\log|\det(P-z)|\) converges in probability through all dimensions and almost surely along \(N=2^j\) under every allowed coupling.
The almost-sure limsup through all dimensions equals \(u(z)\) under every such coupling.
These are ordinary determinants and \(\log 0=-\infty\).
The point \(i\) lies on the remaining imaginary axis and is treated separately by the [two-resonance analysis](Yin_C_F0380_v1.md#statement).

<a id="argument"></a>
## A real rank-one pulse has at most one upper-half-plane eigenvalue

Work on the full Fock representation of the free real semicirculars \(x,y,w\), with vacuum \(\Omega\).
Let \(A=2+x,\ B=xy+yx+wyw\).
For a real amplitude \(t\), add \(tP_\Omega\) to \(x\), where \(P_\Omega\) is the orthogonal projection onto the vacuum, and denote the resulting operators by \(A_t,B_t\).
Both are bounded selfadjoint and the negative spectral space of \(A_t\) has dimension at most one.
Indeed \(A\ge0\), and any two-dimensional space on which \(A_t\) is strictly negative would contain a nonzero vector orthogonal to \(\Omega\).

Put \(S_t=|A_t|^{1/2}\) and \(J_t=I-2\mathbf1_{(-\infty,0)}(A_t)\), assigning positive sign also at zero.
Nonzero eigenvalues of \(A_tB_t\) are eigenvalues of \(J_t C_t\), \(C_t=S_tB_tS_t=C_t^*\): write the product in the order \(S_t(J_t S_tB_t)\) and apply \(J_t S_tB_t\) to each eigenvector.
It cannot annihilate an eigenvector at a nonzero eigenvalue.
Eigenvectors of \(J_t C_t\) for distinct upper-half-plane eigenvalues span a totally isotropic space for the Hermitian form with matrix \(J_t\).
Indeed testing the two equations with \(C_t=C_t^*\) gives \((\bar\lambda-\mu)\langle v,J_t u\rangle=0\) for every such pair, including each vector paired with itself.
The projection of a totally isotropic space onto the negative space of \(J_t\) is injective.
Consequently \(A_tB_t\) cannot have two distinct upper-half-plane eigenvalues.

In the real word basis complex conjugation fixes \(A_tB_t\).
The unitary multiplying each word by \((-1)^{\# y}\) fixes \(\Omega,x,w\) and sends \(y\) to \(-y\), hence sends \(A_tB_t\) to \(-A_tB_t\).
Any eigenvalue outside both coordinate axes would thus produce two distinct eigenvalues in the upper half-plane.
This rules out an off-axis eigenvalue for every real \(t\).

<a id="pulse"></a>
## The leading coefficient of the physical pulse never vanishes at a nonreal point

For any nonreal \(z\) the free background block \(K_z=\left(\begin{smallmatrix}B&I\\zI&A\end{smallmatrix}\right)\) is invertible: \(AB-z\) and \(BA-z\) are invertible by the cyclic identity at the selfadjoint \(A^{1/2}BA^{1/2}\).
Let \(U\) have the three columns \((\Omega,0),(y\Omega,0),(0,\Omega)\), and let \(G_z=U^*K_z^{-1}U\).
Let \(J\) exchange the first two features and fix the third.
The ratio polynomial for one vacuum pulse is \(p_z(t)=\det(I_3+tJG_z)\), since the exact perturbation of \(K_z\) is \(t U J U^*\).
A zero of this finite determinant produces a nonzero kernel vector of the perturbed \(K_z\) by the finite-rank inverse identity (if \(a+tJG_z a=0\), use \(K_z^{-1}Ua\)).
The two channel equations then give an eigenvector of \(A_tB_t\) at \(z\).
Thus the preceding symmetry proof excludes real zeros of \(p_z\) when the center is off both axes.

Furthermore \(G_z\) is invertible at *every* nonreal \(z\).
If \(G_z a=0\), write \((f,g)=K_z^{-1}Ua\).
Then \(f\perp\Omega,y\Omega,\ g\perp\Omega\) from \(U^*(f,g)=0\), while \(Bf+g\) belongs to the span of \(\Omega,y\Omega\) and \(zf+Ag\) belongs to the span of \(\Omega\).
Pairing the first equation with \(f\) shows \(\langle f,g\rangle\) is real.
Pairing the second with \(g\) and taking imaginary parts, since \(z\notin\mathbb R\), gives \(\langle g,f\rangle=0\) and then \(\langle g,Ag\rangle=0\).
The positive \(A=2+x\) is injective since its kernel projection has trace zero in a faithful trace representation.
Thus \(g=0\), then \(f\in\mathbb C\Omega\) and \(f=0\).
The three feature vectors are independent, so \(a=0\).
In particular \(p_z\) has degree three with nonzero leading coefficient.

The limiting reflected-pair polynomial is \(Q_z(t)=p_z(t)p_z(-t)\), by diagonalizing the exchange of two equivalent endpoint features as in the [two-channel computation](Yin_C_F0373_v12.md#edge).
For the off-axis \(z\) in the statement, compactness on bounded intervals and the nonzero leading coefficient at infinity now give
\[
                \inf_{t\in\mathbb R}\frac{|Q_z(t)|}{(1+|t|)^6}>0.    \tag{1}
\]

<a id="geometry"></a>
## Applying the lower bound to the true integer amplitudes

Write \(T=K\sqrt N\) with a sufficiently small fixed \(K=K_z>0\).
Flag \(|M_e|>T\) before drawing its original signed tail value, using an independent conditional-small substitute there and the original value at every unflagged edge.
The resulting complete background is independent of the graph of flags.
For clarity, it has the same bounds as the [fixed small cutoff](Yin_C_F0373_v7.md#critical-recurrence) at this \(z\): its centered symmetric core up to \(\sqrt N/\log^3(N+3)\) has normalized variance at most \(1+o(1)\) after conditioning on \(|M|\le T\), and the sparse intermediate edges have degree at most two off a vanishing and dyadically summable failure.
Its negative first-factor norm is at most \(2K/\sigma+o(1)\).
The ordinary background log converges to \(u(z)\) in probability and almost surely along the dyadics, by the Hermitian reference and negative-subspace determinant argument there.
Its weak selfadjoint polynomial laws come from changing \(O(\sqrt N)\) original entries in rank.
The [cyclic physical inverse bound](Yin_C_F0373_v9.md#physical-tail-space) at this \(z\) gives uniform background norms and a uniformly bounded inverse of \(P_0-z\) on the guards.
The same is true of \(K_{0,z}^{-1}\) via its four blocks \(R A_0,-R,-zR',B_0R\).
The transpose identity gives the same bound on \(R'\) for the real symmetric factors.

Use the [selection and independent base calculation](Yin_C_F0373_v13.md#selection) with these nine original feature matrices at \(z\).
We detail the inputs needed to use it at the present center.
The number of flagged edges is \(O_K(\sqrt N)\) except on an exponentially small event.
Suppressing collisions costs \(O_K(1)\) edges in expectation.
Conditionally on the size of the remaining isolated matching its endpoints are uniform and independent of the base.
Each feature matrix is a bounded rational expression in the base inputs on the good guards.
Its diagonal entries at a uniform sampled endpoint converge to their free traces with polynomial failure at any fixed tolerance, exactly by the [fixed-accuracy proof](Yin_C_F0373_v13.md#uniform-pair): the common compact singular-square interval for \(P_0-z\) permits polynomial approximation at fixed accuracy, and the bounded-word estimates use only the real input laws.
This polynomial approximation uses adjoints also for complex \(z\); real coefficients of the output expressions are not required.
Consequently the six-degree polynomial of each diagonal pair block \(D_e(t)\) has coefficients within any prescribed fixed tolerance of \(Q_z\) except with the stated polynomial probability at a typical pair.
Here \(D_e(t)=I_6+t(J\otimes W)G_e^d\), where \(W\) exchanges endpoints, and \(G_e^d\) retains only the on-site feature blocks.
The [off-diagonal compression estimate](Yin_C_F0373_v11.md#geometry) uses only bounded operator norms and applies to this finite complex list.
Suppress the edges required by that estimate and all coefficient failures at a sufficiently small fixed tolerance.
On the size and base guards the number \(B_N\) of suppressed edges has \(T^{-1}\mathbb E[\mathbf1_{\rm guards} B_N]=O_z(N^{-c_z})\) for some \(c_z>0\).
Indeed the three contributions before division by \(T\) are \(O(1)\) for collisions, \(O(N^{1/4})\) for large off-diagonal entries and \(O(\sqrt N N^{-c_z'})\) for sampled coefficient failures.
The additional probability of the off-diagonal fourth-trace failure is itself polynomially small.
All selections are measurable before sampling any actual flagged amplitude.

Put back all the true tail integers at the retained disjoint pairs, with increments \(t_e=(M_e-M_e^0)/(\sigma\sqrt N)\) relative to their base values.
By (1) and the uniform coefficient tolerance each retained block satisfies \(|\det D_e(t)|\ge c_z(1+|t|)^6\) for every real \(t\): the coefficient error divided by \((1+|t|)^6\) is at most seven times its largest coefficient error.
The normalized blocks \(D_e(t)/(1+|t|)\) have bounded norms on the base guard and hence have uniformly positive smallest singular value.
For the direct coupling of all pairs, the [exact normalized determinant matrix](Yin_C_F0373_v13.md#all-amplitudes) at this \(z\) is \(F=I+(J\otimes\Lambda)G_E\), where \(\Lambda=\bigoplus t_e W\).
Left division by \(S=I_3\otimes(I+|\Lambda|)\) leaves the omitted off-diagonal blocks of norm \(O_z(N^{-1/32})\) since \(\|S^{-1}(J\otimes\Lambda)\|\le1\).
Thus \(S^{-1}F\) has a uniform singular floor, and \(\det S\ge1\).
In particular the physical ratio costs at worst \(O_z(\sqrt N)\) in the unnormalized logarithm and the starting determinant for the remaining restorations is nonzero.
No upper magnitude cutoff has been used on the good pairs.

<a id="return"></a>
## Putting every remaining original draw back

Conditional on all the previous data, the suppressed edges still have independent original signed tails above \(T\).
In deterministic order restore one actual integer \(m\) in place of its base integer \(|m^0|\le T\).
The determinant is a polynomial of degree at most six in \(m\), since the perturbed two-channel block is affine of rank at most six in that coordinate.
Start only on the good state just obtained and stop at the first ratio with modulus less than \(N^{-24}\).
Before stopping the old value is nonzero; a bad ratio forces \(|m-w|<N^{-4}|w-m^0|\) for at least one root \(w\).
As \(|m|>T\ge |m^0|\), this implies \(|m-w|<4N^{-4}|w|\) for large \(N\).
The [relative tail interval bound](Yin_C_F0373_v5.md#restore), or directly the \(k^{-4}\) masses, bounds the conditional probability by \(C(N^{-4}+T^{-1})\) per edge.
For the direct count, a hit requires \(|w|\ge T/(1+4N^{-4})\), the interval contains \(O(1+N^{-4}|w|)\) integers, and each has conditional mass at most \(C T^3 |w|^{-4}\).
The stopped union bound and the suppressed count give vanishing failure summable along dyadics.
This includes an exact zero at the next state; no arithmetic nonvanishing premise for general complex \(z\) is used.

On success the total additional downward cost is \(O(\sqrt N\log N)=o(N)\).
The base ordinary limit gives the lower comparison in the stated two probability modes.
The universal regularized upper bound for the original polynomial gives the reverse inequality almost surely under every coupling and hence also the needed marginal upper bound.
This proves the original off-axis conclusions.

## Current assessment
[Selected decision](#decision-off-axis-reviewed)

## Assessment history

### Decision off-axis-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:58 |
| status | open |
| reason | The real rank-one pulse admits at most one upper-half-plane eigenvalue and has both conjugation and sign symmetries. All off-axis real pulse amplitudes are uniformly nonresonant after normalization. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original critical law off both axes](#statement) | All-size ordinary convergence in probability, all dyadic sizes almost surely, and full-size almost-sure limsup for each specified off-axis center in the original integer model. |
| argument | [Upper-half-plane index and symmetries](#argument) | Actual free Fock pulse, real rank-one negative space, two involutions and exclusion of off-axis roots. |
| support | [Cubic leading coefficient](#pulse) | Invertibility of the three-feature vacuum compression and the uniform normalized real-amplitude floor. |
| support | [Geometric restoration](#geometry) | Independent conditional base, actual off-axis features and uniform estimates at all original tail amplitudes. |
| support | [First-failure comparison](#return) | Suppressed edges with their actual untruncated conditional law, possible exact zeros and the two convergence modes. |

### Decision off-axis-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:02 |
| status | proved |
| reason | The one-negative-direction bound and the two free symmetries exclude all off-axis pulse roots. Uniform normalization at infinity and genuine tail restoration then pass to the unmodified model. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original critical determinant off both axes](#statement) | Each specified center with nonzero real and imaginary parts, original pure integer and sign laws, full-size probability, all dyadic convergence and every-coupling upper limit. |
| argument | [Free pulse spectrum](#argument) | Rank-one negative subspace, paired nonreal eigenvectors, sign symmetry and real conjugation. |
| support | [Uniform pulse floor](#pulse) | Three physical features, invertible vacuum compression and nonzero degree-six leading coefficient. |
| support | [Original remaining draws](#return) | No exact nonvanishing assumption for off-axis integer states; first-failure union and dyadic probability. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0386_v2.md#off-axis-whole-proof) | Both free arguments, bounded reference, independent selection and unbounded actual integer restoration. |
