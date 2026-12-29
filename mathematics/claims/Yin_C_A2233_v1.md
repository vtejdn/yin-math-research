---
author: Yin
---

# Two-letter logarithmic bounds from unequal heights and finite intervals of conjugates

On 29 December 2026 UTC I obtained these bounds for Yin on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The correlated comparison of [C2232](Yin_C_A2232_v1.md#integral-realization-at-positive-regularization) pays for a call by the logarithm of its integral pivot.
We can still control this payment when the only integer height available on the pair takes unequal values.
When one height vanishes a local hypothesis on consecutive conjugates gives the same sharp payment as in the common-height case.

## Statement

### Two different heights

Write \(\ell\) for the full logarithmic determinant with the usual group trace, summed on matrix diagonals.
Let \(g,h\) have infinite order and let \(\eta:\langle g,h\rangle\to\mathbb Z\) be onto.
For
\[
 X=2-g-g^{-1},\qquad Y=2-h-h^{-1},
\]
interchange the letters and invert either as needed so that \(m=\eta(g)\ge l=\eta(h)\ge0\).
For \(u,v\in\mathbb C\), not both zero, we have
\[
       \ell(uX+vY)\ge\log\max(|u|,|v|)-C                              \tag{1}
\]
in the following cases.

1. For \(m=l=1\) and \(g^{-1}h\) of infinite order take \(C=0\).
2. For \(m>l>0\) put \(\xi=l/m\) and take
   \[
   \gamma=\sup_{r>0}\frac{e^{\xi r}+e^{-\xi r}-2}{e^r+e^{-r}+2},
   \qquad
   C=\frac1l\log(1+\gamma^{-l})\le\log(1+6/\xi^2).
   \]
   More precisely the left side is at least \(\log|u|\), with \(\log 0=-\infty\), and for \(|u|<\gamma |v|\) it is at least
   \[
            \log|v|+\frac1l\log\big(1-(|u|/(\gamma|v|))^l\big).      \tag{2}
   \]
3. For \(m=1,l=0\) take \(C=0\) if for every nonempty finite interval of integers \(I\) the group
   \[
           H_I=\langle h_j:j\in I\rangle,\qquad h_j=g^{-j}h g^j,
   \]
   has a nonzero homomorphism to \(\mathbb Z\).
   This condition holds if the kernel of \(\eta\) is locally indicable or even just has a nonzero real character.
   The characters on different intervals need not agree.

In case 3 we also have the matrix bound
\[
  \ell\!\left(C_-g^{-1}+C_0+C_+g+\sum_{a=-s}^r D_a h^a\right)
              \ \ge\ \min_{a\in\{-s,r\}}\log|\det D_a|              \tag{3}
\]
for arbitrary complex square matrices of a common size, \(s,r\) positive integers and both extreme \(D_a\) invertible.
If all nonempty finite subsets \(I\) satisfy the character hypothesis then the three terms involving only \(g\) may be replaced by any matrix Laurent polynomial in \(g\).

### Consequence for integral realizations

Keep the notation and hypotheses of [C2232 for the circuit](Yin_C_A2232_v1.md#correlated-values), using any of the above pairs as markers in place of its common-height pairs.
Put \(x=1-g,\ y=1-h,\ A=X+Y,\ d=\ell(A)\), and let \(\rho\) be the law of \(f=x A^{-1}x^*\).
Then
\[
  d+\log\max(t,1-t)\ \le\ b_\rho(t)\
          \le\ d+\log\max(t,1-t)+C,\qquad 0\le t\le1.              \tag{4}
\]
Use the appropriate \(C_O\) per changing orbit.
For the integral system with one equation \(Au=x^*v\) and output \(xu\) per call on \(v\), and every regularization parameter \(\epsilon>0\),
\[
 J_\epsilon(\widehat P)\ \ge\ J_\epsilon(P(w))+
      \sum_O N_O\left(\int-\log\max(t,1-t)\,d\nu_O(t)-C_O\right).    \tag{5}
\]
Thus any allowed substitution of finite full logarithm excludes divergence for this system.
At equal nullities the inequality also holds with the logarithms omitting zero.
All bounds use the local pair alone, with no global height required.

## Argument

### Extreme terms and a radial parameter

Since \(g,h\) have Haar spectral laws, \(\ell(X)=\ell(Y)=0\).
This handles single terms in (1) and (2).
For the rest assume both scalars are nonzero.
Apply [C513 (2)](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) to the top coefficient after right multiplication by \(g^{-1}\) and reversal of height.
At equal heights the coefficient \(-u-v h g^{-1}\) has logarithm \(\log\max(|u|,|v|)\) by the circle mean, as in [C2214](Yin_C_A2214_v1.md#cancellation-in-the-integral-equations).
For \(m>l\) the coefficient is \(-u\).

Suppose now \(m>l>0\).
For complex \(r\) set
\[
 X_r=2-e^r g-e^{-r}g^{-1},\qquad Y_r=2-e^{\xi r}h-e^{-\xi r}h^{-1},
 \qquad F(r)=\ell(uX_r+vY_r).
\]
The real function \(F\) on the real axis is convex.
Indeed the regularized functions \(J_\epsilon(uX_r+vY_r)\) are smooth and subharmonic in \(r\) by [the differentiation in C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison).
The trace is unchanged by multiplying each group letter \(k\) by \(e^{i\eta(k)\operatorname{Im}r/m}\), so they depend only on \(\operatorname{Re}r\) and have nonnegative real second derivative.
Their decreasing limit is finite everywhere on the real axis by the top coefficient estimate with \(-u e^r\) and the norm bound.

Write \(a=|u|/|v|\) and \(\gamma_r\) for the ratio in the definition of \(\gamma\).
For a real \(r>0\) with \(a<\gamma_r\), set \(E_r=(u/v)Y_r^{-1} X_r,\ \theta=a/\gamma_r\).
Since
\[
 Y_r^{-1}=-\sum_{j\ge1}j e^{-j\xi r} h^{-j},
 \qquad \|E_r\|\le\theta<1,\qquad \ell(Y_r)=\xi r,
\]
by the geometric series and the circle mean, multiplicativity gives
\[
      F(r)=\log|v|+\xi r+
        \operatorname{Re}\sum_{n\ge1}\frac{(-1)^{n-1}}n\tau(E_r^n).
\]
For the last identity differentiate \(\ell(I+tE_r)\) on \(0\le t\le1\) by cyclic differentiation of the regularized positive square with regularization sent to zero.
The path stays uniformly invertible, so this gives \(\operatorname{Re}\tau((I+tE_r)^{-1}E_r)\), whose geometric series integrates term by term.

Every term contributing to \(\tau(E_r^n)\) must have
\[
               m k=l(j_1+\cdots+j_n)>0,
\]
where \(k\) is the net exponent of \(g\) in the \(n\) factors from \(X_r\).
Its exponential weight is one.
Thus for each \(n\) the trace is independent of \(r>0\) by absolute convergence, and it vanishes for \(n<l\) since \((m,l)=1\) and \(k\le n\).
The series for \(F\) therefore gives an affine function with slope \(\xi\) in a neighborhood of the chosen \(r\).
Convexity yields \(F(0)\ge F(r)-\xi r\).

### Keeping the gain from the first vanishing traces

For \(T=-E_r/\theta\), a contraction, write
\[
  H(z)=\tau\big((I+zT)(I-zT)^{-1}\big),\qquad \psi(z)=\frac{H(z)-1}{H(z)+1}.
\]
Inside the unit disk \(H\) has positive real part, since the real part before taking the trace is congruent to \(I-|z|^2 T^*T\) by \((I-zT)^{-1}\).
So \(|\psi|<1\).
Its zero at zero has order at least \(l\), by the vanishing traces.
Applying the maximum principle to \(\psi(z)/z^l\) on circles approaching radius one gives \(|\psi(z)|\le|z|^l\).
In particular for \(0<t<1\)
\[
 \operatorname{Re}\sum_{n\ge1}t^n\tau(T^n)
         =\operatorname{Re}\frac{\psi(t)}{1-\psi(t)}
         \le\frac{t^l}{1-t^l}.
\]
Integrating with \(-dt/t\) from zero to \(\theta\) shows
\(\ell(I+E_r)\ge l^{-1}\log(1-\theta^l)\).
This estimate for contractions uses only the first \(l-1\) vanishing traces.
It is attained for \(T\) uniform on the \(l\)-th roots of unity.

Passing to the supremal ratio now gives (2).
The ratio tends to zero at both ends and is strictly between zero and one inside.
At \(r=1\) it is at least \(\xi^2/6\).
For \(a<\gamma\) use the larger of \(a\) and \((1-(a/\gamma)^l)^{1/l}\) after exponentiating the two lower bounds and dividing by \(|v|\).
This maximum is minimized at their intersection \(a=(1+\gamma^{-l})^{-1/l}\).
For \(a\ge\gamma\) the top coefficient suffices.
This proves case 2, including \(C\le\log(1+1/\gamma)\).

### Successive cuts on the height line

For case 3 the \(h_j\) generate \(\ker\eta\), by moving all powers of \(g\) in a word to the left.
If this kernel has a nonzero real character then it detects some \(h_j\).
After conjugation the character detects any one desired \(h_i\), and its image on \(H_I\) is finitely generated torsion-free abelian, giving the required map.
Local indicability also suffices directly.

Write \(Z\) for the matrix in (3) and \(\delta\) for its proposed lower bound.
Use the decomposition into levels \(g^j\ker\eta\).
On any nonempty finite interval \(I\) its compression \(Z_I\) is a block tridiagonal matrix over \(H_I\) with constant neighboring blocks and diagonal blocks
\[
                        C_0+\sum_{a=-s}^r D_a h_j^a .
\]
We prove \(\ell(Z_I)\ge |I|\delta\) by induction on the number of levels, assigning value zero to the empty matrix.

Choose an onto character of \(H_I\) and let \(B\) be the nonempty set of indices where \(h_j\) has nonzero height.
For \(j\in B\) let \(a_j=r\) at positive height of \(h_j\) and \(a_j=-s\) at negative height.
Multiply block row \(j\) on the left by the unitary \(h_j^{-a_j}\).
All entries now have nonpositive heights.
The height-zero part on such a row is just \(D_{a_j}\) in column \(j\).
The remaining rows are all at height zero.
After ordering \(B\) first, the height-zero matrix is block lower triangular with these invertible diagonal blocks and the compression to \(I\setminus B\).
The latter is the direct sum over its consecutive components of shorter interval matrices, with all their groups contained in the character kernel.
Each has the required finite logarithmic bound by induction and subgroup invariance.
Consequently this triangular coefficient is invertible in the logarithmic ring with logarithm at least \(|I|\delta\), by factoring off a shear as in C513.
C513 (2) with the height reversed proves the induction step.
For arbitrary finite subsets and wider Laurent polynomials there is no need to split into components.
Use the induction hypothesis directly on the smaller subset.

Take intervals \(I=\{0,\ldots,N-1\}\).
For every fixed word in \(Z,Z^*\) the summed trace of the compressed word divided by \(N\) tends to the trace of the word in the original group.
Indeed away from a bounded number of boundary levels every path is retained.
The diagonal identity coefficient there is the original identity coefficient, since a displacement returning to the same level is conjugated by \(g^j\) in level coordinates.
All norms are uniformly bounded, so continuous functional calculus gives
\(J_\epsilon(Z)=\lim_N J_\epsilon(Z_I)/N\ge\delta\).
Now let \(\epsilon\downarrow0\).
This proves (3), which for \(uX+vY\) gives \(\log|v|\).
Combined with the top coefficient it proves case 3.

### From the pencil to the circuit

The [calculation of C2214 (4)](Yin_C_A2214_v1.md#cancellation-in-the-integral-equations) uses just the infinite orders for
\[
    U_\rho(z)=\ell((1-z)X-zY)-d,\qquad U_\rho(0)=U_\rho(1)=-d .
\]
Integrating \(\log(t(1-t))\le-\log4\) gives \(d\ge\log2\).
Use (1) and the [maximum principle argument of C2232](Yin_C_A2232_v1.md#the-marker-and-the-auxiliary-variables) with the additional constant \(C\).
Indeed the real boundary estimate uses \(|a-t|\le\max(a,1-a)\max(t,1-t)\) for \(a,t\in[0,1]\), while the difference of potentials tends to zero at infinity.
Approaching the farther endpoint gives the lower bound without the constant.
This proves (4).
The same Gram calculation there applies to the bounded Schur complement and triangular pivots here, giving (5) by C2232 (1).
The equal-nullity limit follows by subtracting the common contribution at zero.

No uniform bound as \(l/m\to0\) follows from the estimate in case 2.
In case 3 a finite interval generating a group with finite abelianization can stop the induction.
The argument also leaves open pairs with no integer height.

## Current assessment

[Selected decision](#decision-reviewed-unequal-heights)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T03:19 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-letter logarithmic bounds, the matrix estimate and costs at positive regularization. |
| argument | [Argument](#argument) | Convexity, vanishing traces, the disk estimate, interval compression and the circuit comparison. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, shears and the coefficient bound (2) on a split integer height. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Cyclic differentiation and subharmonicity for regularized logarithms of bounded analytic families. |
| dependency | [C2214](Yin_C_A2214_v1.md#decision-reviewed-marker-cost) | The two-letter potential and endpoints using only infinite orders, and the common-height calculation. |
| dependency | [C2232](Yin_C_A2232_v1.md#decision-reviewed-correlated-cost) | Boundary argument, correlated comparison, pivot estimate and equal-nullity limit. |

### Decision reviewed-unequal-heights

| Field | Value |
| --- | --- |
| date | 2026-12-29T03:22 |
| status | proved |
| reason | The trace gap controls the radial logarithm before convexity transfers the estimate to zero. At zero height the consecutive interval induction instead preserves the exact extreme coefficient bound. R2198 verifies these proofs and the effect on the integral system. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-letter logarithmic bounds, the matrix estimate and costs at positive regularization. |
| argument | [Argument](#argument) | Convexity, vanishing traces, the disk estimate, interval compression and the circuit comparison. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, shears and the coefficient bound (2) on a split integer height. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Cyclic differentiation and subharmonicity for regularized logarithms of bounded analytic families. |
| dependency | [C2214](Yin_C_A2214_v1.md#decision-reviewed-marker-cost) | The two-letter potential and endpoints using only infinite orders, and the common-height calculation. |
| dependency | [C2232](Yin_C_A2232_v1.md#decision-reviewed-correlated-cost) | Boundary argument, correlated comparison, pivot estimate and equal-nullity limit. |
| review | [R2198](../audits/reviews/Yin_R_A2198_v1.md#finding) | Independent inspection of (1)–(5) and the four dependency interfaces including the two forms of the character hypothesis. |
