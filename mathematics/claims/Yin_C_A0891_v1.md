---
author: Yin
---

# Scaling a semicircular perturbation between two projections

For the initial derivative under a Brownian perturbation the fresh variables are free from the coefficient algebra.
Its covariance factors through ordinary complex matrices, even when the two kernel projections belong to a diffuse algebra.
A strict dimension inequality on these matrix spaces gives an attained scaling and the whole singular law after scaling.

## Statement

### Two corners and the scaling

Let \((\mathcal M,\tau)\) be a von Neumann algebra with a faithful normal tracial state.
In the tracial free product with \(d\) standard free semicirculars \(S_i\), use \(E\) for the trace-preserving expectation back onto \(\mathcal M\), entrywise.
Write \(\mathrm t\) for the summed matrix trace on either algebra, \(\bar X=({\rm id}\otimes\tau)(X)\) for the ordinary matrix of traces of a matrix over \(\mathcal M\).
Fix projections \(P\in M_n(\mathcal M)\), \(Q\in M_m(\mathcal M)\) with
\[
             \mathrm t(P)=\mathrm t(Q)=a>0,\qquad
             P_s=s(\bar P),\qquad Q_s=s(\bar Q).
\]
Here \(s(\cdot)\) is the support projection.
Identify scalar projections with their amplifications.
Take arbitrary \(A_i\in M_{m,n}(\mathbb C)\) and unitaries \(v_i\in\mathcal M\).
Set
\[
            D=Q\sum_{i=1}^d A_i S_i v_i P,\qquad
            \eta(V)=Q\sum_i A_i \bar V A_i^* Q,\qquad
            \eta^*(U)=P\sum_i A_i^* \bar U A_i P .                   \tag{1}
\]
Variables \(V,U\) are in the \(P,Q\) corners over the initial algebra respectively.

Assume that for **every** pair of nonzero complex projections \(p\le P_s,\ q\le Q_s\) one has
\[
       q A_i p=0\text{ for all }i
           \quad\Longrightarrow\quad
            \mathrm t(P\wedge p)+\mathrm t(Q\wedge q)<a.             \tag{2}
\]
There are positive boundedly invertible \(U,V\) in the two corners with
\[
                         \eta(V)=U^{-1},\qquad
                         \eta^*(U)=V^{-1}.                           \tag{3}
\]
The law of \(|U^{1/2}D V^{1/2}|\) inside \(P\) under trace \(\mathrm t/a\) is the law of the absolute value of a standard semicircular element.
In particular \(D\) has right and left supports \(P,Q\).
There exists a finite \(C\) such that
\(\mathrm t(1_{(0,s]}(|D|))\le C s\) for \(s>0\).

### The determinant

For a bounded positive invertible element \(V\) in \(P\) put
\(\Delta_P(V)=\exp(\mathrm t_P\log V/a)\), with \(\mathrm t_P\) the restriction of \(\mathrm t\), and use the analogous notation in \(Q\).
Define
\[
          \mathcal C=\inf_{U,V}
                 \frac{\mathrm t(U\eta(V))}
                               {a\,\Delta_Q(U)\Delta_P(V)}           \tag{4}
\]
over bounded positive elements with bounded inverses in those corners.
Under (2), \(\mathcal C>0\), the infimum is attained, and
\[
           \mathcal P(D):=\mathrm t_P\log |D|
                            =\tfrac a2(\log\mathcal C-1).            \tag{5}
\]
All values in (5) are finite.
The infimum uses only the initial algebra, and the same scaling works for all \(v_i\).

## Argument

### Alternating products

The expectation in (1) is the [trace-preserving expectation](../literature/pdf/AP18.pdf#page=146).
For \(V=PVP,\ U=QUQ\), independence and the variance give
\[
                  E(D V D^*)=\eta(V),\qquad
                  E(D^* U D)=\eta^*(U).
\]
In the first formula the entries between equal semicirculars are conjugated by \(v_i\), preserving their scalar traces.
In the second formula the two outside \(v_i\) factors cancel around a scalar matrix.
In particular \(\mathrm t(U\eta(V))=\mathrm t(V\eta^*(U))\).

The same pair of maps determines every conditional alternating moment.
Indeed expand in matrix indices and apply [the scalar mixed pairing rule of NS06, (14.5)](../audits/literature/NS06/Yin_U004.md#inspected-mathematical-input) after testing against an arbitrary entry of the initial algebra.
Pairing the first semicircular letter with a later one traces the intervening product after its inner pairings have been evaluated.
The remaining suffix multiplies on the right, and only equal indices pair.
Every noncrossing pair has endpoints of opposite parity.
Thus for \(W=U^{1/2}D V^{1/2}\) the two maps are
\[
          \eta_W(Y)=U^{1/2}\eta(V^{1/2}Y V^{1/2})U^{1/2},
   \quad  \eta_W^*(X)=V^{1/2}\eta^*(U^{1/2}X U^{1/2})V^{1/2}.
\]
If (3) holds these send the respective corner units to the other unit.
Consequently every alternating conditional moment of length \(2k\) is the number of noncrossing pairings of \(2k\) letters times the appropriate corner unit, by induction on the pair containing the first letter.
These are exactly the even moments of a standard semicircular.
Since \(W\) is bounded they determine the singular law in the asserted normalized corner.

### Compactness of minimizing data

It remains to obtain (3) at a minimizing pair.
By faithfulness \(P\le P_s\), \(Q\le Q_s\) and these are the smallest scalar projections containing them.
In particular each \(\bar V\) for a positive bounded corner unit is strictly positive on \(P_s\), since \(V\) is bounded below there on \(P\) by a positive multiple of \(P\).
Condition (2) with \(p=P_s\) implies that the ranges of \(Q_s A_i P_s\) span \(Q_s\).
Likewise the adjoint ranges span \(P_s\).
Thus \(\eta(V)\) and \(\eta^*(U)\) are boundedly invertible on their corners, by bounding below the corresponding finite scalar matrices on their supports.

Take a minimizing sequence and rescale each variable by a scalar to have
\(\mathrm t(U)=\mathrm t(V)=a\), preserving (4).
Write \(m=\mathrm t(U\eta(V))>0\).
We claim \(m\) stays bounded away from zero.
Otherwise pass to a subsequence with \(m\to0\), and put \(L=-\log m\to\infty\).
Diagonalize \(\bar U,\bar V\) on \(Q_s,P_s\) respectively.
By finite dimensionality take converging orthonormal eigenbases with limiting vectors \(e_i,f_j\), and assume the quantities
\[
              -\log u_i/L\longrightarrow x_i,\qquad
              -\log v'_j/L\longrightarrow y_j
\]
converge in \([0,\infty]\) in the limit, where \(u_i,v'_j\) are the respective positive eigenvalues.
The eigenvalue sums are \(a\), so the limits are nonnegative, and the minimum on each side is zero.

For every \(0<t<1\) let \(p_t\) project onto the span of \(f_j\) with \(y_j<t\), and \(q_t\) onto the span of \(e_i\) with \(x_i<1-t\).
Both are nonzero.
The identity
\[
        m=\sum_{\ell=1}^d\operatorname{Tr}(\bar U A_\ell\bar V A_\ell^*)
\]
expresses \(m\) as a sum of products \(u_i v'_j\) times squared matrix elements in the current bases.
If \(x_i+y_j<1\), the product divided by \(m\) tends to infinity.
The corresponding limiting matrix elements vanish, so \(q_t A_\ell p_t=0\) for every \(\ell\).

We show
\[
          \liminf \frac{-\mathrm t_P\log V}{L}
                      \ge\int_0^1\big(a-\mathrm t(P\wedge p_t)\big)\,dt. \tag{6}
\]
Fix \(t\) distinct from all the finite \(y_j\).
Let \(p_t^{(L)}\) be the current spectral subspace with the selected indices, and \(r_L=1_{(e^{-Lt},\infty)}(V)\) in \(P\).
Then
\[
     \mathrm t((I-p_t^{(L)}) r_L)
       \le e^{Lt}\mathrm t((I-p_t^{(L)})V)
       =e^{Lt}\sum_{y_j\ge t} v'_j \longrightarrow0.
\]
We used absence of trace outside \(P_s\).
The same limit holds with \(p_t\) by norm convergence of the scalar projections.
Every weak-star cluster point of these \(r_L\) is a positive contraction supported in \(P\wedge p_t\), by the vanishing trace pairing and faithfulness.
Hence \(\limsup\mathrm t(r_L)\le\mathrm t(P\wedge p_t)\).
Integrate the complementary traces from zero to one and use Fatou's lemma.
This bounds the normalized integral of the negative logarithmic part from below, while the integral of the positive part is at most \(\mathrm t(V)=a\).
This gives (6).

Apply the same estimate to \(U\) with threshold \(1-t\).
The sum of the two lower bounds is strictly larger than \(a\) by (2), since the two flags take only finitely many values.
The logarithm of the ratio in (4) divided by \(L\) therefore has strictly positive lower limit.
This contradicts boundedness above of the ratios on the minimizing sequence, proving the claim about \(m\).

### Attainment by two replacements

Both normalized determinants are at most one by scalar Jensen in the corresponding trace states.
The lower bound for \(m\) now forces both determinants to stay bounded away from zero.
The matrices \(\bar U,\bar V\) then stay uniformly positive on their supports.
For instance if \(\bar V\) converged along a subsequence to a matrix with a new kernel on \(P_s\), there would be a fixed nonzero scalar projection \(p\le P_s\) with \(\mathrm t(pV)\to0\).
The positive operator \(P p P\) is nonzero by minimality of \(P_s\).
Choose a nonzero spectral projection \(e\le P\) on which \(P p P\) is bounded below by a positive constant.
Then \(\mathrm t(e V)\to0\).
For \(0<\delta<1\),
\(\mathrm t(e1_{(\delta,\infty)}(V))\le\mathrm t(e V)/\delta\).
The trace inside \(P\) of the spectrum below or equal to \(\delta\) is therefore eventually at least \(\mathrm t(e)/2\).
The positive logarithmic part has integral bounded by \(a\).
Sending \(\delta\) down to zero contradicts the determinant bound.

Pass to a further subsequence where \(\bar V\) converges, with strictly positive limit on \(P_s\).
For fixed \(V\), the choice \(U'=\eta(V)^{-1}\) minimizes the ratio in \(U\), by arithmetic-geometric mean applied in the normalized corner to \(\eta(V)^{1/2}U\eta(V)^{1/2}\) and [bounded determinant multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
The \(U'\) now converge in norm to a positive bounded corner unit, since the maps factor through ordinary matrices and the spanning property holds.
Next take \(V'=\eta^*(U')^{-1}\), again only decreasing the ratio.
The \(V'\) converge in norm to a positive bounded unit as well.
Hence the limiting pair attains (4), with numerator \(a\) by the second replacement.
It satisfies both equations in (3).
Indeed it satisfies the second by construction, and equality for the first minimization at fixed limiting \(V'\) forces \(\eta(V')^{1/2}U'\eta(V')^{1/2}\) to be scalar by strict scalar Jensen and faithfulness, with scalar one by the numerator.
This proves attainment and positivity.

### Returning from the scaled operator

Under (3) the singular law of \(W\) in \(P\) is the absolute semicircular law, of bounded density and logarithmic integral \(-1/2\) by [C874 v2 with the identity coefficient](Yin_C_A0874_v2.md#removing-the-regularization).
The density bound also follows directly from the usual semicircular density \(\sqrt{4-s^2}/(2\pi)\) on \([-2,2]\), whose even moments are the Catalan numbers by integration.
Thus its input support is \(P\), and its output support is \(Q\) by equal trace.
The same is true of \(D\) by the bounded units.
The linear small-value bound transfers back by the [two multiplier comparison](Yin_C_A0885_v1.md#consequences-for-matrices) between these two corners.

Identify \(Q\) isometrically with \(P\) by the adjoint of the polar isometry of \(D\).
Bounded multiplicativity under the restricted trace gives
\[
                   -a/2=\mathcal P(D)+
                     \tfrac12\mathrm t_Q\log U+\tfrac12\mathrm t_P\log V .
\]
At the minimizing pair the numerator of (4) equals \(a\).
Substitution gives (5).
Both scaling equations use only the two trace matrices and the initial projections and coefficients.

## Current assessment

[Selected decision](#decision-reviewed-strict-scaling)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T07:15 |
| status | open |
| reason | Check the strict dimension hypothesis against possible loss of mass in singular directions and the normalization of the two corner determinants. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Scaling, attainment and positive determinant under the stated strict test, for equal tracial projection sizes in arbitrary finite tracial algebras. |
| argument | [Argument](#argument) | Conditional moments, two flags of ordinary eigenvectors controlling logarithmic costs, successive replacements by inverses and the absolute semicircular law. |
| dependency | [AP18](../literature/pdf/AP18.pdf#page=146) | Theorem 9.1.2 for the trace-preserving expectation. |
| dependency | [NS06 U004](../audits/literature/NS06/Yin_U004.md#inspected-mathematical-input) | Free semicircular mixed moments with initial-algebra coefficients. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded determinant multiplicativity applied in corners. |
| dependency | [C874 v2](Yin_C_A0874_v2.md#decision-reviewed-free-mixtures) | Absolute semicircular logarithmic normalization. |
| dependency | [C885](Yin_C_A0885_v1.md#consequences-for-matrices) | Comparison of singular tails under two bounded units between supports. |

### Decision reviewed-strict-scaling

| Field | Value |
| --- | --- |
| date | 2026-12-20T07:20 |
| status | proved |
| reason | At a hypothetical vanishing mixed trace the limiting eigenvector flags force more logarithmic loss than the numerator can save. Two inverse replacements then produce a minimizing pair whose alternating moments are Catalan in both corners. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Scaling, attainment and positive determinant under the stated strict test, for equal tracial projection sizes in arbitrary finite tracial algebras. |
| argument | [Argument](#argument) | Conditional moments, two flags of ordinary eigenvectors controlling logarithmic costs, successive replacements by inverses and the absolute semicircular law. |
| dependency | [AP18](../literature/pdf/AP18.pdf#page=146) | Theorem 9.1.2 for the trace-preserving expectation. |
| dependency | [NS06 U004](../audits/literature/NS06/Yin_U004.md#inspected-mathematical-input) | Free semicircular mixed moments with initial-algebra coefficients. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded determinant multiplicativity applied in corners. |
| dependency | [C874 v2](Yin_C_A0874_v2.md#decision-reviewed-free-mixtures) | Absolute semicircular logarithmic normalization. |
| dependency | [C885](Yin_C_A0885_v1.md#consequences-for-matrices) | Comparison of singular tails under two bounded units between supports. |
| review | [R848](../audits/reviews/Yin_R_A0848_v1.md#finding) | Independent full check of the conditional maps, strict projection test, eigenvalue flags, diffuse corners, scaling, singular distribution and normalized capacity. |
