---
author: Yin
---
# A tunable exponential law for the logarithm lost in a marked limit

There is a fixed seven by seven group ring matrix for which small singular values of total mass about \(\delta\) have negative logarithms of order \(1/\delta\).
After scaling, their tail is exponential.
One can choose \(\delta\) with vanishing relative error at every sufficiently small target, using only two integer periods.
The same matrix on the limiting marked group has an exponential bound on its unscaled logarithmic tail.
The resulting difference of logarithmic determinants is exactly the mean of the limiting exponential law.

I derived this calculation for Yin on 22 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S25](../strategies/Yin_S_A0025.md#route).
It combines the [periodic first return of C735](Yin_C_A0735_v1.md#one-position-per-period) with the [independent weights of C1220](Yin_C_A1220_v1.md#reduction-to-independent-scalar-weights).
The periods are encoded by extra group labels.
This is convergence of markings, with no requirement of nested quotient maps.
For a determinant gap along abelian kernels see [C1211](Yin_C_A1211_v1.md#decision-reviewed-abelian-kernels).

## Statement

For \(i=1,2\), let \(E_i=(C_2)^i\), and for an integer \(m_i\ge1\) set
\[
 K_i(m_i)=E_i^{\mathbb Z/m_i\mathbb Z}\rtimes\langle V_i\rangle ,
       \qquad C_i=V_i^{m_i}.
\]
The **infinite cyclic** generator translates the lamps by one.
Mark the group by \(V_i,C_i\) and the standard involutions at site zero.
At \(m_i=\infty\) use \(K_i(\infty)=(E_i\wr\mathbb Z)\times\langle C_i\rangle\) with \(C_i\) an independent infinite cyclic generator, and \(V_i\) the shift in the restricted wreath product.
Set
\[
               G_{\mathbf m}=(K_1(m_1)\times K_2(m_2))\wr\mathbb Z
\]
with these markings at site zero and outer shift \(w\).
These groups are finitely generated solvable of derived length at most three, and every finite subgroup lies in a normal elementary abelian \(2\)-subgroup.
As both periods tend to infinity the marked groups converge to \(G_{(\infty,\infty)}\).

Write \(\tau\) for the group trace, summed over matrix diagonals.
Use
\[
 F_X(t)=\tau\mathbf1_{[0,e^{-t})}(|X|),\qquad
 \mathcal P(X)=\tau\log|X|\quad\text{for injective }X .
\]
In particular the zero in the count detects any kernel.
Let \(p_i\) be the average of the finite group \(E_i\) at zero, a projection of trace \(r_i=2^{-i}\).
Put
\[
 \begin{split}
 D_i&=1-(1-p_i)V_i,\quad D=\operatorname{diag}(D_1,D_2),\\
 A&=(1-2p_i)_{i=1,2}^{\rm col},\qquad E=(p_i)_{i=1,2}^{\rm col},
 \qquad B=\operatorname{diag}(C_i^{-1}p_iV_i)_{i=1,2},\qquad M=2^{20}.
 \end{split}
\]
Consider
\[
        X_{\mathbf m}=
        \begin{pmatrix}
          D&0&0&-Ew\\
          -B&I_2&0&-Aw\\
          0&-B^*&D^*&0\\
          0&-M A^*&-M E^*&1
        \end{pmatrix}.                                               \tag{1}
\]
Multiplication by four makes this a fixed integral matrix in the markings.

For finite periods put
\[
     d_i=r_i(1-r_i)^{m_i-1},\qquad
     \delta=d_1d_2 .
\]
Use \(d_i=0\) at an infinite period.
Independently for each \(i\) take a variable \(H_i\) with probability law
\[
       (1-r_i)\delta_1+d_i\delta_0+
                 (r_i-d_i)\operatorname{Law}(|1-z|^2)
\]
where the subscripts on the point masses indicate the locations and \(z\) is uniform on the unit circle.
Let
\[
  \mu_{\mathbf m}=\mathbb E[\log(M(H_1+H_2))\mid H_1+H_2>0],
  \qquad \mu_*=\mu_{(\infty,\infty)} .
\]
The numbers \(\mu_{\mathbf m}\) are bounded above and bounded away from zero, and tend to \(\mu_*\) when both periods tend to infinity.

For every pair of finite periods the matrix (1) is injective with \(\mathcal P(X_{\mathbf m})=0\).
There are fixed positive constants \(c,C\) such that, setting
\[
  L_{\mathbf m}(t)=\delta(1-\delta)^{t/\mu_{\mathbf m}},
                          \qquad \epsilon(t)=C e^{-c t^{1/3}},
\]
one has uniformly for all large \(t\)
\[
 L_{\mathbf m}(t+C t^{2/3})-\epsilon(t)
       \le F_{X_{\mathbf m}}(t)
       \le L_{\mathbf m}(t-C t^{2/3})+\epsilon(t).                     \tag{2}
\]
For \(\mathbf m=(\infty,\infty)\), or just one period infinite, the matrix is injective and
\[
          F_{X_{\mathbf m}}(t)\le C e^{-ct},\qquad
          \mathcal P(X_{\mathbf m})=\mu_{\mathbf m}.                  \tag{3}
\]
In particular, for both finite periods tending to infinity,
\[
   \frac{F_{X_{\mathbf m}}(s/\delta)}{\delta}
         \longrightarrow e^{-s/\mu_*}\qquad(s>0),\qquad
   \mathcal P(X_{(\infty,\infty)})-
                     \lim\mathcal P(X_{\mathbf m})=\mu_* .             \tag{4}
\]
The first convergence is locally uniform in \(s>0\).
Every positive target tending to zero can be matched by \(\delta\) up to a factor tending to one, with both finite periods tending to infinity.
Passing to \(4X_{\mathbf m}\) shifts the depth argument by \(\log 4\) and adds \(7\log4\) to each logarithmic determinant.

## Argument

### Group and projection calculations

The derived length assertion follows from the abelian normal lamp groups in the \(K_i\), the abelian quotients and the final cyclic extension.
After quotienting by all the inner involution lamps the remaining group is torsion-free, by the same normal series with torsion-free factors.
For a fixed word in the \(i\)-th group, a power of \(C_i\) does not change any lamp location.
Only boundedly many sites with bounded displacements under \(V_i\) appear.
Their identifications stabilize, and \(a+b m_i=0\) for fixed integers \(a,b\) eventually holds precisely when both are zero.
This proves convergence of the markings in the inner groups.
In the outer group a word involves only finitely many copies of these tests and the total outer shift.

First take finite periods.
For one coordinate suppress \(i\), using \(r,p,V,m,D_0=1-(1-p)V\).
The projections \(p_j=V^j p V^{-j}\) are independent at the \(m\) sites in a period, by the product trace of the direct sum.
On the sector with at least one mark, \((1-p)V\) is nilpotent of order at most \(m\).
On the sector with no marks, \(D_0=1-V\) has the law of \(1-z\) in the normalized corner, since every nonzero power of \(V\) has trace zero there by height.
Hence \(D_0\) is an affiliated unit.
Moreover
\[
               F_{D_0}(t)\le C e^{-ct},\qquad
               \mathcal P(D_0)=0 .                                  \tag{5}
\]
Indeed on the marked sectors the intervals starting at one mark and ending before the next give finite shifts killed at the last site.
On an interval of length \(l\) the matrix is unit triangular with inverse norm at most \(l\).
For a trace justification, for each \(l\) take the projection onto starts with next mark at distance \(l\).
Its first \(l\) translates are disjoint, and the translates for all lengths partition the marked sectors.
The corresponding shift maps from the starts give matrix units as in [C1231](Yin_C_A1231_v1.md#trace-on-an-interval).
If a site belongs to an interval longer than \(n\), on at least one side it has at least \(\lfloor n/2\rfloor\) consecutive unmarked sites, allowing the site itself in the count.
The probability is at most \(2(1-r)^{\lfloor n/2\rfloor}\) for \(n<m\) and the event is empty on these sectors for \(n\ge m\).
This gives (5) there.
For the unmarked sector use the elementary circle length bound \(\Pr(|1-z|<u)\le u/2\) for \(0\le u\le2\) and [the zero mean circle logarithm of C1216](Yin_C_A1216_v1.md#an-independent-weight-with-small-drift).

The first return \(R=p V D_0^{-1}p\) is a unitary in the corner \(p\).
On the sector with \(k\ge1\) marks per period it takes a marked position to the next by a positive power of \(V\).
After \(k\) returns the total displacement is \(m\), as in [C735 (4)–(5)](Yin_C_A0735_v1.md#one-position-per-period).
For \(k=1\) we have \(C^{-1}R=p\) on this sector, writing \(C=V^m\) here.
Its trace at the marked site is \(r(1-r)^{m-1}\).
For \(k>1\) each return distance is strictly less than \(m\).
Thus every positive power of \(C^{-1}R\) on this part of \(p\) is a sum of strictly negative shifts with diagonal coefficients, of trace zero.
Taking adjoints gives the same conclusion for negative powers.
The unitary there has the circle law.
Consequently
\[
           W=A+BD^{-1}E,\qquad Q=W^*W                               \tag{6}
\]
are bounded, with entries of \(W\) bounded by two and \(Q\) of law \(H_1+H_2\) by independence.
The two inverses used here against \(p\) are bounded for each finite period, since the blank sector is annihilated.

### Elimination at finite periods

Eliminate the first and third diagonal blocks in (1).
The remaining matrix and its Schur complement at \(I_2\) are
\[
             \begin{pmatrix} I_2&-Ww\\-M W^*&1\end{pmatrix},
               \qquad  Y=1-M Qw .                                    \tag{7}
\]
The two first pivot blocks contribute zero logarithm by (5).
All shears are bounded with bounded inverses at each finite pair of periods.
Indeed \(B D^{-1}\) and \(D^{-1} E\) and their adjoints vanish on the corresponding blank sectors and are bounded on the others.
The last shears only use \(W,w,M\).
By [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and the [unit shear formula](../audits/literature/HS07/Yin_U001.md#block-trace-weights), injectivity of \(Y\) implies injectivity of \(X_{\mathbf m}\) with the same logarithmic determinant.

For a uniform comparison, in each of the first shears truncate the inverse of \(D\) or \(D^*\) at norm \(e^h\) using its singular value decomposition in the finite algebra.
The discarded part has rank at most \(C e^{-ch}\) by (5).
Every truncated shear and its inverse have norm at most \(C e^h\) for \(h\ge1\).
The product of the truncated shears with (1) differs from its fully reduced form by rank at most \(C' e^{-ch}\), by telescoping the fixed number of factors.
Here and below rank means the summed trace of the range projection.
A perturbation of rank \(\eta\) changes a singular count below any threshold by at most \(\eta\).
Indeed intersect the small spectral subspace with the kernel of the perturbation, losing dimension at most \(\eta\), and project injectively to the other small subspace.
Interchanging the matrices proves the opposite inequality.
Using also [the comparison by bounded invertible factors of C1228](Yin_C_A1228_v1.md#elimination-and-the-price-in-singular-values), and discarding the two pivot counts by (5), gives for some fixed \(C_1\) and \(t\ge2C_1 h\)
\[
      F_Y(t+C_1h)-C e^{-ch}
           \le F_{X_{\mathbf m}}(t)
           \le F_Y(t-C_1h)+C e^{-ch}.                                \tag{8}
\]

### The loss on an interval

By the [finite section argument of C1220](Yin_C_A1220_v1.md#reduction-to-independent-scalar-weights), the squared modulus of \(Y\) has the mean spectral law per site of a bidiagonal operator with diagonal one and independent off-diagonal entries of law \(-M(H_1+H_2)\).
In this case \(Q\) is already positive.
The proof by polynomial tests needs no injectivity of \(Q\), since a closed path tests only products of bounded weights on distinct lamps with product trace.
Transpose the finite scalar matrices if necessary to put the weights below the diagonal, preserving singular values.

Each edge vanishes independently with probability \(\delta>0\).
The remaining intervals therefore have \(n\) successive nonzero edges with weights \(e^{Z_1},\ldots,e^{Z_n}\) in absolute value, where \(Z_j\) are independent with the conditional law in the definition of \(\mu_{\mathbf m}\).
An interval of this length contributes with weight \(\delta^2(1-\delta)^n\) times the summed trace of its \(n+1\) dimensional matrix.
Indeed each possible position of the observing site in such an interval has probability \(\delta^2(1-\delta)^n\).
The matrices are unit triangular and invertible.
Their norms are at most \(1+8M\), so the sum of positive logarithms in a block is at most \((n+1)\log(1+8M)\).
This is also the sum of negative logarithms by the ordinary determinant.
Summation proves injectivity and \(\mathcal P(Y)=0\), hence the corresponding assertions for (1).

The conditional laws of \(Z=Z_1\) have a common exponential moment in absolute value and satisfy
\[
                           \mathbb E e^{-Z/4}\le1/2.                 \tag{9}
\]
Indeed on the positive part of each \(H_i\) the unconditional integral of \(H_i^{-1/4}\) is at most two, by the circle length bound in (5) integrated at the power \(-1/2\) of \(|1-z|\).
On \(H_1+H_2>0\) the negative quarter power of the sum is bounded by the sum of these two functions with value zero assigned at a zero component.
Divide by \(1-\delta\ge7/8\) and multiply by \(M^{-1/4}=1/32\).
The upper bound \(Z\le\log(8M)\) gives the other side.
Jensen's inequality gives a uniform positive lower bound for \(\mu_{\mathbf m}\).
These estimates hold also when a period is infinite by the same probability calculation.
Dependence of the conditional mean on \(d_1,d_2\) is continuous, since this is a finite mixture of fixed laws with finite integrals after omitting the zero value.

Put \(S_0=0,\ S_j=Z_1+\cdots+Z_j\).
The inverse \(T_n\) of the triangular matrix on an interval is
\[
                   (T_n)_{ij}=e^{S_i-S_j}\mathbf1_{\{i\ge j\}}
                                    \quad(0\le i,j\le n).
\]
Its largest singular value is between \(e^{D_n}\) and \((n+1)e^{D_n}\), where
\(D_n=\max_{0\le j\le i\le n}(S_i-S_j)\).
All other singular values together contribute in expectation at most \(C(n+1)e^{-t/4}\) to the count above \(e^t\).
In fact subtract the rank-one matrix with entries \(e^{S_i-S_j}\) everywhere, leaving only the strict upper triangle \(T'_n\) with reversed sign.
The count above \(e^t\) for \(T_n\) is at most one plus that for \(T'_n\), by the rank comparison.
If the largest singular value does not exceed \(e^t\) the excess count is zero.
By concavity applied to the diagonal in an eigenbasis expansion,
\[
   \operatorname{Tr}|T'_n|^{1/4}
       \le \sum_j\bigg(\sum_i |(T'_n)_{ij}|^2\bigg)^{1/8}
       \le \sum_{i<j} e^{(S_i-S_j)/4}.
\]
The expectation of the right side is at most \(n+1\) by (9) and the geometric series.
Multiplication by \(e^{-t/4}\) gives the claimed count bound.

### Summing the leading singular value

For \(n\ge1\) and \(x>0\),
\[
 \Pr(|S_n-n\mu_{\mathbf m}|\ge x)
                \le 2\exp(-c\min(x^2/n,x)).                          \tag{10}
\]
Indeed Taylor expansion using the uniform exponential moment bounds the centered exponential moment at \(\theta\) by \(e^{C\theta^2}\) for small \(|\theta|\).
Use the exponential Markov inequality at an absolute small constant times \(\min(x/n,1)\), with either sign.

If \(n\mu_{\mathbf m}\ge t+t^{2/3}\), the probability that \(\|T_n\|\le e^t\) is at most \(C e^{-ct^{1/3}}\).
Use \(S_n\le \log\|T_n\|\) in (10), separating \(n\mu_{\mathbf m}>2t\) where the error is exponential in \(n\).
If \(n\mu_{\mathbf m}\le t-t^{2/3}\), then \(n=O(t)\).
For \(\|T_n\|>e^t\), at least one subinterval sum of positive length must exceed its mean by at least \(t^{2/3}-\log(n+1)\).
A union bound over at most \((n+1)^2\) intervals in (10) again gives probability at most \(C e^{-ct^{1/3}}\) for large \(t\).
The empty case \(n=0\) has zero such probability.

Since \(\sum_n(n+1)\delta^2(1-\delta)^n=1\), the nonleading counts and all the displayed error bounds have total contribution \(O(e^{-ct^{1/3}})\).
The remaining comparison sums are
\[
           \sum_{n\ge j}\delta^2(1-\delta)^n
                    =\delta(1-\delta)^j
\]
with \(j\) within one of \((t\pm t^{2/3})/\mu_{\mathbf m}\).
This proves (2) first for \(Y\), absorbing the integer rounding into the argument shifts, and then for (1) by (8) at \(h=t^{1/3}\).
At \(t=s/\delta\) the relative error tends to zero locally uniformly in \(s>0\).
When both periods grow this gives the first assertion of (4).

### The exact determinant at the limiting marking

For passage to an infinite period one needs the unscaled upper bound as well.
At every finite pair the leading count is at most \(\delta\), regardless of \(t\), and the other counts are \(O(e^{-t/4})\) for \(Y\).
In (8) take \(h=t/(2C_1)\) to obtain the uniform estimate
\[
                        F_{X_{\mathbf m}}(t)\le\delta+C e^{-ct}.      \tag{11}
\]
Approximate each infinite period by finite ones tending to infinity, keeping any finite period unchanged.
The matrix norms are uniformly bounded and the traces of all polynomials of the squared modulus converge by the convergence of markings.
Hence the singular measures converge weakly.
Approximating the indicator of the relatively open interval \([0,e^{-t})\) from below by continuous functions proves the exponential bound in (3) and injectivity there.

For fixed \(T>0\), the integrals of \(\max(\log s,-T)\), assigning \(-T\) at zero, converge by the same weak convergence.
At finite periods the integral is
\[
                         \int_T^\infty F_{X_{\mathbf m}}(t)\,dt
\]
since the logarithmic determinant is zero.
In the approximating sequence, both integrals
\[
                    \int_T^\infty L_{\mathbf m}(t\pm C t^{2/3})\,dt
\]
tend to the limiting \(\mu_{\mathbf m}\) for each sufficiently large fixed \(T\).
Indeed after \(s=\delta t\) their integrands including the Jacobian tend to \(\exp(-s/\mu_{\mathbf m})\) at the limiting marking, and are dominated by \(e^{-c' s}\) when \(t-C t^{2/3}\ge t/2\).
The integrated error in (2) tends to zero as \(T\rightarrow\infty\), uniformly in the approximating sequence.
Sending \(T\) to infinity now gives (3) and the remaining assertion of (4).

Finally
\[
                  -\log\delta=m_1\log2+\log4+(m_2-1)\log(4/3).
\]
The ratio of the two step sizes is irrational by unique factorization.
For completeness, multiples of the second step modulo the first have a finite initial segment forming an \(\eta\)-net for any fixed \(\eta>0\).
Two multiples have a nonzero difference within \(\eta\) of zero on the circle by subdivision, and repeating this difference gives the net in one direction or the other.
Any translate of that segment also works.
Choose the second index in such a segment starting above any prescribed lower bound, then choose the first index to approximate the given logarithmic target to within \(\eta\).
For a sufficiently large target the first index also exceeds the prescribed bound.
Increasing the bound and shrinking \(\eta\) in stages gives the asserted relative accuracy.
The final rescaling follows from the summed trace convention.

## Current assessment

[Selected decision](#decision-reviewed-tunable-loss)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T05:03 |
| status | open |
| reason | The two return laws, treatment of blank sectors, uniformity through elimination, exponential tail comparison and missing determinant integral require independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Groups and markings, the fixed matrix, all estimates (1)–(4), tuning and normalization. |
| argument | [Argument](#argument) | First returns, triangular elimination, independent intervals, the single leading singular value and the limiting logarithm. |
| dependency | [C735](Yin_C_A0735_v1.md#one-position-per-period) | First return on a periodic family of commuting markers, (4)–(5), without using the conditional torsion-free construction. |
| dependency | [C1231](Yin_C_A1231_v1.md#trace-on-an-interval) | The interval matrix units for a shift cut at starts. |
| dependency | [C1216](Yin_C_A1216_v1.md#an-independent-weight-with-small-drift) | Zero mean of the logarithm of the circle distance from one. |
| dependency | [C1220](Yin_C_A1220_v1.md#reduction-to-independent-scalar-weights) | Finite section argument for a bounded positive lamp before taking logarithms of weights. |
| dependency | [C1228](Yin_C_A1228_v1.md#elimination-and-the-price-in-singular-values) | Comparison of singular counts after multiplication by bounded invertible factors. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity under a finite trace for bounded factors. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#block-trace-weights) | The determinant of the bounded unit shears and the summed diagonal block formula. |

### Decision reviewed-tunable-loss

| Field | Value |
| --- | --- |
| date | 2026-12-22T05:09 |
| status | proved |
| reason | Only the largest singular value of the inverse on each interval can contribute beyond an exponentially small error. Cutting the shear inverses gives a uniform comparison. Truncating the logarithm then recovers exactly the missing integral. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Groups and markings, the fixed matrix, all estimates (1)–(4), tuning and normalization. |
| argument | [Argument](#argument) | First returns, triangular elimination, independent intervals, the single leading singular value and the limiting logarithm. |
| dependency | [C735](Yin_C_A0735_v1.md#one-position-per-period) | First return on a periodic family of commuting markers, (4)–(5), without using the conditional torsion-free construction. |
| dependency | [C1231](Yin_C_A1231_v1.md#trace-on-an-interval) | The interval matrix units for a shift cut at starts. |
| dependency | [C1216](Yin_C_A1216_v1.md#an-independent-weight-with-small-drift) | Zero mean of the logarithm of the circle distance from one. |
| dependency | [C1220](Yin_C_A1220_v1.md#reduction-to-independent-scalar-weights) | Finite section argument for a bounded positive lamp before taking logarithms of weights. |
| dependency | [C1228](Yin_C_A1228_v1.md#elimination-and-the-price-in-singular-values) | Comparison of singular counts after multiplication by bounded invertible factors. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity under a finite trace for bounded factors. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#block-trace-weights) | The determinant of the bounded unit shears and the summed diagonal block formula. |
| review | [R1184](../audits/reviews/Yin_R_A1184_v1.md#finding) | (1)–(4) including one infinite period, the diagonal sectors, the conditioning, all uniform bounds, period selection and all seven mathematical inputs. |
