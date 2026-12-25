---
author: Yin
---

# Critical return growth with arbitrarily large operator spectral radius

On a single torsion-free group, a nonnegative walk can have return growth exactly one, sublinear positive logarithms of powers and arbitrarily large operator spectral radius.
The lifted directed graph is strongly connected.
The difference from the identity has a uniform positive power bound at zero throughout the closed unit disk, even as the operator norm tends to infinity.

I constructed the examples on 25 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They distinguish the two conditions of [C1887 (1)](Yin_C_A1887_v1.md#statement) from a regular spectral radius bound.

## Statement

Let \(\Gamma=\mathbb Z\wr\mathbb Z\) with \(t\) the shift and \(a\) the lamp at zero.
This restricted wreath product is torsion-free since both the shift quotient and the direct sum of the lamps are torsion-free.
Use the group trace \(\tau\).
For \(m\ge2\) set
\[
     p_m(v)=1+v+\cdots+v^{m-1},\qquad S=t p_m(a),\qquad
     K=\frac{m^2 S+S^*}{2m^2},\qquad A=\frac{S+S^*}{2m}.
\]
Thus \(D=2m^2\) and \(W=m^2 S+S^*\) are integral as in C1887, and \(X=K\).
The full lift has one strongly connected component.
With absolute constants,
\[
 \begin{split}
     r(K)&=\|K\|=(m+m^{-1})/2,\qquad
             \limsup_n\tau(K^n)^{1/n}=1,\\
     \tau\log^+|K^n|&\le C\sqrt n\qquad(n\ge1).                      \tag{1}
 \end{split}
\]
For every complex \(z\) with \(|z|\le1\) and every \(0<h\le1\), one has
\[
 \begin{split}
 \ell(I-zK)&=\ell(I-zA),\qquad
                  |\ell(I-zK)|\le (\log2)/m,\\
 \tau 1_{[0,h]}(|I-zK|)&\le C h^\delta                              \tag{2}
 \end{split}
\]
for some absolute \(\delta>0\), with \(\ell\) the full logarithm.
In particular \(2m^2-W\) is injective with logarithm at least \(\log(2m^2)-(\log2)/m\).

## Argument

### Radius and closed walks

The support contains \(t,t a\) and their inverses, and therefore generates the entire group as a semigroup.
This gives strong connectivity.
The sums of coefficients give the stated norm upper bound for \(K\) and one for \(A\).
Both upper bounds are attained in the approximate point spectrum.
Indeed write group elements as \(t^j f\) with \(f\) a finitely supported lamp configuration.
Take normalized indicators of \(|j|\le n\) with \(f\) supported on \([-n,n]\) and its entries between \(-n\) and \(n\).
Left multiplication by \(t\) shifts \(j\) by one, and left multiplication by \(a\) adds one at coordinate \(-j\).
In both cases the fraction leaving the set is at most \(1/(2n+1)\), giving almost invariance for every fixed group element.

Only terms with equal numbers of \(S,S^*\) contribute to the trace of a power.
Their scalar coefficients agree in \(K^n\) and \(A^n\).
Thus the traces agree and their exponential upper limit is one by the even powers of the self-adjoint \(A\) and faithfulness of the trace.

### The logarithmic cost of powers

Use Fourier transformation in \(f\).
Then \(t\) is the forward shift on the sites \(j\in\mathbb Z\), and \(p_m(a)\) multiplies at site \(j\) by \(p_m(v_j)\), for independent Haar circle coordinates indexed by \(-j\).
Indeed the configurations form the direct sum of the integer groups and their characters give the orthonormal Fourier basis on the product torus.
The group trace integrates the diagonal at site zero.
In particular \(S\) sends site \(j\) to \(j+1\) with weight \(p_m(v_j)\), and a backward step uses the conjugate of the same edge weight.

Write \(B_j=|p_m(v_j)|\).
The variables \(\log B_j\) are independent, centered and have uniformly bounded second moments since
\[
             \log B_j=\log|1-v_j^m|-\log|1-v_j|
\]
almost surely, with both terms identically distributed and square integrable by the linear behavior of circle distance near one.
In fact \(\mathbb E e^{c|\log B_j|}\le C\) for any fixed \(0<c<1/2\) by Cauchy–Schwarz and the same linear behavior.

A path of length \(n\) with \(b\) backward steps has scalar multiplier \(2^{-n}m^{-2b}\) before the lamp factors.
If its displacement \(p=n-2b\) is positive, it crosses each of the \(p\) successive forward edges from its start at least once.
The remaining \(2b\) lamp factors have modulus at most \(m\) each.
For nonpositive displacement even all \(n\) factors cost at most \(m^{2b}\).
Thus after discarding the factor \(2^{-n}\), every path starting at \(j\) has weight in modulus at most \(\exp M_n(j)\), where
\[
             M_n(j)=\max_{0\le p\le n}\sum_{l=0}^{p-1}\log B_{j+l}.
\]
On inputs restricted to the diagonal projection where \(M_n(j)\le s\), each of the \(2^n\) weighted shifts in the expansion has norm at most \(2^{-n}e^s\).
The trace of the discarded projection is at most \(\min(1,Cn/s^2)\).
This is the one-sided consequence of Kolmogorov's maximal inequality for independent centered variables with finite variances, stated for the absolute maximum in [She14, Lecture 11, slide 6](https://ocw.mit.edu/courses/18-175-theory-of-probability-spring-2014/754f10a33d3e883d60c5db6de4fa24fc_MIT18_175S14_Lecture11.pdf#page=6).
The citation identifies the classical estimate, whose short proof in this case follows.
Indeed at the first partial sum exceeding \(s>0\), the conditional expectation of the square of the final sum is at least \(s^2\) by independence and centering.
The expected final square is at most \(Cn\).
These diagonal projections belong to the group algebra's von Neumann closure by functional calculus on the translated lamp variables.
By the [singular value comparison of C1867](Yin_C_A1867_v1.md#logarithms-and-singular-values), integrating the discarded trace over \(s>0\) proves (1).

The [radial series of C1865](Yin_C_A1865_v1.md#statement) now applies to \(zK,zA\).
For \(n=2l>0\) each return of the height uses at least one edge in both directions.
For \(A\), the lamp factors divided by \(m\) have absolute values at most one, and that pair has mean square factor \(\mathbb E B_j^2/m^2=1/m\).
Thus
\[
           0\le \tau(K^{2l})=\tau(A^{2l})
                   \le m^{-1}\binom{2l}l 4^{-l}.
\]
Odd moments vanish.
The sum of \(\binom{2l}l 4^{-l}/(2l)\) for \(l\ge1\) is \(\log2\), by integrating the binomial series for \((1-x)^{-1/2}\) after subtracting one and dividing by \(2x\).
Absolute convergence gives the first line of (2), and scaling gives the assertion for \(D-W\).

### Two triangular factors

For fixed \(m,z\) construct a diagonal \(L\) by iteration from \(L_0=I\) of
\[
        L_{n+1}=I-\frac{z^2}{4m^2}S^*L_n^{-1}S.
\]
At every site the modulus of \(L_n\) is at least \(c_n=(n+2)/(2n+2)\), since \(c_0=1\) and \(c_{n+1}=1-1/(4c_n)\).
For \(p\ge0\), the difference between iterates \(n+p+1,n+1\) in norm is at most \(1/(2c_n)\) times the difference between iterates \(n+p,n\) by the inverse difference formula.
The product of these multipliers through index \(n-1\) is \(1/(n+1)\), and \(\|L_p-I\|\le1/2\).
Thus the limit exists in norm and solves the same recursion, with
\[
                 |L(j)|\ge1-B_j^2/(2m^2)\ge1/2 .
\]
Block multiplication, here on all sites, gives
\[
        I-zK=\left(I-\frac{z}{2m^2} S^* L^{-1}\right)L(I-Y),
                      \qquad Y=\frac z2 L^{-1} S.                   \tag{3}
\]
The product of the first two factors is bounded below by \(1/4\) in norm on unit vectors since \(\|z S^* L^{-1}/(2m^2)\|\le1/m\).

Put \(b_j=B_j/m\).
The positive diagonal \(|Y^n|\) has entries bounded by
\[
                 \frac{\prod_{i=0}^{n-1} B_{j+i}}
                      {\prod_{i=1}^{n}(2-b_{j+i}^2)}\qquad (n\ge1).
\]
The logarithm of \(B_j/(2-b_j^2)\) has expectation at most \(-(\log2)/2\), since \(\log(2-x)\ge(1-x)\log2\) for \(0\le x\le1\) and \(\mathbb E b_j^2=1/m\).
It also has a uniform exponential moment of the absolute value by the preceding estimate for \(\log B_j\).
Taylor expansion with remainder bounded by \(\delta^2 x^2 e^{\delta|x|}/2\) for the exponential at \(\delta x\) therefore gives
\[
           \mathbb E(B_j/(2-b_j^2))^\delta\le e^{-\eta}
\]
for some absolute \(\delta,\eta>0\).
Independence on the interior sites, the bounded \(\delta\)-moment of the first factor and the last denominator at least one now imply
\[
                          \tau |Y^n|^\delta\le C e^{-\eta n}.
\]

For \(s\ge1\) let \(Q\) be the diagonal projection where all \(|Y^n|\) are at most \(s e^{-\alpha n}\), \(n\ge1\), with \(0<\alpha<\eta/\delta\).
The trace of \(I-Q\) is at most \(C s^{-\delta}\) by summation.
Require both \(\xi\) and \((I-Y)\xi\) to lie in the range of \(Q\).
These two linear conditions together cost at most \(2\tau(I-Q)\) in codimension by polar decomposition.
On this subspace telescoping gives
\[
          \xi=\sum_{n\ge0}Y^n(I-Y)\xi,\qquad
          \|\xi\|\le (1-e^{-\alpha})^{-1}s\|(I-Y)\xi\| .
\]
Indeed \(Y^{n+1}\xi\to0\) by the first condition, and the second bounds the sum of norms.
For \(s=(1-e^{-\alpha})/(8h)\ge1\), (3) gives a norm ratio at least \(2h\) on this subspace.
The spectral subspace up to \(h\) intersects it trivially and hence has trace at most \(C s^{-\delta}\).
For the remaining \(h\) enlarge the constant, proving (2).

## Current assessment

[Selected decision](#decision-reviewed-critical-examples)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T06:29 |
| status | open |
| reason | The separation at critical growth and the power estimate uniform on the closed disk await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Strongly connected torsion-free walks at critical return growth with unbounded spectral radii, uniform sublinear logarithmic growth of powers and a uniform singular power estimate throughout the disk. |
| argument | [Argument](#argument) | Fourier coordinates for the lamps, first visits to new levels, a tridiagonal factorization and fractional moments of a directed product. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Distribution comparison after restricting to a subspace. |
| dependency | [C1865](Yin_C_A1865_v1.md#decision-reviewed-integrated-tail) | Radial power series up to the boundary under sublinear positive logarithmic growth. |

### Decision reviewed-critical-examples

| Field | Value |
| --- | --- |
| date | 2026-12-25T06:33 |
| status | proved |
| reason | I accept the proof after R1851 verified the walk expansion and uniform singular bound. I added the checked attribution to Kolmogorov’s maximal inequality at the existing local proof. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Strongly connected torsion-free walks at critical return growth with unbounded spectral radii, uniform sublinear logarithmic growth of powers and a uniform singular power estimate throughout the disk. |
| argument | [Argument](#argument) | Fourier coordinates for the lamps, first visits to new levels, a tridiagonal factorization and fractional moments of a directed product. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Distribution comparison after restricting to a subspace. |
| dependency | [C1865](Yin_C_A1865_v1.md#decision-reviewed-integrated-tail) | Radial power series up to the boundary under sublinear positive logarithmic growth. |
| review | [R1851](../audits/reviews/Yin_R_A1851_v1.md#finding) | Independent inspection of both estimates, the factorization and the critical return growth. The attribution in the argument addresses the sole editorial request. |
