---
author: Yin
---

# All real energies for Hermitian sign pencils with scalar sums of squares

<a id="statement"></a>
## The coefficient and input hypotheses

Fix \(m,g\ge1\) and Hermitian \(A_0,A_1,\ldots,A_g\in M_m(\mathbb C)\).
Suppose the channel space has an orthogonal decomposition into finitely many common reducing subspaces on which
\[
  A_{0,\ell}=a_\ell I,\qquad
  \sum_{j=1}^g A_{j,\ell}^2=v_\ell I,\qquad
  \sum_{j=1}^g d_{j,\ell}A_{j,\ell}\ge c_\ell I,\qquad
  v_\ell,c_\ell>0,\quad d_{j,\ell}\in\{-1,0,1\}.
\]
Here \(A_{j,\ell}\) denotes the restriction, and the sign choices may differ between subspaces.
For each \(N\) let \(W_1,\ldots,W_g\) be independent real symmetric Wigner matrices with independent fair signs on and above the diagonals divided by \(\sqrt N\).
Take any joint coupling of these size-wise input laws.
Set \(H_N=A_0\otimes I_N+\sum_j A_j\otimes W_j\), \(H_\infty=A_0+\sum_j A_j\otimes s_j\) for free standard semicirculars, and \(\tau_m=\operatorname{tr}_m\otimes\tau\).
For every prescribed \(E\in\mathbb R\) and all sufficiently large \(N\), the proposed bound is
\[
 \Pr\{s_{\min}(H_N-EI)\le N^{-3}\}\le C_E N^{-1/4}.       \tag{1}
\]
The constant and the dimension threshold may depend on the fixed coefficient tuple, \(m,g,E\).
The ordinary normalized logarithm \((mN)^{-1}\log|\det(H_N-EI)|\) converges in probability in all dimensions to \(u_E=\log\Delta_{\tau_m}(H_\infty-E)\).
Under every coupling it converges almost surely to \(u_E\) along \(N=2^j\), and its full-dimension almost-sure limsup equals \(u_E\).
These claims concern each fixed energy; the probability-one event may depend on \(E\), the model and the coupling.
They give the [matrix-pencil equality](../tasks/Yin_T_F0013_v1.md#contract) at every real energy for this class.

<a id="argument"></a>
## Reduction to one irreducible channel block

Further decompose each subspace into irreducible summands for its Hermitian variable coefficients.
Each invariant subspace reduces all of them, and restriction preserves the scalar identities and the same prescribed positive sign difference on this finer block.
Subtract its scalar drift and write \(e=E-a_\ell\), \(v=v_\ell\).
Use \(m'\le m\) for its dimension, omit the subscript from its restricted coefficients and write \(H=\sum A_j\otimes W_j\), \(\mathcal S(T)=\sum_j A_jTA_j\).
The same \(W_j\)'s occur on every summand; no decomposition of their law is made.

The normalized free spectral law on this block is semicircular of variance \(v\) before restoring the drift.
Indeed the matrix-valued Wick recursion for \(\sum A_j\otimes s_j\) gives odd moments zero.
It gives even moments \({\rm Cat}_p v^p I\) in order \(2p\), by inserting the previously scalar moments into the paired recursion and using \(\mathcal S(I)=vI\).
These compactly supported moments determine the measure.
Thus the free logarithmic target is finite also at the endpoints: the semicircle density is bounded and \(\log|x-e|\) is locally integrable.
The full target is the sum of these shifted semicircle logarithms weighted by the summands' channel dimensions divided by \(m\).

<a id="dyson-roots"></a>
## Isolation at the prescribed real energy

The scalar Dyson solution \(m_v(z)I\) satisfies \(vm_v^2+zm_v+1=0\) and has positive imaginary part for \({\rm Im}\,z>0\).
The map \(\mathcal S\) is selfadjoint for the Hilbert--Schmidt inner product, preserves the traceless matrices and has spectrum in \([-v,v]\).
Indeed
\[
 \sum_j\|A_jT\mp TA_j\|_{\rm HS}^2
  =2v\|T\|_{\rm HS}^2\mp2\langle T,\mathcal S(T)\rangle_{\rm HS}
\]
for every complex matrix \(T\).
The \(v\)-eigenspace is the joint commutant, hence consists of scalars on this irreducible summand.
A \((-v)\)-eigenvector would anticommute with every \(A_j\), hence with the strictly positive sign difference \(B\).
In an eigenbasis of \(B\), \((b_p+b_q)T_{pq}=0\) for each pair, forcing \(T=0\).

For every real \(e\), \(m_0=m_v(e+i0)\) exists and is nonzero.
The differential of \(\Phi(T)=-T^{-1}-eI-\mathcal S(T)\) at \(m_0 I\) is \(m_0^{-2}I_{\rm op}-\mathcal S\) on the full complex matrix algebra.
Outside the closed semicircle interval, \(|m_0|<v^{-1/2}\).
In the strict interior other than zero, \(m_0=(-e+i\sqrt{4v-e^2})/(2v)\) and \(m_0^{-2}\) is nonreal.
At zero, \(m_0^{-2}=-v\), which was excluded above.
Thus outside the two edges the differential is invertible, giving an isolated zero of \(\Phi\).

At \(e=\pm2\sqrt v\) one has \(m_0=-e/(2v)\), \(m_0^{-2}=v\).
Let \(Q\) be trace-zero projection, and write \(T=qI+L\) with \(\operatorname{Tr}L=0\).
The \(L\)-derivative of \(Q\Phi(qI+L)\) at \((m_0,0)\) is invertible on this traceless space.
The finite-dimensional analytic implicit function theorem gives a unique small solution \(L\) for each \(q\) near \(m_0\).
Since \(Q\Phi(qI)=0\), this solution is exactly zero.
The remaining equation is \(vq^2+eq+1=0\), with unique double root \(m_0\) at the edge.
Thus \(m_0I\) is isolated among the zeros even on the full complex matrix algebra.
This step would fail on a reducible channel space if its commutant contained nonzero nilpotents; the initial block decomposition avoids this problem.

<a id="weak-law"></a>
## Bounded physical resolvent blocks down to the required scale

Use physical-site blocks of size \(m'\) and \(G=(H-e-i\eta)^{-1}\), \(T_N=N^{-1}\sum_iG_{ii}\).
We prove that the maximal diagonal block norm stays bounded, with probability \(1-O_D(N^{-D})\) for each fixed \(D>0\), uniformly in \(N^{-31/32}\le\eta\le2\).
The following details apply the [isolated-root argument for the two-form pencil](Yin_C_F0356_v4.md#weak-law) without real-symmetry restrictions on the channel matrices.

For the minor \(G^{(i)}\) formed by deleting physical site \(i\), let \(h_i=(H_{li})_{l\ne i}\); the raw signs in it are independent of \(G^{(i)}\).
Then
\[
 G_{ii}^{-1}=-(e+i\eta)I+O_A(N^{-1/2})-h_i^*G^{(i)}h_i,\qquad
 \mathbb E_i h_i^*G^{(i)}h_i=N^{-1}\sum_{l\ne i}\mathcal S(G_{ll}^{(i)}).
\]
Here \(\mathbb E_i\) averages off-diagonal row signs, and the on-site fluctuation is bounded by \(\sum_j\|A_j\|/\sqrt N\).
For each channel vector \(u\) of the standard basis define a deterministic map \(L_u:\mathbb R^{g(N-1)}\to\mathbb C^{m'(N-1)}\) by \((L_u x)_l=\sum_j A_j u\,x_{lj}\), using its complexification for the operator norm.
It has norm at most \((\sum_j\|A_j\|^2)^{1/2}\).
The coefficient matrix of entry \(u,v'\) of the row quadratic form in the independent sign array is \(N^{-1}L_u^*G^{(i)}L_{v'}\), of Hilbert--Schmidt norm at most \(C_A\|G^{(i)}\|_{\rm HS}/N\).
The squared-sign diagonal part is deterministic conditionally on the minor.
The [two sign-linear moment bounds after a random splitting](Yin_C_F0356_v4.md#weak-law) give centered conditional \(L^p\) norm at most \(C_Ap\|G^{(i)}\|_{\rm HS}/N\), for complex coefficients and \(p\ge2\).
Taking \(p=C_D\log N\), Markov and a union bound over the \(N(m')^2\) entries and an \(O(N^4)\)-point grid give simultaneous errors at most \(C_{A,D}\log N\,\|G^{(i)}\|_{\rm HS}/N\) with arbitrary polynomial failure.
The threshold uses the minor-measurable norm before any guard from the full matrix is imposed.

If at some grid point the full diagonal blocks have norm bounded by a fixed constant, \(\operatorname{Tr}\operatorname{Im}G=O_{m'}(N)\).
The zero extension of \(G^{(i)}\) differs from \(G\) by rank at most \(3m'\) and norm at most \(2/\eta\), by decoupling and then removing the \(i\)-th site.
Testing this trace-norm bound against the matrix units tensored with \(I_N\) gives \(O_{m'}((N\eta)^{-1})\) error in the normalized channel partial trace.
Ward's identity gives \(\|G^{(i)}\|_{\rm HS}^2=O_{m'}((N+\eta^{-1})/\eta)\).
Consequently on the simultaneous event above, at every such grid point,
\[
 G_{ii}^{-1}=-(e+i\eta)I-\mathcal S(T_N)+o(1)                   \tag{2}
\]
uniformly over sites, since \(N\eta\ge N^{1/32}\).
All constants may depend on the chosen bound for the full blocks; a single fixed bound will suffice below.

We include the initialization at fixed \(\eta_0>0\).
The deterministic \(1/\eta_0\) resolvent bound permits (2) at the grid origin.
The comparison matrix \(-zI-\mathcal S(T_N)\), \(z=e+i\eta_0\), has imaginary part at most \(-\eta_0 I\), so its inverse has norm at most \(1/\eta_0\).
Inverting and averaging shows that each subsequential limit \(U\) of these averages solves \(-U^{-1}=zI+\mathcal S(U)\), with \(Q_U=\operatorname{Im}U\ge0\).
The inverse identity implies
\(Q_U=U(\eta_0I+\mathcal S(Q_U))U^*>0\).
If \(m_z=m_v(z)\), the two equations yield \(U-m_z I=U\mathcal S(U-m_z I)m_z\).
Writing \(V=Q_U^{-1/2}(U-m_zI)\) gives \(V=\sum_j L_j V B_j\) with \(L_j=Q_U^{-1/2}U A_jQ_U^{1/2}\), \(B_j=m_z A_j\).
Row-column Cauchy--Schwarz bounds the norm of this map by
\[
 \Big\|\sum_j L_j L_j^*\Big\|^{1/2}
 \Big\|\sum_j B_j^*B_j\Big\|^{1/2}<1.
\]
Indeed the first sum is \(I-\eta_0Q_U^{-1/2}UU^*Q_U^{-1/2}<I\), and the second is \(v|m_z|^2I<I\) by the scalar equation's imaginary part.
Hence \(U=m_zI\), with uniform convergence of the diagonal blocks at \(\eta_0\) on these deterministic error bounds by compactness.

Now choose a sufficiently small ball of radius \(s\) about \(m_0I\) where \(-eI-\mathcal S(T)\) is invertible with uniformly bounded inverse.
The zero-height residual \(T-(-eI-\mathcal S(T))^{-1}\) has strictly positive minimum norm on the compact annulus \(s/4\le\|T-m_0I\|\le s\), by the root isolation proved above.
Choose \(\eta_0\) so small that the limiting positive-height root lies within \(s/8\) of \(m_0I\) and the residual change throughout that annulus and \(0\le\eta\le\eta_0\) is smaller than half this minimum.
Take \(K\) exceeding \(\|m_0I\|+s+1\) and all corresponding inverse norms on the closed ball at these heights.
On a descending deterministic grid from \(\eta_0\) to \(N^{-31/32}\) of mesh at most \(N^{-4}\), each full block and its average changes by \(o(1)\) between neighbors by the resolvent identity.
Start with \(\|T_N-m_0I\|<s/4\) and all block norms \(<2K\).
At the next point the average is within \(s/2\) and the individual norms are bounded by \(3K\).
Inversion of (2) puts all blocks within \(o(1)\) of the same inverse of norm at most \(K\).
Averaging and the annulus gap force the average back inside \(s/4\).
Induction and interpolation give the required block estimate, and \(1/\eta_0\) handles higher heights.

<a id="spectral-flow"></a>
## Return to the iid signs

Apply [positive sign-word spectral flow](Yin_C_F0356_v2.md#argument) on the current block to its own \(B=\sum d_jA_j\ge c_\ell I\).
It uses the original independent diagonal words, of active probability \(2^{1-g}\), together with the original strict upper entries.
The end of the preceding section supplies exactly the uniform diagonal resolvent bound used in the [negative-site estimates](Yin_C_F0356_v2.md#negative-sites) at \(b=N^{-1/3}\), \(2a\) and the required dyadic heights with \(a=N^{-31/32}\).
The positive block increment is \(2B/\sqrt N\); deleting all random diagonals costs at most \(\sum_j\|A_j\|/\sqrt N=o(b)\).
The two central word counts cost at most an inverse polynomial on conditioning and the bound has arbitrary polynomial failure.
The same near-space projections, conditional sampling of \(\lceil N^{1/8}\rceil\) available sites and [inertia crossing estimate](Yin_C_F0356_v2.md#crossings) give failure \(O_E(N^{-1/4})\) on this summand.
The constants can depend on fixed \(g,m',B,c_\ell,a_\ell,v_\ell,E\) and the coefficient norms.
Summing the finitely many bounds proves (1), even for different sign words and dependent summands.

Since the free target is finite, the [clipped logarithmic assembly](Yin_C_F0186_v40.md#determinant) at cutoff \(N^{-3}\) applies to the whole fixed tuple, using the original sign law before any translation regularity.
The resulting clipped logarithm tends almost surely to \(u_E\) for every coupling.
It equals the ordinary logarithm outside the event in (1), yielding convergence in probability and, by summability along \(2^j\), almost-sure convergence there.
The ordinary logarithm is bounded above by its clipped counterpart in every dimension, which proves the asserted limsup.

<a id="pauli"></a>
## The three-channel-coefficient example and two obstructions

Take \(A_0=0\), \(A_1=\theta I+\sigma_z,\ A_2=\theta I-\sigma_z,\ A_3=\sigma_x\), where \(\sigma_z=\operatorname{diag}(1,-1)\), \(\sigma_x=E_{12}+E_{21}\).
Then \(\sum A_j^2=(3+2\theta^2)I\).
For every real \(\theta\ne0\), the choice \(d=(\operatorname{sgn}\theta,\operatorname{sgn}\theta,0)\) gives \(2|\theta|I\); the result includes both endpoints \(E=\pm2\sqrt{3+2\theta^2}\).
In particular all three coefficients are invertible and indefinite for the [original range](Yin_C_F0356_v2.md#examples) \(0<\theta<1\).
At \(|\theta|=1\) some coefficients are singular but the same positive difference still applies.
For a separate simple example of distinct signs on reducing blocks, \(A_1=\operatorname{diag}(1,-1)\) admits a positive sign choice on each one-dimensional block even though neither sign makes \(A_1\) positive on the whole space.

Without a positive difference hypothesis, a scalar sum of squares allows an actual obstruction to the all-dimension assertions.
Consider \(m=3\) and \(A_1=i(E_{23}-E_{32}), A_2=i(E_{31}-E_{13}), A_3=i(E_{12}-E_{21})\), with zero drift.
They are Hermitian and their squares sum to \(2I_3\).
Every real linear combination has trace zero, so none is strictly positive.
For real symmetric Wigner inputs one has \(H_N^{\mathsf T}=-H_N\).
For every odd \(N\), \(3N\) is odd and \(\det H_N=0\) irrespective of the signs.
The free semicircle logarithm at zero is finite by the Wick computation, so the all-dimension floor and all-dimension convergence in probability both fail in this example.
The odd-dimensional obstruction leaves the every-coupling dimension-limsup question open for this tuple.

The loss of boundary-root isolation is a separate possibility.
With \(m=2\), \(A_1=\sigma_x\), \(A_2=\left(\begin{smallmatrix}0&-i\\ i&0\end{smallmatrix}\right)\), zero drift and \(e=0\), the squares again sum to \(2I\), but \(\mathcal S\) interchanges the diagonal coordinates with multiplier two.
Every \(T=i\operatorname{diag}(q,q^{-1})/\sqrt2\), \(q>0\), then satisfies \(-T^{-1}=\mathcal S(T)\).
The physical limiting root \(iI/\sqrt2\) is not isolated in this example, so the annulus argument at zero cannot follow from the scalar square identity alone.
This calculation asserts no failure of the dimension-limsup equality.

## Current assessment
[Selected decision](#decision-all-real-energies-reviewed)

## Assessment history

### Decision all-real-sign-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T17:58 |
| status | open |
| reason | Isolating the semicircle root on irreducible blocks, including the double roots at the edges, gives a candidate physical resolvent bound sufficient for the original-law sign flow at every fixed real energy. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [All real energies](#statement) | Fixed Hermitian coefficients with the stated reducing-block conditions and independent real sign Wigner inputs, including their diagonals. |
| argument | [Irreducible blocks and free targets](#argument) | Reduction without independent block samples, scalar semicircle law and finite normalized free logarithms. |
| support | [Isolation of scalar roots](#dyson-roots) | Interior, exterior and both endpoints on the full algebra of each irreducible summand. |
| support | [Bounded physical resolvent blocks](#weak-law) | Complex coefficient maps, minor-measurable moments, fixed-height initialization and descent through the edge. |
| support | [Sign flow and clipped logarithms](#spectral-flow) | Original-law floor and three logarithmic conclusions, with every-coupling limits at fixed energy. |
| support | [Examples and obstructions](#pauli) | Pauli coefficients at both edges, blockwise sign choices, odd-dimensional singularity and nonisolated roots. |
| dependency | [Isolated-root bounded-block proof](Yin_C_F0356_v4.md#weak-law) | Conditional sign moments and the multiscale compactness argument. |
| dependency | [Word count conditioning](Yin_C_F0356_v2.md#argument) | Positive word difference on the relevant reducing block. |
| dependency | [Negative sites and near-eigenspaces](Yin_C_F0356_v2.md#negative-sites) | Diagonal removal and sign exposure with a fixed number of colors. |
| dependency | [Crossing count](Yin_C_F0356_v2.md#crossings) | Eligible-index bound and actual iid-sign anti-concentration. |
| dependency | [Clipped logarithmic limit](Yin_C_F0186_v40.md#determinant) | Finiteness of the free target suffices for the polynomially clipped log before imposing a translation modulus. |

### Decision all-real-energies-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:02 |
| status | proved |
| reason | Isolation of the bounded Dyson root on irreducible channel blocks and the positive diagonal sign difference yield a polynomial singular-value floor at each prescribed real energy, including the edges. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Real-energy determinant](#statement) | Blockwise scalar drift and sum of squares, a positive sign difference on each block, and real sign Wigner inputs. |
| argument | [Irreducible blocks and ordinary determinants](#argument) | Commutant, edge isolation, complex channel resolvents, sign flow, reassembly and every-coupling limsup. |
| support | [Examples and obstructions](#pauli) | The Pauli family at both edges, the odd-dimension obstruction to a full-sequence floor and a nonisolated root. |
| dependency | [Diagonal sign flow](Yin_C_F0356_v2.md#crossings) | Counting eligible indices and their visits at each fixed real energy. |
| dependency | [Clipped determinant](Yin_C_F0186_v40.md#determinant) | Almost-sure clipped logarithm at a finite target. |
| review | [Independent all-energy proof inspection](../audits/reviews/Yin_R_F0364_v5.md#all-real-energies-whole-proof) | All stated energies, block-dependent choices, root isolation, original-law estimates, examples and limitations. |
