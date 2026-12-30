---
author: Yin
---

# Algebraic atoms and logarithmic energy paid for by a single trajectory

I obtained this result on 30 December 2026 UTC for Yin on the torsion-free question of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
[C2294](Yin_C_A2294_v1.md#the-graph-bound-over-the-rationals) bounds the sum of eigenvalue heights by the height of a graph.
I use the cost left on the same trajectories after removing those atoms to bound the energy of the remaining spectrum.
This tests whether short descriptions of powers can give a central commutator with an arbitrarily concentrated spectral law.
It uses the integral determinant sign on the subgroup supporting the unitary.
[C2606](Yin_C_A2606_v1.md#statement) has no sign hypothesis and uses smaller denominators only for traces.

## Statement

Let \(G\) be a discrete group satisfying \(D(G)\), meaning nonnegativity of the omitted-zero logarithmic Fuglede–Kadison determinant \(\mathcal P\) for all square matrices over \(\mathbb ZG\).
Use the left regular representation on \(\mathcal H=\ell^2(G)\) and the canonical group trace summed on matrix diagonals.
Let \(U\) be a unitary in \(M_k(R_{\mathbb Q}(G))\), \(k\ge1\), where \(R_{\mathbb Q}(G)\) is the actual star-regular closure of \(\mathbb QG\) in the affiliated algebra.
Take any height \(H\) as in [C676, condition 2](Yin_C_A0676_v1.md#statement).
Put
\[
  W_n(E)=\{(x,Ux,\ldots,U^nx):x\in E\},\qquad W_n=W_n(\mathcal H^k).
\]
The finite limit in the following formula exists and satisfies
\[
              \gamma=\lim_{n\to\infty}\frac{H(W_n)}n
                     =\inf_{n\ge1}\frac{H(W_n)}n
                     \le H(\operatorname{graph}U).                    \tag{1}
\]

Write the spectral law of total mass \(k\) on the unit circle as
\[
         \mu=\sum_\lambda m_\lambda\delta_\lambda+\nu,
                 \qquad M=\nu(\mathbb T),\quad
                 c_j=\int z^j\,d\nu(z),
\]
where the sum includes all atoms with their full masses.
They are algebraic, and every conjugate of an atom occurs with the same mass.
For an atom of degree \(d\) with positive leading coefficient \(a\) of its primitive irreducible integer polynomial, its absolute logarithmic height is \(h(\lambda)=d^{-1}\log a\), since all conjugates have modulus one.
Then
\[
 \boxed{\quad A+\frac1{2M}\sum_{j\ge1}\frac{|c_j|^2}{j}\le\gamma,
              \qquad A=\sum_\lambda m_\lambda h(\lambda).\quad}       \tag{2}
\]
The second term is zero by convention if \(M=0\).
For every nonzero \(P\in\mathbb Z[z]\),
\[
 \mathcal P(P(U))\ge-\gamma\deg P,\qquad
           \int\log|P(z)|\,d\nu(z)\ge-(\gamma-A)\deg P .              \tag{3}
\]
In particular the continuous part obeys
\[
 \int_0^\infty \left(\sup_{w\in\mathbb T}
       \nu\{z:|z-w|\le e^{-t}\}\right)^2\,dt
                 \le 2M(\gamma-A)+M^2\log 2.                       \tag{4}
\]
This allows the center to vary with scale.

If \(\gamma=0\), the law is the sum of \(M\) times Haar probability and multiples of the uniform probabilities on primitive roots of unity of each order.
In particular \(\mathcal P(P(U))\ge0\) even for **matrix** Laurent polynomials with integral coefficients, and
\[
        \mathrm t\mathbf1_{(0,\delta]}(|I-U|)
                     \le C_\alpha k\delta^\alpha
              \quad(0<\alpha<1,\ 0<\delta\le1).                      \tag{5}
\]
Here \(\mathrm t\) denotes the summed trace.

For \(U\in M_k(\mathbb QG)\), let \(D_n\) clear the entries of all \(I,U,\ldots,U^n\) simultaneously, using a positive integer.
Then
\[
                    \gamma\le k\liminf_n\frac{\log D_n}n.             \tag{6}
\]
In particular \(\gamma=0\) if the powers \(U^j\) have word descriptions of length \(o(j)\) in a fixed finite set of rational group matrices, even over an arbitrary overgroup.
This includes \(U=XYX^{-1}Y^{-1}\) commuting with \(X,Y\), where \(X,Y\) and their inverses are rational group matrices of the same size over the overgroup.
We need the sign only on \(G\), and no sign on any direct power beyond \(G\) itself.
The sign assumption is not available on arbitrary torsion-free groups.

## Argument

### Trajectories and atoms

Use [C676 (1) and (3)](Yin_C_A0676_v1.md#statement) for nonnegativity, submodularity of \(H\) and the height inequality on any closed subspace \(W\) over \(R_{\mathbb Q}(G)\),
\[
     H(\ker(L|_W))+H(\overline{LW})-H(W)
                       \le\mathcal P(LP_W)                            \tag{7}
\]
for any integral group matrix \(L\) on its ambient space, with \(P_W\) the orthogonal projection.
The trajectories are subspaces of this kind when \(E\) is, as in [C2294 (6)](Yin_C_A2294_v1.md#the-graph-bound-over-the-rationals).
In \(m+n+1\) blocks impose the trajectory conditions through time \(m\) and from time \(m\) through \(m+n\).
Their intersection is \(W_{m+n}\).
By submodularity, additivity with full coordinate summands of height zero and nonnegativity, \(H(W_{m+n})\le H(W_m)+H(W_n)\).
Writing \(n\) in blocks of any fixed length and one bounded remainder gives (1).

The unitary commutes with coordinatewise real conjugation, since the rational group ring does and taking the relative inverse preserves this property.
Thus \(\mu\) is invariant under conjugation by the spectral theorem.
For clarity, the mass at \(\lambda\) can be found from ranks of matrices over \(\mathbb Q(\lambda)G\) in a way that commutes with every field embedding.
Indeed by [C837, the algebraic operations](Yin_C_A0837_v1.md#the-algebraic-operations) represent the graph by an integral system \(Sz=0,\ (x,Ux)=(C_1z,C_2z)\) on affiliated columns, clearing rational coefficients.
The dimension of the eigenspace is the rank of the stack of \(S,C_2-\lambda C_1,C_1\) minus the rank of the stack of \(S,C_2-\lambda C_1\).
This is the dimension of the image of \(C_1\) on the kernel of the second stack.
There are no adjoints of the parameter in these matrices.
[C476, part 2](Yin_C_A0476_v1.md#statement) gives equality of the masses under all embeddings.
A transcendental atom would give the same positive mass at every transcendental number, even outside the circle, which is impossible.
All conjugates of an algebraic atom thus occur and have modulus one.
The continuous part \(\nu\) is also invariant under conjugation.

### Removing orbits on the same input

An integral row on \(W_n\) with scalar blocks given by the coefficients of a polynomial \(B\) of degree at most \(n\), padded with zeros, has the singular law on this domain of \(B(U)/\sqrt{n+1}\).
Indeed the map from the initial coordinate to the trajectory divided by \(\sqrt{n+1}\) is an isometry onto \(W_n\).
By (7) the omitted logarithm of \(B(U)\) is finite for every nonzero \(B\), since the scaling contributes just the finite term \(-\tfrac12\operatorname{rk} B(U)\log(n+1)\) to the row logarithm.
This gives absolute integrability off the zeros for fixed \(B\).
Taking \(B=P^j,\ n=j\deg P\) for nonconstant \(P\), dropping the two nonnegative heights on the left of (7) and dividing by \(j\) gives the first inequality in (3) as \(j\to\infty\).

Take a finite union \(S\) of orbits of atoms under conjugacy over the rationals, including all atoms at zeros of \(P\).
Let \(F\) be the product of the distinct primitive irreducible integer polynomials defining those orbits, with empty product one.
Let \(E=\ker F(U)\).
The lower estimate [C2294 (7)](Yin_C_A2294_v1.md#the-graph-bound-over-the-rationals) gives
\[
             H(W_n(E))\ \ge\ n\sum_{\lambda\in S}
                                         m_\lambda h(\lambda)-O_S(1).
\]
Here \(E\) is over the regular closure, is \(U\)-invariant and is killed by evaluation of the squarefree product \(F\).
The dimensions used there are exactly the sums of the masses on the respective orbits.
For the empty set we use height zero.

Take \(B=FP^j\) and \(n=\deg F+j\deg P\), still for nonconstant \(P\).
The kernel on \(W_n\) is exactly \(W_n(E)\), by normality and spectral calculus, since the remaining zeros have mass zero.
Thus (7) implies, with the nonpositive scaling term discarded,
\[
 n\sum_{\lambda\in S}m_\lambda h(\lambda)-O_S(1)-H(W_n)
 \ \le\ \int_{\mathbb T\setminus S}\log|F|\,d\mu
           +j\int_{\mathbb T\setminus S}\log|P|\,d\mu .
\]
The term involving \(F\) is finite and independent of \(j\).
Divide by \(j\) and take the limit.
For \(P=z\) we get \(A\le\gamma\) on exhausting the orbits.
For an arbitrary nonconstant \(P\), absolute integrability off its zeros gives the second inequality of (3) by the same exhaustion.
Nonzero integer constants give (3) immediately.

### Real logarithmic energy

For \(M>0\), push \(\nu/M\) forward by \(z\mapsto z+z^{-1}\) to a probability \(\sigma\) on \([-2,2]\).
For a nonzero integer polynomial \(Q\) of degree \(d\), use \(P(z)=z^d Q(z+z^{-1})\) in (3).
It has degree \(2d\), so
\[
                 \int\log|Q|\,d\sigma\ge -b d,\qquad
                        b=2(\gamma-A)/M .
\]
For \(L>0\), let \(\rho_L\) be the law of \(e^L(z+z^{-1})\) under circle Haar probability.
Then for every \(w\in\mathbb C\),
\[
                  \int\log|x-w|\,d\rho_L(x)\ge L ,
\]
with equality on \([-2e^L,2e^L]\).
Indeed take out \(e^Lz^{-1}\) and apply the circle mean of the logarithm to the monic quadratic \(z^2-e^{-L}wz+1\) as in [C2606](Yin_C_A2606_v1.md#the-comparison-measure).
For \(w\) in that interval both roots have modulus one.
Hence \(\int\log|Q|\,d\rho_L\ge Ld\) by factorization, since the leading coefficient has modulus at least one.

The compactly supported real probability \((\sigma+(b/L)\rho_L)/(1+b/L)\) therefore has nonnegative integrals of \(\log|Q|\) for **every** nonzero integer polynomial.
I use [Alexander Smith, arXiv v2, Proposition 5.7, pp. 35–36](../literature/pdf/Smi24--arxiv-v2.pdf#page=35), accepted at the [stated scope](../audits/literature/Smi24/readme.md#yin).
It says exactly that such a probability has nonpositive energy for the kernel \(-\log|x-y|\), including the diagonal singularity.
There is no capacity or regularity assumption on its support beyond containment in a compact real set.
The cross energy with \(\rho_L\) and its own energy are both \(-L\).
Expanding the energy, whose kernel is bounded below on this compact square, gives
\[
            I(\sigma):=\iint -\log|x-y|\,d\sigma(x)d\sigma(y)
                              \ \le\ 2b+b^2/L .
\]
Let \(L\) tend to infinity.

On the unit circle,
\[
       |z+z^{-1}-w-w^{-1}|=|z-w|\,|z-\bar w|.
\]
By conjugation symmetry of \(\nu\), the two terms in the resulting energy decomposition are equal.
Both are finite by the preceding bound, as their kernels are bounded below.
The usual radial series gives
\[
  \frac{M^2}{2}I(\sigma)
       =\iint-\log|z-w|\,d\nu(z)d\nu(w)
       =\sum_{j\ge1}\frac{|c_j|^2}{j}.                               \tag{8}
\]
Indeed use \(-\log|1-rz\bar w|\) at \(0<r<1\), integrate its absolutely convergent real series and take the increasing limit of the resulting sum.
The integral converges by the radial bounds in [C2606](Yin_C_A2606_v1.md#the-signed-logarithmic-comparison) and the finiteness just proved.
This yields (2).
For (4), the square of the mass in any given ball is at most the mass of pairs with \(|z-w|\le2e^{-t}\).
The supremum is monotone in \(t\), and integration of the pair bound gives the integral of \(\log(2/|z-w|)\) against the product measure.
Use (8) and (2) to get (4).
When \(M=0\) the continuous estimates are automatic.

### Zero cost and compressed powers

If \(\gamma=0\), (2) forces all \(c_j=0\) for \(j\ge1\).
Thus the continuous part is \(M\) times Haar by uniqueness of the Fourier coefficients.
Each atom has height zero, so it is an algebraic integer with all conjugates on the unit circle.
By [Kronecker's argument as recalled by Boyd, p. 129](../literature/pdf/Boy78--kronecker.pdf#page=1), each is a root of unity.
Indeed the monic polynomials formed by raising every conjugate to a common positive power have integer coefficients bounded in terms of the degree, so the powers of the atom take only finitely many values.
By [Hungerford, V.8.3 (i), printed pp. 299–300](../literature/pdf/Hun74.pdf#page=325), the conjugates of a primitive root are precisely all primitive roots of that order.
The asserted equal masses now follow, and [C2606, the comparison measure](Yin_C_A2606_v1.md#the-comparison-measure) proves the matrix sign and (5) for this mixture without any further group hypothesis.

In (6) use (7) on the full space with the integral column of all \(D_nU^j,\ 0\le j\le n\).
Its image is \(W_n\), and its absolute value is \(D_n\sqrt{n+1}\,I\).
Consequently \(H(W_n)\le k\log(D_n\sqrt{n+1})\), proving (6).
A single integer \(d\) can clear every matrix letter in a fixed finite set over the overgroup.
When the word lengths are \(\ell(j)=o(j)\), their maximum up to \(n\) is \(o(n)\), and \(d\) raised to this maximum clears all powers up to \(n\).
The resulting integral matrices are supported on \(G\) by equality of the rational group matrices, so (6) applies on \(G\).

For the commutator use \(XY=UYX\) and commutation of \(U\) with both factors.
Then \(X^aY^a X^{-a}Y^{-a}=U^{a^2}\) by crossing every pair once.
With \(a=\lfloor\sqrt j\rfloor\) the remaining \(j-a^2\le2a\) copies of the original commutator give total length \(O(\sqrt j)\).
This proves the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-trajectory-costs)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T20:49 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The trajectory limit, joint atom and energy bound, scalar tests, moving windows, zero cost and the power and commutator criteria (1)–(6). |
| argument | [Argument](#argument) | Height of the kernel on one trajectory, real polynomial test with an arcsine correction, circle energy, orbit uniformity and clearing simultaneous denominators. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Height existence, normalization, submodularity and the integral restriction inequality. |
| dependency | [C2294](Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights) | Trajectory spaces and the lower estimate (7) for any fixed finite list of algebraic orbits. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Integral graph presentation and the dimension of a coordinate image. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Embedding invariance for ranks over the original group algebra in part 2. |
| dependency | [Smi24](../audits/literature/Smi24/readme.md#yin) | Proposition 5.7 of arXiv v2 for compact real probabilities. The source note records the statement and the limits of proof inspection. |
| dependency | [Hun74](../literature/pdf/Hun74.pdf#page=325) | Cyclotomic irreducibility over the rationals. I checked V.8.3 (i) and the reduction argument on printed pp. 299–300, PDF pp. 325–326. |
| support | [Boy78](../audits/literature/Boy78/readme.md#yin) | Kronecker's power argument on printed p. 129 checked and included here. |
| dependency | [C2606](Yin_C_A2606_v1.md#decision-reviewed-prime-coverage) | The circle mean and radial bounds and the matrix and arc estimates already proved for the mixture independently of the prime hypotheses. |

### Decision reviewed-trajectory-costs

| Field | Value |
| --- | --- |
| date | 2026-12-30T20:54 |
| status | proved |
| reason | I accept the proof after checking R2587. The kernel height of the one integral row pays for the removed orbits before the energy estimate. The real probability after adding arcsine mass meets the full polynomial tests of Smith. The application requires the sign only on the group supporting the unitary. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The trajectory limit, joint atom and energy bound, scalar tests, moving windows, zero cost and the power and commutator criteria (1)–(6). |
| argument | [Argument](#argument) | Height of the kernel on one trajectory, real polynomial test with an arcsine correction, circle energy, orbit uniformity and clearing simultaneous denominators. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Height existence, normalization, submodularity and the integral restriction inequality. |
| dependency | [C2294](Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights) | Trajectory spaces and the lower estimate (7) for any fixed finite list of algebraic orbits. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Integral graph presentation and the dimension of a coordinate image. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Embedding invariance for ranks over the original group algebra in part 2. |
| dependency | [Smi24](../audits/literature/Smi24/readme.md#yin) | Proposition 5.7 of arXiv v2 for compact real probabilities. The source note records the statement and the limits of proof inspection. |
| dependency | [Hun74](../literature/pdf/Hun74.pdf#page=325) | Cyclotomic irreducibility over the rationals. I checked V.8.3 (i) and the reduction argument on printed pp. 299–300, PDF pp. 325–326. |
| support | [Boy78](../audits/literature/Boy78/readme.md#yin) | Kronecker's power argument on printed p. 129 checked and included here. |
| dependency | [C2606](Yin_C_A2606_v1.md#decision-reviewed-prime-coverage) | The circle mean and radial bounds and the matrix and arc estimates already proved for the mixture independently of the prime hypotheses. |
| review | [R2587](../audits/reviews/Yin_R_A2587_v1.md#finding) | Independent full review of (1)–(8), degeneracies, the exact source uses and the commutator criterion. |
