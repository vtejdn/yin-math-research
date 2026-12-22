---
author: Yin
---
# Recovering the distribution of wreath depths from a spectral tail

In a mixture of iterated wreath products, suppose the spectral tail multiplied by \(t^p\) stays bounded for some \(1<p<2\).
Its limiting profiles determine the vague limits of the rescaled weights in windows of order \(\sqrt N\) near depth \(N\).
The local limits of the rescaled tail are exactly Gaussian convolutions of positive measures with uniformly bounded mass on unit intervals.
The measures can have atoms.
For example, the variance of the Gaussian imposes a sharp bound on the amplitude of a sinusoidal oscillation.

This is a project deduction for Yin in [A0006](../tasks/Yin_T_A0006_v2.md#contract), developed by a delegated researcher on 22 December 2026 UTC.
The main researcher proposed recovering the distribution by Gaussian convolution using the [amplitude of C1229](Yin_C_A1229_v1.md#statement).
The researcher who developed C1229 suggested rounding the weights in blocks with bounded cumulative error.
This permits exact asymptotics in the [construction of C1228](Yin_C_A1228_v1.md#the-three-transfers), which previously gave comparison up to constant factors.
The classification concerns that family of operators and the associated mixtures.
The construction uses torsion and leaves the torsion-free determinant question open.

## Statement

### Mixtures and their translates

Fix \(0<a<1\) and put
\[
  p:=1+a,\qquad \Lambda(a):=\log\frac{\pi a}{\sin(\pi a)},\qquad
  q:=e^{-\Lambda(a)},\qquad v:=\Lambda'(a),\qquad D_a:=\Lambda''(a).
\]
Use the iterates \(Y_N\) of [C1229](Yin_C_A1229_v1.md#statement), starting with \(1-v_0\) on the infinite cyclic group and replacing \(Y_N\) by \(1-Y_Nv_{N+1}\) at the next wreath product, with lamp at zero and new shift \(v_{N+1}\).
Write \(W_N\) for a variable with the group trace law of \((-\log|Y_N|)_+\), and \(F_N(t):=\Pr(W_N>t)\).
For the positive amplitude \(C(v)\) of C1229 (1) set
\[
  \kappa:=\frac{(\log\Gamma)''(1+a)}{D_a},\qquad
  K_a:=\frac{a C(v)\sqrt{2\pi D_a}}{v},\qquad
  \sigma^2:=\frac{D_a}{4v},\qquad
  \varphi_\sigma(u):=\frac{e^{-u^2/(2\sigma^2)}}{\sqrt{2\pi}\sigma}.
\]

**Definition.**
For \(A>0\), finite \(w_0\ge0\) and finite \(h_N\ge0\) for \(N\ge1\), put
\[
 \begin{split}
   w_N&:=A q^N N^{-\kappa} h_N,\qquad
   z_N:=\sqrt{vN},\qquad d_N:=z_{N+1}-z_N\quad(N\ge1),\\
   \eta&:=\sum_{N\ge1} h_N d_N\,\delta_{z_N},\qquad
   T(t):=\sum_{N\ge0} w_N F_N(t),\qquad H(y):=e^{p y^2} T(e^{y^2}) .
 \end{split}                                                         \tag{1}
\]
The weights need not sum to one.
Use \(t,y\ge0\) and extend measures on \([0,\infty)\) by zero to the line.
For a locally finite Borel measure \(\nu\) write \(\nu_y(E):=\nu(y+E)\) and
\[
   (\varphi_\sigma*\nu)(y):=\int_{\mathbb R}\varphi_\sigma(y-u)\,d\nu(u).
\]
Vague convergence means convergence against all continuous functions of compact support.
Differences of locally finite measures are understood on bounded sets and on tests integrable against both measures.

The bounded case uses \(b\equiv1\).
More generally take any positive measurable \(b\) on \([0,\infty)\) with
\[
       |\log b(y)-\log b(x)|\le L(1+|y-x|)\qquad(x,y\ge0) .            \tag{2}
\]
Then
\[
       H(y)=O(b(y))
            \quad\Longleftrightarrow\quad
       \eta([y,y+1])=O(b(y))\qquad(y\rightarrow\infty).                \tag{3}
\]
Under either condition the weights are summable and
\[
          H(y)=A K_a(\varphi_\sigma*\eta)(y)+o(b(y)).                 \tag{4}
\]
Under the same bound, for every sequence \(y_j\rightarrow\infty\) the measures \(\eta_{y_j}/b(y_j)\) have vaguely convergent subsequences.
Along the sequence, vague convergence to \(\nu\) implies
\[
        \frac{H(y_j+u)}{b(y_j)}
                 \longrightarrow A K_a(\varphi_\sigma*\nu)(u)         \tag{5}
\]
locally uniformly in \(u\in\mathbb R\).
Conversely, assuming the bounds in (3), pointwise convergence of the left side to finite values on a nonempty open interval implies vague convergence along the sequence and determines \(\nu\) uniquely.
In particular for \(c\ge0\),
\[
       H(y)\longrightarrow c
        \quad\Longleftrightarrow\quad
       \eta_y\longrightarrow\frac{c}{A K_a}\,du
                         \quad\text{vaguely}.                          \tag{6}
\]

### One integral element

Let \(G\) be a discrete group with group trace \(\tau\).
For a positive injective \(B\) in its group von Neumann algebra put
\[
 F_B(t):=\tau(\mathbf 1_{(0,e^{-t})}(B)),\qquad
 H_B(y):=e^{p y^2} F_B(e^{y^2}),\qquad D_r(B):=\tau((-\log B)_+^r).
\]
For every positive locally finite Borel measure \(\mu\) on \([0,\infty)\) satisfying \(\mu([y,y+1])=O(b(y))\), there are a finitely generated elementary amenable \(G\) and an \(x\in\mathbb ZG\) with \(B:=x^*x\) injective and
\[
          H_B(y)=(\varphi_\sigma*\mu)(y)+o(b(y)).                      \tag{7}
\]
Every finite subgroup of \(G\) is an elementary abelian \(2\)-group.
The element can be chosen so that \(D_r(B)\) is finite for \(0<r<p\) and infinite for \(r>p\), with
\[
             D_p(B)<\infty
                \quad\Longleftrightarrow\quad
               \int_{[0,\infty)}(1+u)\,d\mu(u)<\infty.               \tag{8}
\]
For example, for any \(h\) satisfying (2) in place of \(b\), take \(b=h\) and \(d\mu(u)=h(u)\,du\).
Extend \(h\) by zero to negative arguments.
For \(Z\) normal of mean zero and variance \(\sigma^2\) this gives
\[
          F_B(t)\sim t^{-p}\mathbb E h(\sqrt{\log t}+Z).              \tag{9}
\]
On each compact subinterval of \(1<p<2\), one fixed element of the integral group ring of a finitely generated free group suffices by varying the quotient group.
A countable list of triples \((p,b,\mu)\), with \(1<p<2\) unrestricted, can be realized in one group by one element per triple.
No effectiveness is asserted.

For the converse, use the operators of [C1228 (7)–(11)](Yin_C_A1228_v1.md#one-group-for-the-tests) with dyadic \(q_0\in(0,1)\), \(k\) independent bits per position, and arbitrary integers \(m(0)=0,\ 0\le m(n+1)-m(n)\le k\).
Let \(l\) be the matrix size in C1228 (10).
Use (1) with
\[
       w_N:=(1-q_0)^2 q_0^{N+1} 2^{-m(N+1)}\quad(N\ge0),\qquad
       A:=\frac{2^l}{4^p K_a}.                                        \tag{10}
\]
Then (3)–(6) hold with \(H_B\) replacing \(H\) and with the factor \(A K_a\) replaced by one.

In particular, for fixed \(p\), the locally uniform limits of \(H_B(y_j+\cdot)\) as \(y_j\rightarrow\infty\), among these operators with bounded \(H_B\), are exactly the functions \(\varphi_\sigma*\nu\) for positive Borel measures \(\nu\) on \(\mathbb R\) satisfying \(\sup_{x\in\mathbb R}\nu([x,x+1])<\infty\).
For \(\omega>0\) and \(c\in\mathbb R\) the asymptotic
\[
           H_B(y)=1+c\cos(\omega y)+o(1)
\]
is possible in this family exactly when \(|c|\le e^{-\sigma^2\omega^2/2}\).

## Argument

### From one depth to a Gaussian kernel

Put \(s:=y^2\).
For \(N\ge1\) divide the contribution of the depth by its mesh factor and omit \(A h_N\), writing
\[
      P_N(y):=\frac{e^{ps}q^N N^{-\kappa}}{d_N}F_N(e^s).
\]
We show that for every fixed \(R\),
\[
 \begin{aligned}
   P_N(y)&=K_a\varphi_\sigma(y-z_N)+o(1)
                                 &&(|y-z_N|\le R,\ y\rightarrow\infty),\\
   P_N(y)&\le C_1\exp(-c_1|y-z_N|^2)
                                 &&(N\ge1,\ y\ \text{sufficiently large}).
 \end{aligned}                                                       \tag{11}
\]
The first error is uniform over the displayed range.
Positive constants in the proof may depend on the fixed parameters.

Take first \(s/(2v)\le N\le 2s/v\) and put \(r:=s/N\).
Use \(a_*(r):=(\Lambda')^{-1}(r)\), \(I(r):=r a_*(r)-\Lambda(a_*(r))\) and \(\beta(a):=1/2-\kappa\), with the corresponding definition at other arguments.
By [C1229 (1)](Yin_C_A1229_v1.md#statement),
\[
 P_N(y)=(a_*(r)C(r)+o(1))\,
   \frac{N^{\beta(a)-\beta(a_*(r))}}{\sqrt N\,d_N}
    \exp\{-N(I(r)-ar+\Lambda(a))\}.
\]
Put \(J_a(r):=I(r)-ar+\Lambda(a)\), which satisfies \(J_a(v)=J_a'(v)=0\).
Its second derivative is \(1/\Lambda''(a_*(r))\), bounded above and below by positive constants here, by [C1226](Yin_C_A1226_v1.md#preliminary-estimates).
The identities \(r-v=(y-z_N)(y+z_N)/N\) and \(z_N^2=vN\) give \(N J_a(r)\ge c_2(y-z_N)^2\).
Smoothness bounds the extra power of \(N\) by \(\exp(C_2|y-z_N|(\log N)/\sqrt N)\), which can be absorbed in this Gaussian estimate with a smaller \(c_2\) and a fixed prefactor.

For \(|y-z_N|\le R\) the extra power tends uniformly to one and Taylor expansion gives
\[
       NJ_a(r)=\frac{(y-z_N)^2(y+z_N)^2}{2ND_a}+o(1)
                        =\frac{(y-z_N)^2}{2\sigma^2}+o(1).
\]
Now \(\sqrt N\,d_N\rightarrow\sqrt v/2\), and \(2a C(v)/\sqrt v=K_a/(\sqrt{2\pi}\sigma)\).
This gives the first line of (11).

For \(0<d<1\), [C1226 (4)](Yin_C_A1226_v1.md#preliminary-estimates) gives
\[
    e^s F_N(e^s)\le2\mathbb E(W_N-e^s/2)_+
                     \le C_d e^{-ds+N\Lambda(d)}\qquad(N\ge0).
\]
For \(N<s/(2v)\) choose \(d>a\), and for \(N>2s/v\) choose \(d<a\), both sufficiently close to \(a\).
In each case \((a-d)s+N(\Lambda(d)-\Lambda(a))\le-c_3(s+N)\), since the secant slope can be taken between \(3v/4\) and \(5v/4\).
This absorbs the polynomial factor in \(P_N\) and proves (11) also outside the middle range.
It bounds the normalized depth-zero term by \(O(e^{-c_3s})\).

On \(z_N\in[y,y+1]\), (11) gives a uniform positive lower bound for large \(y\).
Positivity of the weights proves necessity in (3).
Conversely, the unit interval condition holds with a single constant for all \(y\ge0\), by local finiteness and (2).
It gives \(h_N\le C_3 b(z_N)/d_N\), hence summability of the weights.
The translated measures \(\eta_y/b(y)\) satisfy
\[
       \frac{\eta_y([j,j+1])}{b(y)}\le C_4 e^{L |j|}
                           \qquad(j\in\mathbb Z,\ y\ge0).             \tag{12}
\]
For an interval crossing zero in the original coordinates use the mass on \([0,1]\).
The Gaussian bound in (11) times (12) is summable in \(j\).
Consequently the contribution of \(|z_N-y|>R\) to \(H(y)/b(y)\) is uniformly small as \(R\rightarrow\infty\), and likewise for the convolution divided by \(b(y)\).
The depth-zero error divided by \(b(y)\) tends to zero by (2).
Summing the first line of (11) on the remaining compact interval proves (4) and sufficiency in (3).
By (2) the error at \(y+u\) is \(o(b(y))\) uniformly on bounded \(u\)-intervals.

### Inverting the local limits

The bounds (12) allow diagonal selection for the integrals of a countable dense family of compactly supported tests, for instance piecewise linear tests with rational data, approximating on each integer interval \([-m,m]\) with support there.
Uniform bounds on the masses of these intervals extend convergence to all continuous tests of compact support.
The positive limit functional on the locally compact line is integration against a unique regular Borel measure by [Riesz representation](../audits/literature/BHV08/readme.md#regular-probability-measures).
Testing with cutoffs on \([j-1,j+2]\) equal to one on \([j,j+1]\) gives the same exponential growth bound for the limit with a larger constant.

Under vague convergence, convolution at \(u\) converges locally uniformly by (12).
Indeed the Gaussian and its derivative have summable bounds against (12), uniformly for \(u\) in a compact interval.
Cutting off the tails gives pointwise convergence, and the derivative bound gives equicontinuity.
Together with (4) this proves (5).

Suppose two limits have the same convolution on an open interval.
For their difference \(\rho\), the finite signed measure \(d\gamma(x):=e^{-x^2/(2\sigma^2)}d\rho(x)\) satisfies
\[
             \int e^{ux/\sigma^2}\,d\gamma(x)=0
\]
on that interval.
Its power series in \(u\) about any interior point converges for all complex \(u\), since every exponential in \(|x|\) is integrable against \(|\gamma|\).
Every coefficient vanishes, so the identity holds in particular at all imaginary arguments.

For each \(M>0\) the image of \(\gamma\) on the circle under \(x\mapsto e^{\mathrm i\pi x/M}\) has all Fourier coefficients zero, hence is zero by [Fourier uniqueness](../literature/pdf/BHV08--draft-2007.pdf#page=399).
For a compactly supported continuous test, take \(M\) large enough for the support to lie in \((-M,M)\) and integrate its \(2M\)-periodic extension.
The integral is zero, and the error in using the original test is bounded by its supremum norm times \(|\gamma|(\{|x|\ge M\})\).
Letting \(M\rightarrow\infty\) gives \(\gamma=0\) and then \(\rho=0\).
The same reasoning applies to signed densities whose absolute values satisfy the exponential bound on unit intervals.
For these two measure theorems we accept the statements in the BHV08 draft of 23 February 2007, Appendix A.3, p. 316 and Appendix D.1, pp. 393–394, using the [recorded representation check](../audits/literature/BHV08/readme.md#regular-probability-measures) and the [circle check in R662](../audits/reviews/Yin_R_A0662_v1.md#source-coverage), without a new inspection of their proofs.

Under the pointwise hypothesis all subsequential vague limits therefore coincide.
If convergence failed on some test, a subsequence separated on that test would still have a vaguely convergent subsequence, a contradiction.
This proves the converse in (5).
For (6) take \(b=1\).
A finite limit of \(H\) gives boundedness at infinity, and the proposed constant multiple of Lebesgue measure has precisely the required convolution.
Conversely, vague convergence of the translates alone supplies the unit interval bound by testing with a nonnegative compactly supported majorant of \(\mathbf 1_{[0,1]}\).
Thus (5) applies in both directions.

### Transfer to an integral element

Apply the [interval construction](Yin_C_A1228_v1.md#intervals-with-independent-bits), [three transfers](Yin_C_A1228_v1.md#the-three-transfers), [elimination](Yin_C_A1228_v1.md#elimination-and-the-price-in-singular-values) and [matrix units](Yin_C_A1228_v1.md#one-integral-group-ring-element) of C1228.
These steps apply to every allowed \(m\), before any estimate on the weights.
For clarity, the trace counts on an interval of \(n+1\) sites are summed with weight \((1-q_0)^2q_0^n\).
The test of its \(n\) vectors of bits succeeds with probability \(2^{-m(n)}\).
For \(n=N+1\) the start entry on success is unitarily conjugate to \(|Y_N|^2\), which halves the argument of \(F_N\).
For \(n=0\) it is the identity.
The failure contribution decays exponentially in the threshold for the negative logarithm.
Eliminating the inverses shifts that threshold by at most \(O(\log(t+2))\) on intervals with \(n\le t\), while larger intervals have exponentially small total weighted dimension.
The last matrix units multiply the summed trace by \(2^{-l}\), and passing to \(x^*x\) uses the singular threshold \(t/2+\log b_*\) with the fixed integer denominator \(b_*\) of C1228 (11).
Thus \(B\) is injective and for some \(C_5,c_5>0\), putting \(t_\pm:=t/4\pm C_5\log(t+2)\), we have for large \(t\)
\[
      2^{-l}T(t_+)-C_5 e^{-c_5t}\le F_B(t)
                       \le2^{-l}T(t_-)+C_5 e^{-c_5t}.                \tag{13}
\]

Since \(t_+\le t\), the lower bound shows \(H_B(y)=O(b(y))\) implies \(H(y)=O(b(y))\).
Under the latter condition use (4) at \(y_\pm:=\sqrt{\log t_\pm}=y+O(1/y)\), where \(y:=\sqrt{\log t}\).
By (12) the convolution and its derivative on \([y-1,y+1]\) are \(O(b(y))\).
Both arguments thus give the same leading term up to \(o(b(y))\), and \((t/t_\pm)^p\rightarrow4^p\).
Consequently
\[
          H_B(y)=2^{-l}4^p A K_a(\varphi_\sigma*\eta)(y)+o(b(y)).
\]
This proves the assertions (3)–(6) for the integral element with (10).
Also, for each \(r>0\),
\[
      D_r(B)<\infty
        \quad\Longleftrightarrow\quad
      \sum_{N\ge0} w_N\mathbb E W_N^r<\infty.                          \tag{14}
\]
Indeed \(t/5\le t_-\le t_+\le t/3\) for large \(t\), and we can integrate (13) against \(rt^{r-1}dt\) using monotonicity of \(T\).
The weights (10) are summable.
Here and below we use [Tao11, Theorem 1.7.15](../literature/pdf/Tao11--author-preliminary.pdf#page=216) for nonnegative Borel functions of two variables with sigma-finite measures, separating positive and negative parts for integrable real tests.
We accept the statement in the author's preliminary edition, pp. 200–201, as [checked in R1032](../audits/reviews/Yin_R_A1032_v1.md#finding) without reviewing the source proof.

### Approximating a prescribed measure

Choose a dyadic \(q_0\in(q,1)\) and an integer \(k\) so large that
\[
           0<\lambda_0:=\log_2(q_0/q)<k-1 .
\]
Fix the transfer, elimination and matrix units with these parameters, so that \(l\) and \(A\) in (10) are known before choosing the forbidden positions.
We shall construct \(m\) with
\[
       \frac{\eta_y-\mu_y}{b(y)}\longrightarrow0
                                      \quad\text{vaguely}.            \tag{15}
\]
As in (6), a continuous majorant gives the bound in (3) from (15) and the unit interval condition for \(\mu\).
The Gaussian tail estimate using (12) then permits replacing \(\eta\) by \(\mu\) in the formula for \(H_B\).
This gives (7).

First spread each point \(u\) over a neighborhood that shrinks as \(u\) grows.
For \(u,z\ge0\), \(r\in\mathbb R\), put
\[
 \begin{split}
     \lambda(u)&:=2(L+1)+(1+u)^{1/5},\qquad
     k_u(r):=\tfrac12\lambda(u)e^{-\lambda(u)|r|},\\
     g(z)&:=e^{-(1+z)^{11/10}}+\int_{[0,\infty)} k_u(z-u)\,d\mu(u).
 \end{split}                                                         \tag{16}
\]
The lower bound for \(\lambda\) absorbs the possible growth of \(\mu\) in (2).
In particular the integral is finite and locally bounded, by summing on unit intervals where \(\mu([j,j+1])\le C_6 e^{Lj}\).

For a continuous test \(f\) supported in \([-R,R]\) we have
\[
    \int_0^\infty f(z-y)g(z)\,dz
                  -\int f(u-y)\,d\mu(u)=o(b(y)).                      \tag{17}
\]
The first term of \(g\) contributes \(o(b(y))\) by (2).
For \(y>R\) the inner test integral with \(k_u\) may be extended to the full line.
On \(|u-y|\le R+1\) its difference from \(f(u-y)\) tends uniformly to zero by uniform continuity and the tail \(e^{-\lambda(u)\epsilon}\) beyond any fixed distance \(\epsilon>0\).
The mass here is \(O(b(y))\).
For \(R+j<|u-y|\le R+j+1\), \(j\ge1\), the absolute value of the inner integral is at most \(\|f\|_\infty e^{-j\lambda(u)}\).
The mass divided by \(b(y)\) is at most \(C_R e^{Lj}\), by the unit interval condition and (2).
This gives a summable bound whose contribution on each fixed band tends to zero, proving (17).

The small positive first term of (16) also ensures that for each fixed \(M>0\),
\[
          \frac{g(z')}{g(z)}=1+o(1)
                  \qquad(|z'-z|\le M/z,\ z\rightarrow\infty) .        \tag{18}
\]
Indeed its own log changes by \(O_M(z^{-9/10})\).
For \(u\le2z+2\) each log kernel changes by \(O_M(z^{-4/5})\).
For \(u>2z+2\) both kernels are bounded by \(C_7 e^{-c_7 u^{6/5}}\) for large \(z\), since both distances are at least \(u/3\).
After integration the bound becomes \(C_8e^{-c_8 z^{6/5}}\) by the unit interval estimate.
This is negligible beside the first term of \(g\).

Since \(d_N=O(1/z_N)\), (17) still holds with \(g(z)\,dz\) replaced by
\[
                     \sum_{N\ge1}g(z_N)d_N\,\delta_{z_N}.
\]
In fact the integral of \(g\) on \([y-R-1,y+R+1]\) is \(O(b(y))\) by (17) with a continuous majorant.
On the contributing cells \([z_N,z_{N+1}]\) the relative error for \(g\) is uniformly \(o(1)\) by (18), and the oscillation of \(f(\cdot-y)\) is uniformly \(o(1)\).
These estimates bound the integrated error by \(o(b(y))\).

### Rounding with bounded partial sums

For \(n=N+1\ge2\) define the real number \(x_n\) by
\[
        (1-q_0)^2 q_0^n 2^{-x_n}
                   =A q^N N^{-\kappa} g(z_N).                         \tag{19}
\]
By (18), \(x_{n+1}-x_n\rightarrow\lambda_0\).
Choose \(n_0\) so that for all \(n\ge n_0\) the increments are in \([\delta,k-1]\) for some \(\delta>0\) and
\[
               0\le\lfloor x_n\rfloor\le kn-1 .
\]
The latter is possible since \(x_n/n\rightarrow\lambda_0\).

Partition these indices into maximal consecutive blocks with constant \(\lfloor x_n\rfloor\).
Each has length at most \(1+1/\delta\).
On an entire block choose either \(m(n):=\lfloor x_n\rfloor\) or \(m(n):=\lfloor x_n\rfloor+1\).
Then \(f_n:=2^{x_n-m(n)}\) belongs to \([1/2,2]\), and \(f_n-1\) is nonnegative throughout the first choice and nonpositive throughout the second.
Use the first choice if the cumulative sum of \(f_n-1\) before the block is nonpositive, and the second otherwise.
Thus
\[
             \left|\sum_{n=n_0}^M(f_n-1)\right|\le1+1/\delta
                                          \qquad(M\ge n_0).           \tag{20}
\]
Indeed within a block the sum moves monotonically toward zero until any crossing, and the overshoot is at most the block length.
Between adjacent blocks the floors increase by an integer between one and \(k-1\).
Thus the increments of \(m(n)\) are in \([0,k]\), and the initial segment can be filled from \(m(0)=0\) by such increments since \(m(n_0)\le kn_0\).

For (10) the actual \(h_N\) in (1) now equals \(f_{N+1}g(z_N)\) for \(N+1\ge n_0\).
For the test in (17) put \(a_N:=g(z_N)d_N f(z_N-y)\).
On the contributing range, including the two adjacent cells,
\[
            |a_{N+1}-a_N|\le o(1)g(z_N)d_N
\]
uniformly as \(y\rightarrow\infty\), by (18), \(d_{N+1}/d_N\rightarrow1\) and uniform continuity.
The sum of \(g(z_N)d_N\) on that range is \(O(b(y))\) by the discrete version of (17) with a majorant.
Hence \(\sum_N |a_{N+1}-a_N|=o(b(y))\).
Summation by parts using (20) gives \(\sum_{N+1\ge n_0}(f_{N+1}-1)a_N=o(b(y))\), since the test vanishes at the initial indices for large \(y\).
This proves (15).

The group and finite subgroup assertions follow from [C1228 (11)](Yin_C_A1228_v1.md#one-integral-group-ring-element).
On a compact range of \(p\)'s we can take \(q_0>\max q\) and \(k>1+\max\log_2(q_0/q)\) uniformly.
The word and denominator can then be fixed because \(m\) occurs only in the commutator relations specifying which positions are forbidden.
For a countable list use the separate rows of the [same group construction](Yin_C_A1228_v1.md#one-group-for-the-tests) simultaneously.
Each row can have its own \(q_0,k,l,A\), and all rows are available using the same finite generating set.

### Moments and oscillations

For \(0<r<p\), (7) and the convolution bound from (12) give integrability since \(b(\sqrt{\log t})\le e^{O(1+\sqrt{\log t})}\).
For \(r>p\) take \(a<d<\min(1,r-1)\).
By [C1229 (2)](Yin_C_A1229_v1.md#statement), \(w_N\mathbb E W_N^{1+d}\) tends to infinity.
Indeed the exponential gain \(\exp(N(\Lambda(d)-\Lambda(a)))\) dominates the powers of \(N\) and the loss from \(g(z_N)\ge e^{-(1+z_N)^{11/10}}\), since \(f_{N+1}\ge1/2\).
Use (14) and \(x^{1+d}\le 1+x^r\) for \(x\ge0\).

At \(r=p\) the same moment equivalent cancels \(q^N N^{-\kappa}\) exactly to leading order.
The finitely many initial moments of order \(p\) are finite by the bound before (12) with \(d>a\).
By (14) and \(1/2\le f_{N+1}\le2\), finiteness is equivalent to \(\sum_N g(z_N)<\infty\), starting at \(N=1\).
By (18) and \(\int_{z_N}^{z_{N+1}}z\,dz=v/2\), this is equivalent to \(\int_0^\infty z g(z)\,dz<\infty\).
For each \(u\ge0\),
\[
         \frac u2\le\int_0^\infty z k_u(z-u)\,dz
                                      \le u+1/\lambda(u).
\]
Use the right half of the kernel for the lower bound and its mean absolute displacement for the upper bound.
Local finiteness of \(\mu\) and the finite first moment of the extra term in (16) now give (8).
For \(b=h\) the contribution of \([y,y+1]\) to the convolution in (7) is bounded below by a positive constant times \(h(y)\), by (2).
Symmetry of the Gaussian therefore gives the relative equivalent (9).

If \(H_B\) is bounded, (12) for \(b=1\) gives the asserted uniform bound on the masses of unit intervals in each limit.
Conversely, for a given such \(\nu\) on the line put copies of \(\nu|_{[-j,j]}\) centered at \(y_j:=4j^2\), \(j\ge1\), and sum them to form \(\mu\) on the half-line.
The supporting intervals have gaps larger than one, so \(\mu\) has bounded mass on unit intervals and \(\mu_{y_j}\) tends vaguely to \(\nu\).
Apply (7) with \(b=1\) and the local uniform convergence of the convolutions to realize this limit.

Finally \(1+c\cos(\omega u)\) is the convolution with the signed density
\[
             1+c e^{\sigma^2\omega^2/2}\cos(\omega u).
\]
Indeed \(J(\omega):=\int_{\mathbb R}e^{\mathrm i\omega x}\varphi_\sigma(x)\,dx\) satisfies \(J'(\omega)=-\sigma^2\omega J(\omega)\) by integration by parts and \(J(0)=1\).
A proposed asymptotic of this form gives that local limit along \(y_j=2\pi j/\omega\).
By uniqueness the displayed density must be nonnegative, giving the bound on \(|c|\).
Conversely, when it is nonnegative, use its restriction to \([0,\infty)\) in (7) with \(b=1\).
The missing negative half-line contributes \(o(1)\), proving sufficiency including equality.

## Current assessment

[Selected decision](#decision-reviewed-depth-recovery)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T05:03 |
| status | open |
| reason | The proposed inverse theorem and realization require review of the local limits, the trace and scale constants, the approximation for singular measures and the moment test after rounding. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence, asymptotics and recovery (1)–(6), integral realization and converse (7)–(10), critical moments, common words and groups, all bounded local limits and the sharp oscillation bound. |
| argument | [Argument](#argument) | Gaussian estimates, compactness and inversion, trace comparison, smoothing and rounding, moments, local limits and oscillations. |
| dependency | [C1226](Yin_C_A1226_v1.md#decision-reviewed-logarithmic-power) | Smooth exponent functions, derivatives of the rate function and the uniform power bound (4) including depth zero. |
| dependency | [C1229](Yin_C_A1229_v1.md#decision-reviewed-amplitude) | The positive continuous amplitude and equivalent (1) on compact intervals of positive slopes, and the moment equivalent (2) at the critical and larger orders. |
| dependency | [C1228](Yin_C_A1228_v1.md#decision-reviewed-prescribed-tails) | The group and bit tests (7), interval weights (8), transfers (9), elimination and matrix units (10)–(11), with arbitrary allowed increments, fixed word and simultaneous rows. |
| dependency | [BHV08, Appendix A.3](../audits/literature/BHV08/readme.md#regular-probability-measures) | Riesz representation of a positive functional on continuous compactly supported functions on the locally compact line. |
| dependency | [BHV08, Appendix D.1](../literature/pdf/BHV08--draft-2007.pdf#page=399) | Fourier uniqueness for finite measures on the circle, used on each period of the Gaussian-weighted difference. |
| dependency | [Tao11](../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15 for the nonnegative moment and smoothing integrals with sigma-finite measures. |

### Decision reviewed-depth-recovery

| Field | Value |
| --- | --- |
| date | 2026-12-22T05:09 |
| status | proved |
| reason | The local Gaussian estimate and the exponential bound on translated mass allow inversion from any open interval. Smoothing followed by rounding with bounded cumulative error realizes the stated positive measures and preserves the critical moment test. The open candidate selector contained no earlier finding. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence, asymptotics and recovery (1)–(6), integral realization and converse (7)–(10), critical moments, common words and groups, all bounded local limits and the sharp oscillation bound. |
| argument | [Argument](#argument) | Gaussian estimates, compactness and inversion, trace comparison, smoothing and rounding, moments, local limits and oscillations. |
| dependency | [C1226](Yin_C_A1226_v1.md#decision-reviewed-logarithmic-power) | Smooth exponent functions, derivatives of the rate function and the uniform power bound (4) including depth zero. |
| dependency | [C1229](Yin_C_A1229_v1.md#decision-reviewed-amplitude) | The positive continuous amplitude and equivalent (1) on compact intervals of positive slopes, and the moment equivalent (2) at the critical and larger orders. |
| dependency | [C1228](Yin_C_A1228_v1.md#decision-reviewed-prescribed-tails) | The group and bit tests (7), interval weights (8), transfers (9), elimination and matrix units (10)–(11), with arbitrary allowed increments, fixed word and simultaneous rows. |
| dependency | [BHV08, Appendix A.3](../audits/literature/BHV08/readme.md#regular-probability-measures) | Riesz representation of a positive functional on continuous compactly supported functions on the locally compact line. |
| dependency | [BHV08, Appendix D.1](../literature/pdf/BHV08--draft-2007.pdf#page=399) | Fourier uniqueness for finite measures on the circle, used on each period of the Gaussian-weighted difference. |
| dependency | [Tao11](../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15 for the nonnegative moment and smoothing integrals with sigma-finite measures. |
| review | [R1185](../audits/reviews/Yin_R_A1185_v1.md#finding) | The mixture and operator assertions through (10), sharp amplitude bound, and the precise analytic and group inputs. |
