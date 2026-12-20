---
author: Yin
---

# Two finite windows for ascending extensions and their normal logarithms

A delegated researcher for Yin developed this argument on 20 December 2026 UTC for [A0009](../tasks/Yin_T_A0009_v1.md#contract) and [S51](../strategies/Yin_S_A0051.md#route).
It extends the [cyclic rank convention of C814](Yin_C_A0814_v1.md#a-laurent-series-realization), the [interval ranks and costs of C509](Yin_C_A0509_v1.md#statement) and the [group window calculation of L110 v6](../ledger/Yin_L_A0110_v6.md#proposition-scaling-hnn-inner-rank-and-integer-dimension-embeddings).
Boundary conditions give opposite bounds on the same regularized logarithm.
They also distinguish the actual logarithm from contributions on a bounded amount of spectral mass.

## Statement

Let \(B\) be a unital \(*\)-subalgebra of a finite von Neumann algebra with a faithful normal tracial state, and \(\alpha\) a trace-preserving unital \(*\)-endomorphism of \(B\).
Use the canonical tracial ascending extension by \(u b u^{-1}=\alpha(b)\), meaning that the trace vanishes at nonzero degree.
Use summed matrix trace.
The following results hold, with [the rank and logarithm conventions below](#inclusions).

1. Trace-preserving inclusions preserve the generated tracial spectral data, affiliated calculus and rational stalks on the restricted points.
   For an \(\alpha\)-invariant Sylvester rank on the coefficient ring the [ascending construction](#the-ascending-algebra-and-the-two-windows) gives the greatest extension by (1) and the limit of \(r(T_n)/n\).
   This rank construction also works for an injective unital endomorphism of an abstract unital ring.
2. After unitary shifts write the matrix as \(M=\sum_{j=0}^d C_j u^j\) with \(C_j\in M_{p,q}(B)\).
   For the two finite matrices \(T_n,W_n\) over \(B\) in (1), the rank and every \(G_\epsilon\) satisfy the [monotone increment bounds](#opposite-bounds-from-the-two-windows) (2), with total gap at most \(d\) times the full value.
   The rank is the greatest extension at the given tracial point.
3. The [omitted logarithm](#recovering-the-omitted-logarithm) satisfies (3)–(9), including the exact variational formula, regularization schedules, positive tail criterion, rank stabilization and trimmed formulas with the stated sharp examples.
   A common matrix rank denominator passes to the extension, and in its presence finiteness of all omitted logarithms passes as well.
   Without a denominator, deleting any fixed positive amount of the smallest positive singular-value mass of \(W_n\) suffices for convergence after division by \(n\), but no prescribed vanishing deletion works in general.
4. For simultaneous same-height compressions of any finite Laurent family, every expression with the [indicated relative inverse operations](#uniform-spectral-counts-for-relative-inverses-and-kernel-maps) satisfies (10) at all thresholds and the joint graph projection limit.
   For \(A,B\) of common degrees in \([0,d]\), the compressed maps from kernel to cokernel have the spectral and rank bounds in [Normal directions](#normal-directions), and their prelimit potential differences satisfy (12) uniformly in \(\epsilon>0\).

## Argument

### Inclusions

All von Neumann traces are faithful normal tracial states, with the sum on matrix diagonals denoted by \(\mathrm t\).
Write \(U(N)=L^0(N)\) for the affiliated algebra.
For a bounded \(p\)-by-\(q\) matrix \(X\) put \(r(X)=\mathrm t(s(X^*X))\), with \(s\) denoting support, and \(\nu(X)=q-r(X)\).
Write \(P(X)\) for the integral of \(\log s\) over strictly positive singular values, allowing \(-\infty\), and set
\[
  F_\epsilon(X)=\tfrac12\mathrm t\log(X^*X+\epsilon^2 I_q),\qquad
  G_\epsilon(X)=F_\epsilon(X)-q\log\epsilon
              =\tfrac12\mathrm t\log(I_q+X^*X/\epsilon^2).
\]
The same \(G_\epsilon\) results from \(XX^*\) by polar decomposition.
Spectral calculus gives \(G_\epsilon(X)/\log(1/\epsilon)\to r(X)\) and \(G_\epsilon(X)+r(X)\log\epsilon\downarrow P(X)\) as \(\epsilon\downarrow0\).
For the first limit use dominated convergence after division, and for the second apply monotone convergence on the positive spectrum after subtracting from a constant upper bound.

A unital trace-preserving inclusion of bounded tracial \(*\)-algebras identifies the two GNS closures of the smaller algebra by the unitary on the cyclic spaces induced by the inclusion.
This gives a normal trace-preserving inclusion of the generated von Neumann algebras.
Indeed the cyclic subspace of the smaller algebra reduces its von Neumann closure on the larger space.
Restriction there is normal and faithful, since an element acting by zero there kills the common trace vector and hence has zero squared \(L^2\)-norm.
Borel spectral projections, kernels, polar decompositions and hence the singular laws are preserved.
The same is true of affiliated operations.
For instance the bounded spectral cuts converge in measure, the inclusion preserves the measure topology by the equality of spectral laws of differences, and addition, multiplication and adjoint extend by measure continuity.
One can see the product estimate by restricting to the intersection where the second factor has norm at most \(b\) and its output lies in a spectral cut where the first has norm at most \(a\).
The codimension is bounded by the sum of the two discarded traces, by polar decomposition of the map into the first discarded subspace.
The product there has norm at most \(ab\).
This gives continuity by expanding differences and taking large fixed bounds for the factors bounded in measure.
Inverses of full square matrices and relative inverses are reflected by spectral calculus and polar decomposition.

In particular the tracial rank and its rational stalk restrict faithfully.
For any Sylvester rank on the larger algebra the stalk at the pulled-back point also embeds in the larger stalk.
Indeed full pivots remain full, and the rank of each fraction is the rank of its bordered matrix minus the pivot size by [C814](Yin_C_A0814_v1.md#realizing-full-matrices-by-units).
Thus the rank-zero quotient gives an injective map.
On universal differentials the inclusion follows by restricting the injective map of the algebraic tensor squares to the kernels of multiplication.
Surjectivity of restriction on all rank points would be false.
For the diagonal algebra in \(M_2(\mathbb C)\), the two diagonal units have equal rank upstairs by the off-diagonal matrix units, hence rank \(1/2\), while evaluation at either coordinate gives an integer rank downstairs.

### The ascending algebra and the two windows

Let \(B\) be a unital bounded tracial \(*\)-algebra and \(\alpha:B\to B\) a unital trace-preserving \(*\)-endomorphism.
It is injective by faithfulness.
Adjoin a unitary \(u\) satisfying \(ubu^{-1}=\alpha(b)\).
Write \(B_\infty\) for the algebraic direct limit with copies \(j_m B\), \(m\ge0\), satisfying \(j_m b=j_{m+1}\alpha(b)\).
The map \(\beta(j_m b)=j_m\alpha(b)\) is a trace-preserving automorphism with inverse \(j_m b\mapsto j_{m+1}b\).
The algebra with the displayed presentation is exactly \(B_\infty[u,u^{-1};\beta]\).
The maps \(j_m b\mapsto u^{-m}bu^m\) and \(b\mapsto j_0b\), fixing the stable letter, give the two inverse homomorphisms.

Use the trace which takes the coefficient at degree zero and applies the direct limit trace.
The product rule and \(\beta\)-invariance give traciality, and the squared \(L^2\)-norm of a Laurent polynomial is the sum of the squared \(L^2\)-norms of its coefficients.
Coefficients act boundedly, since a trace-preserving \(*\)-embedding preserves the operator norm \(\lim_{k\to\infty}\tau((x^*x)^k)^{1/(2k)}\), and \(u\) acts by a shift.
This realizes the canonical tracial extension in its GNS closure.
In a given unitary realization the same law holds precisely when \(\tau(bu^j)=0\) for all \(b\in B,\ j\ne0\), since conjugating by powers of \(u\) then gives the condition for all of \(B_\infty\).

Take any finite matrix over the extension.
Left and right multiplication by powers of \(u\) give
\[
                    M=\sum_{j=0}^d C_j u^j,\qquad C_j\in M_{p,q}(B).
\]
First move all coefficients into \(B\) by a common left power, then move the lowest degree to zero by a right power.
For the zero matrix take \(d=0\).
These unitary operations preserve every singular law, and can be made simultaneously on any finite family of the same shape.
Put \(C_j=0\) outside \([0,d]\).
**Definition of the two windows.**
Define two matrices over the original \(B\) by
\[
  T_n=(\alpha^i C_{j-i})_{0\le i,j<n},\qquad
  W_n=(\alpha^\ell C_{d+j-\ell})_{\substack{0\le\ell<n+d\\0\le j<n}} .
  \tag{1}
\]
The last \(n\) block rows of \(W_n\) are \(\alpha^d T_n\).
In the orthogonal decomposition by heights \(u^s L^2(B_\infty)\), the block from height \(s\) to \(h\) of left multiplication by \(M\) is \(\beta^{-h}C_{h-s}\).
Restrict inputs to \(s=-d-j,\ 0\le j<n\), retaining every output \(h=-\ell\).
This gives \(W_n\).
In particular \(W_n^*W_n\) compresses \(M^*M\) exactly, while \(T_n\) keeps the output heights equal to the input heights up to the common coefficient embedding.
All computations in (1) use nonnegative powers of the original endomorphism.
For the coefficient algebra \(B=\mathbb C[b^{\pm1}]\) with Haar trace and \(\alpha(b)=b^2\), these entries are ordinary Laurent polynomials in the original \(b\).

The next rank statement uses only the algebra and an injective unital endomorphism, with the multiplication identities defining the skew extension and no involution needed.
Any Sylvester rank \(\rho\) on \(B\) invariant under \(\alpha\) extends uniquely to a \(\beta\)-invariant rank on \(B_\infty\), by computing every finite matrix at a common stage.
Every rank extending \(\rho\) over the ascending algebra must have that restriction by conjugation.
By [C679, greatest extension](Yin_C_A0679_v1.md#decision-reviewed-greatest-extension) and its [cyclic formula](Yin_C_A0679_v1.md#further-consequences), the pointwise greatest extension is
\[
                  \rho^{\mathbb Z}(M)=\lim_{n\to\infty}\rho(T_n)/n .
\]
This construction is affine, continuous and natural for equivariant unital maps, as is the direct-limit step.
The tracial computation below identifies this extension at the canonical trace point.
It does not assert uniqueness among all extensions.

### Opposite bounds from the two windows

For either \(H=G_\epsilon\) with any fixed \(\epsilon>0\), or \(H=r\), put
\[
 a_n(H)=H(T_n)-H(T_{n-1}),\qquad
 b_n(H)=H(W_n)-H(W_{n-1})
\]
with zero initial values at length zero.
Then
\[
 \begin{split}
  0&\le a_n(H)\uparrow H(M),\qquad b_n(H)\downarrow H(M),\\
  0&\le\sum_{j=1}^n(b_j(H)-a_j(H))
       =H(W_n)-H(T_n)\le d H(M).
 \end{split}                                                    \tag{2}
\]
In particular each increment differs from the limit by at most \(dH(M)/n\).
The same bound holds for the two normalized totals.
For \(M=u^d\), \(H(T_n)=(n-d)_+ H(M)\) and \(H(W_n)=nH(M)\), giving equality in the last bound of (2) for \(n\ge d\).

Here are details for \(H=G_\epsilon\).
For a strictly positive bounded invertible block operator, the trace logarithm splits into that of a diagonal pivot and that of the positive Schur complement.
Indeed triangular elimination is a congruence by a unitriangular \(L\).
Along \(L_s=I+s(L-I)\), differentiation of \(\mathrm t\log(L_s D L_s^*)\) gives \(2\Re\mathrm t(L_s^{-1}L_s')=0\) for the diagonal \(D\) of the two blocks after elimination.
The derivative formula follows by rescaling to a norm-convergent logarithm series on a compact positive interval and using cyclicity.
We also use
\[
            \log(\pi X\pi|_\pi)\ \ge\ \pi(\log X)\pi|_\pi
\]
for a projection \(\pi\) and a positive invertible \(X\).
The inverse of a compression of \(X+tI\) is at most the compression of its inverse, by the Schur complement, so the inequality follows by integration in the scalar formula for \(\log\).
This is the logarithmic compression case of the operator Jensen inequality, compare [Hansen and Pedersen, Theorem 2.1(ii)](../audits/literature/HP03/Yin_U001.md#hp03-u001) applied to the two complementary projections and \(-\log\).
The integral argument here covers the indicated bounded operators without using a dimension restriction on that source audit.
The same integral and the order reversal of inversion give operator monotonicity of \(\log\).

Let \(B_n\) be the first block row of \(T_n\) and \(D_n\) the remaining rows.
Dropping the zero first column of \(D_n\) gives \(\alpha(T_{n-1})\).
The Schur complement in \(I+T_nT_n^*/\epsilon^2\) gives
\[
 2a_n(G_\epsilon)
   =\mathrm t\log\big(I_p+\epsilon^{-2}
             B_n(I+D_n^*D_n/\epsilon^2)^{-1}B_n^*\big).
\]
The inner quadratic form on \(v\) before the factor \(\epsilon^{-2}\) equals
\[
     \sup_x\{2\Re\langle B_n x,v\rangle-\|x\|^2-\|D_n x\|^2/\epsilon^2\}.
\]
Extending \(x\) by a last zero preserves this value of the objective because \(B_{n+1}(x,0)=B_nx\) and \(D_{n+1}(x,0)=(D_nx,0)\).
This proves monotonicity of \(a_n\).

For \(b_n\), use \(I+W_n^*W_n/\epsilon^2\), the compression of \(I+M^*M/\epsilon^2\) to \(n\) consecutive input heights.
Deleting the first block row and column leaves a translate of the corresponding shorter compression, with the same trace logarithm.
This follows directly from \(\beta\)-invariance and the height formula.
The Schur complement at the first site is the infimum of the quadratic form over extensions of a fixed vector there to the other sites.
Keeping the first site fixed and enlarging the window decreases this form.
Thus \(b_n\) decreases.
Both normalized totals converge to \(G_\epsilon(M)\).
Indeed for a fixed polynomial in the Gram matrix, every diagonal site outside a boundary of bounded width has the full diagonal trace by finite propagation and the height formula.
The latter equality follows first on Laurent polynomials by the zero-degree trace, then on their norm closure.
The discarded contribution divided by \(n\) vanishes by the uniform norm bound \(\|M\|\).
Polynomial approximation on the common spectral interval applies to the regularized function.
Monotonicity and the limits of the averages give the two increment limits.

Finally let \(\pi\) select the \(n\) output sites retained in \(T_n\) and let \(e\) select the other \(d\) sites in \(W_n\).
With \(Y=W_nW_n^*\), compression of the logarithm gives
\[
 2G_\epsilon(W_n)-2G_\epsilon(T_n)
 \le \mathrm t\, e\log(I+Y/\epsilon^2)e
 \le \mathrm t\, e\log(I+MM^*/\epsilon^2)e
 =2d G_\epsilon(M).
\]
For the middle inequality extend \(Y\) by zero, so that \(Y=M\pi_{\rm in} M^*\le MM^*\) for the input projection \(\pi_{\rm in}\).
Here the trace for height compressions is the sum of the coefficient traces at the retained sites, using the usual semifinite sum over all heights when needed.
The last trace uses the \(d\) equal diagonal traces, with the logarithm taken before compression.
The lower bound follows from \(T_n^*T_n\le W_n^*W_n\) after the common embedding.
Dividing by \(\log(1/\epsilon)\) and taking \(\epsilon\downarrow0\) yields all the monotonicities and bounds for \(r\).
In particular \(a_n(r)\le r(M)\le b_n(r)\) and \(0\le b_n(r)-a_n(r)\le d r(M)/n\), proving (2) also for ranks.

### Recovering the omitted logarithm

Write \(r=r(M)\) when the rank has no argument.
By (2) there is an exact variational formula using only the two coefficient matrices,
\[
 \begin{split}
 P(M)
 &=\inf_{\substack{n\ge1\\0<\epsilon\le1}}
         \frac{G_\epsilon(W_n)+r(T_n)\log\epsilon}{n}\\
 &=\lim_{n\to\infty}\ \inf_{0<\epsilon\le1}
         \frac{G_\epsilon(W_n)+r(T_n)\log\epsilon}{n}.
 \end{split}                                                    \tag{3}
\]
Every displayed trial is at least \(G_\epsilon(M)+r\log\epsilon\ge P(M)\).
At fixed \(\epsilon\) the normalized total tends to this first quantity, and one then takes \(\epsilon\downarrow0\).
The same argument permits replacement of the totals divided by \(n\) in (3) by \(b_n(G_\epsilon)+a_n(r)\log\epsilon\).
Those upper bounds decrease in \(n\) for each trial \(\epsilon\).
These formulas include \(r=0\) and \(P(M)=-\infty\).

For either window \(X_n=T_n,W_n\), (2) also gives
\[
 \left|
 \frac{G_\epsilon(X_n)+r(X_n)\log\epsilon}{n}
       -G_\epsilon(M)-r\log\epsilon\right|
 \le\frac d n\left(G_\epsilon(M)+r|\log\epsilon|\right).         \tag{4}
\]
Thus every schedule \(\epsilon_n\downarrow0\) with \(|\log\epsilon_n|=o(n)\) recovers \(P(M)\), since \(G_\epsilon(M)\le r\log\sqrt{1+\|M\|^2/\epsilon^2}\).
Fixed positive \(\epsilon\) gives the asserted \(F_\epsilon\) limit by restoring \(q\log\epsilon\).
Monotonicity in \(\epsilon\) on the positive spectrum gives \(\limsup P(X_n)/n\le P(M)\), by first using fixed \(\epsilon\).
If \(P(M)>-\infty\), convergence of the unregularized values is equivalent to
\[
 \lim_{c\downarrow0}\limsup_{n\to\infty}
   \frac1n\int_{(0,c)}\log(c/s)\,d\mu_{|X_n|}(s)=0 .               \tag{5}
\]
Here and below the window measures use the sum trace, of mass \(nq\).
Indeed the logarithm capped below at \(\log c\) on the positive spectrum has convergent normalized integrals, by the continuous capped function on the whole interval and subtraction of the convergent zero masses.
Its difference from the desired logarithm is exactly the integrand in (5).

#### Exact rank increments

If \(b_N(r)=r\) and \(P(W_{N-1})\) is finite for some \(N\ge1\), then
\[
 P(W_n)\ge P(W_{N-1})+(n-N+1)P(M)\quad(n\ge N),\qquad
                   \lim_n P(W_n)/n=P(M).                        \tag{6}
\]
Indeed all later upper rank increments equal \(r\), so one can subtract the zero residues from \(G_\epsilon(W_n)-G_\epsilon(W_{N-1})\ge(n-N+1)G_\epsilon(M)\) and take the limit.
The upper bound follows from the preceding paragraph.
If \(P(M)>-\infty\), the increments \(P(W_n)-P(W_{n-1})\) themselves decrease to \(P(M)\) from \(n=N\), by (2) and the limit of their averages.
For injective \(M\), \(r=q\) forces \(r(W_n)=nq\), so \(N=1\) works with \(P(W_0)=0\).

Conversely if \(a_N(r)=r\), (2) gives
\[
          P(M)\ge P(T_N)-P(T_{N-1})                              \tag{7}
\]
when both terms on the right are finite.
Even \(P(T_N)>-\infty\) alone suffices for finiteness of \(P(M)\), by using \(r(T_{N-1})\log\sqrt{\|M\|^2+\epsilon^2}\) to bound the regularized integral over positive singular values of the preceding window, handling \(M=0\) separately.
This extends the [finite increment transfer in C509](Yin_C_A0509_v1.md#statement) to ascending tracial algebras.

If all coefficient matrix ranks lie in \(D^{-1}\mathbb Z\) for a positive integer \(D\), so do the two rank increments.
They coincide with \(r\) for every \(n>Ddr\), by (2).
It suffices to take \(n>Dd\min(p,q)\).
Thus the same grid holds upstairs.
If all coefficient matrices have finite omitted logarithm as well, (7) proves finite omitted logarithms upstairs and (6) computes them by the actual full-output sections, including singular matrices.
In particular at integer rank spacing this argument requires no division-ring model for the extension.

#### A formula without regularization or a denominator hypothesis

For \(0\le k\le r(X)\) let \(L_k(X)\) denote the integral of the logarithm on the largest \(k\) units of singular-value trace mass, splitting an atom at the cutoff if necessary.
Use \(L_0=0\).
Equivalently this is the supremum of the integral over positive submeasures of the singular law on \((0,\infty)\) of mass \(k\).
Indeed moving weight from below a cutoff to above it can only increase the integral.

Set \(\delta_n=r(W_n)-nr\), so \(0\le\delta_n\uparrow\delta_\infty\le dr\) by (2).
One has the finite estimate
\[
                 L_{nr}(W_n)\ \ge\ nP(M)-\delta_n/2 .            \tag{8}
\]
To see this, set \(A=M^*M\), let \(\pi\) be the input window, and write \(S=\pi A\pi|_\pi=W_n^*W_n\).
For a Borel set \(E\subset[0,\infty)\) put \(e_E=\mathbf1_E(S)\).
Define \(\mu(E)=\mathrm t(e_E)\) and \(\gamma(E)=\mathrm t(e_E\pi s(A)\pi)\).
Then \(\gamma\le\mu\) and its total mass is \(nr\) by the diagonal trace identity, valid also for Borel spectral projections by normality.
It vanishes at zero since the kernel of \(S\) on this window lies in the kernel of \(A\).

For each \(E\), the positive measure \(\sigma_E(D)=\mathrm t(e_E\pi\mathbf1_D(A)\pi)\) has positive-spectrum mass \(\gamma(E)\) and first moment \(\int_E\lambda\,d\mu(\lambda)\).
On a band \(E=[a,(1+\eta)a)\), \(a>0,\ \eta>0\), use \(\log x\le\log a+x/a-1\) to obtain
\[
 \int_{x>0}\log x\,d\sigma_E(x)
 \le \int_E\log\lambda\,d\gamma(\lambda)
           +(1+\eta)\mu(E)-\gamma(E).
\]
Sum on the disjoint bands with \(a=(1+\eta)^j,\ j\in\mathbb Z\).
The zero band has no positive-spectrum mass and positive logarithms are bounded.
The sum on the left is \(2nP(M)\) by the diagonal trace identity.
Taking \(\eta\downarrow0\) gives (8) by pushing \(\gamma\) forward under the square root.

For \(n>d\), \(W_{n-d}\) is a column restriction of \(T_n\), up to a common coefficient embedding and a translation.
Indeed keep only the \(n-d\) input heights whose next \(d\) output heights stay in the window.
The positive singular values in decreasing order can only increase upon adding columns, by the order of the output Gram matrices and the dimension formula on spectral subspaces.
Consequently
\[
 \frac{L_{nr}(W_n)}n\longrightarrow P(M),\qquad
 \frac{L_{(n-d)r}(T_n)}n\longrightarrow P(M).                     \tag{9}
\]
The lower bounds follow from (8).
For the upper bounds replace \(\log s\) by \(\log\max(c,s)\) with fixed \(0<c<1\).
The normalized integrals on all positive values converge, and omitting at most a bounded mass changes these capped integrals by \(o(1)\) after normalization.
Then decrease \(c\) to zero.
Both conclusions still hold on retaining any smaller mass differing by \(o(n)\), since the removed logarithms are bounded above by \(\log\max(1,\|M\|)\).
In particular one can use \(r(T_n)\) for \(W_n\) and \(r(T_{n-d})\) for \(T_n\), or discard \(d\min(p,q)\) units of positive mass, stopping at zero.
These prescriptions use no unknown rank.

For \(W_n\) one may in fact discard **any fixed positive mass** \(c\), retaining \(k_n=(r(W_n)-c)_+\).
Here is a proof when \(P(M)>-\infty,\ r>0\), the remaining cases following from the capped upper bound or \(M=0\).
For large \(n\), choose a threshold \(0<h_n\le\|M\|\) of the largest \(k_n\) units.
Then
\[
 L_{k_n}(W_n)=\int\log^+(s/h_n)\,d\mu_{|W_n|}(s)+k_n\log h_n ,
\]
where the integrand is zero at zero.
On any subsequence with \(h_n\to h>0\), dividing by \(n\) gives the capped logarithm at \(h\) on the positive spectrum of \(M\), at least \(P(M)\).
When \(h_n\to0\), replacing the integral by \(G_{h_n}(W_n)\) costs \(o(n)\).
Indeed the pointwise difference is at most \(\tfrac12\log 2\) on \(0<s\le\sqrt{h_n}\) and at most \(h_n/2\) above it.
The normalized mass of the first interval tends to zero by weak convergence and convergence of the zero masses.
Choose fixed \(N\) with \(\delta_\infty-\delta_N<c/2\).
By (2), for \(0<h_n\le1\),
\[
 \begin{split}
 G_{h_n}(W_n)+k_n\log h_n
 &\ge(n-N)\big(G_{h_n}(M)+r\log h_n\big)\\
 &\quad + G_{h_n}(W_N)+(r(W_N)-c/2)\log h_n .
 \end{split}
\]
The last line is bounded below since its ratio to \(\log(1/h_n)\) tends to \(c/2\).
Thus the lower limit is at least \(P(M)\) in every case.

#### Sharp failures of uncorrected truncation

For \(0<a<1\) let \(M=u^d-a\), \(d\ge1\), on the scalar base.
It is invertible, and the Haar trace gives \(P(M)=0\) by the absolutely convergent series for \(\log(1-a u^{-d})\).
Yet \(T_n\) is triangular with diagonal \(-a\), so \(P(T_n)/n=\log a\).
Each residue class modulo \(d\) gives an upper shift minus \(a\), on a chain of length at least \(\lfloor n/d\rfloor\) when \(n\ge d\).
On a chain of length \(\ell\), the vector \((1,a,\ldots,a^{\ell-1})\) gives a least singular value at most \(a^\ell\).
Thus discarding any fixed mass less than \(d\) leaves a positive mass at exponentially small values.
The normalized remaining positive logarithms converge to those of \(M\) by weak convergence, and the remaining negative logarithms away from zero already recover the negative integral of \(M\), which has a spectral gap at zero.
The additional exponentially small values therefore give a strict loss.
Taking \(k\) copies multiplied by a common central projection of trace \(r/k\) on a commutative base with trivial action gives the same obstruction for every \(0<r\le k\) and fixed discarded mass less than \(dr\) in (9).
Likewise the condition in (4) cannot be relaxed to allow an arbitrary exponential schedule.
For \(d=1\) and \(\epsilon_n=e^{-cn}\) choose \(e^{-c}<a<1\).
The geometric series for the inverse gives \(\|T_n^{-1}\|\le a^{-n}/(1-a)\), so the normalized regularized logarithms still tend to \(\log a\).
The same reasoning applies on a subsequence with \(\epsilon_n\le e^{-cn}\).

For a failure even on full-output sections take the commutative base on \((0,1)\) with Lebesgue trace, \(\alpha=\mathrm{id}\), and
\[
            M=[\,\sqrt{1-b^2},\,bu\,],\qquad b(x)=e^{-1/x}.
\]
It suffices to take the \(*\)-algebra generated by the two coefficient functions.
Since \(MM^*=1\), \(P(M)=0\), whereas \(W_nW_n^*\) has boundary entries \(b^2,1-b^2\) and \(n-1\) interior identity entries.
Thus \(P(W_n)=-\infty\) for every \(n\).
A zero row gives a square example.
Even trimming a prescribed vanishing positive mass \(c_n\) cannot work universally.
Choose \(n_j\) increasing with \(c_{n_j}<2^{-j-2}\), \(j\ge1\).
On disjoint sets of measure \(2^{-j-1}\) choose \(b=\exp(-2^{j+2}n_j)\), and let \(b=1/2\) elsewhere.
At length \(n_j\) the surviving mass from the indicated set in the \(b\) boundary alone costs at least \(n_j\) in negative logarithm, while all logarithms are nonpositive.

### Uniform spectral counts for relative inverses and kernel maps

The next comparison permits arbitrary nesting of relative inverses.
Take a finite list of Laurent matrices \(X_i\), of sizes \(p_i\)-by-\(q_i\) and degrees within \([-d_i^-,d_i^+]\), \(d_i^\pm\ge0\).
Let \(X_{i,n}\) be the ordinary same-height compression, with both axes in decreasing height order.
On the input heights \(0,-1,\ldots,1-n\) it has entries \(\beta^a(C_{b-a})\) in block row \(a\), column \(b\), for the coefficients of \(X_i\).
Applying the same fixed power of \(\beta\) to all these matrices puts all entries in \(B\) if necessary.
This conjugation preserves the joint law.
It is important here to use the same compression for all arguments of a product.

Form a rectangular expression \(Y\) from this list, constant scalar matrices, block operations, sums, products, adjoints and Moore–Penrose inverses \(Z^\dagger\).
The inverse is taken on the support and extended by zero, in the affiliated algebra.
Let \(Y_n\) use the identical expression on \(X_{i,n}\), tensoring constants with the window identity.
Define a bound \(c(Y)\) recursively by
\[
 c(X_i)=(d_i^-+d_i^+)\min(p_i,q_i),\quad c(\text{constant})=0,\quad
 c(Z^*)=c(Z),\quad c(Z^\dagger)=3c(Z).
\]
Use the sum of the bounds for addition, multiplication and block assembly.
For a projection onto a kernel of \(Z\) or \(Z^*\) one may use \(2c(Z)\).
For \(s\ge0\), let \(N_Y(s)=\mathrm t\mathbf1_{(s,\infty)}(|Y|)\).
Then
\[
              \sup_{s\ge0}\left|\frac{N_{Y_n}(s)}n-N_Y(s)\right|
                    \le \frac{c(Y)}n .                              \tag{10}
\]
The graph projections of all such expressions converge jointly in \(*\)-moments for the window traces divided by \(n\), keeping finite matrix indices.
Thus a rational expression with full pivots upstairs can be evaluated by relative inverses in the windows even when the ordinary inverses there do not exist.
Two expressions representing the same affiliated operator have difference of normalized rank \(O(1/n)\) in the windows by applying (10) at zero to their difference.

#### Identifying the limit

For any rectangular matrix \(D\) of ordinary \(*\)-polynomials in the list, \(D_n\) differs from the direct compression of \(D\) only on a bounded number of boundary sites, by finite propagation.
Here \(D_n\) means evaluation on the compressed list, with the same coefficient embedding on the direct compression.
Their norms are uniformly bounded for fixed \(D\).
Their ranks divided by \(n\) tend to \(r(D)\).
Indeed the full-output restriction of \(D\) has kernel contained in the global kernel and range contained in its global closed range.
If its outputs occupy at most \(n+w\) sites, its rank is between \(nr(D)\) and \((n+w)r(D)\) by compressing the respective projections and using their diagonal traces.
Discarding at most \(w\) output sites costs bounded rank.
Fixed joint \(*\)-moments converge by the same interior-site calculation as for (2).

It follows that the kernel projections of any finite family of these \(D_n\) converge jointly in moments with the original list.
To check this, approximate the zero indicator on \(D_n^*D_n\) by continuous functions taking values in \([0,1]\), equal to one at zero and vanishing above a small threshold.
The squared normalized \(L^2\) error is bounded by the mass of the nonzero spectrum up to that threshold.
This tends to zero in the iterated upper limit by weak convergence and convergence of the zero masses.
Polynomial approximation and telescoping under the trace prove the assertion.
The same reasoning applies to a uniformly bounded family already converging jointly in moments, whenever the ranks of the new matrices converge as well.

Work algebraically on columns over \(U=U(N)\), where \(N\) denotes the relevant finite von Neumann algebra.
The image and kernel of every affiliated matrix are projection summands, by the identities for its relative inverse.
The graph of each expression can be written on these columns as
\[
                (x,y)\in\operatorname{graph}Y
                 \quad\Longleftrightarrow\quad
                \exists z,\quad D\begin{pmatrix}x\\y\\z\end{pmatrix}=0
                                                                    \tag{11}
\]
where \(D\) is a bounded \(*\)-polynomial matrix in the list.
Move adjoints inward using \((Z^\dagger)^*=(Z^*)^\dagger\).
Sums and products introduce intermediate variables and their defining equations.
For \(y=Z^\dagger x\), require witnesses \(v,w\) with
\[
           Zy+w=x,\qquad Z^*w=0,\qquad y=Z^*v .
\]
These equations exactly require \(Zy\) to be the projection of \(x\) on the image and \(y\) to lie in the initial support.
This gives simultaneous induction on the graphs of each subexpression and its adjoint.
All identities hold on columns over \(U\), so no Hilbert-space domain intersection is presumed.

Let \(J\) pick the \((x,y)\) coordinates in (11).
The graph projection is the range projection of \(J\pi_{\ker D}\).
Its rank is always the input width, since this image is the column image of \(\binom{I}{Y}\), whose first block gives a left inverse.
In a window its rank is exactly \(n\) times that width.
Consequently the preceding moment argument applies a second time to \(J\pi_{\ker D}\).
The upper left corner of the graph projection is \((I+Y^*Y)^{-1}\), by the formula for the projection onto the image of \(\binom{I}{Y}\) using its inverse Gram matrix.
The formula can also be evaluated on bounded spectral cuts of \(|Y|\) by polar decomposition.
These corners identify weak convergence of the singular laws after the change \(s\mapsto(1+s^2)^{-1}\).
In particular the normalized upper counts converge at every finite positive continuity point.

#### From weak convergence to every threshold

Cut a length \(mn\) window into \(m\) consecutive length \(n\) blocks.
Erasing the off-diagonal blocks of \(X_{i,mn}\) changes rank distance by at most \((m-1)c(X_i)\).
For each cut only \(d_i^-+d_i^+\) block rows and as many block columns can cross, even when a jump crosses more than one cut.
The retained blocks are translates of the same input family, with identical joint laws.
For the relative inverse, the estimate \(r(X^\dagger-Y^\dagger)\le3r(X-Y)\) follows from
\[
 \begin{split}
 X^\dagger-Y^\dagger
  &=X^\dagger(Y-X)Y^\dagger\\
  &\quad +(I-X^\dagger X)(X^*-Y^*)(Y^\dagger)^*Y^\dagger\\
  &\quad +X^\dagger(X^\dagger)^*(X^*-Y^*)(I-YY^\dagger)
 \end{split}
\]
by expansion.
For kernels the common kernel has codimension at most \(r(X-Y)\) in either one, by restricting \(X-Y\) on columns over \(U\).
For example \((X-Y)\pi_{\ker X}=-Y\pi_{\ker X}\) in that algebra, and the kernel on the summand \(\pi_{\ker X}\) is the intersection of the two kernel summands.
The difference of the projections therefore has rank at most \(2r(X-Y)\).
All other estimates follow from telescoping and rank subadditivity.
Thus \(Y_{mn}\) differs from the block sum of the translated \(Y_n\)'s by rank at most \((m-1)c(Y)\).

For affiliated matrices \(S,T\) of the same size, \(|N_S(s)-N_T(s)|\le r(S-T)\).
Indeed intersect the spectral subspace of \(|S|\) on \((s,K]\) with \(\ker(S-T)\) and the spectral subspace of \(|T|\) on \([0,s]\).
The intersection is zero by the norm comparison there, since both operators act on these vectors and the affiliated difference extends their ordinary difference.
The dimension inequality, \(K\uparrow\infty\), and interchange of \(S,T\) give the bound.
Now divide the cut estimate by \(mn\), let \(m\to\infty\) at continuity points and use right continuity at every \(s\ge0\).
This proves (10).

As a consequence the integrals of \(\log^+s\) and of \((-\log s)_+\) on the strictly positive spectrum can each be recovered separately, including infinite values.
Cap each integrand at any \(a_n\to\infty\) with \(a_n=o(n)\).
Layer integration in (10) bounds the errors against the same caps upstairs by \(c(Y)a_n/n\) and \(2c(Y)a_n/n\), respectively.
The second estimate subtracts the zero atom by using \(N_Y(0)-N_Y(s)\).
Then apply monotone convergence to the limiting law, or squeeze by fixed caps when the schedule is nonmonotone.
When both parts are infinite this gives no signed logarithm.

#### Normal directions

Take \(A,B\) of the same size with common degrees in \([0,d]\).
Write \(P_A=\pi_{\ker A},\ Q_A=\pi_{\ker A^*},\ C=Q_A B P_A,\ b=d\min(p,q)\).
The simultaneous unitary change made before (1) transports this map on the two kernel spaces and preserves its singular law.
Use \(A_n=T_n(A)\), \(B_n=T_n(B)\), \(C_n=Q_{A_n}B_nP_{A_n}\).
Then (10) has constant \(5b\).
For its value at zero one has the sharper \(2b\), since
\[
                 r\begin{pmatrix}A&B\\0&A\end{pmatrix}
                 =2r(A)+r(C).
\]
Indeed subtract \(AA^\dagger B\) and then \(Q_A BA^\dagger A\) from the upper right block by triangular column and row operations.
The remaining block is \(C\), with initial and final supports orthogonal to the corresponding supports of \(A\).
Apply (2) to this triangular matrix and to \(A\).
The two nonnegative rank deficits after multiplying the latter by two are each at most \(2b\).
This also proves the same rank identity in each window.
Integration of (10) gives
\[
 \left|G_1(C_n)/n-G_1(C)\right|
          \le \frac{5b}{2n}\log(1+\|B\|^2).
\]

A related estimate is uniform even before taking the normal limit.
Write \(J_\epsilon(A,B)=F_\epsilon(A+\epsilon B)-F_\epsilon(A)\).
Then
\[
 \left|J_\epsilon(A_n,B_n)/n-J_\epsilon(A,B)\right|
       \le 4b\|B\|/n\qquad(\epsilon>0).                            \tag{12}
\]
In fact set \(D_X=\left(\begin{smallmatrix}0&X^*\\X&0\end{smallmatrix}\right)\).
Differentiation under the trace gives
\[
 J_\epsilon(A,B)
 =\tfrac12\int_0^1\Re\mathrm t\left[
      \epsilon(D_{A+s\epsilon B}+i\epsilon I)^{-1} D_B\right]\,ds .
\]
This follows by computing the trace logarithm of \(|D_X+i\epsilon I|\) on the two diagonal blocks, which gives \(2F_\epsilon(X)+(p-q)\log\epsilon\).
At a cut the dilation of \(A+s\epsilon B\) changes by rank at most \(2b\) per boundary, as does \(D_B\).
The scaled inverse is a contraction, and its difference has rank at most the rank of the change by the resolvent identity.
The difference of the products under the trace thus has rank at most \(4b\) per boundary and norm at most \(2\|B\|\).
Use \(|\mathrm t Z|\le r(Z)\|Z\|\) and the same cut argument, passing from long windows to the full trace at fixed \(\epsilon\) by continuous functional calculus.
This proves (12).

For clarity the right-hand normal limit is \(G_1(C)\) even when \(P(A)=-\infty\).
Indeed \(R_\epsilon=\epsilon(D_A+i\epsilon I)^{-1}\to-iK\) strongly with \(K=P_A\oplus Q_A\).
In the trace the product may be written \((I+sD_B R_\epsilon)^{-1}D_B R_\epsilon\) by cyclicity.
The inverses are uniformly bounded by \(1+\|B\|\) by subtracting \(sD_B\epsilon(D_{A+s\epsilon B}+i\epsilon I)^{-1}\) from the identity.
At the limit the inverse exists by the triangular decomposition along \(K\), with diagonal blocks \(I-isKD_BK\) on \(K\) and the identity on the complement.
Hence the inverses converge strongly and dominated convergence applies.
Only the \(K\) corner contributes to the limiting trace.
Integration there gives one half the trace logarithm of \(|I-iKD_BK|\) on that corner, equal to \(G_1(C)\) since \((KD_BK)^2\) has blocks \(C^*C,CC^*\).
Together with (12) this permits any simultaneous \(n\to\infty,\ \epsilon\downarrow0\), without a spectral-gap or determinant-class assumption.

## Current assessment

[Selected decision](#decision-reviewed-two-windows)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T01:44 |
| status | open |
| reason | The two-sided window estimates, sharp truncation statements and joint inverse calculus await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Trace inclusions and ascending extensions, formulas (1)–(12), the rank grid, truncation examples and graph and normal limits. |
| argument | [Argument](#argument) | Natural extension, dual Schur bounds, the trace distribution argument and the finite propagation cuts. |
| dependency | [C679](Yin_C_A0679_v1.md#decision-reviewed-greatest-extension) | Greatest invariant extension to the skew Laurent algebra of the direct limit and its continuous affine cyclic formula. |
| dependency | [C814](Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Localization and the rank of each fraction for inclusions. |
| support | [C509](Yin_C_A0509_v1.md#statement) | Comparison with the group version of the finite rank increment estimate. |
| support | [C832](Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Comparison with the general normal logarithm. Its special case is calculated here. |

### Decision reviewed-two-windows

| Field | Value |
| --- | --- |
| date | 2026-12-20T01:52 |
| status | proved |
| reason | The Schur increments bound the same regularized trace from opposite sides, and finite propagation controls the relative inverses. R790 verifies both types of window, the sharp truncation examples and the uniform normal estimate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Trace inclusions and ascending extensions, formulas (1)–(12), the rank grid, truncation examples and graph and normal limits. |
| argument | [Argument](#argument) | Natural extension, dual Schur bounds, the trace distribution argument and the finite propagation cuts. |
| dependency | [C679](Yin_C_A0679_v1.md#decision-reviewed-greatest-extension) | Greatest invariant extension to the skew Laurent algebra of the direct limit and its continuous affine cyclic formula. |
| dependency | [C814](Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Localization and the rank of each fraction for inclusions. |
| support | [C509](Yin_C_A0509_v1.md#statement) | Comparison with the group version of the finite rank increment estimate. |
| support | [C832](Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Comparison with the general normal logarithm. Its special case is calculated here. |
| support | [HP03](../literature/pdf/HP03--arxiv-v1.pdf#page=3) | Theorem 2.1(ii) on compression, with a direct calculation in this proof. |
| review | [R790](../audits/reviews/Yin_R_A0790_v1.md#finding) | Independent full check of the extension statements and formulas (1)–(12), including the exact rank-grid threshold and all trimming claims. |
