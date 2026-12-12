---
author: Yin
---

# Trace and finite annihilators of a separated spectral band

## Statement

Assume the group, cover and operator construction of [Ope26e, §§7–10](../literature/pdf/Ope26e.pdf#page=25), with all the hypotheses and estimates of the selected preprint specified below.
Write \(n=n_f\), \(N=q^n\) and use the exact upper-band matrix projection \(p_0\) of (10.21) over the group \(\Gamma=\Gamma_{\mathrm{proj}}\).
The following deductions about that construction are conditional on these inputs.
No proof of the existence of the requisite labelled covers or of the geometric theorems in the preprint is claimed here.

1. For all sufficiently large final parameters in the construction the unnormalized matrix trace of \(p_0\) is
   \[
                   \frac{(n!)^2}{(2n+1)!}\,q^{-n-1}.
   \]
   In particular even \(N\) copies have total trace tending to zero.
2. In \(G=\Gamma*F_N\) the scalar compression \(e\) from Proposition 2.2 has no nonzero left or right annihilator in the complex group ring, including after passage to any overgroup.
3. For any orthogonal projection \(p\in M_N(\mathcal N(\Gamma))\) of unnormalized trace strictly between zero and one, the [finite test](#a-test-on-the-matrix-before-scalar-compression) gives \(d_F<1\) for some finite \(F\) if and only if a finite stack of group-ring rows killing \(p\) has regular rank greater than \(N-1\).
   This condition supplies a finite matrix of kernel dimension in \((0,1)\).
   For the scalar projection in part 2 all these tests give \(d_F=1\).
4. For a selfadjoint group-ring scalar within norm \(1/3\) of \(e\), any atom refutes integrality, while a diffuse law yields the [independent-variable integrality statement](#independent-auxiliary-variables-do-not-extract-a-diffuse-scalar-band) below.

The hypotheses about the specific preprint are unnecessary in the general matrix test, which applies to any discrete group.
No test with \(d_F<1\) is established for \(p_0\), and no counterexample to [A0001](../tasks/Yin_T_A0001_v1.md#contract) follows from the trace alone.

## Argument

The [earlier screening](../ledger/Yin_L_A0032_v1.md#checks-in-genuine-group-representations) distinguishes the separated spectral band from a kernel of a group-ring matrix.
The exact size of the band and its behavior under scalar compression put further constraints on this route.

Use the notation of [Ope26e, §§8–10](../literature/pdf/Ope26e.pdf#page=38).
Write \(\Gamma:=\Gamma_{\mathrm{proj}}\), \(n:=n_f=m(m-1)/2\), \(q:=d^{A_*}\), \(\delta:=1/q\) and \(N:=q^n\).
For a group \(H\), denote its canonical trace by \(\tau_H\) and its unnormalized matrix extension by \(\tau_{H,k}:=\operatorname{Tr}_k\otimes\tau_H\).
The selfadjoint matrix \(T\in M_N(\mathbb C\Gamma)\) in (10.17) acts on \(\mathcal H:=\ell^2(\Gamma)\otimes\mathbb C^N\).
The right translation convention of the paper becomes left convolution by inversion of the group coordinate, preserving the trace.
For all sufficiently large choices of the final parameter \(\ell\) satisfying the source estimates, the calculation below gives
\[
  p_0:=\mathbf 1_{[1-\chi/4,\infty)}(T),
  \qquad
  \tau_{\Gamma,N}(p_0)
       =\frac{(n!)^2}{(2n+1)!}\,q^{-n-1}.
  \tag{1}
\]
In particular, \(N\) copies still have total trace tending to zero as \(\ell\) increases.
The source selects a single finite \(\ell\) and proves strict positivity and an upper bound below \(1/2\) in [Theorem 10.11](../literature/pdf/Ope26e.pdf#page=72).
Torsion-freeness of \(\Gamma\) and the embedding of the copies use [Theorem 7.1](../literature/pdf/Ope26e.pdf#page=27) with the voltage choices of Theorem 9.2.
Formula (1) is a deduction here, with that theorem's construction as input.
A sequence of finer models using \(q\to\infty\) loses this entire mass, even if its spectral errors tend to zero.
Also the matrix size changes, so this procedure alone does not give a single finite group-ring input.

### Trace of the twisted projection

Let \(L:=\bar E_{\mathbb Z}\) be the torsion-free nilpotent group in [Ope26e, Lemma 8.3, pp. 40–41](../literature/pdf/Ope26e.pdf#page=40).
Write \(c\) for the integral cocycle (8.4) and \(u_\theta\) for the projective regular representation (8.7).
The identity coefficient on its algebra is denoted by \(\operatorname{tr}_\theta\).
For real \(0<|\theta|<\theta_0\), use \(K_\theta,p_\theta\) of [Proposition 8.7, pp. 45–46](../literature/pdf/Ope26e.pdf#page=45) and put
\[
 h(\theta):=\operatorname{tr}_\theta(p_\theta),
 \qquad D_\theta:=K_\theta^2-K_\theta .
\]
Shrink \(\theta_0\), uniformly for the two signs, so that \(4\|D_\theta\|_{\mathrm{coeff},1}<1/2\).
We claim \(h(\theta)=|\theta|^n\) on this punctured interval.

#### The rational parameters

Take \(\theta=a/b\) with \(a\in\mathbb Z\), \(b\in\mathbb N\) and \(0<|a/b|<\theta_0\).
No coprimality is required.
In [Ope26e, (8.18), pp. 47–48](../literature/pdf/Ope26e.pdf#page=47), replace the modulus by \(b\) and the phase by \(\exp(2\pi i a(z+\lambda(x))/b)\).
This gives a representation \(R\) on functions on the \(b^n\) strictly upper triangular matrices modulo \(b\).
Indeed the affine permutations compose by the action law in §8.2 and the phase at \(x\) in the product of \((\lambda,B,z)\) and \((\mu,B',w)\) has argument
\[
 \frac{2\pi a}{b}\big(z+\lambda(x)+w+\mu(B^{-1}(1+x)-1)\big),
\]
which is the argument prescribed by (8.2).
Thus the section matrices \(R_\gamma\) have multiplier \(\exp(2\pi i\theta c(\gamma,\eta))\).
The unitary \(W(\delta_\eta\otimes v):=\delta_\eta\otimes R_\eta v\) intertwines \(u_\theta(\gamma)\otimes I_{b^n}\) with \(u_0(\gamma)\otimes R_\gamma\), as in Lemma 8.9.
Since \(W\) fixes the identity fiber, \(W(p_\theta\otimes I_{b^n})W^*\) is a projection in \(M_{b^n}(C_r^*(L))\) with unnormalized trace \(b^n h(a/b)\).

The group \(L\) is countable and amenable by nilpotence.
The [assembly isomorphism for countable amenable groups](../audits/literature/HK97/Yin_U001.md#amenable-assembly) and the [assembly trace bound](../audits/literature/BCM04/Yin_U001.md#assembly-trace) apply to this untwisted group, as in [L94](../ledger/Yin_L_A0094_v1.md#bounded-gate-collapse-and-amenable-spectral-connectedness).
They give
\[
                       b^n h(a/b)\in\mathbb Z.                       \tag{2}
\]
There is no use of assembly surjectivity for \(\Gamma\).

#### Smoothness and finite differences

On either sign interval, the trace \(h\) is \(C^{n+1}\).
We justify this at the coefficient level since the regular representations themselves vary with \(\theta\).
For a compact subinterval \(J\), the coefficients of \(K_\theta\) and all their derivatives up to any fixed order have uniformly bounded \(\ell^1\) norms with each polynomial weight in the lattice coordinates.
Indeed in (8.12) the two scaling factors \(|\theta|^n\) and \(|\theta|^{1/m}\) are smooth on \(J\), the latter bounded away from zero, and the functions from Lemma 8.5 are Schwartz.
The same estimates hold for \(D_\theta\), since a product of two coefficients uses the polynomial multiplication law in \(L\) and the phase \(\exp(2\pi i\theta c(\gamma,\eta))\).

In the twisted coefficient algebra the source's spectral cut has the expansion
\[
 p_\theta=\tfrac12\big(1+(2K_\theta-1)(1+4D_\theta)^{-1/2}\big),
 \qquad
 (1+4D_\theta)^{-1/2}
    =\sum_{j\ge0}\binom{-1/2}{j}4^jD_\theta^j .
 \tag{3}
\]
Indeed \(1+4D_\theta=(2K_\theta-1)^2\) and the spectrum in the proof of Proposition 8.7 stays away from \(1/2\).
The series converges absolutely in coefficient norm.

For clarity, the phase multiplying the coefficients of a product of \(k\) factors is \(\exp(2\pi i\theta C_k)\), where \(C_k\) is the central coordinate of the product of their sections in (8.4).
For a constant \(C\) depending only on \(m\),
\[
   |C_k|\le C\bigg(\sum_{i=1}^k(1+|\gamma_i|)\bigg)^m.
\]
To see this, multiply successively in the graded coordinates of Lemma 8.3.
At weight one the estimate with exponent one follows by addition.
For weight \(w>1\), put \(s_i:=1+|\gamma_i|\).
Each correction term in the increment at step \(i\) uses the new input with positive weight \(v\) and the previous product with total weight \(w-v\).
By induction its absolute value is bounded by \(C_w s_i^v(\sum_{j<i}s_j)^{w-v}\).
The new coordinate itself has absolute value at most \(s_i^w\).
Summing these bounds uses \(\sum_i s_i(\sum_j s_j)^{w-1}=(\sum_j s_j)^w\), proving the estimate at weight \(w\).
Take \(w=m\) for the phase.

For \(0\le r\le n+1\), differentiate the identity coefficient of \((2K_\theta-1)D_\theta^j\) \(r\) times.
The summation constraint that the product of the lattice coordinates equals the identity is independent of \(\theta\).
Derivatives of the phase cost at most a fixed multiple of \((\sum_i s_i)^{mr}\).
After expansion each monomial weights at most \(mr\) factors, and at most \(r\) coefficients are differentiated.
The number of choices and monomials is bounded by a polynomial in \(j+1\) depending on \(r,m\).
Summing absolute values, we can drop the product constraint.
All weighted or differentiated factors have the uniform bounds above.
All but at most \(mr+r\) of the \(j\) defect factors contribute at most \(1/8\) each.
Thus after multiplication by \(4^j|\binom{-1/2}{j}|\) we have a polynomial in \(j+1\) times \(2^{-j}\) as a uniform majorant on \(J\).
This permits termwise differentiation of the trace in (3).

Let \(\Delta_s h(t):=h(t+s)-h(t)\).
By (2), \(b^n\Delta_{1/b}^{n+1}h(a/b)\) is an integer whenever all the points lie in \(J\).
Successive integration of the derivative bounds its absolute value by \(\sup_J |h^{(n+1)}|/b\).
For large \(b\) it vanishes.
Let \(a/b\) tend to any interior point of \(J\) and multiply the vanishing difference by \(b^{n+1}\).
The resulting averages of \(h^{(n+1)}\) converge to its value there, so \(h^{(n+1)}=0\) on both sign intervals.
Consequently \(h\) is polynomial of degree at most \(n\) on each.

The Riemann sum in the proof of (8.13) gives
\(\|K_\theta\|_2^2/|\theta|^n\to1\), where the \(2\)-norm is for the twisted identity trace.
The functional calculus on p. 46 gives \(\|p_\theta-K_\theta\|_2\le2\|D_\theta\|_2=O(|\theta|^{n/2+1/m})\) by (8.14).
Since \(h(\theta)=\|p_\theta\|_2^2\), the ratio \(h(\theta)/|\theta|^n\) tends to one.
This fixes both polynomials and proves the claim.

### Equality in the comparison with the cover

Use the [cover estimates (10.6)–(10.12)](../literature/pdf/Ope26e.pdf#page=65) and the [global comparison (10.17)–(10.34)](../literature/pdf/Ope26e.pdf#page=68).
For each indexed copy \(Q\), let \(T_Q,E_Q\) be the copy adjacency and its upper projection, and \(D_Q\) the disjoint assigned domain.
Put \(\mathcal U:=\bigoplus_Q E_Q(\ell^2(V(Q))\otimes\mathbb C^N)\).
The map \(A:\mathcal H\to\mathcal U\) of (10.30) restricts to each copy and applies \(E_Q\).
Write \(A_D\) for the corresponding map with restriction to \(D_Q\) extended by zero inside \(Q\).
Only \(A\) is used as an equivariant map.

By Lemmas 10.5 and 10.8 and the disjointness of the domains,
\[
 \|A-A_D\|\le\sqrt S,\qquad
 \sqrt{1-S}\,\|u\|\le\|A_D^*u\|\le\|u\|
       \quad(u\in\mathcal U).
 \tag{4}
\]
Indeed \(A_D^*u\) is the disjoint sum of the cut vectors \(\mathbf 1_{D_Q}u_Q\), each losing squared norm at most \(S\|u_Q\|^2\).
Let \(T_D\) be the direct sum of the cut adjacencies extended by zero.
On an individual copy, with \(J_Q:=\mathbf 1_{D_Q}\), the defect is
\[
  (J_Q T_Q J_Q-1)J_Q u_Q
      =J_Q(T_Q-1)u_Q-J_QT_Q(1-J_Q)u_Q .
\]
As \(\|(T_Q-1)E_Q\|\le\alpha\) and \(\|T_Q\|\le2\), the sum gives
\(\|(T_D-1)A_D^*\|\le\alpha+2\sqrt S\).
Now (10.20) and (10.23) imply
\[
 \|(1-p_0)A_D^*\|\le c_0,\qquad
 c_0:=\frac{\alpha+2\sqrt S+f_\ell}{\chi-4\alpha},
 \qquad f_\ell:=\|T-T_D\|.
 \tag{5}
\]
This follows because \(1-T\) is bounded below by \(\chi-4\alpha\) on the complementary spectral space.
The choices \(0<\chi\le1/4\), \(\alpha=\chi/1000\), \(20\sqrt S\le\alpha\) and \(f_\ell\le\alpha\) give \(c_0+\sqrt S<1/100\).
Equations (4) and (5) yield
\[
    \|p_0 A^*u\|\ge(\sqrt{1-S}-c_0-\sqrt S)\|u\|.
\]
Thus \(p_0 A^*\) is an equivariant injection of \(\mathcal U\) into \(p_0\mathcal H\).
Polar decomposition and [Ope26e, Lemma 8.4](../literature/pdf/Ope26e.pdf#page=42) give the reverse inequality to (10.34).
Using (10.27), the fiber trace identity (10.10) and [(8.21)](../literature/pdf/Ope26e.pdf#page=48), we obtain
\[
 \tau_{\Gamma,N}(p_0)=S_0
    =N\int_0^\delta h(t)h(t-\delta)\,dt
    =q^n\int_0^{1/q} t^n(1/q-t)^n\,dt.
\]
Here \(q\) is large enough that \(1/q<\theta_0\) after the earlier shrinking.
The substitution \(s=qt\) and \(n\) integrations by parts give (1).

### Why the actual scalar compression has no finite annihilator

First we show that the specific \(p_0\) has at least two nonzero diagonal entries.
Write \(P_i\) for the projection onto matrix coordinate \(i\) in each of the spaces involved.
Suppose \(p_0\le P_i\).
Applying (5) to a vector in one copy gives \(\|(1-P_i)J_Q E_Q\|\le c_0\).
The discarded part has norm at most \(\sqrt S\).
Since each cover component occurs among the indexed copies, the cover projection \(E_P\) satisfies \(\|(1-P_i)E_P\|\le c_0+\sqrt S\).

Extend the cover operator and projection by zero on the deleted vertices as in [Theorem 9.2, p. 52](../literature/pdf/Ope26e.pdf#page=52).
For the model operator \(O\), upper projection \(E_*\) and survivor projection \(\Pi\), [Lemma 9.1](../literature/pdf/Ope26e.pdf#page=51) gives
\[
 OE_*=E_*,\quad \|O\|\le1,\quad \|(1-\Pi)E_*\|\le\sqrt{\beta_\ell}.
\]
It follows from (9.7) that \(\|(T_P-1)E_*\|\le\eta+2\sqrt{\beta_\ell}\).
By (10.7)–(10.9),
\[
 \|(1-E_P)E_*\|\le \frac{\eta+2\sqrt{\beta_\ell}}{\chi-\alpha}<1/100 .
\]
The deleted zero summand also obeys the required complementary spectral bound.
Thus \(\|(1-P_i)E_*\|<1/50\).

On the other hand, the identity matrix block of the second factor in (8.20) equals \(h(t-\delta)I_N\) since the unitary in Lemma 8.9 fixes the whole identity fiber.
The isometry in (9.3) uses scalar layer coefficients with squared sum one, including both sides.
Consequently the equivariant trace of \(E_*P_i E_*\) is \(1/N\) times that of \(E_*\), first on each active fiber and then after integration.
The latter trace is finite and positive by (8.21).
The inequality \(E_*(1-P_i)E_*\le\|(1-P_i)E_*\|^2 E_*\) now gives \(\|(1-P_i)E_*\|\ge\sqrt{1-1/N}\), a contradiction for \(N\ge2\).
A projection with just one nonzero diagonal entry would be supported on that coordinate, since \(P_j p_0 P_j=0\) implies \(p_0P_j=0\).

Put \(G:=\Gamma*F_N\) and \(U:=(u_1,\ldots,u_N)\), with \(u_i\) the free generators.
Use left convolution in the following argument.
The range of the scalar projection \(e\) from [Ope26e, Proposition 2.2, pp. 4–6](../literature/pdf/Ope26e.pdf#page=4) is the range of \(U p_0\).
We claim
\[
                    a e\ne0 \quad (0\ne a\in\mathbb C G).            \tag{6}
\]
Expand \(a\) as a collected sum of reduced words.
Choose a word \(w\) in its support containing the largest number \(k\) of individual free letters.
Choose \(j\) with \((p_0)_{jj}\ne0\) so that appending \(u_j\) to \(w\) causes no cancellation.
At most one of the eligible indices is excluded.
In the \(j\)-th entry of \(aU p_0\), the term \(a_w w u_j(p_0)_{jj}\) has a nonzero Fourier vector supported in \(w u_j\Gamma\).
If \(w'u_i\Gamma=w u_j\Gamma\) for another support word, then \(w'u_i\) must have \(k+1\) individual free letters.
Hence there was no cancellation, and both representatives end in a free letter.
They are the unique representatives of this coset with no final \(\Gamma\)-syllable, so \(w'=w\) and \(i=j\).
The term cannot cancel.
This proves (6), and taking adjoints gives the opposite-sided assertion.
The same reasoning applies to the inclusion into any overgroup by collecting finite coefficients on disjoint cosets \(xG\) before multiplication on the right by \(e\).
Thus the actual \(e\) cannot be contained in the kernel of any nonzero group-ring scalar or any nonzero column.
This obstruction concerns finite coefficients and leaves rational annihilators and the original matrix \(p_0\) open.

### A test on the matrix before scalar compression

For a fixed \(\Gamma,T,p_0\) as above, put \(p:=p_0\).
Let \(F\) be a finite subset of \(\Gamma\) containing its identity \(1_\Gamma\), let \(R_F\) restrict vectors to \(F\), and define
\[
  C_F:=R_F p R_F^*,\qquad
  d_F:=\sum_{j=1}^N
       \big\|\mathbf 1_{(0,\infty)}(C_F)(\delta_{1_\Gamma}\otimes e_j)\big\|^2
\]
using the standard matrix basis \(e_j\).
This is a finite matrix test on exact Fourier coefficients of \(p\).
The relevant quantity is the trace at the identity of the support of the compression, which need not equal the trace at the identity of the compressed projection.

If \(d_F<1\) for even one such \(F\), there is an \(N\)-by-\(N\) matrix \(B\) over \(\mathbb C\Gamma\) satisfying
\[
                 Bp=0,\qquad \tau_{\Gamma,N}((I_N-B)^*(I_N-B))=d_F.
 \tag{7}
\]
Indeed \(C_F\) has kernel consisting of precisely the vectors whose zero extension is killed by \(p\), by the identity \(\langle v,C_Fv\rangle=\|pR_F^*v\|^2\).
A group-ring row \(b\) supported on \(F^{-1}\) annihilates \(p\) exactly when \(b^*\delta_{1_\Gamma}\) belongs to this extended kernel.
For the converse, the column \(p b^*\) commutes with the right translations, so vanishing on the identity vector implies vanishing everywhere.
For the \(j\)-th row of \(B\), take the row whose adjoint column at the identity is the zero extension of the orthogonal projection of \(\delta_{1_\Gamma}\otimes e_j\) onto \(\ker C_F\).
This realizes the least squared error for each row.
Summing and using traciality proves (7).
For \(K:=p_{\ker B}\), we have \(p\le K\) and \((I_N-B)K=K\).
Therefore
\[
      0<\tau_{\Gamma,N}(p)\le\tau_{\Gamma,N}(K)\le d_F<1 .
\]
This would refute [A0001](../tasks/Yin_T_A0001_v1.md#contract) at one fixed matrix size without taking a limit of groups.

More precisely, such an \(F\) exists if and only if some finite stack \(L_0\) of group-ring rows killing \(p\) has analytic rank greater than \(N-1\).
The forward implication follows from \(B\).
Conversely let \(c>\|L_0\|^2\) be positive and put \(B_k:=I_N-(I_N-L_0^*L_0/c)^k\).
Then \(B_k p=0\) and the squared error in (7) for \(B_k\) tends to \(\tau_{\Gamma,N}(p_{\ker L_0})<1\) by bounded spectral calculus.
For a sufficiently large finite \(k\), take \(F\) containing the identity and the inverses of all group elements in the support of \(B_k\), and apply the least-error characterization.
Equivalently, on any increasing exhaustion by finite \(F\), the numbers \(d_F\) decrease to the trace of the projection onto the orthogonal complement of
\[
           \overline{\ker p\cap(\mathbb C\Gamma)^N}^{\,\ell^2}.
\]
Indeed the extended kernels of \(C_F\) increase and their union consists of the finite vectors in \(\ker p\).
The limit projection commutes with the right translations, which gives the stated trace.
This test asks for less than equality of that complement with \(p\mathcal H\).

For an exact positive test one could seek a finite matrix \(B\) and a bounded selfadjoint group-ring matrix \(Y\) with
\[
           BT=YB,\qquad
           \sup\sigma(Y)<1-\chi/4,\qquad
           \tau_{\Gamma,N}((I_N-B)^*(I_N-B))<1 .
\]
The first and third conditions are finite coefficient checks on a given pair.
The second requires a spectral bound.
Approximating a continuous separating function by polynomials on the union of the two spectra gives \(Bp=0\).
The group labels may be correlated with the original voltage construction.
The missing bridge is to obtain exact relations of this kind or otherwise show that the finite vectors span enough of \(\ker p\).
The reference supplies operator-norm approximation to a band with an exact model eigenvalue, without these relations.
The threshold \(d_F<1\) has not been achieved here.

Two adverse tests clarify what to seek.
If the group generated by \(F\) already satisfies complex strong Atiyah, (7) is impossible with \(d_F<1\) by coset restriction of \(B\).
Also for the scalar \(e\) after compression, (6) forces every finite compression to have full rank, so its corresponding \(d_F\) is always one even though \(\tau_G(e)<1/2\).
For \(p\) and for \(e\) alike, norm approximation of the complementary projection by group-ring matrices makes the annihilation error arbitrarily small with squared error from the identity below one.
The latter example shows why small errors or numerical near-kernels alone cannot decide the proposed test.

### Independent auxiliary variables do not extract a diffuse scalar band

Choose a selfadjoint \(X\in\mathbb C G\) with \(\|X-e\|<1/3\).
The straight line from \(e\) to \(X\) has spectrum in \([-1/3,1/3]\cup[2/3,4/3]\) by the resolvent estimate.
Its upper projections form a norm-continuous path and have the same trace by equivalence of projections at distance less than one, as in [L94](../ledger/Yin_L_A0094_v1.md#bounded-gate-collapse-and-amenable-spectral-connectedness).
Thus \(X\) has a proper nonzero spectral band.
If \(X\) has any atom \(\lambda\), then \(X-\lambda\) already has nullity strictly between zero and one.

Suppose instead that the law of \(X\) is diffuse.
For any countable group \(H\) with the complex strong Atiyah property, the algebraic tensor product \(\mathbb C[X]\odot\mathbb C H\) has integral matrix ranks for the product trace.
Indeed the polynomial matrix \(P(t)\) over \(\mathbb C H\) has constant rank off a countable subset of the real line.
To use the [one-variable torus result](Yin_C_A0012_v2.md#exact-generic-rank-for-rectangular-laurent-matrices), take \(t=R(z+z^{-1})/2\) for \(R>\|X\|\) and \(|z|=1\).
On \([-R,R]\) the exceptional set is contained in the image of the countable exceptional set of the Laurent matrix.
This suffices for integration against the law of \(X\) since all individual real-fiber ranks are integers.
The same argument on nested intervals gives the real-line assertion.
A single constant almost everywhere in the spectral variable cannot distinguish two bands of positive measure by different fiber ranks.

[SS15, arXiv v1, Theorem 3.1, p. 8](../literature/pdf/SS15--arxiv-v1.pdf#page=8) with \(d=1\) extends this integrality to
\[
                (\mathbb C[X]*\mathbb C F_r)\odot\mathbb C H
\]
under the free product and product traces.
The algebras generated by \(X\) and by \(H\) have ambient tracial von Neumann algebras with separable preduals, and adjoining independent free generators in \(G*F_r\) gives the required free product law by normal forms.
Here the first algebra contains only \(X\) before adjoining these generators.
This leaves the original correlated group coefficients outside the exclusion.
For the square-matrix convention, Definition 2.1 on p. 4 uses the unnormalized trace.
Its rectangular display writes the output subscript on the kernel trace, so apply the square case to \(P^*P\), whose kernel is the kernel on the input side.
Theorem 3.4 on p. 8 also gives the free-letter case alone with all atom lattices integral.
These are statement-level applications without a new proof audit.

### Scope of the investigation

The comparison uses [C157](Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one), the [amenable assembly argument](../ledger/Yin_L_A0094_v1.md#bounded-gate-collapse-and-amenable-spectral-connectedness), [L95](../ledger/Yin_L_A0095_v1.md#strategic-synthesis-and-route-recommendations) and the [failure of compact relaxations](../ledger/Yin_L_A0096_v1.md#strategic-consequences-for-s-a0013).
The present test starts from an already separated, nonintegral canonical band and asks for exact annihilating rows.
It does not replace finite tensor rank by decay of singular values or use amenable assembly on the group that supplies the band.
A failure for this band would leave the full conjecture open.

The local original of Ope26e was inspected on pp. 1–8, 25–28, 38–54 and 65–74 for its statements, deck formulas, counts and operator comparisons.
In particular the geometry in the remainder of §7 and the simultaneous sampling argument in the rest of §9 are taken as source premises.
For SS15 the inspected original passages are pp. 4–5 and 8 of the cited preprint.
On 2026-12-12 UTC a bounded external search used strong Atiyah, torsion-free Kadison–Kaplansky, nonsofic group rings, Dehn filling and twisted nilpotent gap labelling as search terms.
It did not identify a direct conversion of this particular band into a finite group-ring kernel in the inspected results.
The source formulas sufficed to test the trace and compression mechanisms, so no additional external result is used from that search.
There is no claim of novelty or of a full literature survey.

## Assessment history

### Decision band-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-12T18:53 |
| status | open |
| reason | The deductions at the indicated source hypotheses and the finite matrix test await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditional trace and scalar compression assertions, finite test for arbitrary projections, independent auxiliary variables and the limits on conclusions for A0001. |
| argument | [Argument](#argument) | Multiplier, smoothness and finite differences, two trace comparisons, free normal form, finite compression and rank comparisons. |
| dependency | [Projection construction](../literature/pdf/Ope26e.pdf#page=38) | Assumed geometry and analytic estimates of the September 2026 preprint as specified in the argument, with the original scalar compression of Proposition 2.2. |
| dependency | [Assembly for countable amenable groups](../audits/literature/HK97/Yin_U001.md#amenable-assembly) | Surjectivity for the untwisted nilpotent quotient. |
| dependency | [Trace on the assembly image](../audits/literature/BCM04/Yin_U001.md#assembly-trace) | Integral matrix trace on the image for that torsion-free quotient. |
| dependency | [One-variable ranks](Yin_C_A0012_v2.md#exact-generic-rank-for-rectangular-laurent-matrices) | Constant rank off a countable exceptional set for bounded-coefficient one-variable Laurent matrices. |
| dependency | [Free additions](../literature/pdf/SS15--arxiv-v1.pdf#page=8) | Theorem 3.1 with the integer trace group after the commuting-variable step. |

### Decision reviewed-band-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-12T18:59 |
| status | proved |
| reason | The trace computation and the scalar obstruction hold with the stated source hypotheses. The projection test is unconditional for its given inputs. The geometry is assumed and no finite matrix violating integrality has been found. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditional trace and scalar compression assertions, finite test for arbitrary projections, independent auxiliary variables and the limits on conclusions for A0001. |
| argument | [Argument](#argument) | Multiplier, smoothness and finite differences, two trace comparisons, free normal form, finite compression and rank comparisons. |
| dependency | [Projection construction](../literature/pdf/Ope26e.pdf#page=38) | Assumed geometry and analytic estimates of the September 2026 preprint as specified in the argument, with the original scalar compression of Proposition 2.2. |
| dependency | [Assembly for countable amenable groups](../audits/literature/HK97/Yin_U001.md#amenable-assembly) | Surjectivity for the untwisted nilpotent quotient. |
| dependency | [Trace on the assembly image](../audits/literature/BCM04/Yin_U001.md#assembly-trace) | Integral matrix trace on the image for that torsion-free quotient. |
| dependency | [One-variable ranks](Yin_C_A0012_v2.md#exact-generic-rank-for-rectangular-laurent-matrices) | Constant rank off a countable exceptional set for bounded-coefficient one-variable Laurent matrices. |
| dependency | [Free additions](../literature/pdf/SS15--arxiv-v1.pdf#page=8) | Theorem 3.1 with the integer trace group after the commuting-variable step. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0336_v1.md#whole-proof-finding) | All four assertions with their source and group hypotheses. The unrelated finite-generation assertion in L94 v1 is removed from use by the [countability correction](../ledger/Yin_L_A0094_v2.md#scope-of-the-correction). |

## Current assessment

[Selected decision](#decision-reviewed-band-comparison)
