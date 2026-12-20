---
author: Yin
---

# Conditional expectation by spectral localization

In the [joint spectral test](../tasks/Yin_T_A0009_v1.md#flexible-milestones) one can localize some of the observables and leave the others free to act between measurements.
We determine what happens to their products, including in continuous spectrum.

## Statement

Let \((\mathcal M,\tau)\) be finite with a faithful normal tracial state, \(X=(X_1,\dots,X_d)\) a bounded self-adjoint tuple, \(N=W^*(X)\), \(Q_y=\sum_i(X_i-y_i)^2\) and \(c_s=(s/\pi)^{d/2}\).
Let \(e\) be the largest central projection of \(N\) with \(eN\) abelian.
Define
\[
  \mathcal B=(eN)'\cap e\mathcal M e,\qquad
  \Phi(B)=E_{\mathcal B}(eBe),
\]
where the conditional expectation preserves the restricted trace.
Write \(f(eX)\) for joint functional calculus in the corner with identity \(e\).
All corner expressions, including a corner exponential, are zero if \(e=0\).

For every integer \(n\ge0\), \(t_0,\ldots,t_n>0\) summing to one, \(B_1,\ldots,B_n\in\mathcal M\) and bounded continuous scalar \(f\) on \(\mathbb R^d\), we have the following limit in \(L^1(\mathcal M,\tau)\).
\[
 \begin{split}
 &c_s\int f(y)e^{-s t_0 Q_y} B_1 e^{-s t_1 Q_y}
                           \cdots B_n e^{-s t_n Q_y}\,dy\\
 &\hspace{35mm}\longrightarrow
           f(eX)\Phi(B_1)\cdots\Phi(B_n) \qquad(s\to\infty).           \tag{1}
 \end{split}
\]
The product for \(n=0\) is the identity of the corner.
For \(A\in\mathcal M\), without a self-adjointness restriction, this gives
\[
 c_s\int f(y)\exp(A-sQ_y)\,dy\longrightarrow
             f(eX)\exp_{e\mathcal M e}\big(\Phi(A)\big).             \tag{2}
\]
The convergence in (2) is locally uniform in any fixed finite list of complex linear parameters in \(A\), including all derivatives.
In particular the first derivative at zero with \(f=1\) recovers \(\Phi\) in \(L^1\).
The trace of (1) with \(n=2,\ B_1=B^*,\ B_2=B,\ f=1\) tends to \(\|\Phi(B)\|_2^2\).

### Recovering the full relative commutant

For each single coordinate use (1) with \(n=1,\ f=1,\ t_0=t_1=1/2\) and denote the resulting limit map by \(P_j\).
Let \(\alpha_j>0,\ \sum_j\alpha_j=1\).
Even for a noncommuting tuple, for every \(B\in\mathcal M\),
\[
        \left(\sum_j\alpha_j P_j\right)^k(B)
                \longrightarrow E_{N'\cap\mathcal M}(B)
                  \quad\text{in } L^2,\quad k\to\infty .             \tag{3}
\]
The right side is the center-valued trace when \(B\in N\).
Each \(P_j\) here can even be replaced before iteration by its integral at any fixed strictly positive scale, also allowing a different scale for each \(j\).

If \(X\) commutes, (1) recovers the conditional expectation onto \(N'\cap\mathcal M\), including on diffuse spectral subspaces.
In a commutative ambient algebra \(\Phi\) is the identity.
For a commuting self-adjoint tuple in a matrix algebra it is the sum of compressions to common eigenspaces.
If \(X\) does not commute, the surviving corner is determined inside \(N\) even if \(\mathcal M\) is a factor.

## Argument

### Discarding the other spectral summand

Write \(h_i=e^{-s t_i Q_y}\).
The kernel integrals exist by the Gaussian estimate in [C847](Yin_C_A0847_v1.md#metric-differentiation).
By estimating a single factor in trace norm and the others in operator norm we obtain for the left side of (1) the bound
\[
              \|f\|_\infty (n+1)^{d/2}\prod_{j=1}^n\|B_j\| .          \tag{4}
\]
Indeed for an index \(i\) with largest \(t_i\),
\[
             c_s\int \|h_i\|_1\,dy=t_i^{-d/2}M_{s t_i}(0)
                        \le (n+1)^{d/2}
\]
by [the heat bound](Yin_C_A0847_v1.md#integrated-heat-and-joint-spectral-mass).

Split each \(h_i=eh_i+(1-e)h_i\).
In any term containing a complementary factor, estimate that factor in trace norm.
Its integrated bound is
\[
             t_i^{-d/2}\big(M_{s t_i}(0)-\tau(e)\big)\to0
\]
by [the abelian summand formula](Yin_C_A0847_v1.md#an-estimate-by-polynomial-relations).
Only finitely many terms occur for fixed \(n\), and every \(t_i\) is positive.
Thus only the term with all heat factors on \(e\) remains, compressing each intermediate \(B_j\) on both sides.
This does not require \(e\) to commute with \(B_j\).

### Localization in the abelian corner

Now work in the corner, keeping its finite trace, and suppress the symbol \(e\).
The coordinates commute.
The trace-preserving expectation is the restriction of the orthogonal projection in \(L^2\), as in [AP18, Theorem 9.1.2](../literature/pdf/AP18.pdf#page=146), applied after normalizing any nonzero restricted trace.
We give the additional approximation argument needed here.

For \(B\) in this corner,
\[
   B-E_{\mathcal B}B\ \in\
    \overline{\sum_{j=1}^d[X_j,e\mathcal M e]}^{\,\|\cdot\|_2}.        \tag{5}
\]
In fact the orthogonal complement of this sum is the joint kernel of the self-adjoint operators of left minus right multiplication by \(X_j\).
This is the fixed space for conjugation by the unitaries generated as a group by \(\exp(iuX_j)\), \(u\in\mathbb R\), by differentiation and exponentiation.
The closest vector to zero in the closed convex hull of the orbit of \(B\) exists and is unique in Hilbert space.
It is fixed and is the orthogonal projection onto that fixed space, since the pairing with every fixed vector is constant on the hull.
It is a bounded element of the corner of norm at most \(\|B\|\).
Indeed choose a net of bounded convex combinations converging in \(L^2\) and a weak-star cluster point in the same norm ball.
Pairing against bounded elements by the trace identifies that cluster point with the \(L^2\) limit.
A bounded fixed element belongs to \(\mathcal B\), so the projection is \(E_{\mathcal B}B\).
This proves (5).

Fix an intermediate position occupied by \(B\), with adjacent time proportions \(a,b>0\).
The remaining factors outside these two heat factors are bounded by the product of the other operator norms.
Replacing \(B\) by an error \(D\) gives the bound
\[
 \begin{split}
 c_s\int\|e^{-s a Q_y}D e^{-s b Q_y}\|_1\,dy
 &\le \left(c_s\int\|e^{-s a Q_y}D\|_2^2\,dy\right)^{1/2}
       \left(c_s\int\|e^{-s b Q_y}\|_2^2\,dy\right)^{1/2}\\
 &= (2a)^{-d/4}(2b)^{-d/4}\|D\|_2\sqrt{\tau(e)}.                   \tag{6}
 \end{split}
\]
Both evaluations use commutation of the coordinates and the scalar Gaussian integral.

For \(D=[X_j,C]\) with \(C\) bounded, subtract \(y_j\) from \(X_j\) in both terms.
In the first term use
\[
      \|e^{-s a Q_y}(X_j-y_j)\|\le(2\exp(1)s a)^{-1/2}
\]
by joint functional calculus, and integrate the trace norm of the right heat factor, which gives \(b^{-d/2}\tau(e)\) with the normalization.
For the other term interchange left and right.
For each fixed commutator this gives convergence to zero, also for every finite sum of them.
Equation (6) permits passage to the \(L^2\) closure.
By (5) one can successively replace each \(B_j\) by its conditional expectation with error tending to zero.
The new factors commute with the heat factors and keep their original order with respect to one another.
The heat factors multiply to \(e^{-sQ_y}\).
The [continuous inversion formula](Yin_C_A0847_v1.md#recovery-by-three-kernels) on \(e\) proves (1).

### An arbitrary bounded perturbation

The exponential in (2) is the sum over \(n\ge0\) of integrals of the products in (1), with all \(B_j=A\), over the simplex \(t_i\ge0,\ \sum_i t_i=1\).
Use \(dt_1\cdots dt_n\) and \(t_0=1-\sum_{i\ge1}t_i\).
Indeed expanding the heat factors gives a term with exponents \(m_0,\dots,m_n\) and scalar integral
\[
           \int\prod_{i=0}^n\frac{t_i^{m_i}}{m_i!}\,dt
                    =\frac{1}{(n+\sum_i m_i)!}
\]
by successive scalar integrations.
This gives every ordered word in \(A,-sQ_y\) exactly once in the absolutely convergent exponential series at each \(y\).
The estimate proving (4) bounds the integral of the trace norm, including on the simplex boundary, by a summable majorant after integration over the simplex,
\[
           \|f\|_\infty (n+1)^{d/2}\|A\|^n/n! .
\]
Thus (1) on its interior suffices by dominated convergence and gives (2).
For finitely many complex parameters expand the \(n\) occurrences of \(A\) multilinearly.
The sum of norms is bounded by the same majorant with \(\|A\|\) replaced by a bound for the sum of the coefficient norms times the absolute parameters on a larger polydisc.
This proves local uniform convergence, also for derivatives by the Cauchy formula.
The first derivative and the two-insertion trace assertion follow directly, since the expectation respects adjoints.

### Finite scale and iteration

On \(L^2(\mathcal M,\tau)\) let \(L_j,R_j\) denote left and right multiplication by \(X_j\).
The one-coordinate map at scale \(s>0\) is
\[
       B\longmapsto
       (s/\pi)^{1/2}\int_{\mathbb R}
             e^{-s(X_j-y)^2/2} B e^{-s(X_j-y)^2/2}\,dy
           =\exp\big(-s(L_j-R_j)^2/4\big) B.
\]
Use the joint functional calculus of the commuting pair \(L_j,R_j\) and complete the scalar square.
The map on bounded operators takes values in \(\mathcal M\) by norm integration.
It is a positive self-adjoint contraction on the Hilbert space, and the spectral theorem gives strong convergence as \(s\to\infty\) to the projection onto \(\ker(L_j-R_j)\).
For bounded inputs this is \(P_j\), also by uniqueness of the \(L^1\) limit in (1).
The projection description extends to all of \(L^2\) by density.

Each of the averages in (3), whether at finite positive scales or at the limit, is a positive self-adjoint contraction.
Its fixed space is \(\bigcap_j\ker(L_j-R_j)\) because a positive weighted sum of the nonnegative quadratic forms of the deficits can vanish only if they all vanish.
By the spectral theorem its powers converge strongly on \(L^2\) to projection onto that space.
For bounded inputs the convex hull argument for (5) applies without the commutation assumption on the generators.
It identifies this projection with the trace-preserving expectation onto \(N'\cap\mathcal M\).
For \(B\in N\) all conjugates and the bounded limit lie in \(N\), so this is the expectation onto its center.
For \(a,b\in N\), pairing \(ab-ba\) with any central element gives zero, which proves the trace property.

In particular the result of iteration is independent of the weights, the scales and the choice of bounded self-adjoint generators of \(N\).
For a commutative ambient algebra the assertion about the identity is immediate.
For commuting matrices the joint projections \(p_\lambda\) give the conditional expectation \(B\mapsto\sum_\lambda p_\lambda Bp_\lambda\) by orthogonal projection in \(L^2\).
The distinction between (1) and (3) is already present for two generating self-adjoint matrices in \(M_2(\mathbb C)\).
In that case (1) has zero limit whereas (3) gives the normalized trace times the identity.

## Current assessment

[Selected decision](#decision-reviewed-localization)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T02:55 |
| status | open |
| reason | Check the operator-valued limit, compression under interspersed insertions, the analytic expansion, and the order and topology of the iterated expectation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All finite insertions, bounded tilts with derivatives, and recovery of the relative commutant by iteration at positive or limiting scales. |
| argument | [Argument](#argument) | Trace-norm estimates, the commuting corner, commutator approximation, the simplex formula and two spectral projection arguments. |
| dependency | [C847](Yin_C_A0847_v1.md#decision-reviewed-joint-mass) | Total heat bound, limit on the complementary summand and inversion on the abelian part. |
| support | [AP18](../literature/pdf/AP18.pdf#page=146) | Theorem 9.1.2 on the conditional expectation obtained by orthogonal projection. |

### Decision reviewed-localization

| Field | Value |
| --- | --- |
| date | 2026-12-20T02:59 |
| status | proved |
| reason | All positive time proportions give the same conditional expectation after simultaneous localization. The separate one-coordinate maps already recover the full relative commutant by iteration at any fixed positive scales. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All finite insertions, bounded tilts with derivatives, and recovery of the relative commutant by iteration at positive or limiting scales. |
| argument | [Argument](#argument) | Trace-norm estimates, the commuting corner, commutator approximation, the simplex formula and two spectral projection arguments. |
| dependency | [C847](Yin_C_A0847_v1.md#decision-reviewed-joint-mass) | Total heat bound, limit on the complementary summand and inversion on the abelian part. |
| support | [AP18](../literature/pdf/AP18.pdf#page=146) | Theorem 9.1.2 on the conditional expectation obtained by orthogonal projection. |
| review | [R803](../audits/reviews/Yin_R_A0803_v1.md#finding) | Independent inspection of both limits, all bounded insertions, the analytic expansion, mixed derivatives and spectral projection arguments, including the operator-algebra inputs. |
