---
author: Yin
---

# A generalized Karcher equation for families bounded in measure

The [common compression test](Yin_C_A0868_v1.md#a-group-criterion) uses a projection selected for an entire group.
For the group of signs of a single spectral resolution one can first average the orbit of the identity.
An arithmetic average can be unbounded in measure even for a uniformly tight family.
Instead we average relative resolvents, which are always contractions.

## Statement

### Center of a family of positive affiliated units

Let \((\mathcal M,\tau)\) be a von Neumann algebra with a faithful normal tracial state and set \(\mathcal U=L^0(\mathcal M)\).
A mean \(m\) on a nonempty index set \(J\) is a positive unital linear functional on \(\ell^\infty(J)\).
For a uniformly operator-norm bounded family \(Y_j\) in \(\mathcal M\) let \(m_j Y_j\in\mathcal M\) be specified by
\[
          \varphi(m_j Y_j)=m_j\varphi(Y_j)
                       \qquad(\varphi\in\mathcal M_*).
\]
Call a family of positive affiliated units \(A_j\) tight in both directions if it and its inverses are [bounded in measure](Yin_C_A0868_v1.md#a-group-criterion).
Assume this tightness and take any mean \(m\), with no countable additivity assumption.

There exists exactly one positive affiliated unit \(H\) such that
\[
       m_j\,R_H(A_j)=\tfrac12 I,\qquad
       R_H(A)=(I+H^{-1/2} A H^{-1/2})^{-1}.                           \tag{1}
\]
It satisfies, for \(L>0\) and \(\epsilon=\pm1\),
\[
        \tau(1_{(4L,\infty)}(H^\epsilon))
             \le4\sup_j\tau(1_{(L,\infty)}(A_j^\epsilon)).            \tag{2}
\]
Replacing \(A_j\) by \(A_j^{-1}\) replaces \(H\) by \(H^{-1}\).
Replacing every \(A_j\) by \(V^* A_j V\), for the same \(V\in\mathcal U^\times\), replaces \(H\) by \(V^* H V\).
If all \(A_j\) belong to the affiliated algebra of a unital von Neumann subalgebra, \(H\) also belongs to that affiliated algebra.

### Stability and limits

For positive affiliated units \(B_n\) tight in both directions, if
\[
                 \|m_j R_{B_n}(A_j)-I/2\|_1\longrightarrow0,
\]
then \(B_n\to H\) and \(B_n^{-1}\to H^{-1}\) in measure.
In particular the centers of the families clipped by scalar spectral calculus to \([1/n,n]\) have these two limits.
No common moment bound on the inputs is needed.

## Argument

### Bounded intervals

For finitely many positive boundedly invertible inputs the equation is the \(s=1/2\) case of the [generalized Karcher equation of Pálfia](../audits/literature/Pal16/readme.md#yin), since the normalized monotone kernel is \(2(t-1)/(t+1)\).
Here we prove the assertions directly in the finite trace setting, including for general means.

The displayed formula for the mean of a bounded family defines a bounded linear functional on the predual, hence an element of the algebra.
This operation preserves order.
It commutes with left and right multiplication by fixed bounded elements.
Its \(L^1\) and \(L^2\) norms are bounded by the suprema of the respective norms by testing against bounded operators in the trace and Hilbert pairings.
For the second assertion one can use density in \(L^2\) or test against the mean itself.
See [AP18, Section 7.4](../literature/pdf/AP18.pdf#page=119) for these pairings.
Every use of \(m\) below is on bounded scalar functions or uniformly bounded operator families.

First assume \(a I\le A_j\le b I\) for constants \(0<a\le b<\infty\).
On that operator interval equation (1) is the fixed point equation
\[
                  H=\left(2m_j(H+A_j)^{-1}\right)^{-1}.
\]
The right hand side is order preserving by the two inversions.
It maps the interval into itself by the bounds on the sum.
Iterating from \(a I\) gives an increasing sequence with a strong limit in the interval.
This is also an \(L^2\) limit by normality of the trace and the uniform bound.
The resolvent identity gives an \(L^2\) Lipschitz bound uniform in \(j\) for the inner inversion, since \(\|(H+A_j)^{-1}\|\le1/(2a)\).
The outer inversion has the same continuity by its uniform lower bound before inversion.
Thus the limit solves (1).
Only uniform estimates passed through the mean.

### Tail control and covariance

We use the [tracial topology of convergence in measure](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) and the [product estimates of C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices).
The positive cone is closed there, and continuous scalar functions of self-adjoint elements are continuous for this topology by [BHL21, Proposition 5.7](../literature/pdf/BHL21--arxiv-v2.pdf#page=37) with the [sequential scope convention](../audits/literature/BHL21/Yin_U001.md#separability-in-the-applications).
Inversion at a unit is continuous among units.
Indeed reduce by fixed multiplication to \(I+Z_n\to I\), and use the small spectral subspace estimate in [C869](Yin_C_A0869_v1.md#error-of-the-disk-cut).

For any proposed solution \(H\), put \(e=1_{(4L,\infty)}(H)\).
For an input \(A\), replace it by \(A\wedge L\) in \(R_H(A)\).
The two resolvents are positive contractions and their difference has rank at most \(\tau(1_{(L,\infty)}(A))\), since the inverse identity factors the difference through the removed part.
Thus its trace norm is bounded by the same number.
The inequality \(I-(I+D)^{-1}\le D\) for \(D\ge0\) gives
\[
              e(I-R_H(A\wedge L))e
                         \le L e H^{-1}e\le e/4 .
\]
Pairing the equation for \(I-R_H\) against \(e\) yields
\(\tau(e)/2\le\tau(e)/4+\sup_j\tau(1_{(L,\infty)}(A_j))\).
Also \(R_{H^{-1}}(A^{-1})=I-R_H(A)\) by scalar calculus on the relative operator.
This proves (2) in both directions.
For the clipped inputs and every \(L>1\), the same original upper tail bounds suffice.

Under congruence by \(V\) the relative operator is conjugated by the unitary
\[
                    U=(V^*H V)^{-1/2}V^*H^{1/2} .
\]
Both products of \(U\) with its adjoint equal \(I\) in \(\mathcal U\), implying it is bounded.
It is independent of \(j\), so the mean of the resolvents, and also its residual from \(I/2\), transform by this same unitary.
The congruent family remains tight in both directions by the product estimates.

### Separation of approximate solutions

Suppose \(H_n,K_n\) are two sequences of positive units tight in both directions, for which the two residuals in (1) tend to zero in trace norm.
We prove \(H_n-K_n\to0\) in measure.
It suffices first to treat \(H_n,K_n\) which are bounded with bounded inverses at each \(n\), without assuming bounds uniform in \(n\).
Indeed clipping both to \([1/n,n]\) leaves these sequences tight and changes each term by a quantity tending to zero in rank.
The difference of the inverse square roots before and after each clipping satisfies this same rank bound.
By splitting the product at the two outside factors and using the resolvent identity, each resolvent in (1) then changes by at most twice that rank bound in rank, uniformly in \(j\).
The trace norm changes by at most the same amount, since the two values are positive contractions.
This also controls the change of their mean.

Suppress \(n\) and change coordinates by \(H_n^{-1/2}\).
The two proposed centers now are \(I,e^D\), with
\[
      D=\log(H_n^{-1/2} K_n H_n^{-1/2}),\qquad
      A'_j=H_n^{-1/2} A_j H_n^{-1/2}.
\]
The self-adjoint \(D\) is bounded at this fixed \(n\).
Define for \(0\le t\le1\)
\[
      Z_t=(I+e^{-tD/2} A'_j e^{-tD/2})^{-1}
              = e^{tD/2}(e^{tD}+A'_j)^{-1}e^{tD/2}.
\]
The notation suppresses \(j\).
For a possibly unbounded \(A'_j\) the middle inverse is bounded by \(e^{\|D\|}I\).
The resolvent identity in the affiliated algebra with the bounded difference \(e^{tD}-e^{sD}\) gives norm differentiability and
\[
                        Z'_t=(D Z_t+Z_t D)/2-Z_t D Z_t .
\]
Let \(J_D=\operatorname{sgn}D\), with value zero at zero.
We have
\[
                    \tau(J_D Z'_t)\ge\tau(|D| Z_t(I-Z_t)).           \tag{3}
\]
In fact the difference is
\(\tau(|D| Z_t^2)-\tau(J_D Z_t D Z_t)\).
Use the joint spectral measure of left and right multiplication by \(D\) on the vector \(Z_t\in L^2(\mathcal M)\).
By traciality and \(Z_t^*=Z_t\) the measure is symmetric on the two variables \(x,y\).
The difference integrates
\((\operatorname{sgn} x-\operatorname{sgn} y)(x-y)/2\)
against this measure, giving (3).

If the \(D\) do not tend to zero in measure, pass to a subsequence and choose fixed \(\alpha,\beta>0\) with \(\tau(1_{(\alpha,\infty)}(|D|))\ge\beta\).
The operators \(e^D\) and their inverses are bounded in measure by the original tightness assumptions.
This holds uniformly also for \(e^{\pm tD/2}\) since \(0\le t\le1\).
Thus the family \(e^{-tD/2} A'_j e^{-tD/2}\), over all \(t,j,n\), is tight in both directions.
For some \(M>1\) its spectral projection \(f\) on \([1/M,M]\) always has complement trace less than \(\beta/2\).
Consequently \(Z_t(I-Z_t)\ge M(1+M)^{-2} f\).
The trace of the product of \(f\) and \(1_{(\alpha,\infty)}(|D|)\) is at least \(\beta/2\), without assuming they commute.
So the right side of (3) is at least \(\alpha\beta M/(2(1+M)^2)\).
Integrate in \(t\) for each fixed input.
The same positive lower bound holds for every \(\tau(J_D(Z_1-Z_0))\) and hence for its mean.
But the latter is bounded in absolute value by the sum of the two residual trace norms, by covariance at the endpoints.
This contradiction proves \(D\to0\) in measure.
It follows that
\[
           K_n-H_n=H_n^{1/2}(e^D-I)H_n^{1/2}\longrightarrow0
\]
in measure by boundedness in measure of the outside factors.
The inverse identity gives the same conclusion for \(H_n^{-1}-K_n^{-1}\).

### Limit for the original inputs

Clip all \(A_j\) to \([1/n,n]\) and take a solution \(H_n\) in the corresponding bounded interval.
By (2) these solutions are tight in both directions.
Their residuals for the **original** inputs tend to zero in trace norm, since the rank difference for the input clipping is bounded by the sum of the two original tails above \(n\), uniformly in \(j\).
Here the inverse identity bounds the resolvent rank difference by that same rank.
The comparison just proved, applied to any two subsequences, makes both \(H_n\) and \(H_n^{-1}\) Cauchy in measure.
Completeness and continuity of multiplication give mutual positive inverses \(H,H^{-1}\) as their limits.

The products \(H_n^{-1/2} A_j H_n^{-1/2}\) converge to \(H^{-1/2} A_j H^{-1/2}\) in measure uniformly in \(j\).
Otherwise a choice of one offending \(j\) on a subsequence would contradict the product estimates with a varying middle factor bounded in measure.
The resolvent identity with the two outside contractions gives uniform convergence of the resolvents in measure.
This gives uniform \(L^1\) convergence by splitting their absolute values at any small threshold and using their common norm bound.
Thus \(H\) solves (1).
The comparison for two sequences proves uniqueness by taking two constant solutions, and proves stability by keeping one sequence constant at \(H\).
This also completes the covariance and inverse assertions.

If the inputs are affiliated with a unital von Neumann subalgebra, perform this construction in the subalgebra with its restricted trace.
The mean there has the same value in the ambient algebra since every normal functional restricts to a normal functional.
The two solutions agree by uniqueness.
This last reasoning also proves compatibility of (1) with normal trace-preserving inclusions when the same scalar mean is used.

## Current assessment

[Selected decision](#decision-reviewed-resolvent-center)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T05:41 |
| status | open |
| reason | Check the generalized Karcher equation at the relative resolvent kernel under tail bounds alone, particularly the mean operation and the strict comparison of two approximate solutions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Any mean on a uniformly two-sided tight family of positive affiliated units, tail estimates, covariance, uniqueness and stability in measure. |
| argument | [Argument](#argument) | Bounded intervals, rank-controlled clipping, differentiated path, joint spectral measure of left and right multiplication, Cauchy convergence for both inverse limits. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts and products with bounded families in measure. |
| dependency | [C869](Yin_C_A0869_v1.md#error-of-the-disk-cut) | Inversion in measure near the identity among affiliated units. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Completeness and continuity of the affiliated algebra operations. |
| dependency | [BHL21](../audits/literature/BHL21/Yin_U001.md#separability-in-the-applications) | Proposition 5.7 on scalar functions and spectral probabilities under convergence in measure on each sequence. |
| dependency | [AP18](../literature/pdf/AP18.pdf#page=119) | Section 7.4 on the predual and tracial products. |
| support | [Pal16](../audits/literature/Pal16/readme.md#yin) | Attribution for the bounded generalized Karcher equation at parameter one half, proved here by a tracial argument. |

### Decision reviewed-resolvent-center

| Field | Value |
| --- | --- |
| date | 2026-12-20T05:45 |
| status | proved |
| reason | Clipping gives solutions of bounded problems with the original uniform tail control. The sign of the relative logarithm detects separation of two approximate solutions uniformly over the inputs. Both inverse limits therefore exist in measure. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Any mean on a uniformly two-sided tight family of positive affiliated units, tail estimates, covariance, uniqueness and stability in measure. |
| argument | [Argument](#argument) | Bounded intervals, rank-controlled clipping, differentiated path, joint spectral measure of left and right multiplication, Cauchy convergence for both inverse limits. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts and products with bounded families in measure. |
| dependency | [C869](Yin_C_A0869_v1.md#error-of-the-disk-cut) | Inversion in measure near the identity among affiliated units. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Completeness and continuity of the affiliated algebra operations. |
| dependency | [BHL21](../audits/literature/BHL21/Yin_U001.md#separability-in-the-applications) | Proposition 5.7 on scalar functions and spectral probabilities under convergence in measure on each sequence. |
| dependency | [AP18](../literature/pdf/AP18.pdf#page=119) | Section 7.4 on the predual and tracial products. |
| support | [Pal16](../audits/literature/Pal16/readme.md#yin) | Attribution for the bounded generalized Karcher equation at parameter one half, proved here by a tracial argument. |
| review | [R828](../audits/reviews/Yin_R_A0828_v1.md#finding) | Independent full check of the predual pairing, comparison for noncommuting inputs, truncation estimates, subalgebras, covariance and uniqueness. |
