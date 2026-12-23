---
author: Yin
---
# Rationality of one-sided holonomic functions in the rank closure

Failure of relative property (T) for an infinite cyclic subgroup makes its intersection with the ambient rank closure a field by [C547](Yin_C_A0547_v1.md#statement).
We prove rationality for every element of that intersection given by a one-sided holonomic function, allowing a quotient for the boundary values.
The proof uses finite sections of a graph of two analytic multipliers.
A recurrence of least order among all polynomial multiples gives a uniform bound on the number of long zero intervals of the coefficients of any further multiple.

The main agent for Yin developed this argument on 23 December 2026 UTC for [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#route).

## Statement

Let \(G\) be a discrete group with an infinite-order element \(h\) such that \((G,\langle h\rangle)\) fails relative property (T).
Write \(E_G\) for the rank closure in the affiliated algebra of the actual \(*\)-regular closure of \(\mathbb CG\) under left convolution.
Rank is the group trace of the range projection, summed on matrix diagonals.
Identify the affiliated algebra of \(\langle h\rangle\) with measurable functions modulo null sets on the circle with normalized Haar measure, taking \(h\) to \(z\).

Suppose \(a,b\) are bounded measurable functions on the circle with vanishing negative Fourier coefficients, \(b\ne0\) almost everywhere and \(b_0\ne0\).
Use the same letters for the formal series of their Fourier coefficients and write \(f=a/b\) in \(\mathbb C[[z]]\).
Assume the coefficients \(f_n\) are P-recursive, meaning they satisfy
\[
           \sum_{j=0}^r p_j(n) f_{n+j}=0\quad(n\gg1),\qquad
           p_j\in\mathbb C[n],\quad p_0p_r\ne0.                    \tag{1}
\]
We allow \(r=0\).
Then
\[
         a(h)b(h)^{-1}\in E_G
             \quad\Longleftrightarrow\quad f\in\mathbb C(z).       \tag{2}
\]
In this case the boundary quotient agrees almost everywhere with the rational function.
Multiplication by any nonzero rational function of \(h\) and replacement of \(h\) by \(h^{-1}\) preserve the test.

In particular any single-valued meromorphic algebraic branch in the open unit disk with boundary values giving an element of \(E_G\) is rational.
The conclusion also applies to a bounded analytic multiplier such as \(\exp(z)\), excluding its value at \(h\) from \(E_G\).
The result makes no assertion of one-sidedness for an arbitrary element of the intersection.
It needs neither finite torsion bounds nor assumptions on logarithmic determinants.

## Argument

### A uniform bound on consecutive zeros

Assume \(f\) is nonrational.
For a sequence considered up to eventual equality let \(S\) be forward shift.
The eventual sequences form a vector space over \(\mathbb C(n)\) by pointwise multiplication and \(S\) acts semilinearly by \(n\mapsto n+1\).
The span of all integer shifts of the coefficient sequence is finite dimensional by (1), solving in both directions.
For a nonzero sequence in this space the dimension of its own shift span is the smallest possible recurrence order.
Indeed the first dependence of successive forward shifts has nonzero first and last coefficients by invertibility of shift, and then generates a spanning interval by solving in both directions.

Among all \(g=c f\) with \(0\ne c\in\mathbb C[z]\), choose one with smallest dimension \(r\) of the shift span of its coefficients.
Such coefficients are finite linear combinations of backward shifts of the original sequence.
No multiple is eventually zero since \(f\) is nonrational, so \(r\ge1\).
Fix a recurrence (1) of order \(r\) for \(g\).
For every \(0\ne P\in\mathbb C[z]\) of degree at most \(m\) the coefficients \(y\) of \(Pg\) have exactly the same shift span as those of \(g\), by inclusion and minimality.

There is a constant \(C\ge1\) depending only on \(g\) and the recurrence such that
\[
       \#\{n\ge0:y_n=y_{n+1}=\cdots=y_{n+r-1}=0\}
                                      \le C(m+1).                   \tag{3}
\]
To see this put \(v_n=(g_n,\ldots,g_{n+r-1})^{\mathsf T}\).
For some \(n_0\), all \(n\ge n_0\) satisfy the recurrence with nonvanishing leading and trailing coefficients and \(v_n\ne0\), since a zero vector would give a zero tail.
There is an invertible rational companion matrix \(B(n)\) such that \(v_n=B(n)v_{n+1}\) there.
Write \(B=U/q\) with polynomial entries of \(U\) and \(q\) of degrees bounded by \(D\) and \(q(n)\ne0\) there.
Then for \(n\ge n_0+m\),
\[
      (y_n,\ldots,y_{n+r-1})^{\mathsf T}
       =\left(\sum_{j=0}^m P_j B(n-j)\cdots B(n-1)\right)v_n ,
\]
where the term for \(j=0\) uses the identity.
After clearing the common denominator \(\prod_{k=1}^m q(n-k)\), this matrix has entries of degree at most \(Dm\).
Its determinant is nonzero as a polynomial, since the \(r\) consecutive shifts on each side form bases of the same space over \(\mathbb C(n)\).
Thus at most \(rDm\) such integers can give zero vectors.
Including smaller indices proves (3).

### Finite sections of an operator preserving all future half-lines

Let \(h\) act by a measure-preserving transformation on a probability space and take the tracial crossed product by \(\langle h\rangle\).
In the fiber model of [C547](Yin_C_A0547_v1.md#vectors-vanishing-on-a-set-of-indices), left \(h\) shifts the index upward on \(\ell^2(\mathbb Z)\) and left functions act by diagonal multiplication along the orbit.
A bounded column operator \(T\) over this algebra with \(l\) outputs has fibers \(T_x\).
Assume that input supported on \([i,\infty)\) has output supported there for every integer \(i\).
For the finite section \(T_x[N]\) using input and output indices \(0,\ldots,N-1\), we have
\[
                    \mathbb E\operatorname{rank} T_x[N]
                                     \le N\operatorname{rk} T.      \tag{4}
\]

Indeed let \(K_i(x)\) be the closed span of \(T_x e_j\) for \(j\ge i\), and \(L_i(x)=K_i(x)\ominus K_{i+1}(x)\).
These are measurable fields by successive finite spans and limits.
The projections of the \(L_i\) sum orthogonally to the range projection, since the union of the \(K_i\) spans the range densely and their intersection vanishes by the support condition.
By stationarity the expected sum of the \(l\) diagonal entries at index zero of the projection of \(L_i\) equals that at index \(-i\) of the projection of \(L_0\).
This covariance follows for the algebra generators from the fiber formulas and passes to bounded operators by normality.
The trace is the expectation at index zero, so summing nonnegative entries gives \(\operatorname{rk} T=\mathbb E\dim L_0\).
Finally output restriction to the section kills \(K_N\), and the section image lies in the restriction of \(K_0\).
Its dimension is at most \(\sum_{i=0}^{N-1}\dim L_i\), proving (4).

### An incompatible rank on the complement of an event

We may assume \(G\) countable.
Indeed a sequence of regular expressions witnessing rank approximation uses only countably many group elements, and a subgroup containing those elements and \(h\) inherits failure of the relative property by restriction of representations.
The trace and the regular operations are preserved by the subgroup inclusion.

Suppose (2) fails in the direction from membership to rationality.
Use the \(c,g,r,C\) fixed above and put \(u=c(h)a(h)b(h)^{-1}\in E_G\).
By [C547, (8) and (9)](Yin_C_A0547_v1.md#commutators-in-rank) with half-circle events there are probability-preserving actions of \(G\) and event projections \(D_j\) with
\[
  \mathbb E(D_j\mid\mathcal I_j)\longrightarrow 1/2
     \ \text{in } L^2,\qquad
  \Pr(D_j\triangle hD_j)\longrightarrow0,\qquad
  \operatorname{rk}[D_j,u]\longrightarrow0,                         \tag{5}
\]
where \(\mathcal I_j\) denotes invariance under \(h\).
For a fixed \(j\) write \(D=D_j,\ Q=1-D\).
In the cyclic crossed product form
\[
           T=\binom{Q b(h)}{Q c(h)a(h)}
            =\binom{Q}{Q u} b(h).
\]
Since \(b(h)\) is an affiliated unit, subtracting \(u\) times the first row from the second in the affiliated algebra gives
\[
                \operatorname{rk}T\le \Pr(Q)+\operatorname{rk}[D,u]. \tag{6}
\]
The cyclic and full crossed products give the same ranks by trace preservation.
Both bounded entries of \(T\) preserve the future half-lines by their Fourier supports.

Identify section inputs with polynomials of degree less than \(N\) modulo \(z^N\).
On the section \(b\) acts by an invertible lower triangular matrix since \(b_0\ne0\).
Right multiplication of the section by its inverse therefore gives the same ordinary rank as the map
\[
                     P\longmapsto (Q_x P,Q_x(gP\bmod z^N)),          \tag{7}
\]
where \(Q_x\) keeps the indices \(i\) with \(h^i x\in Q\) in the point-action convention.
Its first component already has rank the number of kept indices.
Let \(m=\lfloor\alpha N\rfloor\) with \(0<\alpha<1/(8C)\).
If there are more than \(C(m+1)\) starting indices of runs of \(r\) consecutive kept positions in the section, then (3) makes the second component injective on the polynomials of degree less than \(m\) supported on the discarded positions.
Their dimension adds to the rank of the first component.

The conditional probability given \(\mathcal I_j\) of an \(r\)-run of \(Q\) tends in \(L^1\) to \(1/2\) as \(j\) grows.
Indeed it differs from the conditional probability of \(Q\) by an \(L^1\) error at most \(\sum_{i=1}^{r-1} i\Pr(D\triangle hD)\).
For all sufficiently large \(j\), with probability at least \(3/4\) this conditional probability and that of \(D\) both exceed \(1/3\).
For each such fixed \(j\), run counts divided by \(N\) and discarded counts in the first \(m\) positions divided by \(m\) converge in probability to the respective conditional probabilities as \(N\to\infty\), by the mean ergodic argument in [C547](Yin_C_A0547_v1.md#asymptotically-invariant-functions-on-the-circle).
Ignoring the last \(r-1\) possible starts does not affect the limit.
Thus for all large \(N\) the two counts exceed \(N/4\) and \(m/4\) together with probability at least \(1/2\).
The first count then exceeds \(C(m+1)\).
Averaging (7) and using (4) gives
\[
                  N\operatorname{rk}T\ge N\Pr(Q)+m/8 .
\]
Taking \(N\to\infty\) contradicts (5) and (6) for sufficiently large \(j\).

If \(f\) is rational, clearing its polynomial denominator gives an identity between polynomial multiples of \(a\) and \(b\), first for their coefficients and hence in \(L^2\).
Nonzero polynomials of \(h\) are units in the affiliated algebra with inverses in the regular closure, proving the converse and the rational multiplier assertion.
Inversion of \(h\) preserves the cyclic group and its relative property.

### Algebraic and exponential examples

For a single-valued meromorphic algebraic branch \(w\) in the disk choose a polynomial equation \(\sum_{j=0}^d A_j(z)w^j=0\) with \(A_d\ne0\).
The function \(A_d w\) satisfies a monic polynomial equation with polynomial coefficients, so is bounded in the disk by the elementary root bound and has removable singularities at its poles.
It has radial limits everywhere, since along each radius the cluster set is compact and connected and lies among the finitely many roots of the limiting monic polynomial.
Dominated convergence gives the bounded boundary function with the indicated Taylor coefficients and no negative Fourier coefficients.
The series of \(A_d w\) is P-recursive.
Indeed differentiation in characteristic zero preserves the finite extension of \(\mathbb C(z)\) generated by this algebraic germ, by implicit differentiation of its separable minimal polynomial.
A linear dependence of derivatives gives a nonzero polynomial-coefficient differential equation after clearing denominators.
Taking coefficients gives (1) after shifting indices, since for each fixed shift the contributions of different derivative orders have distinct degrees as polynomials in the index.
Apply (2) with \(b=1\) and undo the polynomial factor.
For \(\exp(z)\) the coefficients \(1/n!\) give (1) directly and no nonzero polynomial multiple has a zero tail, by multiplying its coefficients by \(n!\) and comparing falling factorials.

### Relation to other cyclic tests

[C548](Yin_C_A0548_v1.md#statement) proves rationality for arbitrary measurable multipliers under its phase hypotheses.
Here no prescribed nearly invariant eigenphases are required.
Searches on 23 December 2026 UTC for zeros of polynomial multiples of P-recursive series, analytic crossed products and ranks of finite sections did not supply the uniform estimate (3) or this cyclic conclusion.
All recurrence and finite section estimates used here are proved above.

## Current assessment

[Selected decision](#decision-reviewed-holonomic)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T07:28 |
| status | open |
| reason | The recurrence and crossed-product estimates await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Cyclic rationality for one-sided P-recursive quotients under failure of relative property (T). |
| argument | [Argument](#argument) | Minimal shift span, a polynomial bound on zero runs, finite sections and almost invariant events. |
| dependency | [C547](Yin_C_A0547_v1.md#decision-reviewed-cyclic-gaussian) | The cyclic fiber convention, conditional event estimates (8), mean ergodic argument and rank commutators (9). |

### Decision reviewed-holonomic

| Field | Value |
| --- | --- |
| date | 2026-12-23T07:33 |
| status | proved |
| reason | Minimality makes the determinant nonzero for every polynomial tested. The section bound then gives a positive rank cost independent of the action. The source attribution missing from the initial submission is supplied below. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Cyclic rationality for one-sided P-recursive quotients under failure of relative property (T). |
| argument | [Argument](#argument) | Minimal shift span, a polynomial bound on zero runs, finite sections and almost invariant events. |
| dependency | [C547](Yin_C_A0547_v1.md#decision-reviewed-cyclic-gaussian) | The cyclic fiber convention, conditional event estimates (8), mean ergodic argument and rank commutators (9). |
| support | [Stanley, Theorems 2.1 and 1.5](../audits/literature/Sta80/readme.md#yin) | Attribution for the algebraic series and P-recursive implications proved locally, with no imported proof premise. |
| review | [R1329](../audits/reviews/Yin_R_A1329_v1.md#finding) | Independent review of the entire argument, examples and C547 interface at the initial submission. |
