---
author: Yin
---

# A free determinant formula and positive averages of signed returns for paired columns

For a square matrix with one group translation in each column, a finite-dimensional optimization gives the full logarithmic determinant with independent free translations.
With positive weights on both ends of each pair the same optimization gives a formula on **every** group.
It uses only traces of powers of one matrix that propagates along reduced words.
The individual traces can grow exponentially.
A positive average of finitely many of them recovers low spectral mass with summable error on the logarithmic scale.

For torsion-free groups one can discard repetitions and use just primitive cyclic paths after handling finite components.
The resulting criterion also detects a finite negative moment at a sufficiently small prescribed order.
Doubling the pairs always permits positive weights, at the price of using repeated labels in the original group.

I obtained these results for Yin on 29 December 2026 UTC for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
The starting point is the [choice of metric in C2227](Yin_C_A2227_v1.md#choosing-the-metric-and-the-orientations).
Compare [C1815](Yin_C_A1815_v1.md#statement) for capacity bounds on a free Haar pencil, [C2053](Yin_C_A2053_v1.md#statement) for a test by primitive paths of regular bipartite graphs and [C2151](Yin_C_A2151_v1.md#statement) for unitary walks using a single reflection.
Here the weights can be unequal and the matrix of the walk can have spectrum outside the closed unit disk.

## Statement

### Free translations

Use left convolution, the summed group trace \(\mathrm t\), \(\nu(X)=\mathrm t1_{\{0\}}(|X|)\), and \(\ell(X)=\mathrm t\log |X|\) including the kernel.
Write \(\mu_X\) for the trace spectral measure of \(|X|\) and put
\[
       J(X)=\int_{(0,1]}|\log x|\,d\mu_X(x),\qquad
       J_b(X)=\int_{(0,1]} x^{-b}\,d\mu_X(x)\quad(b>0).
\]
In particular these last two quantities omit the kernel.

Use \(d\) pairs of letters \(i,\bar i\) with reversal, vectors \(a_t\in\mathbb C^d\), \(M=(a_t)_t\), and columns
\[
                       D_i=a_i+a_{\bar i}g_i .
\]
The labels \(g_i\) in a discrete group can coincide or be the identity.
Use \(D_F\) for independent free generators instead.
Let \(i(t)\) denote the pair containing \(t\), and assume
\[
  \dim\operatorname{span}\{a_t:i(t)\in I\}\ge |I|
                       \quad\text{for all sets of pairs }I.
\]
Assume strict inequality on all nonempty proper sets.
This includes the [two spaces at the minimum of C1920](Yin_C_A1920_v1.md#two-constant-spaces).
Then
\[
  \boxed{\quad
   \exp(2\ell(D_F))=
      \min_{\sum_i y_i=0}\ \max_{\substack{s_t\ge0\\s_i+s_{\bar i}=1}}
      \det\left(\sum_t e^{y_{i(t)}}s_t a_t a_t^*\right)>0 .\quad}     \tag{1}
\]
Here \(y\) is real.
If equality holds in the dimension condition on proper nonempty sets, one can compute the free logarithm by adding the answers for the strict diagonal blocks obtained by [splitting in C2227](Yin_C_A2227_v1.md#splitting-equalities-in-the-dimension-condition).
If the dimension condition fails, even the corresponding columns alone cannot be injective, by the dimension of their constant output space.

At any optimizing choice in (1), either every pair has a zero weight or all weights are positive.
In the first case the value is just the squared absolute determinant of the selected basis, one vector from each pair.

### Positive weights and arbitrary substitutions

More generally take any constant \(K>0\), real \(y\) of sum zero and strictly positive weights with \(s_i+s_{\bar i}=1\) such that
\[
           u_t=e^{y_{i(t)}/2}K^{-1/2}a_t,\qquad
           \|u_t\|=1,\qquad \sum_t s_t u_t u_t^*=I_d .               \tag{2}
\]
These conditions imply the dimension condition, possibly with equalities, by tracing the partial sums.
Write \(U=(u_t)_t,\ S=\operatorname{diag}(s_t)\), and let \(R\) take coordinate \(i\) to \(\bar i\) by \(g_i\) and \(\bar i\) to \(i\) by \(g_i^{-1}\).
Put
\[
       L=-R(U^*U-I),\qquad T=I-L,\qquad \lambda=\nu(T).
\]
A transition from \(b\) to \(\bar t\) uses \(-u_t^*u_b\) and the label transporting coordinate \(t\) to \(\bar t\), with \(t\ne b\).
In particular no transition immediately reverses the preceding step, using the formal letters.

There is a constant \(0<\alpha<1\), depending only on the data in (2), such that the following holds.
For \(n\ge1\) put
\[
 \begin{split}
      w_{nj}&=[z^{n-1}](1-z)^{\alpha-1}
                           (1-(1-z)^\alpha)^{j-1} \qquad(1\le j\le n),\\
      B_n&=\sum_{j=1}^n w_{nj} L^j,\qquad h_n=\mathrm t B_n .
 \end{split}                                                         \tag{3}
\]
The weights are nonnegative and sum to one at each \(n\).
The following bounds, and all subsequent comparison constants for (2), are uniform over groups and labels.
\[
 \begin{split}
   \lambda&=2\nu(D),\\
   \sum_{n\ge1}\frac{1}{n}
       \left|h_n-\lambda-2\mu_D((0,n^{-\alpha}])\right|&\le C,         \tag{4}\\
   \boxed{\quad 2\ell(D)=\log\det K
                   -\alpha\sum_{n\ge1}\frac{\Re h_n}{n}.\quad}        \tag{5}
 \end{split}
\]
The real series in (5) converges absolutely or tends to positive infinity.
The absolute value in (4) can be taken on the complex difference.
In particular the free value in (5) has no return term.

### Primitive paths

Suppose now that the group is torsion-free.
On the type graph of \(L\) keep only nonzero transitions.
Lift each transition by its group label from every group coordinate.
Separate the types on which the connected components of the lift, ignoring directions, are finite.
Let \(L_\infty\) be the remaining matrix and let \(\lambda_\infty=\nu(I-L_\infty)\).

For \(j\ge1\) let \(c_j\) sum the complex weights of closed \(j\)-step walks of \(L_\infty\) on types with a specified start, whose ordered label product is the identity.
Use only walks whose cyclic sequence of transitions is not a proper repetition.
Define \(v_n=\sum_{j=1}^n w_{nj} c_j\).
Then
\[
    \sum_{n\ge1}\frac{|v_n-\lambda_\infty
                                -2\mu_D((0,n^{-\alpha}])|}{n}\le C,
    \qquad
    \alpha\sum_{n\ge1}\frac{|v_n-\lambda_\infty|}{n}=2 J(D)+O(1).      \tag{6}
\]
The last comparison means two inequalities allowing infinity.
One can also take just the real part before the last absolute value.
For some \(b_0>0\) and every fixed \(0<b<b_0\),
\[
    1+J_b(D)\ \asymp_b\
                  1+\sum_{n\ge1} n^{\alpha b-1}|v_n-\lambda_\infty| . \tag{7}
\]
The same comparison holds with \(h_n-\lambda\), or with the real part of either difference.

The test (6) concerns exactly the possible unbounded negative part of the omitted logarithm when the coefficient data are fixed.
The [doubling below](#doubling-the-pairs) gives (2) for the purpose of these tests even if an original optimizer has zero weights.
In that step the free reference matrix changes.
The estimates do not show boundedness of the primitive sums in (6) for arbitrary torsion-free groups.

## Argument

### The two possibilities at a minimum

The existence of a minimizing \(y\), a maximizing \(s\) there, and a positive matrix \(K\) given by the sum in (1) follows from [C2227 (5) and its proof](Yin_C_A2227_v1.md#choosing-the-metric-and-the-orientations).
The vectors \(u_t\) then have norm at most one with equality at positive weights, and \(U S U^*=I\).
A vector of weight one is orthogonal to all other positive-weight vectors.
Thus if exactly \(k\) pairs have both weights positive, their vectors lie in the orthogonal complement of \(d-k\) orthonormal vectors.
Strictness excludes \(0<k<d\).

If \(k=0\), choose the end of weight one as the constant term in each column, multiplying the column by a group unitary if necessary.
This keeps a free generating system in the free comparison.
Normalize by left multiplication by \(K^{-1/2}\) and column factors \(e^{y_i/2}\).
After a unitary change of output basis the result on the free group is \(I-X\), where column \(i\) of \(X\) is a constant vector of norm at most one times its free generator.
The traces of all positive powers vanish.
Also \(\mathrm t|X^j|^2\le d\), since the words from distinct sequences of input letters are distinct, and the matrix of squared absolute coefficients has column sums at most one.
Here the initial input index and final output index are retained in the sum of the squared Hilbert norms of the entries.
Thus \(\mathrm t\log^+|X^j|\) is bounded.
Apply [C1865 (2)](Yin_C_A1865_v1.md#statement) with the trace divided by \(d\), obtaining \(\ell(I-X)=0\).
The product of the column factors is one.
This proves (1) in this case, using determinant multiplicativity as in [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
The value of \(\det K\) follows directly from the selected columns.

When \(k=d\), (2) holds and the proof of (5) will give (1).
For a block triangular splitting, the full logarithms add.
For example factor an upper triangular two-block matrix as the product of the diagonal matrix with just the lower diagonal block and identity above it, an upper shear with the given off-diagonal entry, and the diagonal matrix with just the upper diagonal block and identity below it.
This works even at a singular block.

### A difference of projections

Assume (2).
Define projections
\[
           P=S^{1/2}U^*U S^{1/2},\qquad
           Q=S^{1/2}(I-R) S^{1/2}.
\]
The first assertion follows from \(U S U^*=I\), the second from \(R S R=I-S\).
Both have trace \(d\).
Moreover
\[
              S^{1/2} R T S^{1/2}=P-Q .                             \tag{8}
\]
Let \(V\) have column \(i\) with entries \(I,g_i\) at \(i,\bar i\) and zero elsewhere.
Set \(D'=UV=K^{-1/2}D\operatorname{diag}(e^{y_i/2})\).
An isometry \(Z\) onto \(I-Q\) has in the same positions \(\sqrt{s_{\bar i}}I,\sqrt{s_i}g_i\).
Thus
\[
                U S^{1/2} Z=D'\operatorname{diag}(\sqrt{s_i s_{\bar i}}).
\]
The spectral measure of \(|P-Q|\) is twice the singular measure of this last square matrix.
Indeed \((P-Q)^2\) is block diagonal for \(I-Q,Q\), with blocks \((I-Q)P(I-Q)\) and \(Q(I-P)Q\).
The first has the law of \(P(I-Q)P\) on \(P\) by polar decomposition and equality of the traces of \(I-Q\) and \(P\).
The second has that same law since \(PQP\) on \(P\) and \(QPQ\) on \(Q\) have identical laws and we subtract from the corresponding identities.

Multiplication on either side by a bounded invertible changes singular values by at most fixed factors.
This follows by comparing squared moduli for left multiplication, using injective projection of one spectral space to the other and polar decomposition, and taking adjoints for right multiplication.
Consequently
\[
       \nu(T)=2\nu(D),\qquad
       2\mu_D((0,c u])\le\mu_T((0,u])\le 2\mu_D((0,C u])
                                  \qquad(u>0).                       \tag{9}
\]
Using (8) and the multiplicativity of the full determinant, the two copies of the diagonal factors exactly cancel the contribution of \(S\).
We obtain
\[
                        \ell(T)=2\ell(D)-\log\det K.                 \tag{10}
\]

### A uniform resolvent estimate on a segment

For \(0\le r<1\),
\[
      S^{1/2} R (I-rL) S^{1/2}=r P+(1-r) S-Q .
\]
The positive contraction \(Y=rP+(1-r)S\) is between \(\delta I\) and \((1-\delta) I\), where \(\delta=(1-r)\min_t s_t\).
The real part of \((I-2Q)(Y-Q)\) is block diagonal for \(I-Q,Q\) with lower bound \(\delta I\).
This gives a lower bound for the operator and its adjoint, hence
\[
                         \|(I-rL)^{-1}\|\le C/(1-r).                \tag{11}
\]
It does not require the spectral radius of \(L\) to be at most one.

### Polynomial averages from the segment

We give details using only (11) and the uniform norm bound on \(L\).
Put \(w=1-z\) and take \(r(z)=1-w^\alpha\) with the branch positive on positive \(w\).
For \(|z|<1\), \(|\arg w|<\pi/2\) and \(0<|w|<2\).
For all sufficiently small fixed \(\alpha>0\),
\[
             F(z)=(I-r(z)L)^{-1},\qquad \|F(z)\|\le C |w|^{-\alpha}. \tag{12}
\]
Indeed if \(|w|\le1\) compare with \(r=1-|w|^\alpha\) in (11).
The change in parameter is at most \(\alpha(\pi/2)|w|^\alpha\), allowing a Neumann series.
For \(1\le |w|<2\) the parameter \(r(z)\) tends uniformly to zero as \(\alpha\downarrow0\).
Choose \(\alpha<1\) once for both comparisons.

At zero the ordinary geometric expansion gives
\[
    B(z)=\sum_{n\ge1} B_n z^{n-1}=w^{\alpha-1} L F(z),\qquad
    B(z)-I/w=-w^{-1} F(z) T .
\]
The two factors defining the scalar weights in (3) have nonnegative coefficients by the binomial series.
Summing over \(j\ge1\) gives \(1/w\).
We claim
\[
  \|B_n\|\le C,\qquad
  \|T B_n\|\le C n^{-\alpha},\qquad
  B_n-I=E_n T,\quad \|E_n\|\le C n^\alpha .                          \tag{13}
\]
Indeed \(F'=r'F L F\) gives \(\|F'\|\le C|w|^{-1-\alpha}\).
The identity \(T F=I-w^\alpha L F\) shows that \(T F\) is bounded and its derivative is \(O(|w|^{-1})\).
Thus the derivatives of \(B(z)\) and \(T B(z)\) are \(O(|w|^{-2})\) and \(O(|w|^{\alpha-2})\).
For \(\beta>1\) the circle mean of \(|1-z|^{-\beta}\) on radius \(1-1/n\) is \(O_\beta(n^{\beta-1})\) for \(n\ge2\), by comparison with the integral of \((n^{-1}+|\theta|)^{-\beta}\) on \([-\pi,\pi]\).
Apply the Cauchy coefficient formula there to these two derivatives and divide by \(n-1\).
For \(E_n\) apply it directly to \(-w^{-1}F(z)\).
This proves (13), including \(n=1\) by adjusting constants.

### Spectral mass and the logarithm

For any spectral projection \(f\) of \(|T|\), the last bound of (13) gives
\[
       |\mathrm t((B_n-I)f)|\le C n^\alpha \mathrm t(|T|f).
\]
On a spectral set bounded away from zero instead write \(f=f|T|^{-1}|T|\) using the restricted inverse.
Taking the polar isometry of \(T\) out of \(T B_n\) in (13) yields
\[
                 |\mathrm t(f B_n)|\le C n^{-\alpha}\mathrm t(f|T|^{-1}).
\]
In each estimate we used the absolute bound for a trace pairing with a positive operator.
On the kernel \(B_n\) acts by the identity.
Splitting at \(n^{-\alpha}\) now gives
\[
 \left|h_n-\lambda-\mu_T((0,n^{-\alpha}])\right|
       \le C\int_{x>0}\min(n^\alpha x,(n^\alpha x)^{-1})\,d\mu_T(x).
                                                                      \tag{14}
\]
For each \(x>0\) the sum of the integrand with weights \(1/n\) is uniformly bounded, by splitting at \(x^{-1/\alpha}\).
Also multiplying a cutoff by a fixed positive scalar changes the corresponding count by a summable amount with these weights, uniformly over measures of bounded mass.
Indeed for each \(x\) only an interval with bounded endpoint ratio in \(n\) can contribute.
This proves (4) by (9) and shows \(h_n\to\lambda\) by dominated convergence in (14).

For real \(0\le z<1\), differentiation along the invertible path gives
\[
        \ell(I-r(z)L)=-\alpha\sum_{n\ge1}\frac{z^n}{n}\Re h_n .
\]
The derivative is \(-\Re\mathrm t(r' L F)\), by differentiating the traced logarithm of the positive squared modulus and dividing by two.
This differentiation follows locally by rescaling the positive invertible and using the norm convergent logarithm series and cyclicity.
The left side tends to \(\ell(T)\).
To see this, ordered singular values change by at most \((1-r)\|L\|\) from those of \(T\), by the spectral subspace comparison used for (9).
They are also at least \(c(1-r)\) by (11).
Combining gives a lower bound by a fixed positive multiple of the corresponding singular values of \(T\).
For finite full logarithm this gives dominated convergence, and otherwise the uniform upper bound and Fatou's lemma give the limit.
By (4) the negative part of the series of real coefficients divided by \(n\) is summable.
Taking the limit in the series and using (10) proves (5).
For free generators every positive power of \(L\) has trace zero, since every path has a nonempty reduced word.
This completes (1).

### Small negative moments

Here and below the same estimates hold on taking real parts of the traces.
For \(0<b\le1/2\) and \(x>0\) write
\[
           H_N(x)=\sum_{1\le n\le N,\ n\le x^{-1/\alpha}}
                                   n^{\alpha b-1}.
\]
Uniformly in \(b,N,x\),
\[
 \sum_{n=1}^N n^{\alpha b-1}\min(n^\alpha x,(n^\alpha x)^{-1})
                  \le C_\alpha(1+b H_N(x)).                         \tag{15}
\]
For \(x>1\) use the convergent sum of \(n^{-1-\alpha/2}\).
Otherwise put \(y=x^{-1/\alpha}\).
Summing the two powers on either side of \(y\) bounds the left side by \(C_\alpha\min(N,y)^{\alpha b}\).
Integrating the decreasing function \(t^{\alpha b-1}\) up to \(\min(N,y)\) gives the claimed comparison.

Multiply (14) by \(n^{\alpha b-1}\), use the reverse triangle inequality on the absolute values, and sum through \(N\).
The difference between \(\sum_{n\le N}n^{\alpha b-1}|h_n-\lambda|\) and \(\int_{x>0}H_N(x)\,d\mu_T(x)\) is bounded in absolute value by
\(C'(1+b\int_{x>0}H_N(x)\,d\mu_T(x))\) with \(C'\) independent of \(b\).
For \(C'b<1/2\) absorb the last term before letting \(N\) increase.
For fixed \(b\), \(1+H_\infty(x)\) is comparable to \(x^{-b}\) on \(0<x\le1\) by the same integral comparison.
Using (9) proves (7) for \(h_n-\lambda\).
At order zero the harmonic sum through \(x^{-1/\alpha}\) is \(\alpha^{-1}|\log x|+O(1)\) on that interval, giving the logarithmic formula for \(h_n-\lambda\) by (4).

### Removing repetitions

In a finite connected component of the undirected lift there is at most one site per type.
Indeed a right translation between two sites of one type would stabilize the component, and a nonidentity translation has infinite order.
The types of the component form a whole component of the finite type graph, and all its translates give the corresponding lift.
Choosing these sites as representatives removes the group labels by a diagonal unitary change.
Hence the finite part of \(L\) is, up to unitary conjugacy, one of finitely many constant matrices.
The corresponding \(T\) has all positive singular values bounded below uniformly.
By (14) restricted to this part, its contribution to \(h_n\) differs from its kernel dimension by \(O(n^{-\alpha})\).
The resolvent and polynomial bounds used in (14) restrict to each block.

On the other types let \(W_{ij}\) be the squared modulus of the constant coefficient from \(j\) to \(i\) in \(L_\infty\), zero for a missing transition.
Write \(\widehat s_i=s_{\bar i}\), using the original weights even if the reverse state lies in another component.
Then
\[
                        W s=s,\qquad W^{\mathsf T}\widehat s=\widehat s .
\]
Indeed in the full matrix the sum over all columns for row \(i\) with weights \(s_j\) is \(u_{\bar i}^*U S U^*u_{\bar i}=1\) before removing the term \(s_{\bar i}\).
The column calculation is identical with the reversed weights, and restriction to components preserves the equalities.
Make a Markov chain by using transition probability
\[
                  p_{ji}=\widehat s_i W_{ij}/\widehat s_j
                          \quad\text{from }j\text{ to }i.
\]
It has stationary weights \(\pi_j=s_j\widehat s_j\), also on the lift with the same weights at every translate.
On a closed path its probability product is the squared absolute value of the original path weight.

Let \(A_m\) be the sum over these types of the \(m\)-step return probabilities on the lift, at group coordinate one.
We claim
\[
                            \sum_{m\le N} A_m\le C\sqrt N
                                      \qquad(N\ge1).                 \tag{16}
\]
Here is a direct proof allowing arbitrary real transition probabilities from the fixed system.
Let \(P_0\) be the Markov operator on functions on the lift in the Hilbert space with weights \(\pi\).
It is a contraction by stationarity and Cauchy–Schwarz.
Write \(H=(P_0+P_0^*)/2\).
For \(1/2\le u<1\) one has
\[
                 \Re (I-uP_0)^{-1}\le(I-uH)^{-1}.
\]
Conjugate \(I-uP_0\) on both sides by \((I-uH)^{-1/2}\).
The result is identity plus a skew-adjoint operator, whose inverse has real part at most identity.

Every vertex lies on an infinite simple ray starting there, by local finiteness and infinitude of its undirected component.
The form of \(I-uH\) controls, up to fixed factors, \((1-u)\|f\|^2\) and the sum of squared differences on this ray.
Indeed the form of \(I-H\) is half the sum of squared differences with weights \(\pi_j p_{ji}\) over the directed transitions, uniformly positive on their support.
For a ray \(x=x_0,x_1,\ldots\), telescoping \(|f(x_h)|^2\) and using Cauchy–Schwarz gives
\[
        |f(x)|^2\le C\|f\|
                \left(\sum_h|f(x_{h+1})-f(x_h)|^2\right)^{1/2}.
\]
Thus the diagonal of \((I-uH)^{-1}\) on normalized point vectors is bounded by \(C(1-u)^{-1/2}\), by the variational formula for the squared norm of evaluation in this form.
The same upper bound holds for the generating series of returns by the preceding real-part inequality.
Taking \(u=N/(N+1)\) proves (16).

Write \(e_m=\mathrm t(L_\infty^m)-c_m\).
If a repeated path returns, the group product on its primitive period has finite order and thus is the identity.
Each primitive returning path has absolute weight at most a fixed \(\eta<1\).
Indeed either all transition probabilities on the path are one or at least one is smaller than one by a fixed gap from the finite probability list.
In the first case its types form a deterministic cycle with no exits, and stationarity with strictly positive weights excludes incoming transitions from outside.
The primitive period then goes once around this cycle, giving a finite component since it returns on the lift.
This was excluded.
Reading the first period from the specified start counts every repeated walk, so
\[
        |e_m|\le\sum_{\substack{h j=m\\ h\ge2}}\eta^{h-2}A_j,
          \qquad
        \sum_{m\ge1} m^{b-1}|e_m|\le C_b\quad(0\le b<1/2).           \tag{17}
\]
The second inequality follows by summing (16) over dyadic intervals with the indicated weights.

For \(0\le b<1/2\), the nonnegative coefficients in (3) satisfy
\[
           \sum_{n\ge j} n^{\alpha b-1} w_{nj}\le C_{\alpha,b} j^{b-1}.
\]
Indeed \(\int_0^1 z^{n-1}(1-z)^{-\alpha b}\,dz\ge c n^{\alpha b-1}\) by integrating over \(1-1/n\le z\le1\).
Use the generating series, then set \(r=1-(1-z)^\alpha\).
The resulting integral is
\(\alpha^{-1}\int_0^1 r^{j-1}(1-r)^{-b}dr\le C_{\alpha,b}j^{b-1}\)
by exponential comparison for \(j\ge2\), treating \(j=1\) directly.
Together with (17) and the finite part estimate this bounds
\(\sum_n n^{\alpha b-1}|(h_n-\lambda)-(v_n-\lambda_\infty)|\).
This proves (6) and (7).

### Doubling the pairs

Let \(M\) be any constant \(d\)-by-\(2d\) matrix of row rank \(d\) without any assumption on its column pairs.
Write \(M_0=(M M^*)^{-1/2}M\).
Complete its rows to a unitary by a matrix \(N_0\) of \(d\) rows.
Let \(E\) be the diagonal sign equal to one at \(i\) and minus one at \(\bar i\).
Use two copies of the original alphabet and take
\[
             \widetilde U=
              \begin{pmatrix}M_0&M_0\\N_0 E&-N_0 E\end{pmatrix}.
\]
Every column has norm one and \(\widetilde U\widetilde U^*=2I\), by the orthogonal completion.
Thus (2) holds with \(K=I,\ y=0,\ S=I/2\), using \(\widetilde U\) itself for the coefficient matrix.
Assign identical group labels on both copies.
An orthogonal change on the input copies gives the direct sum of \(\sqrt2 M_0 V\) and \(\sqrt2 N_0 E V\).
Their singular laws coincide.
Indeed \(V/\sqrt2,E V/\sqrt2\) have complementary images and are isometries, as do \(M_0^*,N_0^*\).
The two opposite compressions have equal singular laws by the projection calculation after (8), using the image of \(M_0^*\) for \(P\) and that of \(EV\) for \(Q\).
Thus the logarithmic and small moment tests for this larger matrix apply to \(M V\) up to fixed factors on singular values and duplication of the trace.
The two copies use independent letters only when computing the new free reference.

### Exponential growth before averaging

Take \(d=2,\ K=I,\ y=0\) and
\[
 u_1=e_1,\quad u_{\bar1}=e_2,\qquad
 u_2=(1,2)^{\mathsf T}/\sqrt5,\quad
 u_{\bar2}=(1,-2)^{\mathsf T}/\sqrt5.
\]
The weights \(s_1=4/5,\ s_2=1/2\) and their complements satisfy (2).
Use a generator \(g_1\) of the infinite cyclic group and \(g_2=1\).
Then \(D\) is boundedly invertible, with columns \(e_1+g_1 e_2\) and \(2 e_1/\sqrt5\).
For any unit circle value of \(g_1\), ordinary determinants give
\[
      \det(I-z L)
       =\det\big(I+z U R U^*+z^2(U U^*-I)\big)
       =(1-3z/5)^2+16z^4/25 .
\]
Indeed factor \(I-zR\) from \(I-zR+z R U^* U\), use \((I-zR)^{-1}=(I+zR)/(1-z^2)\), and move the rectangular factors inside the remaining determinant.
The reciprocal roots solve \(\xi^2-3\xi/5\pm4\mathrm i/5=0\).
One has modulus greater than one, since the square root of \(9/25+16\mathrm i/5\) with positive real part has real part greater than \(13/10\) and squared modulus greater than \(16/5\).
The logarithmic derivative of the displayed polynomial therefore has radius of convergence below one at zero.
It generates the negatives of the power traces, the same on every circle fiber.
Hence \(\limsup_j|\mathrm t L^j|^{1/j}>1\), although the averaged series in (5) converges absolutely.

## Current assessment

[Selected decision](#decision-reviewed-free-and-averaged)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T02:59 |
| status | open |
| reason | The argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact free logarithm, arbitrary substitutions at positive weights, harmonic and moment tests for primitive paths and doubling. |
| argument | [Argument](#argument) | Optimizing choices, projections, the segment estimate, polynomial averages, weighted summation, the lift, doubling and the example. |
| dependency | [C2227](Yin_C_A2227_v1.md#decision-reviewed-edge-estimates) | Existence of the optimizing metric and endpoint weights, their identities and the indicated splitting on tight sets. |
| dependency | [C1865](Yin_C_A1865_v1.md#decision-reviewed-integrated-tail) | Formula (2) at sublinear positive logarithms for the free matrix when each pair selects one end. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity of the full determinant including zero and unit value on shears. |
| support | [C1920](Yin_C_A1920_v1.md#decision-reviewed-completions) | Strict paired dimensions at the specified minimum. |
| support | [C1815](Yin_C_A1815_v1.md#decision-reviewed-sharp-capacity) | Comparison with general capacity bounds for a free Haar pencil. |
| support | [C2053](Yin_C_A2053_v1.md#decision-reviewed-primitive-walks) | Comparison with the earlier primitive test for regular bipartite graphs. |
| support | [C2151](Yin_C_A2151_v1.md#decision-reviewed-reflection-walks) | Comparison with the test by a fixed reflection. |

### Decision reviewed-free-and-averaged

| Field | Value |
| --- | --- |
| date | 2026-12-29T03:03 |
| status | proved |
| reason | R2196 verifies the optimization, the logarithmic identity, the moment comparison and the uniform error after discarding repetitions. The sums for arbitrary torsion-free labels remain to be controlled. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact free logarithm, arbitrary substitutions at positive weights, harmonic and moment tests for primitive paths and doubling. |
| argument | [Argument](#argument) | Optimizing choices, projections, the segment estimate, polynomial averages, weighted summation, the lift, doubling and the example. |
| dependency | [C2227](Yin_C_A2227_v1.md#decision-reviewed-edge-estimates) | Existence of the optimizing metric and endpoint weights, their identities and the indicated splitting on tight sets. |
| dependency | [C1865](Yin_C_A1865_v1.md#decision-reviewed-integrated-tail) | Formula (2) at sublinear positive logarithms for the free matrix when each pair selects one end. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity of the full determinant including zero and unit value on shears. |
| support | [C1920](Yin_C_A1920_v1.md#decision-reviewed-completions) | Strict paired dimensions at the specified minimum. |
| support | [C1815](Yin_C_A1815_v1.md#decision-reviewed-sharp-capacity) | Comparison with general capacity bounds for a free Haar pencil. |
| support | [C2053](Yin_C_A2053_v1.md#decision-reviewed-primitive-walks) | Comparison with the earlier primitive test for regular bipartite graphs. |
| support | [C2151](Yin_C_A2151_v1.md#decision-reviewed-reflection-walks) | Comparison with the test by a fixed reflection. |
| review | [R2196](../audits/reviews/Yin_R_A2196_v1.md#finding) | Independent review of the entire argument, including all limits, the seven cited project inputs, the doubling and the example. |
