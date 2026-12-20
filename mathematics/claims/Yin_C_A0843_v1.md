---
author: Yin
---

# One rank-one projection tested against every finite list of dyadic group words

A delegated researcher for Yin developed this classification on 20 December 2026 UTC for [A0009](../tasks/Yin_T_A0009_v1.md#contract) and [S52](../strategies/Yin_S_A0052.md#route).
It tests a boundary of the finite-rank gauge calculus.
The allowed coefficients may be changed by any tuple preserving the output.
There is no requirement that the change arise from a chosen regularization or from the relator.

## Statement

Let \(G=\mathrm{BS}(1,2)=\langle b,t\mid tbt^{-1}=b^2\rangle\), \(H=\ell^2(G)\), \(\rho_g\delta_h=\delta_{hg}\).
Use the Schatten classes \(\mathcal I_p=\mathcal S_p(H)\) for \(0<p<\infty\), with the usual norm or quasi-norm on singular values, and \(\mathcal I_\infty=\mathcal B(H)\).
There is a **single** rank-one orthogonal projection \(R_0\) such that for every finite list of group elements \(g_j\) and exponents \(0<p_j\le\infty\),
\[
 R_0\in\sum_j[\rho_{g_j},\mathcal I_{p_j}]
 \quad\Longleftrightarrow\quad
 \langle g_j:p_j>1\rangle\ \text{is noncyclic}.
\]
The trivial group is cyclic.
In the positive case the terms with \(p_j\le1\) may be omitted and the remaining coefficients belong simultaneously to \(\bigcap_{1<p<\infty}\mathcal S_p\).
In the negative case even convergence of the outputs against every finite-rank trace test is impossible under uniform bounds on the respective coefficients.
The equivalence remains true with compact operators in place of all bounded operators at \(p=\infty\).

In particular for \(b,t\) both coefficients may be in every Schatten class of exponent greater than one, but neither can be made trace class while keeping the other bounded.
This forbids exact elimination by any bounded Fox gauge modulo finite rank at this input.
The projection is constructed for this group and these group-element tests.
The statement does not classify all rank-one projections or arbitrary linear combinations of group elements.

## Argument

### Coordinates

Use the [coordinates of the dyadic presentation](Yin_C_A0842_v1.md#the-two-maps).
For convenience, every element is \((a,n)\) in \(D_0\rtimes\mathbb Z\), \(D_0=\mathbb Z[1/2]\), with
\[
  (a,n)(c,m)=(a+2^nc,n+m),\qquad b=(1,0),\quad t=(0,1).
\]
The inverse presentation map sends \((p/2^j,n)\) to \(t^{-j}b^pt^jt^n\) for \(j\ge0\), well defined by the relation and multiplication after common denominators.
Conjugate by the unitary \(\delta_g\mapsto\delta_{g^{-1}}\), sending \(\rho_{g^{-1}}\) to the left translation \(\lambda_g\).
Write
\[
 U=\lambda_b,\quad V=\lambda_t,\quad A=\operatorname{Ad}_U,\quad
 B=\operatorname{Ad}_V,\qquad
 d^*(X,Y)=(A^{-1}-I)X+(B^{-1}-I)Y .
\]
Then \(BAB^{-1}=A^2\).
A bounded Fox gauge in these coordinates adds
\((PK,QK)=((B^{-1}-I-A^{-1})K,(I-A^{-2})K)\)
for a bounded \(K\).
Its \(d^*\) vanishes by the displayed relation.
A change by a finite-rank residual of one coefficient lies in trace class.
We prove the stronger output obstruction in these coordinates and then transfer it back by the fixed inversion unitary.

### A sharp simultaneous Schatten obstruction

The [homogeneous examples](Yin_C_A0842_v1.md#compact-cycles) distinguish algebraic and approximate Fox elimination.
For inhomogeneous pairs a stronger obstruction reaches all Schatten exponents above one.
There is one unit vector \(\xi\in H\) and a positive pair \(X,Y\in\bigcap_{p>1}\mathcal S_p(H)\) such that
\[
 R=\xi\xi^*=d^*(X,Y)
 \quad\text{but}\quad
 R\notin d^*(\mathcal S_1(H)\times\mathcal B(H)).
 \tag{1}
\]
In particular no bounded gauge can put the first component in trace class, even if arbitrary homogeneous changes are allowed in place of Fox gauges.
The same is true if only convergence of the outputs against every finite-rank test is requested, provided both the trace norms of the first coefficients and the operator norms of the second coefficients stay uniformly bounded.
The threshold in (1) is sharp for this pair of coefficient conditions.
Trace-class inputs are already allowed as first coefficients, and two trace-class inputs could not produce a projection of trace one by cyclicity.

#### A criterion for lifting a positive rank-one output

For any unit vector \(\eta\) put \(R_\eta=\eta\eta^*\) and
\[
 Z_l(\eta)=2^{-l}\sum_{a=0}^{2^l-1} U^a V^l R_\eta V^{-l} U^{-a},\qquad l\ge0 .
\]
This is a positive operator of trace one, with \(Z_0(\eta)=R_\eta\).
Define \(X_l(\eta)\) as the odd-index part of this sum and \(Y_l(\eta)\) as twice the even-index part, for \(l\ge1\).
Then
\[
 d^*(X_l(\eta),Y_l(\eta))=Z_{l-1}(\eta)-Z_l(\eta).
 \tag{2}
\]
Indeed \(A^{-1}\) takes the odd indices onto the preceding even indices, and \(B^{-1}\) takes each even index \(2a\) to \(a\) at level \(l-1\).
Also \(0\le X_l\le Z_l,\ 0\le Y_l\le2Z_l\).
Hence summability of \(\|Z_l(\eta)\|_{\mathcal S_p}\) for \(l\ge1\) and fixed \(p>1\) gives the desired lift by summing both positive sequences, using eigenvalue monotonicity and the telescope (2).

For a quantitative test let \(\mu_l\) be the spectral probability measure of \(U\) at \(V^l\eta\), parametrized by \(\theta\in\mathbb R/\mathbb Z\) with \(z=e^{2\pi i\theta}\).
Let \(a_l\) be the supremum of its masses on arcs of length \(2^{-l}\).
For \(D=2^l\),
\[
 \|Z_l(\eta)\|_2^2
 =\int\!\!\int
 \left|D^{-1}\sum_{j=0}^{D-1}e^{2\pi i j(\theta-\varphi)}\right|^2
 \,d\mu_l(\theta)\,d\mu_l(\varphi)
 \le C a_l .
 \tag{3}
\]
The equality follows by expanding the trace of the square and using the spectral formula for each overlap.
The squared geometric sum after normalization is bounded by the minimum of \(1\) and \(1/(4D^2\operatorname{dist}(\theta-\varphi,\mathbb Z)^2)\).
For fixed \(\varphi\), integrate on successive arcs of length \(D^{-1}\) to either side and sum the resulting convergent series of inverse squares.
For \(1<p\le2\), Hölder's inequality on eigenvalues gives
\[
 \|Z_l(\eta)\|_{\mathcal S_p}
 \le (C a_l)^{(p-1)/p}
\]
since their sum is one.
For \(p\ge2\) it suffices to use the Hilbert–Schmidt bound.

#### Finite-dimensional subspaces and their spectral measures

For each integer \(m\ge2\), put \(d_m=2^m-1\) and \(N=m^3d_m^6\).
Write \(d'=d_m\) below.
We construct a finite-rank projection \(\Pi_m\) and a unit vector \(\eta_m\) in its range with
\[
 \|(A-I)\Pi_m\|\le C m^{-1/2},\qquad
 \|(B-I)\Pi_m\|_{\mathcal S_1}\le C(d')^{-2},\qquad
 \sup_{m\ge2}\sum_{l\ge1}\|Z_l(\eta_m)\|_{\mathcal S_p}<\infty
 \quad(p>1).
 \tag{4}
\]
We use the coordinates \((2^ns,n)\) with \(s\in D_0\).
Here \(V\) increases \(n\) by one keeping \(s\) fixed, and on level \(n\) the operator \(U\) translates \(s\) by \(2^{-n}\).

For \(r=0,\ldots,d'-1\), choose a unit vector \(v_r\) supported on the subgroup \(2^{-N}\mathbb Z\) of the \(s\) coordinate.
Under the Fourier transform on this subgroup the translation by \(2^{-N}\) is multiplication by \(e^{2\pi i\theta}\).
Take the squared modulus of the Fourier transform of \(v_r\) to be the density of the law modulo one of
\[
 \theta=\frac r{d'}+S_N,\qquad
 S_q=2^{-q}\left(W+\sum_{j=1}^q 2^{j-1}D_j\right)\quad(0\le q\le N).
 \tag{5}
\]
Here \(W\) is uniform on \([0,1)\) and the \(D_j\) are independent binary digits of probability \(1/m\) for the value \(1\), independent of \(W\).
This probability law is absolutely continuous because of \(W\), so its square-root density is an admissible Fourier transform.
At level \(0\le n\le N\) the spectral parameter of \(U\) on this vector has law
\[
 \frac{2^{N-n}r}{d'}+S_n\pmod 1,
\]
by multiplying (5) by \(2^{N-n}\).
The deterministic phase is periodic in \(n\) with period \(m\) modulo one, since \(2^m\equiv1\bmod d'\).

First work in one window \(0\le n<N\).
For \(k=0,\ldots,m-1\) take the unit vector with horizontal value \(\sqrt{m/N}\,v_r\) on levels \(n\equiv k\bmod m\) in this window and zero elsewhere.
Use a separate right translate by a power of \(t\) for each \(r\), so the \(d'\) windows have pairwise disjoint sets of levels.
These right translations commute with \(U,V\).
Let \(\Pi_m\) project onto the span of the \(md'\) orthonormal vectors so obtained, and \(\eta_m\) be their sum divided by \(\sqrt{md'}\).

Since \(0\le S_n<1\), we have \(\mathbb E S_n^2\le\mathbb E S_n=2^{-n-1}+(1-2^{-n})/m\).
The mean squared deviation from the deterministic phase on a row is at most \(4\pi^2\mathbb E S_n^2\le 4\pi^2(2^{-n}+1/m)\).
Averaging over the \(N/m\) levels of one residue class bounds the squared error for each basis vector by \(4\pi^2(2m/N+1/m)\).
The error vectors are mutually orthogonal by level support.
Thus \(U\) on the subspace differs from a diagonal unitary there by operator norm \(O(m^{-1/2})\).
The range projections of two isometries differ in norm by at most twice the norm of their difference, giving the first estimate in (4).
Similarly \(V\) acts as cyclic permutation of the \(m\) residue classes within each window up to endpoint errors of norm at most \(\sqrt{2m/N}\) per vector.
The trace norm of the difference of projections onto two unit vectors is at most twice the norm of their difference, by subtracting the two outer products.
Summing gives the second estimate, since \(2md'\sqrt{2m/N}=2\sqrt2(d')^{-2}\).

We next prove, for the spectral masses in (3) for \(\eta=\eta_m\), that
\[
 a_l\le C\min\{2^{-l}+(d')^{-1},\ (1-1/m)^l\}.
 \tag{6}
\]
The spectral measure is the average over \(0\le n<N\) and \(0\le r<d'\) of the horizontal laws at level \(q=n+l\).
In fact each of the \(Nd'\) translated rows carries squared norm \(1/(Nd')\).
The rows remain disjoint after applying \(V^l\), and spectral projections of \(U\) preserve levels.
Within each row we may undo its right translation, since this commutes with \(V^l\) and with the spectral projections.
For \(q\le N\), averaging the deterministic phases over \(r\) gives a shifted uniform grid of \(d'\) points conditional on \(S_q\), since \(d'\) is odd.
This gives the first bound.
For fixed \(r\), the first \(l\) binary digits of \(S_q\) are independent digits from (5), as \(q\ge l\).
Their most probable pattern has probability \((1-1/m)^l\), and an interval of length \(2^{-l}\) meets at most two dyadic intervals of that length up to null endpoints, giving the second bound after a deterministic translation.

For \(q>N\), write \(h=q-N\).
The horizontal law is the uniform lift through the \(2^h\)-th power map of the law in (5).
Indeed translation by \(j2^{-q}\) takes the support subgroup to a disjoint coset unless \(2^h\mid j\), in which case the Fourier coefficient is that of (5) at \(j/2^h\).
These coefficients characterize the claimed lift.
Thus its angle can be written \((r/d'+S_N+J_0)/2^h\) modulo one, with \(J_0\) uniform on \(\{0,\ldots,2^h-1\}\) and independent.
Averaging over \(r,J_0\) now gives a shifted uniform grid of \(2^h d'\) points.
Before adding the deterministic shift, the first \(l\le q\) digits of \((S_N+J_0)/2^h\) are independent, with at most \(h\) initial fair digits followed by biased digits from (5).
Each pattern again has probability at most \((1-1/m)^l\), since \(m\ge2\).
This proves (6) in both cases.

Use
\[
 \min\{2^{-l}+(d')^{-1},\ (1-1/m)^l\}
 \le 2^{-l}+(d')^{-1/2}(1-1/m)^{l/2}.
\]
For every fixed \(0<\alpha\le1\), the sum of the \(\alpha\)-th powers of the right side is bounded by \(C_\alpha(1+m(d')^{-\alpha/2})\), uniformly bounded in \(m\).
Indeed \((a+b)^\alpha\le a^\alpha+b^\alpha\) for \(a,b\ge0\), and \(1-(1-1/m)^{\alpha/2}\ge\alpha/(2m)\) by concavity.
Together with (3) this completes (4).

#### A single output for all exponents

Take \(m_i=i^{12}\), \(i\ge2\), and put the corresponding constructions in mutually disjoint sets of levels by further right translations by powers of \(t\).
Continue to write \(\Pi_{m_i},\eta_{m_i}\) for the translates.
Set
\[
 \xi=\sum_{i\ge2}\alpha_i\eta_{m_i},\qquad
 \alpha_i=c i^{-2}>0,\qquad \sum_i\alpha_i^2=1.
\]
By Cauchy–Schwarz applied to each quadratic form,
\[
 R=\xi\xi^*\le \Big(\sum_i\alpha_i\Big)\sum_i\alpha_i R_{\eta_{m_i}} .
\]
All the averaging maps defining \(Z_l\) are positive.
Thus (4), eigenvalue monotonicity and the triangle inequality give \(\sum_l\|Z_l(\xi)\|_{\mathcal S_p}<\infty\) for every \(p>1\).
The sums of \(X_l(\xi),Y_l(\xi)\) converge in all these norms to the same positive operators \(X,Y\) because convergence in each norm implies operator-norm convergence.
Equation (2) yields the left side of (1).

If \(R=d^*(F,T)\) with \(F\) trace class and \(T\) bounded, pairing with the finite-rank projections in (4) would give
\[
 c^2 i^{-4}
 =\operatorname{Tr}(\Pi_{m_i}R)
 \le C i^{-6}\|F\|_{\mathcal S_1}
     +C(2^{i^{12}}-1)^{-2}\|T\|.
 \tag{7}
\]
Indeed \(\Pi_{m_i}\xi=\alpha_i\eta_{m_i}\), and transposing the formula for \(d^*\) puts the differences on \(\Pi_{m_i}\).
The estimate is impossible as \(i\rightarrow\infty\).
It also precludes convergence against all finite-rank tests under the two uniform bounds, by taking the proposed limit at each fixed \(i\) before sending \(i\) to infinity.
This proves (1).
In particular \(X\notin P\mathcal B(H)+\mathcal S_1(H)\), since \(X=PK+F\) would give the forbidden representation \(R=d^*(F,Y-QK)\).
The proof uses the coupled action of \(b\) and \(t\) throughout.
It does not rely on preservation of the defect by a particular regularizer.

<a id="retained-word-classification"></a>
### A classification for every finite set of retained group elements

One can make the conclusion independent of which group generator is retained.
Use the ideals of the statement.
Write \(C_g=\operatorname{Ad}_{\lambda_g}\) and \(\partial_g=C_g^{-1}-I\) in the left translation coordinates.
For one and the same rank-one orthogonal projection \(R_*\), for every finite list \(g_1,\ldots,g_s\) in \(G\) and every \(0<p_j\le\infty\),
\[
 R_*\in\sum_{j=1}^s\partial_{g_j}\mathcal I_{p_j}
 \quad\Longleftrightarrow\quad
 \langle g_j:p_j>1\rangle\ \text{is noncyclic}.
 \tag{8}
\]
The trivial group counts as cyclic.
For the positive direction the coefficients at all indices with \(p_j>1\) can be taken simultaneously in \(\bigcap_{p>1}\mathcal S_p\), and all other coefficients zero.
In particular the conclusion remains the same if a bounded coefficient space is replaced by the compact operators.
After undoing the inversion of the group basis, \(\partial_g Z\) becomes \([\rho_g,Z'\rho_{g^{-1}}]\), where \(Z'\) is \(Z\) in the original coordinates.
Conjugating \(R_*\) by that same fixed inversion unitary gives the projection for the original commutator sums.
The projection in (8) is chosen separately from that in (1), by combining both kinds of tests below.

#### Tests with the two error norms exchanged

For each \(m\ge2\) take again \(d'=2^m-1\).
There is a second family satisfying
\[
 \|(A-I)\Pi_m\|_{\mathcal S_1}\le C(md')^{-1},\qquad
 \|(B-I)\Pi_m\|\le C m^{-1},\qquad
 \sum_{l\ge1}a_l^\alpha\le C_\alpha\quad(0<\alpha\le1).
 \tag{9}
\]
This time take \(N=m^3\), set all \(D_j=0\) in (5), and use \(W\) uniform on \([0,(md')^{-2}]\).
Separate consecutive translated windows by at least one unused level.
Every deterministic eigenvalue error for \(U\) is at most \(2\pi(md')^{-2}\) in norm, since \(S_n=2^{-n}W\).
Summing the projection differences over \(md'\) vectors gives the first bound of (9).
Only the last residue class in each window contributes an error under \(V\), and the endpoint errors from different windows are orthogonal by the separation.
The norm of the difference from cyclic permutation is therefore at most \(\sqrt{2m/N}\), giving the second bound.
The uniform grid calculation at \(q=n+l\) still applies because the distribution of the angle added to each grid point is independent of \(r\).
Its size is \(2^{\max(q-N,0)}d'\), so
\[
 a_l\le C\bigl(2^{-l}+2^{-\max(l-N,0)}(d')^{-1}\bigr).
\]
This gives the last bound of (9) because \((N+1)(d')^{-\alpha}\) is bounded for each fixed \(\alpha>0\).

#### Tests for any one retained word

For every \(g\in G\) we claim there is an integer \(q_g\ge1\) and, for every \(m\ge2\), a positive finite-rank contraction \(E_{g,m}\) and a unit vector \(\eta_{g,m}\) satisfying
\[
 \begin{aligned}
 \langle\eta_{g,m},E_{g,m}\eta_{g,m}\rangle &\ge q_g^{-1},\\
 \|(A-I)E_{g,m}\|+\|(B-I)E_{g,m}\|+
       \|(C_g-I)E_{g,m}\|_{\mathcal S_1}&\le C_g' m^{-1/2},\\
 \sum_{l\ge1}a_l(\eta_{g,m})^\alpha &\le C_\alpha q_g^{2\alpha}
 \qquad(0<\alpha\le1),
 \end{aligned}
 \tag{10}
\]
where \(C_g'\) is independent of \(m\) and \(a_l(\eta)\) is the spectral concentration from (3).
Each vector and the range of its test operator are supported on only finitely many levels.
Conjugation differences for a fixed word are bounded in either indicated norm by the sum of those for its letters, by telescoping and unitary invariance.
Inversion of a word preserves the norm of its difference.

For \(g=(a,0)\), take a power of two \(q_g\) with \(q_g a\in\mathbb Z\).
Use (9) with horizontal generator \((1/q_g,0)\), which gives the same group under rescaling.
The word \(g\) is a power of that generator, giving the required trace-norm estimate.
The original \(U\) is its \(q_g\)-th power.
The preimage of an arc under this power map is a union of \(q_g\) arcs of no greater length, which gives (10).
This includes the identity.

For a word of nonzero height, replace it by its inverse if necessary and write the resulting element as \(g=(a,k)\) with \(k>0\).
Take \(q_g=2^k-1\) and use the group
\[
 \widetilde G=(q_g^{-1}D_0)\rtimes\mathbb Z,\qquad
 u=-a/q_g,\quad h=(u,0),\qquad g=h t^k h^{-1}.
\]
When \(q_g=1\) this is \(G\) itself.
Otherwise the horizontal quotient is \(D_0/q_gD_0\), represented by integer residues since \(2\) is invertible modulo \(q_g\).
Every right coset of \(G\) has a horizontal representative, so the index is at most \(q_g\).
Under \((x,n)\mapsto(x/q_g,n)\) the group \(G\) is isomorphic to \(\widetilde G\).
Apply (4) in \(\widetilde G\) with horizontal generator \((1/q_g,0)\).
Replace \(\Pi_m,\eta_m\) by \(\lambda_h\Pi_m\lambda_h^*,\lambda_h\eta_m\).
This gives the trace-norm difference for \(g\) by the bound for \(t^k\).
The differences for \(b,t\) in operator norm are \(O_g(m^{-1/2})\) because \(h^{-1} b h=b,\ h^{-1}t h=(u,1)\) are fixed words in the rescaled generators.
Conjugation by \(\lambda_h\) does not affect the horizontal spectral measures at \(V^l\eta_m\), since \(V^l\lambda_h V^{-l}\) is horizontal and commutes with the horizontal generator.
The \(q_g\)-th power for the original \(U\) costs at most a factor \(q_g\) on each arc mass.

Decompose \(\ell^2(\widetilde G)\) over the right cosets \(G s_j\) with horizontal \(s_j\) and choose a block carrying squared vector norm \(\beta\ge1/q_g\).
Its projection commutes with all left translations by \(G\).
Compress the conjugated projection to this block and normalize the compressed vector by \(\beta^{-1/2}\).
Upon identifying the block with \(\ell^2(G)\) by right translation, both norms of conjugation differences can only decrease by compression.
The new spectral masses are at most \(\beta^{-1}\) times the previous masses, since all the spectral projections and \(V^l\) reduce the block.
The conjugated projection dominates the rank-one projection on its vector, so its compression dominates \(\beta\) times the projection on the normalized compression.
This proves (10) using the uniform power summability following (6).
All operations preserved finite level support, up to translations of those levels.

#### Combining all tests

Enumerate \(G=\{h_j:j\ge1\}\).
For each \(j\ge1,\ i\ge2\), use (10) at \(g=h_j,\ m=i^{12}\).
By further right translations arrange that the level supports of the pairs are disjoint for all \((j,i)\), and denote the translated pairs by \(E_{j,i},\eta_{j,i}\).
These translations preserve (10).
Put
\[
 w_{j,i}=c\,2^{-j}q_{h_j}^{-4}i^{-2}>0,\qquad
 \xi_*=\sum_{j,i}w_{j,i}\eta_{j,i},\qquad R_*=\xi_*\xi_*^*,
 \quad \sum_{j,i}w_{j,i}^2=1 .
\]
The weights are summable because \(q_{h_j}\ge1\), and the normalization is possible since the vectors are orthonormal.
By disjoint level support, \(E_{j,i}\) kills all the vectors in this sum except \(\eta_{j,i}\).
Thus for each fixed \(j\),
\[
 \operatorname{Tr}(E_{j,i}R_*)\ge w_{j,i}^2/q_{h_j}.
 \tag{11}
\]
Suppose the subgroup in (8) is cyclic, generated by \(h_j\).
Pair a putative representation with \(E_{j,i}\), using
\[
 \operatorname{Tr}\big(E_{j,i}\partial_{g_\nu}T_\nu\big)
 =\operatorname{Tr}\big(((C_{g_\nu}-I)E_{j,i})T_\nu\big)
\]
by cyclicity with a finite-rank factor.
For indices with \(p_\nu>1\), the conjugation difference of the test for \(g_\nu\) has trace norm \(O(i^{-6})\) by (10) since \(g_\nu\) is a fixed power of \(h_j\).
For the other indices it has operator norm \(O(i^{-6})\) since \(g_\nu\) is a fixed word in \(b,t\), and the corresponding coefficients are trace class by \(\ell^{p_\nu}\subseteq\ell^1\) for \(p_\nu\le1\).
The resulting bound on the pairing is \(O(i^{-6})\), contradicting the constant times \(i^{-4}\) in (11).
The same argument applies to approximation against all finite-rank tests with uniform bounds in the stated ideals.
This proves the exclusion for every finite list, with no bound on its length required in advance.

#### The noncyclic case

A noncyclic finitely generated subgroup contains some \(g=(a,k)\) with \(k>0\), since a finite subset of \(D_0\) has a common denominator and generates a cyclic group.
Its projection to \(\mathbb Z\) cannot be injective, so by taking a suitable power of a nonzero horizontal element the subgroup also contains \(b^r\) for some integer \(r>0\).
Then \(g b^r g^{-1}=b^{rD}\) with \(D=2^k\).
The averaging used for (2) now takes the form
\[
 Z_l'(\eta)=D^{-l}\sum_{a'=0}^{D^l-1}
       C_{b^r}^{a'} C_g^l R_\eta .
\]
The spectral measure of \(U^r\) at \(\lambda_g^l\eta\) is the image under \(z\mapsto z^r\) of the measure of \(U\) at \(V^{kl}\eta\), since \(g^l\) is a horizontal factor times \(t^{kl}\).
Thus the arc mass at length \(D^{-l}\) is at most \(r a_{kl}(\eta)\).
Using (3) and (10) gives, with \(\alpha=\min\{1/2,(p-1)/p\}\),
\[
 \sum_{l\ge1}\|Z_l'(\eta_{j,i})\|_{\mathcal S_p}
 \le C_p r^\alpha q_{h_j}^{2\alpha}
 \qquad(1<p<\infty).
\]
As in the construction of (7), \(R_*\le(\sum w_{j,i})\sum w_{j,i}R_{\eta_{j,i}}\) by Cauchy–Schwarz.
Since \(\sum_{j,i} w_{j,i} q_{h_j}^{2\alpha}<\infty\), the resulting averages \(Z_l'(\xi_*)\) are summable in every such Schatten norm.

For \(l\ge1\) group the indices as \(a'=Dv+j'\), \(0\le v<D^{l-1},\ 0\le j'<D\).
Assign the term at \(j'=0\) weight \(D\) for the \(g\) coefficient and zero for the \(b^r\) coefficient.
For \(1\le j'<D\), assign it weight \(D-j'\) for the \(b^r\) coefficient and zero for the \(g\) coefficient.
These weights multiply the terms already normalized by \(D^{-l}\).
The two positive coefficients are bounded above by \(D Z_l'(\xi_*)\).
The positive part of the \(g\) difference gives \(Z_{l-1}'(\xi_*)\) because
\[
 C_g^{-1}C_{b^r}^{Dv} C_g^l=C_{b^r}^v C_g^{l-1},\qquad D D^{-l}=D^{-(l-1)} .
\]
The \(b^r\) difference moves each positive weight to the preceding index and subtracts it at the given index.
At \(j'=0\) this gives \(D-1\) against the remaining \(-D\) from the \(g\) difference, while each \(1\le j'<D\) receives \(D-j'-1\) and loses \(D-j'\).
Thus the total coefficient at level \(l\) is \(-1\) at every index before multiplication by \(D^{-l}\).
This proves (2) with \(Z_l'\) and generators \(b^r,g\).
Summing over \(l\) gives the desired representation of \(R_*\).
Finally each of \(b^r,g\) is a word in the allowed \(g_\nu\) with \(p_\nu>1\).
For two letters \(v,w\) use
\[
 \partial_{vw}Z=\partial_w(C_v^{-1}Z)+\partial_v Z,\qquad
 \partial_{v^{-1}}Z=-\partial_v(C_v Z),
\]
and iterate.
Every resulting coefficient remains in the intersection of all the indicated Schatten ideals.
This proves (8).

For the pair \(b,t\) in (8) both exponents greater than one therefore give a lift of \(R_*\).
A bounded Fox gauge preserves the output exactly, so making either coefficient trace class would contradict (8) with the other generator alone retained.
Even if the proposed gauge is specified in the quotient by finite rank, lifting its parameter to a bounded operator gives the same contradiction.
The projection \(R_0\) is the inverse-coordinate image of \(R_*\).

## Current assessment

[Selected decision](#decision-reviewed-word-criterion)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T02:07 |
| status | open |
| reason | The phase concentration estimates, simultaneous testing vector and the classification over arbitrary finite lists await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact criterion for one projection, prescribed ideals, uniform bounded approximation and the gauge consequence. |
| argument | [Argument](#argument) | Two families of spectral measures, weighted flows, coset compressions and a countable orthogonal sum of testing vectors. |
| support | [C842](Yin_C_A0842_v1.md#the-two-maps) | Comparison with the two-generator Fox action. The multiplication rule, inversion and boundary formulas needed here are given directly. |

### Decision reviewed-word-criterion

| Field | Value |
| --- | --- |
| date | 2026-12-20T02:12 |
| status | proved |
| reason | The two families of almost invariant tests combine into a single unit vector. The weighted sums lift its projection on every noncyclic retained subgroup and exclude every cyclic list even under the specified bounded approximation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact criterion for one projection, prescribed ideals, uniform bounded approximation and the gauge consequence. |
| argument | [Argument](#argument) | Two families of spectral measures, weighted flows, coset compressions and a countable orthogonal sum of testing vectors. |
| support | [C842](Yin_C_A0842_v1.md#the-two-maps) | Comparison with the two-generator Fox action. The multiplication rule, inversion and boundary formulas needed here are given directly. |
| review | [R797](../audits/reviews/Yin_R_A0797_v1.md#finding) | Independent verification of all lists and exponents, subspace and arc estimates, the two averaging identities and the quotient consequence. |
