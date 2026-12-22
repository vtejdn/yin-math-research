---
author: Yin
---

# Stability of the Fourier diagonal and uniform bounds for generalized inverses

On a product group, can unbounded operators that separate off one coordinate remove the loss from a fixed integral matrix, including at a jump of rank?
We prove that the entire uniform logarithmic bound can be tested after these subtractions.
For an arbitrary affiliated operator the only obstruction at a tight scale is approximation by a short sum of group elements.
For a generalized inverse even this possibility at a diverging scale is excluded, using the original matrix equation and the projection off the kernel.

I developed this argument on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S3](../strategies/Yin_S_A0003.md#route).
It uses [C1308](Yin_C_A1308_v1.md#statement) and resolves the stability question directly on Fourier vectors.
The finite diagonal lemma of [Tao16](https://terrytao.wordpress.com/2016/05/18/a-symmetric-formulation-of-the-croot-lev-pach-ellenberg-gijswijt-capset-bound/) motivates the support count.
The argument below includes its own rank estimate.
For this version I integrated the finite-set estimate in the weights to control the norm of the discarded Fourier part in [the original problem](Yin_C_A1309_v1.md#statement).

## Statement

### Scalar stability

Use the group traces, affiliated inclusions, diagonal \(\Delta_h\) with \(h\ge2\), tails \(F\), and residual
\[
           Y=\Delta_h x-\sum_{i,k} b_{ik}^{(i)} a_{ik}^{(\widehat i)}
\]
of [C1308 (1)](Yin_C_A1308_v1.md#statement), with at most \(r\) slices in total.
There is no moment assumption on the factors.
For a scalar \(x\) put \(z=x\mathbf1_{[0,R]}(|x|)\), and let \(d_r(z)\) be its distance in trace square norm to the sums of at most \(r\) scalar multiples of group elements.
Then for \(R,t>0\) and integers \(m\ge1\)
\[
     d_r(z)^2\le t^2+R^2 m^h(F_Y(t)+F_x(R))
                  + C_{h,r}m^{-1/6}\|z\|_2^2.                       \tag{1}
\]
For a sequence of tests, even in varying groups, if \(x\) is uniformly tight and \(Y\to0\) in measure, then \(x\) differs in measure by a term tending to zero from such sums with uniformly bounded coefficients.
In particular \(\Delta_h x\) is exactly a sum of at most \(r\) slices if and only if \(x\) is a sum on at most \(r\) group elements.

### Uniform estimate using the matrix equation

Fix an \(n\times n\) integral group-ring template \(B\), evaluated in arbitrary discrete groups.
More generally its coefficients and number of terms can be taken from any fixed finite lists of complex numbers and sizes.
Take \(x\) to be any \(n\times n\) affiliated matrix in the same group, and form \(Y\) as above with at most \(r\) slices **per entry**.
Write \(\pi\) for the kernel projection of \(B\).
Use the sum of the group traces on matrix diagonals.
For every \(\theta>0\) there is a constant \(K>1\) depending only on the lists, \(n,h,r,\theta\) such that at every \(t>0\),
\[
   F_x(Kt)\le\theta F_x(t)+K\big(F_Y(t)+F_{Bx}(t)+F_{\pi x}(t)\big).
                                                                        \tag{2}
\]
For \(x=B^\dagger\), the inverse between the supports extended by zero, \(Bx\) is a projection and \(\pi x=0\).
Thus the last two tails vanish for \(t\ge1\).
In particular with \(J_R\) as in C1308 there is a uniform \(C\) such that
\[
                        J_R(B^\dagger)\le C(1+J_R(Y))                \tag{3}
\]
for every \(R\ge0\), without a tightness or rank hypothesis.
Here \(J_\infty(B^\dagger)\) is precisely the negative part integral of the logarithm for \(B\) omitting zero.
Consequently a uniform lower bound for \(\mathcal P_G(B)\) is equivalent to the existence, at each evaluation, of at most the prescribed numbers of slices leaving a uniformly bounded positive logarithmic integral.
The slices can even be chosen anew at each truncation \(R\), with just the bound for that truncation required.
The same equivalence for whole operators holds for uniform integrability of positive logarithms of the inverses, and for uniform bounds or uniform integrability of any fixed positive powers of their positive logarithms or absolute values.
No coefficient rationality or size restriction applies to the slices.

## Argument

### Directions removed from a single coordinate

Use [the array of C1308](Yin_C_A1308_v1.md#the-array-and-the-projection), with \(m\) copies of the group per coordinate, \(M=m^h\) choices, and commuting left projections \(D_i\) of trace at most \(r_i\) before extension, \(\sum_i r_i\le r\).
Their complementary product \(Q\) satisfies \(Q\mathbf X=Q\mathbf Y\).
Use the sum trace on the array.
For a group element \(g\) write
\[
           u_g=m^{-1/2}(g^{(1)},\ldots,g^{(m)})^{\mathsf T}
\]
on a single set of copies.
Regard \(u_g\) both as an operator column with \(u_g^*u_g=1\) and as a unit vector in the column trace Hilbert space.
As vectors these are orthonormal.
As operators their range projections \(P_g=u_g u_g^*\) have trace one and
\[
       \operatorname{Tr}(P_g P_l)=\|u_g^*u_l\|_2^2=1/m\quad(g\ne l),  \tag{4}
\]
since the \(m\) copies of \(g^{-1}l\) are distinct.
Here \(\operatorname{Tr}\) on matrices sums the group traces.

Let \(D\) be any one of the projections before extension, with trace at most \(d\), and \(w_g\) nonnegative summable weights.
For a set \(A\) of size at most \(L\) we have
\[
              \sum_{g\in A}\|D u_g\|_2^2\le d+L\sqrt{d/m}.            \tag{5}
\]
Indeed \(S=\sum_{g\in A}P_g\), \(J=s(S)\) satisfy
\(\operatorname{Tr}((S-J)^2)\le L^2/m\) by (4) and \(\operatorname{Tr}(J)\le\operatorname{Tr}(S)\).
Use \(\operatorname{Tr}(D J)\le d\) and Cauchy–Schwarz on the difference.

Apply (5) with \(A=\{g:w_g>s\}\) and \(L=|A|\) at every \(s>0\).
These sets are finite.
Integration from zero to \(\sup_g w_g\) gives
\[
           \sum_g w_g\|D u_g\|_2^2
               \le d\sup_g w_g+\sqrt{d/m}\sum_g w_g.                 \tag{6}
\]
The term \(d\) is now charged only over an interval of length given by the largest weight.

### The finite Fourier part

For the Fourier coefficients \(c_g\) of \(z\), the column formed from all the diagonal copies of \(z\), divided by \(\sqrt M\), is the Hilbert space vector
\[
                        \xi=\sum_g c_g\, u_g^{\otimes h}.             \tag{7}
\]
The column Hilbert space is identified with the Hilbert space tensor product of the individual column spaces.
This formula holds first for finite sums and then by trace square continuity.
Take \(A\) to consist of \(L=\lfloor m^{1/3}\rfloor\) largest coefficients in absolute value, or all the nonzero ones if fewer.
Write \(\xi_A\) for the corresponding part.
From (6) with \(w_g=|c_g|^2\) off \(A\) and zero on \(A\),
\[
 \|(1-Q)(\xi-\xi_A)\|_2^2
       \le\sum_i \|D_i(\xi-\xi_A)\|_2^2
       \le\sum_i (r_i/L+\sqrt{r_i/m})\|z\|_2^2.         \tag{8}
\]
Indeed \(\sup_{g\notin A}|c_g|^2\le\|z\|_2^2/L\), with zero for an empty remainder.
The right side of (8) is \(O_{h,r}(m^{-1/3})\|z\|_2^2\) since \(L\ge m^{1/3}/2\).
Each inner product for different labels vanishes here because at least one other coordinate retains orthonormal vectors.

On \(\mathbb C^A\) define the two contractions \(U,V\) by sending \(e_g\) respectively to \((1-D_1)u_g\) and to the tensor product of \((1-D_i)u_g\) for \(2\le i\le h\).
The trace of the two defects added together is at most
\[
            \operatorname{tr}(I-U^*U)+\operatorname{tr}(I-V^*V)
              \le r+L\sum_i\sqrt{r_i/m} ,                            \tag{9}
\]
by (5) and \(1-\prod a_i\le\sum(1-a_i)\) on \([0,1]\).
Here \(\operatorname{tr}\) is ordinary matrix trace on \(\mathbb C^A\).
With \(T=\operatorname{diag}(c_g:g\in A)\), \(Q\xi_A\) has squared norm equal to the squared Hilbert–Schmidt norm of \(U T V^{\mathsf T}\), using orthonormal coordinates in the two finite-dimensional spans.

Put \(UT=W|UT|\) in polar form and \(P=W(I-V^*V)^{\mathsf T}W^*\).
Then \(0\le P\le I\), \(\operatorname{tr}(P)\le\operatorname{tr}(I-V^*V)\).
By cyclicity, the squared norm lost on applying \(V^{\mathsf T}\) on the right of \(UT\) is
\[
     \operatorname{tr}(|UT|^2 (I-V^*V)^{\mathsf T})
                           =\operatorname{tr}(T^* U^* P U T).
\]
Thus
\[
      \|(1-Q)\xi_A\|_2^2
          =\operatorname{tr}(T^*(I-U^*U+U^* P U)T).
\]
The middle matrix is a positive contraction of trace at most the right side of (9).
Its diagonal entries weight the numbers \(|c_g|^2\) by at most one each.
So the loss is bounded by the sum of the \(r\) largest squares in the full list, padding by zeros, plus \(L\sum_i\sqrt{r_i/m}\,\|z\|_2^2\).
This use of the *combined* trace avoids charging the largest directions twice.
By (8) we have \(\|(1-Q)(\xi-\xi_A)\|_2\le C_{h,r}m^{-1/6}\|z\|_2\).
The two projected vectors have norms at most \(\|z\|_2\), so by the difference of squared norms
\[
       \left|\|(1-Q)\xi_A\|_2^2-\|(1-Q)\xi\|_2^2\right|
                           \le C_{h,r}m^{-1/6}\|z\|_2^2 .
\]
As \(\|\xi\|_2^2=\|z\|_2^2\), we have
\[
                  d_r(z)^2\le\|Q\xi\|_2^2+
                                 C_{h,r}m^{-1/6}\|z\|_2^2 .          \tag{10}
\]

On the common right cut where all \(X_p\) have absolute value at most \(R\) and all \(Y_p\) at most \(t\), \(Q\xi\) agrees as a column with \(Q\mathbf Y/\sqrt M\), of restricted norm at most \(t\).
The trace loss is at most \(M(F_x(R)+F_Y(t))\).
Everywhere \(\|Q\xi\|\le R\) in operator norm by construction.
Splitting its trace square integral by the common right cut proves (1).

### Convergence in measure and exact equality

Suppose \(x_j\) is uniformly tight and \(Y_j\to0\) in measure.
Write \(a(t)=\limsup_j F_{x_j}(t)\).
By [C1308 (2)](Yin_C_A1308_v1.md#statement), \(a(Ct)\le C a(t)^2\) with \(C>1\).
Starting at any \(t_0\) with \(C a(t_0)<1\), iteration bounds \(C a(C^k t_0)\) by \((C a(t_0))^{2^k}\).
Thus \(R^2 a(R)\to0\) and \(\int_0^\infty 2s a(s)\,ds<\infty\).
For fixed \(R\) this last integral bounds \(\limsup_j\|z_j\|_2^2\) for the cuts at \(R\), by integrating the bounded tails on \([0,R]\) and taking upper limits.
In (1) take upper limits first in \(j\), then as \(R\to\infty\), with \(m,t\) fixed.
We may then let \(m\to\infty\) and \(t\downarrow0\).
It follows that there are \(R_j\to\infty\) with bounded \(\|z_j\|_2\) and \(d_r(z_j)\to0\).
Indeed take successively larger fixed cuts with the two upper limit bounds and pass to each only beyond an index where they hold with an error tending to zero.
Keeping the largest \(r\) coefficients gives the required sums by trace square convergence of the differences and tightness for the discarded spectral part.

For a fixed \(x\) with \(Y=0\), the same iteration gives \(x\in L^2\) and \(R^2F_x(R)\to0\).
By (1), first letting \(R\to\infty\) and then \(m\to\infty,\ t\downarrow0\), we have \(d_r(x)=0\), so its Fourier support has size at most \(r\).
Conversely each group element on the diagonal is itself a slice.

### Testing a moving quantile

Suppose (2) fails for fixed data and \(\theta>0\).
Take counterexamples with \(K_j\to\infty\), thresholds \(t_j>0\), and write \(u_j=F_{x_j}(t_j)>0\).
Let \(C_0>1\) be the constant in [C1308 (2) for the matrix size](Yin_C_A1308_v1.md#statement).
For \(K_j>C_0\),
\[
 \theta u_j+K_j F_{Y_j}(t_j)<F_{x_j}(K_j t_j)
                    \le C_0\big(u_j^2+F_{Y_j}(t_j)\big).
\]
In particular \(u_j>\theta/C_0\), so \(F_{x_j}(K_j t_j)>\theta^2/C_0\).
All three error tails on the right of (2) at \(t_j\) tend to zero.
Fix \(0<\eta<\min\{\theta^2/C_0,1/C_0\}\).
Take \(s_j\) to be the first threshold with \(F_{x_j}(s_j)\le\eta\), using right continuity, so that \(s_j\ge K_j t_j\) and \(F_{x_j}(s_j/2)>\eta\).
The matrices \(y_j=x_j/s_j\) have residuals \(Y_j/s_j\to0\) in measure.
Also \(B_j y_j,\ \pi_j y_j\to0\) in measure.
By C1308 applied to \(y_j\), their upper limit tail obeys the preceding repeated squaring estimate starting at \(t_0=1\) since \(C_0\eta<1\).
Thus the \(y_j\) are uniformly tight, including each omitted finite initial segment.

Apply the scalar conclusion to each entry of \(y_j\), since a matrix entry is a compression and convergence in measure passes to all entries.
We get matrices \(p_j\) of group-ring sums with at most \(r\) terms per entry and uniformly bounded coefficients, with \(y_j-p_j\to0\) in measure.
Indeed convergence of all the entries also gives convergence of the matrix by summing their single-entry embeddings.
The operators \(B_j,\pi_j\) are uniformly bounded, hence \(B_j p_j,\pi_j p_j\to0\) in measure.
Both products are uniformly bounded in norm, so
\[
                        \|B_jp_j\|_2+\|\pi_jp_j\|_2\longrightarrow0.   \tag{11}
\]

Restrict multiplication by \(B_j\) on Fourier vectors to the actual supports used in the entries of \(p_j\), with matrix indices included.
The resulting complex linear maps in the orthonormal coefficient bases have bounded dimensions and only finitely many possible entries, since multiplication uses a fixed finite list and only the coincidences among finitely many products vary.
Their positive singular values therefore have a common positive lower bound, with zero maps allowed.
Project the coefficient vector of \(p_j\) to the kernel of this finite map, giving \(q_j\) with \(B_j q_j=0\) and \(\|p_j-q_j\|_2\to0\) by (11).
We have \(\pi_j q_j=q_j\), hence \(\|q_j\|_2\to0\) by (11).
This would give \(y_j\to0\) in measure, contradicting \(F_{y_j}(1/2)>\eta\).
This proves (2).

### Integration for the generalized inverse

For \(x=B^\dagger\) take \(\theta=1/2\) and integrate (2) at \(t=e^u\) over \(0\le u\le R\).
Shifting the left integral costs at most \(n\log K\), proving (3).
The positive part of the logarithmic integral of \(B\) is bounded by the fixed norm and size bounds.
This proves the lower-bound assertion, the reverse direction using zero slices.
For the remaining assertions, any one of the proposed uniform estimates on \(Y\) implies its tightness.
On taking suprema in (2) for \(t\ge1\) and letting \(t\to\infty\), the limit of the supremal tail of \(B^\dagger\) is at most half itself, hence zero.
Now apply [the moment transfers of C1308](Yin_C_A1308_v1.md#statement).
Zero slices again give the reverse implications.

The estimates hold for all groups and allow the subtracted terms to depend on the evaluation.
They do not construct residuals with controlled positive logarithm or rule out determinant divergence.

## Current assessment

[Selected decision](#decision-reviewed-diagonal-stability)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T20:33 |
| status | open |
| reason | The estimate (6) integrated in the weights and the full argument await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(3), sequence and exact support assertions, and the uniform equivalences. |
| argument | [Argument](#argument) | Column projections, Fourier estimates, two trace defects, scaled limits, finite support maps and integration. |
| dependency | [C1308 estimates](Yin_C_A1308_v1.md#statement) | Equation (2), its matrix version and the moment transfers under tightness. |
| dependency | [C1308 array](Yin_C_A1308_v1.md#the-array-and-the-projection) | Equation (5), the range projections and their trace bounds for arbitrary slices. |
| dependency | [AP18](../audits/literature/AP18/readme.md#central-spectral-variables) | Affiliated operations and spectral calculus in §§2.2 and 7.2. |

### Decision reviewed-diagonal-stability

| Field | Value |
| --- | --- |
| date | 2026-12-22T20:38 |
| status | proved |
| reason | The weighted estimate (6) improves the squared remainder to order m to the power −1/3 and closes the rate gap recorded in R1260 for v1. The independent recheck covers the restored rate and all the uniform conclusions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(3), sequence and exact support assertions, and the uniform equivalences. |
| argument | [Argument](#argument) | Column projections, Fourier estimates, two trace defects, scaled limits, finite support maps and integration. |
| dependency | [C1308 estimates](Yin_C_A1308_v1.md#statement) | Equation (2), its matrix version and the moment transfers under tightness. |
| dependency | [C1308 array](Yin_C_A1308_v1.md#the-array-and-the-projection) | Equation (5), the range projections and their trace bounds for arbitrary slices. |
| dependency | [AP18](../audits/literature/AP18/readme.md#central-spectral-variables) | Affiliated operations and spectral calculus in §§2.2 and 7.2. |
| review | [R1261](../audits/reviews/Yin_R_A1261_v1.md#finding) | Independent verification of v2 including (5)–(10), the matrix quantile, finite coefficient maps and inverse consequences. |
