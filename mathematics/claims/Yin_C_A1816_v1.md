---
author: Yin
---

# Exact determinant formulas for two positive free variables over an arbitrary tracial base

For both the sum and the regularized product, one can first optimize a function of each variable separately and then minimize over a common positive element of the base.
For invertible summands the common minimizer is unique even in a diffuse base.
The main issue is ruling out improving sequences with no norm limit.
Clipping bounds their spectra, and small gradients in the trace norm of order two suffice for comparison with a pair of contraction iterations.

I obtained the extension on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It removes the finite dimension restriction in [C691 (4)–(6)](Yin_C_A0691_v1.md#positive-summands) using [the interior identities of C1287 (3)](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs).
The sum formula in this generality will give a product formula with no invertibility assumption.

## Statement

Let \(\mathcal M\) be a von Neumann algebra with a faithful normal finite trace \(\tau\), \(E\) the trace preserving expectation onto a unital von Neumann subalgebra \(\mathcal B\), and \(\ell=\tau\log\) on bounded positive elements, with zero counted at \(-\infty\).
Use \(>0\) for positive boundedly invertible elements.
For \(Z\ge0\) in \(\mathcal M\) define
\[
  f_Z(G)=\ell(Z+G)-\tfrac12\ell(I+G^2),\qquad
  m(Z)=\sup_{G>0,\ G\in\mathcal B} f_Z(G).
\]
Equivalently, replacing the trial by its inverse,
\[
      m(Z)=\sup_{G>0,\ G\in\mathcal B}
         \left\{\ell(I+G^{1/2} ZG^{1/2})-\tfrac12\ell(I+G^2)\right\}.       \tag{1}
\]
The function \(m\) is finite and norm continuous on the positive cone.
For \(Z>0\) the maximizing trial in \(f_Z\) is unique.

Let \(A_1,A_2\ge0\) in \(\mathcal M\) be free over \(\mathcal B\) for \(E\).
Use \(B>0\) in \(\mathcal B\) in both infima.
Then
\[
  \ell(A_1+A_2)=
       \inf_B\left\{\ell(B)+\sum_{i=1}^2 m(B^{-1/2} A_i B^{-1/2})\right\}.  \tag{2}
\]
For \(P,Q\ge0\) free over the same base,
\[
  \ell(I+P^{1/2}Q P^{1/2})
       =\inf_B\left\{m(B^{-1/2}P B^{-1/2})+m(B^{1/2}Q B^{1/2})\right\}.   \tag{3}
\]
Each infimum is attained uniquely if both arguments are positive invertible.
If \(P,Q\) have the same base-valued law, (3) equals \(2m(P)\).

## Argument

### Fixed points on order intervals

We use [bounded multiplicativity and the trace derivative](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
In particular (1) follows by factoring out the inverse trial.
For \(0<cI\le Z\le dI\) put
\[
    Q_Z(H)=E((Z+H)^{-1})^{-1}-H \qquad (H>0\text{ in }\mathcal B).
\]
As in [C691 (9)](Yin_C_A0691_v1.md#subordination-and-a-positive-minimum),
\[
    Q_Z(H)=\min_{E(Y)=I} E\big(Y^* ZY+(Y-I)^*H(Y-I)\big)               \tag{4}
\]
in the operator order.
Substitution of \(Y=(Z+H)^{-1}E((Z+H)^{-1})^{-1}\) and expansion around it proves the minimum by cancellation of the cross terms.
Thus \(cI\le Q_Z(H)\le dI\) by \(E(Y^*Y)\ge I\) and the trial \(Y=I\).
It is order preserving, and using the minimizing trial for \(H\) at \(\lambda H\) gives
\[
             Q_Z(\lambda H)\le\lambda Q_Z(H)-(\lambda-1)cI
                                          \qquad(\lambda\ge1).
\]

Measure distance between \(H,K\) by the least \(\log\lambda\ge0\) such that \(H\le\lambda K\) and \(K\le\lambda H\).
The triangle inequality follows by multiplication of bounds, and inversion is an isometry.
On every fixed interval \([aI,bI]\), \(0<a<b<\infty\), this distance is equivalent to norm distance, since \(\|H-K\|\le b(\lambda-1)\) and \(\lambda\le1+\|H-K\|/a\).
In particular the interval is complete.
The map \(Q_Z\) contracts there by a fixed factor below one, since the comparison factor can be replaced by \(1+(1-c/d)(\lambda-1)\).
The ratio of its logarithm to \(\log\lambda\) extends continuously at one and has maximum below one for \(1\le\lambda\le b/a\).

We use this with the two maps
\[
  G\longmapsto Q_Z(G)^{-1},\qquad
  (H_1,H_2)\longmapsto (Q_{A_2}(H_2),Q_{A_1}(H_1)),                    \tag{5}
\]
the latter with \(cI\le A_i\le dI\) and maximum distance.
On sufficiently large fixed intervals containing their images these maps have unique fixed points with uniform norm convergence of the iterations.
They are also Lipschitz there in \(\|X\|_2=\tau(X^*X)^{1/2}\) with a possibly larger constant by the inverse difference formula and contractivity of \(E\) in this norm.
Consequently a sequence in the interval with fixed point residual tending to zero in that norm converges to the fixed point in that norm.
Indeed for each fixed number of steps the difference from the starting point tends to zero by the Lipschitz estimate, and the iterates approximate the fixed point uniformly as the number of steps grows.
The fixed points also depend uniformly continuously in operator norm on the parameters with common positive bounds, by uniform approximation with finitely many iterations.
All these statements use the fixed point equations only, without any compactness of the interval.

For the second map write the fixed point as \(H_i\) and put \(C=H_1+H_2\).
Then
\[
        E((A_i+H_i)^{-1})=C^{-1},\qquad
        \ell(A_1+A_2)=\ell(A_1+H_1)+\ell(A_2+H_2)-\ell(C).           \tag{6}
\]
Indeed [C1287 (3)](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs) gives the formulas with \(sI\) added on the left in the logarithm, \(C=H_1+H_2-sI\), and \(sI\) added to both outputs of the second map in (5).
Those inputs \(H_i\) are in \([cI,(d+1)I]\) for \(0<s\le1\) and their residuals for (5) tend to zero in norm.
The contraction therefore gives norm convergence, proving (6).

### The inner optimization

The trace gradient of \(f_Z\) is
\[
                 D=E((Z+G)^{-1})-(G+G^{-1})^{-1}.
\]
If \(cI\le Z\le dI\), clipping the spectrum of \(G\) to \([1/d,1/c]\) can only increase \(f_Z\).
In fact on the lower spectral part the compression of the first term dominates that of \((dI+G)^{-1}\), which dominates the second term there.
On the upper part use \((cI+G)^{-1}\) for the reverse inequalities.
Integrate along the line segment to the clipped operator, on which the same comparison applies to the changing parts.
The supremum is finite by the scalar upper estimate obtained on replacing \(Z\) by \(dI\), and is nonnegative by (1).

Take a maximizing sequence in the clipped interval.
Its gradients tend to zero in \(\|\cdot\|_2\).
Indeed they are uniformly bounded in operator norm there and uniformly continuous as functions of \(G\) on a slightly larger interval by the inverse formula.
If \(\tau(D^2)\) stays bounded below by a positive constant on a subsequence, moving each \(G\) a sufficiently small fixed distance in the parameter \(s\) along \(G+sD\) gives a uniform increase.
The derivative along that segment stays above half the initial lower bound by uniform continuity and finiteness of the trace.
This contradicts the choice of sequence.
Since \(E((Z+G)^{-1})=(G+Q_Z(G))^{-1}\), taking inverse differences twice shows that the residual \(G-Q_Z(G)^{-1}\) tends to zero in \(\|\cdot\|_2\).
Hence the sequence converges in that norm to the first fixed point in (5).
On such an interval all the traced logarithms used here are continuous in that norm, by the bounded trace derivative on the connecting segment for their positive arguments.
Thus the fixed point attains the supremum.
Every maximizer is stationary in the open cone and therefore equals that fixed point.

For general \(Z\ge0\), clipping to \([\delta,\delta^{-1}]\) for \(0<\delta<1\) costs at most \(\tau(I)\log(1+\delta^2)\).
Raising the bottom part costs at most half this amount by the increasing first term of \(f_Z\).
For the upper part use (1) with inverse trial and the same bound, using equality of the traces of the logarithms after interchanging two Gram products with an identity added.
On the clipped interval \(f_Z\) is uniformly Lipschitz in \(Z\) by the derivative bound.
This proves finiteness and norm continuity of \(m\).

### The outer optimization

Suppose \(cI\le A_i\le dI\).
Write \(\Phi(B)\) for the objective of (2) and let \(G_i\) maximize \(f_{Z_i}\) for \(Z_i=B^{-1/2}A_i B^{-1/2}\).
Then
\[
           B/d\le G_i\le B/c,\qquad
           H_i=B^{1/2}G_i B^{1/2},\qquad
           Q_{A_i}(H_i)=B^{1/2}G_i^{-1}B^{1/2}.                    \tag{7}
\]
Indeed (4) gives \(cB^{-1}\le Q_{Z_i}(G_i)\le dB^{-1}\), using
\(E(Y^*B^{-1}Y)\ge B^{-1}\) when \(E(Y)=I\), by expansion around \(I\).
Then use the fixed point equation and the definition of \(Q\) under congruence by \(B^{1/2}\).

For \(L=L^*\) in the base the derivative of \(\Phi(B^{1/2}e^{sL}B^{1/2})\) at zero is \(\tau(D_B L)\), where
\[
        D_B=M(G_1)+M(G_2)-I,\qquad M(G)=G^2(I+G^2)^{-1}.             \tag{8}
\]
To see this write \(\Phi\) as the sum of the two optimized values
\[
           \ell(A_i+H_i)
               -\tfrac12\ell\left(I+(B^{-1/2} H_i B^{-1/2})^2\right)
\]
minus \(\ell(B)\), now optimizing in \(H_i\).
At fixed trials the argument inside the square along the path is unitarily conjugate to \(e^{-sL/2}G_i e^{-sL/2}\) by polar decomposition.
Differentiation gives (8) at the optimizers.
This also gives the derivative of the optimized value since its increments are bounded by the changes at the old and new optimizers and these depend continuously on \(B\) by (5).
In particular \(D_B\) depends uniformly continuously on \(B\) on intervals with fixed positive bounds.
Here inverse square roots are uniformly norm continuous on those intervals by polynomial approximation.

Clipping \(B\) to \([c,d]\) does not increase \(\Phi\).
Indeed \(M(G)\le G/2\) and \(I-M(G)\le G^{-1}/2\) by scalar calculus.
Thus \(D_B\le B/c-I\) and \(D_B\ge I-d B^{-1}\).
If \(B'\) is the clipped trial, follow the path \(B\exp(s\log(B'B^{-1}))\) for \(0\le s\le1\).
At each point its logarithmic direction is nonnegative on the part below \(c\), nonpositive on the part above \(d\), and zero elsewhere.
The trace derivative is nonpositive by the two bounds.
On the resulting clipped interval \(\Phi\) is bounded both ways by the uniform bounds for \(m\).

Take a minimizing sequence there.
Then \(\|D_B\|_2\to0\) along the sequence by the same uniform improvement argument as for the maximum, now using direction \(L=-D_B\) in (8).
Indeed \(\|L\|\le1\) and for the derivative at \(s\) the direction at \(B(s)\) is
\[
            B(s)^{-1/2}B^{1/2}e^{sL} L B^{1/2}B(s)^{-1/2},
                     \qquad B(s)=B^{1/2}e^{sL}B^{1/2}.
\]
It tends uniformly to \(L\) as \(s\to0\), so the trace derivative remains uniformly close to the initial one.
This argument uses (8) on the same path recentered at \(s\), by the unitary polar factor of \(B(s)^{-1/2}B^{1/2}e^{sL/2}\).

By (7) the \(G_i\) lie in a fixed interval with positive bounds.
Since \(M(G_1^{-1})=I-M(G_1)\), we obtain
\(\|G_2-G_1^{-1}\|_2\to0\), and also the estimate with indices exchanged.
Indeed the inverse function \(v\mapsto\sqrt{v/(1-v)}\) is uniformly approximable by polynomials on the common spectral interval inside \((0,1)\).
Polynomial differences tend to zero in \(\|\cdot\|_2\) by telescoping using the uniform norm bounds.
It follows from (7) that \(H_i\) have vanishing residual for the second map in (5).
Thus the pair converges in \(\|\cdot\|_2\) to the pair \(H_1^0,H_2^0\) of (6).

The convergence of \(G_2-G_1^{-1}\) to zero gives \(B H_1^{-1}B-H_2\to0\) in the same norm.
The unique positive solution of \(B H^{-1} B=K\) for \(H,K>0\) is
\[
               B=H^{1/2}(H^{-1/2} K H^{-1/2})^{1/2}H^{1/2}.
\]
Apply it with \(H=H_1\) and \(K=B H_1^{-1}B\).
All arguments have fixed positive bounds, so polynomial approximation again gives convergence of \(B\) in \(\|\cdot\|_2\) to the unique \(B_0>0\) solving the equation with \(H=H_1^0,\ K=H_2^0\).
The \(G_i\) converge in the same norm to \(G_i^0=B_0^{-1/2} H_i^0 B_0^{-1/2}\).
These are inverses of one another and maximize at \(B_0\) by (6) and (7), since the equation in (7) is equivalent to the inner fixed point equation.
Thus all traced logarithms at the optimizers converge to the corresponding ones at \(B_0\).
Every minimizer must give the same pair by stationarity (8), hence the same \(B_0\).
Finally
\[
      \ell(H_1^0+H_2^0)
          =\ell(B_0)+\tfrac12\sum_i\ell(I+(G_i^0)^2)
\]
by multiplicativity and the scalar identity for a number and its reciprocal.
Substitution in (6) gives (2).

For general summands add \(\epsilon I\) to each and take the infimum over \(\epsilon>0\).
These infima commute with the infimum over \(B\).
Monotonicity and norm continuity of \(m\) yield (2), even at \(-\infty\).

### Products

For \(Q>0\), add \(\ell(Q)\) to (2) with summands \(P,Q^{-1}\).
This gives (3) by multiplicativity, interchange of the Gram products and the identity
\[
                        m(Z)=\ell(Z)+m(Z^{-1})\qquad (Z>0)
\]
obtained by comparing \(f_Z\) with (1) for \(Z^{-1}\) at the same trial.
In particular the maximizing trials in the original \(f\) for \(Z,Z^{-1}\) are inverse to each other.
When \(P,Q>0\) have the same base-valued law their functions \(f\) agree since the traces can be computed by polynomial approximation.
Thus at \(B=I\) the maximizing trials for \(P,Q^{-1}\) are inverse, giving the fixed point pair in (6) by (7).
This proves attainment at \(I\) and value \(2m(P)\).
For arbitrary \(P,Q\) pass from \(P+\epsilon I,Q+\epsilon I\) in (3) to the infimum over \(\epsilon>0\) by monotonicity on the right, norm continuity on the left and continuity of \(m\).

## Current assessment

[Selected decision](#decision-reviewed-general-base)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T00:51 |
| status | open |
| reason | The extension of the optimization and the passage to the product await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two exact variational formulas over an arbitrary tracial base, with uniqueness for invertible inputs and the identical law case. |
| argument | [Argument](#argument) | Use order contractions, approximate stationary points on clipped intervals and the two positive subordination equations. |
| dependency | [C1287](Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Positive subordination (3) over an arbitrary tracial base. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced logarithm and bounded multiplicativity. |
| support | [C691](Yin_C_A0691_v1.md#decision-reviewed-free-sum-formula) | Earlier finite-dimensional argument, in particular (4)–(6) and (9). |

### Decision reviewed-general-base

| Field | Value |
| --- | --- |
| date | 2026-12-25T00:54 |
| status | proved |
| reason | I accept the proof. Clipping and contraction identify all limiting near-optimizers in the trace norm of order two. The interior identity then fixes the value and monotonicity extends it to singular inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two exact variational formulas over an arbitrary tracial base, with uniqueness for invertible inputs and the identical law case. |
| argument | [Argument](#argument) | Use order contractions, approximate stationary points on clipped intervals and the two positive subordination equations. |
| dependency | [C1287](Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Positive subordination (3) over an arbitrary tracial base. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced logarithm and bounded multiplicativity. |
| support | [C691](Yin_C_A0691_v1.md#decision-reviewed-free-sum-formula) | Earlier finite-dimensional argument, in particular (4)–(6) and (9). |
| review | [R1779](../audits/reviews/Yin_R_A1779_v1.md#finding) | Independent review of both optimizations, limiting arguments, the identical law case and invoked interfaces. |
