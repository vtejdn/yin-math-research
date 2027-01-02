---
author: Yin
---

# The difference of two regularized logarithms under a conditional expectation

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#next-discriminating-step-and-decision-conditions), I considered how to return from a normalized positive form to the actual omitted-zero logarithm.
The comparison [in Nayak, Theorem 4.1](../literature/pdf/Nay18b--arxiv-v2.pdf#page=11) gives the order of the ordinary determinants.
If both vanish it is useful to retain the finite differences before taking the limit.

## Statement

### A relative formula before omitting zero

Work in a finite von Neumann algebra with a faithful normal tracial state \(\tau\), using \(\|B\|_2^2=\tau(B^*B)\).
Let \(E\) be the trace-preserving conditional expectation onto a von Neumann subalgebra and \(X\ge0\) bounded.
Suppose
\[
           Y=E X,\qquad X\le mY,\qquad m\ge1 .
\]
Put \(Q=\mathbf1_{\{0\}}(Y)\le Q_X=\mathbf1_{\{0\}}(X)\).
There is a unique \(0\le T\le mI\) with
\[
             X=Y^{1/2}T Y^{1/2},\qquad TQ=Q .
\]
It satisfies \(E T=I\).
Allow infinite cost at a kernel in \(D=-\tau\log T\).
For \(s>0\) define the real number
\[
              D_s=\tau\log(Y+sI)-\tau\log(X+sI).
\]
Then
\[
 \begin{split}
       D_s&=\int_s^\infty
        \|(X+vI)^{-1/2}(X-Y)(Y+vI)^{-1}\|_2^2\,dv,\\
       D_s&\uparrow D\in[0,\infty]\qquad(s\downarrow0),\\
       D_s&\ge\frac{\|X-Y\|_2^2}{2(\|X\|+s)^2}.
 \end{split}                                                         \tag{1}
\]
In particular the limiting cost vanishes exactly for \(X=Y\).
The leading term when the kernels differ is given by
\[
           \lim_{s\downarrow0}\frac{D_s}{\log(1/s)}
                                       =\tau(Q_X-Q).                 \tag{1a}
\]
If \(Q_X=Q\), for the normalized **omitted-zero** logarithm
\(\ell_0(A)=\int_{(0,\infty)}\log t\,d\mu_A(t)\) of a bounded positive operator,
\[
                     \ell_0(X)=\ell_0(Y)-D .                         \tag{2}
\]
This is an extended identity without subtraction of two negative infinities.

### Changing the normalizing form

In the rest of the statement assume \(Q_X=Q\).
Put \(\widehat X=X+Q,\ \widehat Y=Y+Q\).
Suppose \(R\) is bounded positive injective in the subalgebra and
\[
        \widehat X=R P R,\qquad 0\le P\le I,\qquad
                   Y_0=E P\ge\epsilon I\qquad(\epsilon>0).
\]
Then \(T\) is unitarily conjugate to \(Y_0^{-1/2}P Y_0^{-1/2}\) and
\[
 \begin{split}
             D&=\tau\log Y_0-\tau\log P\le-\tau\log P,\\
      \tau\mathbf1_{[0,u]}(T)&\le \tau\mathbf1_{[0,u]}(P)
                                             \qquad(u\ge0).          \tag{3}
 \end{split}
\]
In particular \(D\) is finite exactly when \(-\tau\log P\) is finite.
For a bounded positive operator \(A\) write \(p_A(t)=\tau\mathbf1_{(0,e^{-t}]}(A)\) for any real \(t\).
For \(t\in\mathbb R,\ v\ge0\),
\[
 \begin{split}
              p_X(t+v)&\le p_Y(t)+\tau\mathbf1_{[0,e^{-v}]}(P),\\
              p_Y(t)&\le p_X(t-\log m).
 \end{split}                                                         \tag{4}
\]
Consequently if \(\tau((-\log P)^q)<\infty\) for \(q>0\), the nonzero negative logarithms of \(X,Y\) have finite \(q\)-th moment together.

## Argument

### The relative operator

Since \(Q=\mathbf1_{\{0\}}(Y)\) belongs to the subalgebra, \(\tau(QX)=\tau(QY)=0\), so \(Q\le\mathbf1_{\{0\}}(X)\).
In general the reverse inclusion can fail, as for a rank-one projection in size two and the normalized trace expectation onto scalars.
The bound \(X\le 2Y\) holds in that example.

The form given by \(\|X^{1/2}\xi\|^2\) on \(Y^{1/2}\xi\) is well-defined and bounded by \(m\|Y^{1/2}\xi\|^2\).
It extends to the complement of \(Q\).
Its representing positive operator on that space together with the identity on \(Q\) gives \(T\), unique by density and the condition on \(Q\).
It belongs to the algebra, since uniqueness gives invariance under conjugation by every unitary in the commutant.
Equivalently this is the bounded factorization step of [Douglas, Theorem 1](../literature/pdf/Dou66--institutional.pdf#page=1) for \(X^{1/2},Y^{1/2}\), with bound \(\sqrt m\), followed by forming a Gram operator on the support of \(Y\).
Taking expectation in the identity for \(X\) gives \(Y=Y^{1/2}(ET)Y^{1/2}\).
Since \((ET)Q=Q\), the same density gives \(ET=I\).

### The integral

Write \(X_v=X+vI,\ Y_v=Y+vI,\ B=X-Y\).
As \(v\to\infty\), \(D_v\to0\) by subtracting \(\log v\) from both logarithms.
For \(v>0\), scalar differentiation under the spectral integrals and the resolvent identity give
\[
 \begin{split}
      -D'_v&=\tau(X_v^{-1}-Y_v^{-1}),\\
       X_v^{-1}-Y_v^{-1}
           &=-Y_v^{-1}B Y_v^{-1}+Y_v^{-1}B X_v^{-1}B Y_v^{-1}.
 \end{split}
\]
The first term on the right has trace zero because \(EB=0\) and \(Y_v^{-1}\) is in the subalgebra.
This proves the integral formula, with a nonnegative integrand.
Moreover
\[
     \|B\|_2\le(\|X\|+v)^{3/2}
                         \|X_v^{-1/2}B Y_v^{-1}\|_2
\]
by multiplying back on both sides and using \(\|Y\|\le\|X\|\).
Integration gives the lower bound in (1).

For a bounded positive \(A\), \(\log(x+s)/\log(1/s)\) tends to zero at every \(x>0\) and to \(-1\) at zero.
It is uniformly bounded on \([0,\|A\|]\) for \(0<s\le1/2\).
This gives (1a) by dominated convergence for the two spectral measures.

### The limit at zero

For \(s>0\) put \(T_s=Y_s^{-1/2}X_sY_s^{-1/2}\).
Then
\[
           T_s=H_s T H_s+I-H_s^2,\qquad
                   H_s=\big(Y(Y+sI)^{-1}\big)^{1/2}.                 \tag{5}
\]
In particular \(T_s\le m I\), and \(T_s\to T\) strongly as \(s\downarrow0\) since \(H_s\to I-Q\) strongly and \(TQ=Q\).
In the trace representation this follows from spectral calculus and the uniform bounds.
By [the trace logarithm calculation in C1192](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) for congruence by a positive invertible,
\[
                             D_s=-\tau\log T_s .
\]
This is the normalization in [Nayak, Theorem 4.1](../literature/pdf/Nay18b--arxiv-v2.pdf#page=11) at \(A=X_s\), since \(E X_s=Y_s\).

For \(0<u<1\) one has the comparison
\[
       \tau\mathbf1_{[0,u]}(T_s)\le \tau\mathbf1_{[0,u]}(T).          \tag{6}
\]
Indeed on the left spectral subspace consider \(\xi\mapsto\mathbf1_{[0,u]}(T)H_s\xi\).
A vector in the kernel has \(H_s\xi\) in the spectral subspace above \(u\).
If \(H_s\xi\ne0\), (5) gives
\[
  \langle T_s\xi,\xi\rangle
      > u\|H_s\xi\|^2+\|\xi\|^2-\|H_s\xi\|^2\ge u\|\xi\|^2 .
\]
If \(H_s\xi=0\), the left side equals \(\|\xi\|^2\).
Thus the map is injective on the indicated subspace, and the polar part of the map restricted by that spectral projection proves (6).

The trace distributions converge weakly by (5), using polynomial approximation on \([0,m]\).
Indeed in the trace representation one has convergence against the identity vector, and the uniform norm bound gives strong convergence for every polynomial.
The positive logarithm is bounded and continuous there with value zero at zero.
For the negative logarithm the tails at \(e^{-t}\) converge for almost every \(t>0\).
If its integral for \(T\) is finite, (6) gives domination, and otherwise Fatou's inequality gives divergence to \(+\infty\).
Hence \(D_s\to-\tau\log T\) in the asserted extended sense, proving (1).
If \(X=Y\), \(T=I\).
For \(X\ne Y\) the lower bound at any fixed \(s>0\) gives \(D>0\).

Now assume \(Q_X=Q\).
In \(\tau\log(X+sI)+D_s=\tau\log(Y+sI)\) the two contributions from \(Q\) agree.
If \(\ell_0(Y)\) is finite then writing the first term off the kernel as the right hand side off the kernel minus \(D_s\) and taking limits gives (2).
If \(\ell_0(Y)=-\infty\), the nonnegative \(D_s\) forces \(\ell_0(X)=-\infty\) as well.
Here the limits off the kernel follow by monotone convergence after subtracting a fixed upper bound.

### The second normalization

We have \(\widehat Y=R Y_0 R\) by bimodularity and \(\widehat X=\widehat Y^{1/2}T\widehat Y^{1/2}\) since \(TQ=Q\).
Write the polar decomposition
\[
            Y_0^{1/2}R=U\widehat Y^{1/2}.
\]
It has unitary \(U\) since the product is injective with dense range.
Then
\[
        \widehat X=\widehat Y^{1/2}
                       U^*Y_0^{-1/2}P Y_0^{-1/2}U
                       \widehat Y^{1/2}.
\]
Cancel the outer factors by dense range and injectivity.
The first equality in (3) follows by logarithmic multiplicativity for bounded operators, including zero determinant, and the inequality follows from \(Y_0\le I\).
For multiplicativity one may use [C1327 (3)](Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) on scaled contractions.
Split the lower cutoff equally among the factors and let the total cutoff tend to infinity on both sides, then restore the scalar norms.
This also gives the congruence identity used at positive \(s\).

For the second inequality of (3) write \(P=Y_0^{1/2}UTU^*Y_0^{1/2}\).
Equivalently test \(Y_0^{-1/2}P Y_0^{-1/2}\) on its lower subspace at \(u\).
The map \(\xi\mapsto\mathbf1_{[0,u]}(P)Y_0^{-1/2}\xi\) is injective there, because \(\|Y_0^{-1/2}\xi\|\ge\|\xi\|\) and on the upper subspace the quadratic form of \(P\) strictly exceeds \(u\) times squared norm for nonzero vectors.
Taking the support traces proves the comparison.

### Lower subspaces away from zero

On the nonzero lower subspace of \(X\) at \(e^{-(t+v)}\), consider the column map
\[
    \xi\ \longmapsto\
    \begin{pmatrix}
       \mathbf1_{(0,e^{-t}]}(Y)\xi\\
       \mathbf1_{[0,e^{-v}]}(T)Y^{1/2}\xi
    \end{pmatrix}.
\]
If the first component vanishes, a nonzero vector in this subspace satisfies \(\|Y^{1/2}\xi\|^2>e^{-t}\|\xi\|^2\) by equality of the kernels.
If the second vanishes as well then \(\langle X\xi,\xi\rangle>e^{-t-v}\|\xi\|^2\), a contradiction.
The trace of the initial support of the column restricted to that subspace is therefore \(p_X(t+v)\).
The final support is under the diagonal sum of the two indicated projections, so (3) gives the first inequality of (4).
For the second use \(X\le mY\) on the nonzero lower subspace of \(Y\) at \(e^{-t}\).
The projection onto the nonzero lower subspace of \(X\) at \(m e^{-t}\) is injective there by the same strict comparison on its complement away from the kernel.
This proves (4).
Taking \(v=t\ge0\) for the first bound, the moment statement follows by integrating the tails with \(qt^{q-1}\), since a bounded shift of the parameter preserves finiteness at infinity.

### Earlier inequalities and the scope of the comparison

I checked [Nayak, arXiv v2, Theorems 4.1 and 4.4](../audits/literature/Nay18b/readme.md#yin), including [p. 13, (4.5)](../literature/pdf/Nay18b--arxiv-v2.pdf#page=13).
Theorem 4.1 at \(A=X_s\) and \(\Phi=E\) gives \(D_s\ge0\) with equality exactly for \(X=Y\).
Theorem 4.4 at the same regular input gives the inverse comparison \(Y_s^{-1}\le E(X_s^{-1})\), hence the sign of \(-D'_s\).
The trace is faithful and normal, and \(X_s\ge s I\).
At \(s=0\) the ordinary determinant inequality for \(X\) alone permits both determinants to vanish.
The integral, limit and omitted-zero conclusions above are proved directly, using the normalized comparison even in that case.

## Current assessment

[Selected decision](#decision-reviewed-relative-formula)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T00:01 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The regularized log difference and its integral, detection of unequal kernel traces, the omitted-zero identity at a common kernel, and comparison with a second normalization. |
| argument | [Argument](#argument) | Resolve the trace of the inverse difference, bound the small singular mass under simultaneous regularization, and compare the low spectral spaces by injective column maps. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Trace logarithm calculation for bounded invertible congruence. |
| dependency | [C1327](Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs) | Both inequalities of (3) for bounded multiplicativity including infinite loss. |
| support | [Nay18b](../literature/pdf/Nay18b--arxiv-v2.pdf#page=11) | Attribution of the determinant order and the comparison of inverses at a positive regularization, Theorems 4.1 and 4.4. |
| support | [Dou66, Theorem 1](../literature/pdf/Dou66--institutional.pdf#page=1) | Attribution for the bounded factorization in the construction of the relative operator. |

### Decision reviewed-relative-formula

| Field | Value |
| --- | --- |
| date | 2027-01-02T00:07 |
| status | proved |
| reason | The regularized trace difference has a nonnegative integral and converges to the full logarithmic loss of the relative operator. The coefficient of the logarithmic divergence detects the kernel difference. At a common kernel the formula compares omitted logarithms without subtracting two infinite quantities. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The regularized log difference and its integral, detection of unequal kernel traces, the omitted-zero identity at a common kernel, and comparison with a second normalization. |
| argument | [Argument](#argument) | Resolve the trace of the inverse difference, bound the small singular mass under simultaneous regularization, and compare the low spectral spaces by injective column maps. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Trace logarithm calculation for bounded invertible congruence. |
| dependency | [C1327](Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs) | Both inequalities of (3) for bounded multiplicativity including infinite loss. |
| support | [Nay18b](../literature/pdf/Nay18b--arxiv-v2.pdf#page=11) | Attribution of the determinant order and the comparison of inverses at a positive regularization, Theorems 4.1 and 4.4. |
| support | [Dou66, Theorem 1](../literature/pdf/Dou66--institutional.pdf#page=1) | Attribution for the bounded factorization in the construction of the relative operator. |
| review | [R2979](../audits/reviews/Yin_R_A2979_v1.md#finding) | Independent full review of the trace formulas, both kernel cases, the spectral argument for the limit, every moment order, and the statements and applicability of the cited external and local inputs. |
