---
author: Yin
---

# Almost identical indicators, different ranks and escaping eigenvalues

<a id="statement"></a>
## Changing a real probability at a resonance

Use the [centered indicator model (1)](Yin_C_F0809_v1.md#statement) for [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) with common probability \(p=d/n\), real symmetric letters and zero diagonals.
Use the [realization (29)](Yin_C_F0811_v1.md#third) with the actual Moore–Penrose convention, including the affine chain (14) and [bases (15)](Yin_C_F0810_v1.md#border).
Write \(R_n=D(W)-C(W)Q(W)^\dagger B(W)\) and hats for the second model.
Count eigenvalues with multiplicity and mass \(1/n\), using the free Brown probability with the original trace.
Denote by \(q\) the denominator order in channels.

We give pairs of deterministic probabilities for which the indicator arrays can be made identical eventually almost surely, and the difference of the expected degrees is below \(e^{-n^2}\).
Both nullities grow and their difference grows.
At the fixed drift \(\sqrt[3]{2}\) in (29) the model with the smaller kernel has the weak limit through all sizes but [at least one escaping eigenvalue as in (33)](#near).
For almost every fixed drift we also determine [the number on this logarithmic scale](#many) and the main term of the ordinary disk average.
This concerns [Axis C](../tasks/Yin_T_F0012_v4.md#axis-c-modes) even on a model with a bounded free inverse.
For the resonant model itself we have an obstruction to the specified first matching, leaving its spectral conclusion open here.

For comparison we verify [growing nullity](#singular) and [limitations of the earlier channel tests](#limits) also on the [first example (18)–(19)](Yin_C_F0810_v1.md#all-degrees) and [the second example (22)](Yin_C_F0810_v1.md#integer).
Use the same lettering and equation numbers from these examples, in particular [the stable readings (16)–(17)](Yin_C_F0810_v1.md#read).
A development agent for Yin obtained the rank and spectral estimates and the channel comparisons on 2026-12-27.

<a id="argument"></a>
<a id="near"></a>
## The same singular realization at arbitrarily close probabilities

Here is a test of replacing a degree by an almost equal degree passing the local kernel condition.
Use exactly the realization (29) including the specified real cubic drift.
Allow any integers
\[
           k=k_n\longrightarrow\infty,\qquad
                   k\le (\log n)^{1/3}/10 ,
\]
so the divergence of \(d=np\) can be arbitrarily slow.
Use \(np(1-p)=k^2,\ 0<p\le1/2\) as in (28).
Choose deterministic \(\hat d>d\) with
\[
     0<\hat d-d<e^{-n^2},\qquad \hat p=\hat d/n,\qquad
              \hat\lambda=\sqrt{n\hat p(1-\hat p)}
                              \ \text{transcendental}.                \tag{32}
\]
The radical is strictly increasing on this interval for large \(n\), so countability of the algebraic numbers permits the choice, even with arbitrarily smaller positive upper bounds.
Write hats for the second model.
Use the same uniforms per indicator to couple the two arrays within size.
Thus the probability of any disagreement of the indicators is at most \(57 n^2|\hat p-p|\), a summable bound.
The matrices themselves still use the respective parameters in both values of the standardized entries.
Almost surely eventually
\[
             \max_j\|\widehat W_j-W_j\|\le e^{-n^2+O(\log n)}
\]
by differentiation of the two entry values in (1), whose derivatives are polynomially bounded on the indicated interval.

In every such coupling, with arbitrary coupling over sizes, almost surely eventually the first model fails the specified [matching equations](Yin_C_F0811_v1.md#failure) and the second has \(\beta=0\) on the full kernel.
The latter therefore satisfies the spectral conclusions of (29), including almost sure weak Brown convergence, convergence of the means and the centered norm estimates, with no restriction on the coupling over the sizes.
In fact the calculation of [the two adjacent stars](Yin_C_F0811_v1.md#two-stars) applies with fourteen letters also for these \(k\), since the mean has logarithm
\[
                  \log n-28 k^3+o(\log n)
\]
and the same concentration proof is summable.
For the second model the [component calculation](Yin_C_F0811_v1.md#classify) even gives \(y=0\) in every kernel vector.
Thus the two kernels of the denominators are different on the identical indicators.
The second right kernel is contained in the first, since with \(y=0\) the equations \(T(x,0)^{\mathsf T}=0\) use only differences with common rescaling.
The two-star vectors of the first model have linearly independent \(y\) coordinates for the different components.
In particular the nullity loss from the first to the second is at least \(n^{1-28/1000+o(1)}\), and at least \(n^{1-o(1)}\) if \(k=o((\log n)^{1/3})\).
Both nullities still tend to infinity as [verified below](#singular).

We will show, on the same eventual events,
\[
 \begin{split}
       \log(1+\|R_n\|)&=O(n\log n),\\
       \log\max_{\zeta\in{\rm spec}(\widehat R_n)}|\zeta|
                              &\ge 2n^2-O(n\log n).                   \tag{33}
 \end{split}
\]
Moreover the unit disk averages of the uncentered empirical log potentials differ by at least \(2n-O(\log n)\), with the larger average for the second model.
Indeed the unit disk average of \(\log|z-\zeta|\) is \(\log|\zeta|\) for \(|\zeta|\ge1\) and \((|\zeta|^2-1)/2\) for the other points, by the circular mean formula followed by radial integration.
Use one eigenvalue attaining the second bound in (33) with weight \(1/n\), and the lower bound \(-1/2\) for the others.
For the first model the [product bound below](#trace) gives an upper bound \(O(\log n)\) after normalization by \(n\).
An arbitrarily small perturbation of these probabilities therefore need not preserve even the order of the disk averages.
This distinction does not by itself compare the two empirical probabilities in the weak topology.

<a id="trace"></a>
### A large coefficient of the trace

For the first bound of (33), \(W_j=(M_j-p(\mathbf1\mathbf1^{\mathsf T}-I))/k\).
The number \(np\) is an algebraic integer satisfying \(x^2-nx+n k^2=0\).
Thus the entries of \(nk Q(W)\) are algebraic integers in a field of degree at most two with conjugate moduli polynomial in \(n\).
A nonzero minor of maximal rank in \(Q(W)\) has modulus at least \(e^{-C n\log n}\), by the field norm of its cleared determinant and expansion over the permutations.
The product of all positive singular values dominates that minor modulus by the exterior power norm, and each singular value is polynomially bounded.
Thus, in decreasing singular order, \(\sum_i\log^+ s_i(Q(W)^\dagger)=O(n\log n)\) by reciprocal pairing on the positive values, with zero terms on the kernel.
This proves the first inequality of (33), since \(\|B\|,\|C\|,\|D\|\) are polynomially bounded.
For \(|z|\le1\) the variational bound
\[
        s_i(R_n-z)\le 1+\|D\|+\|C\|\|B\|s_i(Q(W)^\dagger)
                 \qquad(1\le i\le n)
\]
follows by approximation of \(Q(W)^\dagger\) by a matrix of rank less than \(i\).
Taking logarithms of the product gives \(n^{-1}\log|\det(R_n-z)|\le O(\log n)\), including the convention at a zero.
This proves the claimed upper bound for the unit disk average.

For the second model use a variable \(u\) in both positions of the cubic drift, keeping the denominator fixed, and write \(f(u)=\operatorname{Tr}\widehat R_n(u)\).
The coefficient of \(u^2\) is
\[
                          -\operatorname{Tr}\big(
                              I_y^*\widehat Q^\dagger I_y\big),       \tag{34}
\]
where \(I_y\) inserts the \(n\) coordinates of the second slot in the leading block of the denominator.
In the following computation use \(J_y\) for the same insertion into the **two** inputs of \(\widehat T\).
We claim
\[
             -I_y^* \widehat Q^\dagger I_y
                 = J_y^*(\widehat T^*\widehat T)^\dagger J_y .
\]
Indeed \(J_y v\perp\ker\widehat T\) for every \(v\), by the vanishing of the second coordinate on that kernel.
Solving \(\widehat Q b=I_y v\) forces the last three identity slots of \(b\) to be zero by triangularity.
On the eight leading slots, writing \(b=(b_1,b_2)\) with two and six coordinates respectively, one has
\[
              \widehat T^* b_2=J_y v,\qquad b_2=-\widehat T b_1 .
\]
The unique solution perpendicular to \(\ker\widehat Q\) has
\(b_1=-(\widehat T^*\widehat T)^\dagger J_y v\).
This proves the claim without any estimate on the norm of the coupling to the identity slots.

On an indicated two-star component use the column \(\varphi=(x,y)\) from (28).
Then
\[
             \|\widehat T\varphi\|
                  =\sqrt{2k}\,|1-k/\hat\lambda|
                  \le e^{-n^2+O(\log n)}.
\]
Only the second equation on the leaves remains, because the common scalar multiplier of the indicator differences is now \(1/\hat\lambda\).
At a leaf \(h\) we have \(|(J_y e_h)^*\varphi|=1\).
By \(J_y e_h\perp\ker\widehat T\) and the singular value decomposition,
\[
             1\le \big\|((\widehat T^*\widehat T)^\dagger)^{1/2}
                          J_y e_h\big\|\ \|\widehat T\varphi\| .
\]
Since (34) is the trace of a positive matrix, it is at least \(\exp(2n^2-O(\log n))\).

<a id="cubic"></a>
### Preventing cancellation at the fixed drift

We include details because the other two trace coefficients could be large and of opposite signs.
For \(w=\sqrt{p/(1-p)}\), use the common Laurent representation of the entries with the indicators fixed
\[
              W_j(w)=\frac{(w+w^{-1})M_j
                            -w(\mathbf1\mathbf1^{\mathsf T}-I)}{\sqrt n}.
\]
Write \(w_0=\sqrt{p/(1-p)}\) for the first parameter value and \(\hat w\) for the second.
Thus \(0<\hat w-w_0\le e^{-n^2+O(\log n)}\).
Here \(k w_0^2-\sqrt n\,w_0+k=0\), since \(w_0+w_0^{-1}=\sqrt n/k\).
Consequently \(k w_0\) is an algebraic integer with all conjugates of polynomial modulus, and the degree of the field \(F=\mathbb Q(\sqrt n,w_0)\) is a power of two at most four.

Let \(N=qn\), \(\nu=\dim\ker\widehat Q\) and write \(Q(w)\) for the denominator at the displayed Laurent tuple.
Use coefficient extraction in a formal variable \(t\) to form
\[
 \begin{split}
     b(w)&=[t^\nu]\det(Q(w)^{\mathsf T}Q(w)+tI),\\
     V(w)&=[t^\nu]\operatorname{adj}(Q(w)^{\mathsf T}Q(w)+tI)
                                                    Q(w)^{\mathsf T}.
 \end{split}
\]
At \(\hat w\), \(b(\hat w)>0\) and \(\widehat Q^\dagger=V(\hat w)/b(\hat w)\).
Indeed the denominator at this point has lowest nonzero degree \(\nu\) by the singular value decomposition, and the quotient before extraction tends entrywise to the pseudoinverse as \(t\downarrow0\).
The same extraction at \(w_0\) need not give the pseudoinverse there.

With \(D(w),B(w,u),C(w,u)\) denoting the other evaluated blocks, put
\[
        P(w,u)=(nw)^{2N+2}
              \operatorname{Tr}\big(D(w)b(w)-C(w,u)V(w)B(w,u)\big)
                        =\sum_{j=0}^2 u^j P_j(w).
\]
Thus \(f(u)=P(\hat w,u)/((n\hat w)^{2N+2}b(\hat w))\).
The \(P_j\) have degree \(O(n)\) in \(w\) and coefficients in \(\mathbb Z[\sqrt n]\), with conjugate moduli at most \(\exp(O(n\log n))\).
In fact \(nw\) clears each affine entry with degree at most two, and there are at most \(2N+2\) such factors per term.
Each determinant or adjugate uses at most \(N!\) permutations, with only polynomially many choices per matrix factor in the entry products.
These bounds hold for every choice of indicator pattern and of the extracted index.

Expand \(P_j(w)=\sum_h a_{jh}(w-w_0)^h\).
For a fixed sufficiently large integer \(C\), \(k^{Cn} a_{jh}\) are algebraic integers in \(F\), all conjugates still bounded by \(e^{O(n\log n)}\) by binomial expansion.
The numbers \(1,u_0,u_0^2\) are linearly independent over \(F\), since adjoining the real cubic root of two must have degree three over \(F\) by the tower law and the degree of \(F\).
Take the first \(h\) at which some \(a_{jh}\) is nonzero.
Such an index exists by (34).
Then \(\sum_j u_0^j a_{jh}\ne0\) and its modulus is at least \(e^{-C'n\log n}\), by the integer norm after the same clearing in the extension of degree at most twelve over \(\mathbb Q\).
All higher coefficients have the upper bound \(e^{O(n\log n)}\).
Consequently, for \(\delta=\hat w-w_0\),
\[
             |P(\hat w,u_0)|\ge e^{-O(n\log n)}\delta^h,\qquad
                 |P_2(\hat w)|\le e^{O(n\log n)}\delta^h .
\]
The first inequality uses the upper bound on \(\delta\) to sum the later terms and absorb them into half the leading modulus.
The common denominator now gives \(|f(u_0)|\ge e^{-O(n\log n)}[u^2]f(u)\).
Using (34) and \(|\operatorname{Tr}\widehat R_n|\le n\max_{\zeta\in{\rm spec}(\widehat R_n)}|\zeta|\) proves (33).

<a id="many"></a>
### The number and size of the escaping eigenvalues for almost every fixed drift

There is a stronger statement when the fixed cubic \(u_0\) in the two positions of \(B,C\) is replaced by a common fixed \(u\in[0,1]\) outside a Lebesgue null set.
The null set can depend on the deterministic parameter sequences.
This change preserves all the channel, kernel and spectral arguments for (29), since only the invertibility of the substituted numerator over the level field was needed for the drift.
That scalar Schur complement still has coefficient \(-1\) on \(z\).
Keep the parameters in (32) and write
\[
        L=\log(1/|\hat\lambda-k|),\qquad
                  r=\dim\ker Q(W)-\dim\ker\widehat Q .
\]
Then \(L\ge n^2-O(\log n)\), \(r\ge n^{1-28/1000+o(1)}\) and \(r=o(n)\) almost surely eventually, the upper estimate following already from the [small support bound](Yin_C_F0811_v1.md#small-support).
Order the eigenvalues \(\zeta_i\) of \(\widehat R_n(u)\) by decreasing modulus.
For almost every such fixed \(u\), almost surely through all sizes with any of the stated couplings we have
\[
 \begin{split}
        &\sum_{i=1}^{r}\log|\zeta_i|=(2+o(1))rL,\qquad
              \max_i\log|\zeta_i|\le2L+O(n\log n),\\
        &\frac{1}{\pi}\int_{|z|\le1}
               \frac1n\log|\det(\widehat R_n(u)-z)|\,d^2z
                                      =(2+o(1))\,\frac{rL}{n}.          \tag{35}
 \end{split}
\]
In particular for each \(0<\epsilon<2\) at least \((1-o(1))r\) eigenvalues have log modulus at least \((2-\epsilon)L\).
The null set of drifts can be chosen before the coupling over sizes.

For the proof assume the indicators agree and use the good events above.
Let \(K_0=\ker T,\ K_1=\ker\widehat T\) on the two inputs in (29), and use \(J_y\) as in (34).
Then \(K_1=K_0\cap\ker J_y^*\), and \(r=\dim J_y^* K_0\).
Indeed the extra four equations are multiplied by a common scalar when the degree changes, and only the drift on the second coordinate distinguishes the first two equations after that scaling.
More explicitly let \(\mathcal T(t)\) be the pencil on these inputs obtained by replacing the normalized differences in \(T\) by the indicator differences and the single identity by \(t I\).
Then \(T=\mathcal T(k)/k,\ \widehat T=\mathcal T(\hat\lambda)/\hat\lambda\).
Write \(I_y'\) for the corresponding insertion into the second of the six output slots of \(T\).
For \(v\in K_0\),
\[
                       \mathcal T(\hat\lambda)v
                           =(\hat\lambda-k) I_y' J_y^*v.              \tag{36}
\]
The condition \(J_y^* K_1=0\) was proved on the second model.

Put \(H=J_y^*(\widehat T^*\widehat T)^\dagger J_y\).
For any \(z_0=J_y^*v\), \(v\in K_0\), the same singular value inequality as at a leaf gives
\[
          \|z_0\|^2
             \le (z_0^* H z_0)^{1/2}
                        \frac{|\hat\lambda-k|}{\hat\lambda}\|z_0\|.
\]
It follows from the variational principle that \(H\) has at least \(r\) eigenvalues at least \(\hat\lambda^2 e^{2L}\).
The coefficient of \(u^2\) in the whole matrix \(\widehat R_n(u)\) equals \(H\) by (34).
Let \(e_r(M)\) denote the sum of principal minors of order \(r\), equivalently the \(r\)-th elementary symmetric function of the eigenvalues by determinant expansion.
The polynomial \(f_r(u)=e_r(\widehat R_n(u))\) has degree \(2r\) and leading coefficient \(e_r(H)\ge e^{2rL}\) eventually, since \(H\) is positive and \(\hat\lambda>1\).
Off the real intervals of radius \(e^{-n}\) about the real parts of its roots we obtain
\[
      e^{2rL-2rn}\le |f_r(u)|
                        \le\binom nr\prod_{i=1}^r|\zeta_i| .           \tag{37}
\]
For each pair of indicator patterns on these good events the interval union has length at most \(4n e^{-n}\).
The bound is summable also after averaging over the within-size uniform coupling.
By Tonelli's theorem, for almost every real \(u\in[0,1]\) the sum of the probabilities of exception jointly with these good events is finite.
This gives (37) eventually almost surely for each such \(u\) and every coupling across sizes.

We give an upper estimate at the same scale.
Use \(B_n=e^{C n\log n}\) below with \(C\) enlarged by fixed factors as necessary.
Every integer matrix of order or dimensions \(O(n)\) with polynomially bounded entries has inverse on its nonzero singular spaces of norm at most \(B_n\), by a nonzero maximal minor and the bound on the other singular values.
This applies to \(\mathcal T(k)\) and to its vertical stack with \(J_y^*\).
For \(v\perp K_1\) let \(v_0\) be its orthogonal projection onto \(K_0\), so \(v_0\perp K_1\), and put \(v_1=v-v_0\).
It follows that
\[
                  \|v_0\|\le B_n\|J_y^*v_0\|,\qquad
                  \|v_1\|\le B_n\|\mathcal T(k)v_1\| .
\]
Take \(s=\|\mathcal T(\hat\lambda)v\|\).
Then \(\|v_1\|\le B_n(s+e^{-L}\|v\|)\).
The first two rows of \(\mathcal T(k)\) form [the selfadjoint matrix (27)](Yin_C_F0811_v1.md#threshold) on the whole sample with \(\lambda=k\).
Thus the pair of output coordinates given there by \(v_0\) is a left null vector of \(\mathcal T(k)\) after extending by zero on the four extra rows.
Testing \(\mathcal T(\hat\lambda)v\) on this vector gives
\[
          e^{-L}|\langle J_y^* v_0,J_y^*v\rangle|
                                      \le \|v_0\|s .
\]
If \(J_y^*v_0\ne0\), division by its norm gives
\(\|J_y^*v_0\|\le B_n e^L s+\|v_1\|\).
This bound is automatic when the norm is zero.
Substituting in the bound for \(v_0\), the total coefficient on \(\|v\|\) to absorb is at most \((B_n+1)B_n e^{-L}=o(1)\).
Therefore \(\|\widehat T^\dagger\|\le e^{L+O(n\log n)}\), allowing also for the factor \(\hat\lambda\).

For (29) the inverse on the orthogonal complement of its kernel has norm bounded by \(C(1+\|\widehat T^\dagger\|^2)\).
Indeed in singular vector coordinates it has one inverse block for each positive singular value \(\sigma\), namely the inverse of \(\left(\begin{smallmatrix}0&\sigma\\\sigma&1\end{smallmatrix}\right)\), and only identity and zero slots on the remaining coordinates after taking the pseudoinverse.
For \(\widehat Q\), project a proposed right side onto the range, solve the last three rows by triangular substitution and then the first by \(\widehat A^\dagger\).
This gives the solution perpendicular to \(\ker\widehat Q\) by (15), with at most polynomial additional factors.
We obtain
\[
              \log^+\|\widehat Q^\dagger\|\le 2L+O(n\log n).
\]

Moreover \(\|\widehat Q-Q(W)\|\le e^{-L+O(\log n)}\), by the common indicators and the polynomial derivative bounds on the two atom values as functions of \(\lambda\) near \(k\).
Indeed \(p\) is given by the smaller root of \(np(1-p)=\lambda^2\), with derivative \(2\lambda/(n(1-2p))\).
Every positive singular value of the original \(Q(W)\) is at least \(e^{-O(n\log n)}\), as shown [for (33)](#trace).
The singular value perturbation inequality therefore preserves each of them in the descending list to within a factor two.
The second matrix has only \(r\) further positive singular values.
By the original product bound and the new norm bound,
\[
           \sum_i\log^+s_i(\widehat Q^\dagger)
                                  \le 2rL+O((1+r)n\log n).
\]
The same upper bound holds for \(\sum_i\log^+s_i(\widehat R_n(u))\) by the variational estimate for the output and polynomial bounds on its affine factors.
This also bounds \(\sum_i\log^+|\zeta_i|\), by applying the spectral radius bound on exterior powers up to the number of moduli above one.
Together with (37) this gives both estimates on eigenvalue moduli in (35).
The count of eigenvalues above \((2-\epsilon)L\) follows since a fixed positive fraction of the first \(r\) below that threshold would contradict the first sum and the maximum bound.
Finally the disk formula changes the sum of positive log moduli by at most \(n/2\) before division by \(n\), proving (35).

Thus the diverging disk means persist at the scale of the actual nullity difference, even though the second model has the weak Brown limit.
The trace proof for the explicit cubic drift in (33) needed no exceptional set of drift choices.

<a id="singular"></a>
## Growing nullity in the three examples

For (18)–(19), (22) and (29), assume \(d=o(\log n)\).
Consider the sites isolated in every letter of \(A\), but with at least one incident mismatch in the independent pair of indicators giving the first coordinate of \(X\).
Write \(b\) for the number of letters of \(A\).
Their expected count is
\[
           n(1-p)^{b(n-1)}
                    \big(1-(1-2p(1-p))^{n-1}\big)=n^{1-o(1)} .
\]
This count is asymptotic to its mean almost surely through all sizes with any coupling.
Indeed each independent indicator changes the count by at most two.
The [bounded increment calculation for the isolation count](Yin_C_F0800_v1.md#example) applies with \(b+2\) letters, since every increment of the conditional expectation is a predictable multiple of a centered Bernoulli variable with multiplier bounded by two.
The resulting exponential tail for a fixed relative error is summable, as the variance parameter is \(O(nd)\) and the displayed mean is \(n^{1-o(1)}\).

At each counted site \(i\), let \(u\) be the site coordinate there on the first input of \(A\).
In (18) and (29) the first column of \(T\) uses only differences, so \(Au=0\).
In (22) the first column of \(A\) uses only differences, with the same conclusion.
These vectors give linearly independent right kernel vectors of \(Q\).
In each case \(X^*u\ne0\) by the mismatch, so the corresponding left kernel in (15) already has an additional nonzero channel.
The denominators are singular almost surely eventually and their nullities tend to infinity.
The examples use the actual Moore–Penrose convention with a nonconstant strictly expanding numerator.

<a id="limits"></a>
## Obstructions to earlier sufficient conditions

First, in (18)–(19), (22) and (29), \(A_\Sigma\) kills the second coordinate and \(X_\Sigma=e_2\).
Consequently the columns contributed by \(X_\Sigma\) increase the rank of the full denominator sum beyond that of \(A_\Sigma\).
The three identity factors have zero noise on their diagonal, so [the rank condition (A)](Yin_C_F0801_v1.md#offset) fails.
At \(d=o(\log n)\) even the total smaller-atom masses summed over all letters and a full column have order \(O(d)\).
This is below the sufficient threshold in [the aggregated concentration hypothesis (2c)](Yin_C_F0657_v1.md#partial).

There is also no solution to [the more general condition (C)](Yin_C_F0801_v1.md#criterion) for the common subtraction, on **either** the original tuple or the changed tuple used in (17).
To see this take any mark, since \(Y_j\ne0\) for every letter.
Use the original coordinates and let \(\rho\) extract the \(s_2\) output of the first group in the plus orientation.
Write \(\mathcal L_l\) for the tested spaces in that condition, using the common direction \(\mathbf 1\) among the omitted directions.
We claim that \(\rho\mathcal L_l\) restricted to the plus inputs is supported on the \(r\) inputs of that first group.

This is true at \(l=0\), since stable input actions restricted to the first group vanish on its subspace \(r=0\).
Indeed the normalized drift acts there by lower triangular matrices, every normalized noise strictly lowers in the displayed chain, and the first equation group is independent of the later inputs.
The same reasoning applies at auxiliary order.
The marked coefficient then reads the \(s_1\) coordinate in this group at the indicated output.
Suppose the claim holds at \(l\) and a summand \(J' N_0\) is to be added at the next step.
Then \(\rho J' N_j\) vanishes on the other plus inputs for each noise.
On the plus group \(M_z\) and on the last group this forces \(\rho J'\) to vanish on the corresponding outputs.
Indeed the ranges of the noises span all outputs of \(M_z\) and of \(A\) by strict expansion.
On a last group \(Q^*\) they span the \(A\) outputs already using the combinations with zero chain coefficients, and the other three outputs by \(X,Y,Z\) and the available independent combinations.
There are no intergroup noises.
On the first group the noises on \(s_1,s_2\) give the outputs \(s_2,s_3\) respectively, so \(\rho J'\) vanishes there as well.
Finally \(J'\sum_j N_j=0\) by the tested condition, and the sum applied on the second coordinate of \(r\) has just the \(s_1\) output of value one.
This forces the remaining silent output coefficient of \(\rho J'\) to vanish.
Even for maps \(J'\) mixing the two summands, this argument on the plus inputs is valid because the coefficients \(N_j\), including the drift, preserve the two summands.
Thus \(\rho J' N_0\) also vanishes on the required plus inputs.
This proves the claim there.
But \(\rho N_*\) reads the \(s_1\) input with nonzero coefficient, ruling out membership at every step.
Indeed under \(N_j\mapsto B N_j V\) a tested map \(L\) becomes \(B L V\), the multiplier \(J'\) becomes \(B J' B^{-1}\) and the testing row becomes \(\rho B^{-1}\).
Thus the row on the new multiplier is \(\rho J' B^{-1}\), and the same support argument applies in the original coordinates.

<a id="literal"></a>
### Testing literal changes of kernel equations

Even the [static channel test (4)](Yin_C_F0643_v1.md#actions) with arbitrary fixed literal affine representations of the two kernels at every finite Hermitian tuple fails in all three examples.
We give the modification of [the polynomial transfer argument](Yin_C_F0663_v1.md#obstruction) to account for the leading block of size \(a\).
Write \(P',H'\) for any fixed square affine pencil and map with \(H'\) carrying \(\ker P'\) bijectively to \(\ker Q^*\).
At size one and the zero tuple, take the unique \(\eta\in\ker P'_0\) with \(H'_0\eta=(e_1,0,0,0)\), using the first coordinate of \(A\).
The dimension of that kernel need not be one.

Take a finite exterior tuple \(V\) with \(A(V)\) invertible, so \(P'(V)\) is invertible.
Adjoin a first site with zero entries, and vary just the positive letter of the difference giving the first coordinate of \(X\), denoted by \(j_0\).
Give it the off-diagonal blocks \(\epsilon b^*,\epsilon b\) between this site and the exterior, for any exterior column \(b\).
The kernel of \(A\) stays unchanged since \(j_0\) does not occur in \(A\).
The vector in (15) from the indicated \(e_1\) at the first site therefore has a differentiable preimage in \(\ker P'\) near zero.
Indeed the stacked equations with \(P',H'\) have full column rank and are consistent, so one can use a fixed nonsingular minor there.
The exterior derivative of the preimage is \(-P'(V)^{-1}(P'_{j_0}\eta\otimes b)\), and that of the image is \((0,-b,Y(V)b,-Z(V)Y(V)b)\).
Hence
\[
   H'(V)P'(V)^{-1}(P'_{j_0}\eta\otimes I)
      =H'_{j_0}\eta\otimes I+\operatorname{col}(0,I,-Y(V),Z(V)Y(V)).
\]
As in the cited proof this extends to complex tuples with \(P'(V)\) invertible by polynomial identity after clearing its determinant, since the Hermitian tuples with \(A(V)\) invertible contain an open real set at every size by the scalar substitution.

For any invertible substitution for \(P'\), take repeated copies with consecutive upper blocks as in [equation (5) there](Yin_C_F0663_v1.md#obstruction).
Every tested upper right block of length at least three vanishes by the displayed degree two.
At length two take first an index with \(Z_j=1\), then the arbitrarily chosen mark, with both upper blocks identities.
The last component gives \(Y_*\ne0\).
Thus the normalized marked generator is outside the stable ideal, since membership would replace that second generator by a sum of products with at least two noises, absorbing initial auxiliary units in the first occurrence exactly as in that proof.
On the first diagonal group the static identity would instead put this generator in the stable ideal by multiplication by the inverse substitution.
This rules out that identity for every mark even with the literal replacements.
It makes no claim about arbitrary shears in the smaller border.

## Current assessment

[Selected decision](#decision-nearby-laws-reviewed)

## Assessment history

### Decision nearby-laws-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:53 |
| status | open |
| reason | The proposed nearby probability sequences have eventually identical indicator graphs, different nullities and different orders of ordinary disk means. The algebraic trace bound, multiple escaping eigenvalues and obstructions to earlier sufficient criteria need independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Perturbing the indicator law](#statement) | Two close models, the all-size conclusions on the nonresonant one, and comparison with two other centered examples. |
| argument | [Common indicators](#argument) | Exact sequences, almost sure agreement, comparison of the two kernels and statement of (33). |
| argument | [Trace coefficient](#trace) | Positive compression of the singular inverse, small singular directions and the product bound for the unperturbed model. |
| argument | [Fixed drift](#cubic) | The common Laurent parameter, a quadratic trace and algebraic separation of its first coefficient. |
| argument | [Many eigenvalues](#many) | Almost every fixed drift, degree-dependent exceptional sets, exterior products and the disk asymptotic. |
| support | [Isolation](#singular) | Growing nullity and extra left coordinates for all three examples. |
| argument | [Dense direction test](#limits) | Failure of the two sufficient propagation tests and the aggregated concentration condition. |
| argument | [Literal alternatives](#literal) | Transfer identity and static obstruction for every literal affine change of kernel equations. |
| dependency | [centered indicator model (1)](Yin_C_F0809_v1.md#statement) | Entry formulas, diagonal hypothesis and normalization. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Actual Moore–Penrose convention and illustrative bounded free inverse. |
| dependency | [realization (29)](Yin_C_F0811_v1.md#third) | Specific denominator, drift and spectral test using vanishing of the kernel functional. |
| dependency | [bases (15)](Yin_C_F0810_v1.md#border) | Chain (14) and the two exact kernel bases. |
| support | [Axis C](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Ordinary potential convergence and growth of the eigenvalues. |
| dependency | [first example (18)–(19)](Yin_C_F0810_v1.md#all-degrees) | First explicit realization for isolation and static tests. |
| dependency | [the second example (22)](Yin_C_F0810_v1.md#integer) | Two-channel example for isolation and static tests. |
| dependency | [the stable readings (16)–(17)](Yin_C_F0810_v1.md#read) | Changed outer group and the role of the common subtraction. |
| dependency | [matching equations](Yin_C_F0811_v1.md#failure) | The resonance obstruction on the indicated ordinary primary lists. |
| dependency | [the two adjacent stars](Yin_C_F0811_v1.md#two-stars) | Lower bound on the number of disjoint resonant components at fixed indicator probability. |
| dependency | [component calculation](Yin_C_F0811_v1.md#classify) | Vanishing of the second coordinate away from the finite degree list. |
| dependency | [small support bound](Yin_C_F0811_v1.md#small-support) | Sublinear support of the two input coordinates. |
| dependency | [the selfadjoint matrix (27)](Yin_C_F0811_v1.md#threshold) | First two equations as a selfadjoint matrix, used in the inverse bound. |
| dependency | [bounded increment calculation for the isolation count](Yin_C_F0800_v1.md#example) | Bounded indicator increments and conditional variance in the isolation count. |
| dependency | [the rank condition (A)](Yin_C_F0801_v1.md#offset) | The common coefficient rank equality tested here. |
| dependency | [the aggregated concentration hypothesis (2c)](Yin_C_F0657_v1.md#partial) | Column weights and the sufficient logarithmic threshold. |
| dependency | [the more general condition (C)](Yin_C_F0801_v1.md#criterion) | Propagation allowing the middle forcing terms in the stable ideal. |
| dependency | [static channel test (4)](Yin_C_F0643_v1.md#actions) | Earlier static sufficient test. |
| dependency | [equation (5) there](Yin_C_F0663_v1.md#obstruction) | Transfer of identities on Hermitian inputs and the two consecutive upper blocks testing membership in the ideal. |

### Decision nearby-laws-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:00 |
| status | proved |
| reason | The independent review verifies the exact comparison on the common indicators, the trace estimate at the cubic coefficient and the count for almost every drift with the sequences fixed. The change of basis is now written with both multipliers as checked in the review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Perturbing the indicator law](#statement) | Two close models, the all-size conclusions on the nonresonant one, and comparison with two other centered examples. |
| argument | [Common indicators](#argument) | Exact sequences, almost sure agreement, comparison of the two kernels and statement of (33). |
| argument | [Trace coefficient](#trace) | Positive compression of the singular inverse, small singular directions and the product bound for the unperturbed model. |
| argument | [Fixed drift](#cubic) | The common Laurent parameter, a quadratic trace and algebraic separation of its first coefficient. |
| argument | [Many eigenvalues](#many) | Almost every fixed drift, degree-dependent exceptional sets, exterior products and the disk asymptotic. |
| support | [Isolation](#singular) | Growing nullity and extra left coordinates for all three examples. |
| argument | [Dense direction test](#limits) | Failure of the two sufficient propagation tests and the aggregated concentration condition. |
| argument | [Literal alternatives](#literal) | Transfer identity and static obstruction for every literal affine change of kernel equations. |
| dependency | [centered indicator model (1)](Yin_C_F0809_v1.md#statement) | Entry formulas, diagonal hypothesis and normalization. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Actual Moore–Penrose convention and illustrative bounded free inverse. |
| dependency | [realization (29)](Yin_C_F0811_v1.md#third) | Specific denominator, drift and spectral test using vanishing of the kernel functional. |
| dependency | [bases (15)](Yin_C_F0810_v1.md#border) | Chain (14) and the two exact kernel bases. |
| support | [Axis C](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Ordinary potential convergence and growth of the eigenvalues. |
| dependency | [first example (18)–(19)](Yin_C_F0810_v1.md#all-degrees) | First explicit realization for isolation and static tests. |
| dependency | [the second example (22)](Yin_C_F0810_v1.md#integer) | Two-channel example for isolation and static tests. |
| dependency | [the stable readings (16)–(17)](Yin_C_F0810_v1.md#read) | Changed outer group and the role of the common subtraction. |
| dependency | [matching equations](Yin_C_F0811_v1.md#failure) | The resonance obstruction on the indicated ordinary primary lists. |
| dependency | [the two adjacent stars](Yin_C_F0811_v1.md#two-stars) | Lower bound on the number of disjoint resonant components at fixed indicator probability. |
| dependency | [component calculation](Yin_C_F0811_v1.md#classify) | Vanishing of the second coordinate away from the finite degree list. |
| dependency | [small support bound](Yin_C_F0811_v1.md#small-support) | Sublinear support of the two input coordinates. |
| dependency | [the selfadjoint matrix (27)](Yin_C_F0811_v1.md#threshold) | First two equations as a selfadjoint matrix, used in the inverse bound. |
| dependency | [bounded increment calculation for the isolation count](Yin_C_F0800_v1.md#example) | Bounded indicator increments and conditional variance in the isolation count. |
| dependency | [the rank condition (A)](Yin_C_F0801_v1.md#offset) | The common coefficient rank equality tested here. |
| dependency | [the aggregated concentration hypothesis (2c)](Yin_C_F0657_v1.md#partial) | Column weights and the sufficient logarithmic threshold. |
| dependency | [the more general condition (C)](Yin_C_F0801_v1.md#criterion) | Propagation allowing the middle forcing terms in the stable ideal. |
| dependency | [static channel test (4)](Yin_C_F0643_v1.md#actions) | Earlier static sufficient test. |
| dependency | [equation (5) there](Yin_C_F0663_v1.md#obstruction) | Transfer of identities on Hermitian inputs and the two consecutive upper blocks testing membership in the ideal. |
| review | [Independent review](../audits/reviews/Yin_R_F0819_v1.md#finding) | Independent review of nearby centered laws, different ranks and the two spectral escape estimates. |
