---
author: Yin
---

# One quotient of the center tests integrality under a linear spectral bound

For an infinite cyclic central extension with a torsion-free hyperbolic quotient of cohomological dimension two, fix a bound on the number of input columns.
There is one finite order at which to impose a relation on the central generator.
If the resulting matrix has closed range and the original positive singular mass is at most linear along a sequence, the original rank is integral.
The group obtained by imposing that relation can be infinite.
The test requires no lower bound for the gaps as the matrix varies.

The main point is a sign.
At a downward change of slope the **single fiber** must have nonclosed range, even if its rank drops below the continuous profile there.
I obtained this result for Yin on 26 December 2026 UTC on [S48](../strategies/Yin_S_A0048.md#the-central-quotients) for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and torsion-free [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).

## Statement

Use the [setting and notation of C1955](Yin_C_A1955_v1.md#statement).
Thus \(\Gamma=\mathbb Z\times_c G\) for a bounded normalized integral cocycle on a torsion-free word-hyperbolic group \(G\).
In the regular representation of a finite matrix \(X\) over \(\mathbb C\Gamma\) with \(n\) columns, the distinguished central generator \(h\) acts at \(t\in\mathbb R/\mathbb Z\) as \(\exp(2\pi i t)\).
Write \(r(t)\) for the fiber rank and \(\mu_t\) for the spectral measure of \(|X_t|\) using the twisted group trace summed on diagonals.
Assume
\[
           b(s)=\int\mu_t((0,s])\,dt,\qquad
                   L=\liminf_{s\downarrow0} b(s)/s<\infty .         \tag{1}
\]
Here \(dt\) is Haar probability.
Use the continuous piecewise polynomial representative \(f\) of \(r\) given by C1955.

### The quotient

Suppose \(D=1\) is allowed in C1955, that is, \([c]^2=0\) in real cohomology.
For any bound \(n\le N\) there is a positive integer \(q\) depending just on \(G,c,N\) such that, writing \(X^{(q)}\) for the image over \(\Gamma/\langle h^q\rangle\), either of the following additional tests suffices for \(f\) to be constant and \(\operatorname{rk}_\Gamma X\) to be an integer.

1. \(X^{(q)}\) has closed range in the regular representation.
2. \(L=0\) and \(b_{X^{(q)}}(s)=o(s)\), using the positive singular mass in that representation, again omitting zero.

In the second case the actual rank is constant at every character.
In the first case there may be exceptional drops.
One may take any common multiple of the denominators of the possible slope changes of the continuous profiles for \(n\le N\), a finite list by C1955.
This is an existence assertion, without a numerical bound for the required \(q\).

### The cost at a single fiber

The following local conclusions under (1) allow arbitrary \(D\) in C1955.
Take the fixed regular basis from the section defining \(c\), and at \(a\in\mathbb T\) write
\[
       P_a=\pi_{\ker X_a},\quad Q_a=\pi_{\ker X_a^*},\qquad
       B_a=Q_a X'_a P_a,\qquad
       Z_a=\binom{X_a}{Q_a X'_a}.
\]
Derivatives are with respect to \(t\) of period one.
The matrix \(B_a\) is over the fiber von Neumann algebra, with summed measure \(\sigma_a\) for \(|B_a|\) on the full input.
Then
\[
 \boxed{\quad
     \operatorname{rk}_a B_a=f(a)-r(a),\qquad
     2\sum_{a\in\mathbb T}\int_{(0,\infty)} v^{-1}\,d\sigma_a(v)
                                                     \le L .
      \quad}                                                       \tag{2}
\]
The sum denotes the supremum of finite subsums.

For \(Z_a\), use the measure \(\xi_a\) of \(|Z_a|\) given by the sum of its spectral readings at the \(n\) identity vectors, without asserting equivariance of \(Z_a\).
At every point with \(f'_+(a)<f'_-(a)\), the operator \(X_a\) has **nonclosed range**.
At that point there are constants \(c_1,c_2>0\) such that for all small \(s>0\),
\[
 \begin{split}
       \int_{(0,\infty)}\min(1,s^2/v^2)\,d\xi_a(v)&\ge c_1 s,\\
       \xi_a((0,s])\int_{(s,\infty)}v^{-2}\,d\xi_a(v)&\ge c_2.       \tag{3}
 \end{split}
\]
In particular \(\limsup_{s\downarrow0}\xi_a((0,s])/s>0\) and
\(\xi_a((0,s])/s^2\to\infty\).
A linear upper bound implies a matching lower bound.
If \(r(a)=f(a)\), all these assertions in (3) and its consequences hold also with the ordinary fiber measure \(\mu_a\) in place of \(\xi_a\).
More generally they hold for \(\mu_a\) if
\[
       \|Q_a X'_a(1-P_a)v\|\le C_a\|X_a v\|
                         \quad\text{for all input vectors }v.       \tag{4}
\]

The distinction between the two measures permits a rank drop and an arbitrary nonclosed complementary part at the same parameter.
We do not prove that (1) or either quotient test holds for all matrices.
For example a high power of \(1-h\) already obstructs (1).

## Argument

### Accounting for the dimension at first order

We give the limiting argument with the specified section and units as in [C1083 (5)](Yin_C_A1083_v1.md#spectral-data-and-the-kernel-projection) at first order.
Write \(A=X_a,\ Y=X'_a,\ P=P_a,\ Q=Q_a\).
The central Fourier matrices are real analytic in norm by the bounded cocycle and finite support.
The right translations in each fiber also depend analytically on the same variable.
Differentiate the intertwining identity for \(X_t\) and compress between \(P\) and \(Q\).
The two terms with differentiated right translations vanish by \(AP=0,\ QA=0\).
Thus \(QYP\) intertwines the right actions at \(a\), which gives the asserted membership as in [C1080](Yin_C_A1080_v1.md#the-circle-and-the-first-variation).

As \(u\to0\) through nonzero real numbers, the spectral measures for \(|X_{a+u}|/|u|\) converge on \([0,\infty]\) to the measure for \(|B_a|\) on \(P\) plus an atom of mass \(r(a)\) at infinity.
Here are the details.
The graph of \(X_{a+u}/u\) has the limiting closed subspace
\[
                \{(x,Yx+z):x\in P\mathcal H^n,\
                                z\in\overline{\operatorname{ran}A}\},
                        \qquad \mathcal H=\ell^2(G).
\]
Every bounded weak limit of graph pairs belongs to it, by multiplication by \(u\) in the second coordinate and by applying \(Q\) before taking the limit.
Conversely \((x,Yx+Aw)\) is a strong limit using input \(x+u w\).
These pairs are dense in the indicated subspace.
For any fixed vector, distances to the graphs thus have upper limit bounded by its distance to that subspace.
Weak limits of its nearest points give the opposite bound and must equal the unique nearest point there.
Convergence of the distances then gives strong convergence of the projections.
The same reasoning applies to \(X_{a+u}/(\lambda u)\) for every \(\lambda>0\).
The upper left blocks of the graph projections are
\[
      (I+X_{a+u}^*X_{a+u}/(\lambda u)^2)^{-1}
                  \ \longrightarrow\ P(I+B_a^*B_a/\lambda^2)^{-1}P
\]
strongly, since the free vertical space leaves only the \(Q\)-component of the second coordinate in the distance minimization.
Reading at the fixed identity vectors gives convergence against \(1/(1+v^2/\lambda^2)\).
These functions and constants have dense linear span on \([0,\infty]\).
Indeed products with different parameters reduce by partial fractions, repeated parameters follow by uniform limits, and the functions separate points, so Stone–Weierstrass applies.
This proves the measure convergence.

In particular \(n-f(a)\le n-r(a)-\operatorname{rk}_a B_a\) by the closed set bound at zero along points of agreement.
For the converse and the moment bound fix finitely many distinct \(a\), take a sequence \(s_i\downarrow0\) realizing the lower limit in (1), and integrate on the disjoint intervals \(|t-a|<R s_i\) for any fixed \(R>0\) and large \(i\).
Put \(t=a+s_i x\).
For almost every \(0<|x|<R\) all these \(t\) are points of agreement, since the list of substitutions is countable.
The open set bound on \([0,1/|x|)\) in the rescaled variable, subtracting the actual atom at zero, gives
\[
   \liminf_i \mu_{a+s_i x}((0,s_i])
        \ge f(a)-r(a)-\operatorname{rk}_a B_a
                           +\sigma_a((0,1/|x|)).
\]
Fatou's lemma bounds the sum of these integrals on \((-R,R)\) by \(L\).
Let \(R\to\infty\).
The nonnegative constant term must vanish and the integral of the last term is twice the inverse moment, proving (2).

### A bound on the symmetric difference of kernel readings

Here we use any norm \(C^2\) family \(V(u)\) between fixed Hilbert spaces, and a finite list of fixed input vectors.
Let \(p_u\) be its kernel projection, \(N(u)\) the sum of the readings of \(p_u\) on this list, and \(\rho\) the corresponding measure of \(|V(0)|\).
For small \(s>0\) we claim
\[
          N(s)+N(-s)-2N(0)\le
             C\left(s^2+\int_{(0,\infty)}
                             \min(1,s^2/v^2)\,d\rho(v)\right).       \tag{5}
\]
For a vector \(d\) in the list decompose
\[
   d=p_0d+e+V(0)^*\eta,\qquad
   e=\mathbf1_{(0,s]}(|V(0)|)d .
\]
Use the polar decomposition to take
\(\|\eta\|^2=\int_{(s,\infty)} v^{-2}\,d\rho_d(v)\), with \(\rho_d\) the reading for this vector.
Since \(p_u V(u)^*=0\),
\[
          \|p_u d\|^2\le
             \|p_0d+e+(V(0)-V(u))^*\eta\|^2 .
\]
Use the same \(\eta\) for both signs of \(u=s\).
The cross terms of \(p_0d\) with \(e\) vanish by orthogonality.
The sum of the cross terms involving \(p_0d\) and the differences is bounded in absolute value by \(C s^2\|d\|\,\|\eta\|\) using the second derivative.
The two remaining squares cost at most \(4\|e\|^2+C s^2\|\eta\|^2\) by the first derivative.
This gives (5) after summation.
In particular the estimate uses no trace property across different parameters.

### At a decrease of slope

Use the analytic family
\[
        V(u)=
         \binom{X_{a+u}}{Q_a(X_{a+u}-X_a)/u},\qquad V(0)=Z_a .
\]
The lower row does not change the kernel away from zero since \(Q_a X_a=0\).
At zero the kernel is the kernel of \(B_a\) inside \(P_a\), so the sum of its identity readings is exactly \(n-f(a)\) by (2).
For \(u\ne0\) they sum to \(n-r(a+u)\ge n-f(a+u)\), by C1955.
Thus the left side of (5) is at least
\[
                (f'_-(a)-f'_+(a))s+o(s).
\]
This proves the first inequality of (3).
If \(r(a)=f(a)\), the family \(V(u)=X_{a+u}\) alone gives that inequality for \(\mu_a\).

For (4), on the whole input space we have
\[
    \|B_a v\|\le\|Q_a X'_a v\|+C_a\|X_a v\|,
    \qquad
    Z_a^* Z_a\ \ge\ c (X_a^*X_a+B_a^*B_a)
\]
for some \(c>0\), and both positive operators in the comparison have the same kernel.
Adding \(s^2 I\), taking the inverse in reverse order, multiplying by \(s^2\) and subtracting the common kernel projection gives
\[
   \int_{(0,\infty)}\min(1,s^2/v^2)\,d\xi_a(v)
       \le 2\int_{(0,\infty)}
              \frac{s^2}{s^2+c v^2}\,d(\mu_a+\sigma_a)(v).
\]
Here the two summands in \(X_a^*X_a+B_a^*B_a\) live on orthogonal spaces, the first on \(1-P_a\) and the second on \(P_a\).
The \(\sigma_a\) integral is \(o(s)\), since division by \(s\) gives an integrand dominated by \(1/(2\sqrt c\, v)\) and tending to zero at each positive \(v\).
Use (2).
This gives the first inequality of (3) for \(\mu_a\) with a possible change of constant.
If \(X_a\) has closed range, the lower bound on \(|X_a|\) on \(1-P_a\) gives (4), including the vacuous case \(P_a=I\).
The \(\mu_a\) integral would be \(O(s^2)\), a contradiction.

### The two scales of the fixed measure

Suppose a finite positive measure \(\rho\) satisfies the first inequality of (3).
Write \(F(s)=\rho((0,s])\) and \(J(s)=\int_{(s,\infty)}v^{-2}\,d\rho(v)\).
Then \(J(s)\to\infty\), since a bounded limit would make the first integral \(O(s^2)\).
For small \(s\) apply that inequality at \(t=c_1/(2J(s))\).
The integral there is at most \(F(s)+t^2 J(s)\) by splitting at \(s\), regardless of the ordering of \(s,t\).
This gives \(F(s)J(s)\ge c_1^2/4\).
Now \(s^2 J(s)\to0\) by dominated convergence.
If \(F(s)=O(s)\), summation on \(2^l s<v\le2^{l+1}s\) for \(l\ge0\), enlarging the constant in \(F\) away from zero, gives \(J(s)=O(1/s)\).
Hence \(F(s)\ge c' s\) in this case.
These statements prove all the consequences of (3).

Finally when \(D=1\) a nonconstant profile must have a decrease of slope by periodicity and piecewise affinity.
By C1955 every such point occurs on the specified grid.
Central Fourier transformation on the finite cyclic subgroup of order \(q\) decomposes \(X^{(q)}\) into the \(X_{j/q}\), with measure on singular values equal to the arithmetic average.
Indeed choosing the lifted section at each position gives the same phases as before, now read at the \(q\)-th roots of unity.
Closed range on the finite sum gives closed range at every point of the grid.
Alternatively \(L=0\) excludes all drops by C1955, and \(b_{X^{(q)}}(s)=o(s)\) forces the same bound on each component, contradicting (3) for \(\mu_a\) at a decrease of slope.
Thus both tests imply constancy and the integer conclusion by C1955.

## Current assessment

[Selected decision](#decision-reviewed-single-quotient)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:16 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integrality tests on one finite order quotient, the first-order sum formula, the single-fiber obstruction at decreasing slopes and the comparison using (4). |
| argument | [Argument](#argument) | First-order scaling, the disjoint intervals and inverse moments, the symmetric kernel estimate on the augmented family, the fixed-measure bounds and finite cyclic transformation. |
| dependency | [C1955](Yin_C_A1955_v1.md#decision-reviewed-local-positive-spectrum) | Continuous representative, actual ranks dominated by it, finite alternatives and the common rational grid for affine pieces, integral constants and the zero lower limit case. |
| support | [C1080](Yin_C_A1080_v1.md#the-circle-and-the-first-variation) | The derivative between the two kernels and the fixed central Fourier coordinates, checked here for the bounded section. |
| support | [C1083](Yin_C_A1083_v1.md#spectral-data-and-the-kernel-projection) | First-order graph and scaled measures. The proof here is in the period-one variable and does not use higher order hypotheses. |

### Decision reviewed-single-quotient

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:20 |
| status | proved |
| reason | I accept the proof after R1924. The central order uses denominators of the locations of changes of slope. The test allows a drop at a point of closed range and retains the linear bound along a sequence on the original group. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integrality tests on one finite order quotient, the first-order sum formula, the single-fiber obstruction at decreasing slopes and the comparison using (4). |
| argument | [Argument](#argument) | First-order scaling, the disjoint intervals and inverse moments, the symmetric kernel estimate on the augmented family, the fixed-measure bounds and finite cyclic transformation. |
| dependency | [C1955](Yin_C_A1955_v1.md#decision-reviewed-local-positive-spectrum) | Continuous representative, actual ranks dominated by it, finite alternatives and the common rational grid for affine pieces, integral constants and the zero lower limit case. |
| support | [C1080](Yin_C_A1080_v1.md#the-circle-and-the-first-variation) | The derivative between the two kernels and the fixed central Fourier coordinates, checked here for the bounded section. |
| support | [C1083](Yin_C_A1083_v1.md#spectral-data-and-the-kernel-projection) | First-order graph and scaled measures. The proof here is in the period-one variable and does not use higher order hypotheses. |
| review | [R1924](../audits/reviews/Yin_R_A1924_v1.md#finding) | Independent check of the first-order mass account, the sign in the symmetric estimate and the scope of the common quotient. |
