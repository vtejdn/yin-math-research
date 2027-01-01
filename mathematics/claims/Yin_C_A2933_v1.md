---
author: Yin
---

# An output test for the relative volume of finite integral arrays

On 1 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#route) for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), agent-S proposed measuring how well the images of selected columns approximate a finite list on the output side.
The estimate below for the full range with a kernel uses that observation.
I obtained an exact formula at each trace parameter and cutoff, and a test using two dyadic orthogonal words with a prescribed number of columns.
The number is calculated from finitely many powers without a rank computation.

The [one-point calculation in Ope26k, §B1, pp. 27–28](../literature/pdf/Ope26k.pdf#page=27) motivates the ordinary log volume, as in [C2919](Yin_C_A2919_v1.md#statement).
Here we take a difference of two such volumes, using the same domain for both arrays.
No comparison from the tensor papers is assumed to hold for regular traces.

## Statement

### Relative volumes and an output test

Let \(0\ne T\in M_k(\mathbb ZG)\) for any discrete group \(G\).
Write \(\mathrm t\) for the group trace summed on matrix diagonals, \(\pi\) for the projection onto the closure of the range of left convolution by \(T\), and \(r=\mathrm t\pi\).
Use \(B\ge\max(1,\|T\|)\).
Let \(s(t)\) be the decreasing singular values on \(0<t<k\), including zeros.
Define, for \(h>0,\ 0\le\theta\le k\),
\[
 f_h(x)=\min(h,\log(B/x))\quad(0<x\le B),\qquad f_h(0)=h,
 \qquad L_h(\theta)=\int_0^\theta f_h(s(t))\,dt .
\]
In particular
\[
           L_h(r)\uparrow L=r\log B-\mathcal P_G(T),
\]
where the task logarithm omits zeros.

Take \(d\) direct copies and allow any overgroup \(J\) of \(G\).
Suppress the copies on operators.
Choose two finite ordinary arrays as follows, with rows indexed by matrix coordinates and group labels.

* Take \(\sigma\) finitely supported columns \(U\) such that \(Y=TU\) has full column rank.
  Take \(P\) to be the ordinary projection onto the span of \(Y\).
  The columns can be complex, and the empty selection is allowed.
  For any such full-rank array write \(v(U)=\sqrt{\det(U^*U)}\), with empty volume one.
  Set
  \[
               H_Y=\sigma\log B+\log v(U)-\log v(Y)\ge0 .
  \]
* Take a rectangular \(Q\) over \(\mathbb C J\) with \(kd\) rows and \(QQ^*=I\).
  In every column type choose the same number \(m\ge1\) of distinct right translates of the column at the identity, forming an ordinary array \(Z\).
  Write \(M=dm,\ R=ZZ^*\) and use ordinary trace \(\operatorname{Tr}\) in
  \[
       \alpha=\operatorname{Tr}(P R)/M,\qquad
       \beta=\operatorname{Tr}(P R^2)/M,\qquad
       \gamma=\operatorname{Tr}(P(I-R)^2)/M=\sigma/M-2\alpha+\beta .
  \]
  Here \(Z\) is a contraction.
  If \(Q\) is square orthogonal or unitary then \(R\) is a projection and \(\alpha=\beta\).

For every choice,
\[
              \sqrt{L_h(r)}\le \sqrt{H_Y/M}+\sqrt{h(r-\alpha)} .        \tag{1}
\]
If \(U\) consists of individual coordinate columns, integrality gives \(H_Y\le\sigma\log B\).
If \(U\) consists of more general integral columns, the difference between the two log volumes enters.

For every trace parameter the following formula is exact.
\[
    \boxed{\quad L_h(\theta)=
       \inf\left\{(\sqrt{H_Y/M}+\sqrt{h\gamma})^2+
                                              h(\theta-\beta)_+\right\}.
    \quad}                                                            \tag{2}
\]
One can restrict the infimum to \(J=G*\mathbb F_2,\ kd\ge5,\ m=1\) with two dyadic orthogonal words of [C2870 v2](Yin_C_A2870_v2.md#collecting-coefficients-and-splitting-the-spectral-law).
Take \(U\) from the first \(\sigma\) identity columns of the first word, up to clearing a common denominator, and \(Z\) from all the identity columns of the second.
One may require that the group labels of the different column indices be disjoint, across the two words and \(Y\) together.
Only equal indices may share a label.

### One prescribed selection size

For this test take \(b=\|T\|_{\ell^1}\) summed over all entries and labels, \(B=2b\), and each integer \(d\ge5\).
Calculate in the original group
\[
    r_d=\mathrm t\big(I-(I-T^*T/B^2)^d\big),\qquad
    \sigma_d=\max(0,\lfloor d r_d\rfloor-1).                           \tag{3}
\]
Take the two words and the disjointness convention in (2), with \(\sigma=\sigma_d\).
Write \(u_i,z_i\) for the respective columns before any denominator clearing.
Put \(v_i=T u_i\) for \(1\le i\le\sigma_d\).
Require \(v_i\ne0\) and
\[
          \sum_{i=1}^{\sigma_d}
              \left(1-\frac{|\langle v_i,z_i\rangle|^2}{\|v_i\|_2^2}\right)
                 \ \le\ 2+\left\lceil\log_2(2kd^2)\right\rceil .       \tag{4}
\]
The inner products and norms are those of ordinary coefficient vectors.
Let
\[
          C_d=\inf\frac1d\sum_{i=1}^{\sigma_d}
                                  \log\frac{B}{\|v_i\|_2} .             \tag{5}
\]
Then the feasible sets are nonempty and
\[
             \boxed{\quad 0\le C_d\le L,\qquad
                       \lim_{d\to\infty} C_d=\sup_{d\ge5} C_d=L.\quad} \tag{6}
\]
In particular individual finiteness is equivalent to the existence at every \(d\) of such a pair with bounded cost in (5), using one common bound for this input.
A common bound at given \(k,b\) gives the uniform assertion, also for inputs on a fixed original group, with explicit transfer both ways.
The finite tests need only word equality and rational arithmetic if the bound is given in multiples of \(\log 2\).
There is no bound here on the lengths of the two words or on the heights of the integral arrays.

The column selections in (1)–(6) use the full equalities in the group ring for the output test.
Even (1) can fail if one only requires orthonormal translates by a subgroup omitting a single generating letter.
The input \(T=0\) needs no test.
The auxiliary free product preserves torsion-freeness by cyclic reduction.

## Argument

### What the full translation equations supply

For any bounded left convolution matrix \(D\) in the group von Neumann algebra on the \(k\) original types, used identically in all copies,
\[
                     \operatorname{Tr} Z^*D Z = M\,\mathrm t(D).         \tag{7}
\]
Indeed \(Z\) restricts the group-ring coisometry \(Q\) to coordinate vectors, giving contractivity.
Every selected translate has the same expectation of \(D\) as the corresponding identity column.
Summing on the types and using traciality removes \(Q\) by \(QQ^*=I\).
The trace of the original operator is preserved under inclusion by right cosets.
In terms of the column functions \(q_i\) the equations are
\[
          \sum_i\sum_x q_i(gx)q_i(x)^*=\mathbf1_{g=e}I\qquad(g\in J).
\]
The case \(g=e\) alone would give a norm identity.
Compare the translated frames of [C1203 (1)](Yin_C_A1203_v1.md#two-finite-lists-of-columns) and balanced selections of [C2874](Yin_C_A2874_v1.md#finite-selections).
In particular \(\|\pi Z\|_{\rm HS}^2=rM\) and \(0\le\beta\le\alpha\le r\), because \(P\le\pi\) and \(0\le R\le I\).

Orthonormalize the columns of \(U\) by multiplying on the right by \((U^*U)^{-1/2}\).
This changes the volume of \(Y\) to \(v(Y)/v(U)\) without changing \(P\).
The resulting singular values are at most \(B\), proving \(H_Y\ge0\).
For a unit left singular vector \(y\) at singular value \(s>0\) of the resulting image array, there is a \(T\)-preimage of norm \(1/s\).
The spectral probability of \(|T^*|\) on \(y\) gives zero mass to zero, and its inverse second moment is at most \(s^{-2}\).
Indeed if \(T=W|T|\) is the polar decomposition, \(T=|T^*|W\), and applying \(W\) to the preimage gives the inverse on the support of \(|T^*|\).
By scalar concavity of the logarithm,
\[
     \langle y,f_h(|T^*|)y\rangle
            \le\tfrac12\log(B^2/s^2)=\log(B/s).
\]
Thus with \(D=f_h(|T^*|)\) we have \(\operatorname{Tr} P D P\le H_Y\).
An integral array of independent columns has positive integral Gram determinant.
This gives the upper estimate on \(H_Y\) for individual coordinate inputs.

The positive singular laws of \(T\) and \(T^*\) agree by polar decomposition, and the total traces are the same.
Apply (7) to \(D\pi\) and split \(\pi Z=P Z+(\pi-P)Z\).
In the Hilbert–Schmidt norm this gives
\[
 \sqrt{M L_h(r)}
       \le\|D^{1/2}P\|_{\rm HS}+\sqrt h\,\|(\pi-P)Z\|_{\rm HS}
       \le\sqrt{H_Y}+\sqrt{hM(r-\alpha)} .
\]
This proves (1).

### Every selection gives an upper estimate at each trace parameter

The measure
\[
          \nu(E)=M^{-1}\operatorname{Tr}
                P R\,\mathbf1_E(|T^*|)\,R P
\]
has mass \(\beta\).
It is dominated by the original singular measure, since \(R P R\le R^2\le R\) and (7) applies to each spectral projection.
Among submeasures of this mass the smallest integral of the decreasing function \(f_h\) is \(L_h(\beta)\).
Indeed take the upper \(\beta\) units of the singular law, allowing a fraction of an atom at the cutoff.
Replacing any mass there by mass below the cutoff cannot lower the integral.
The cases of zero and full mass are immediate.
Therefore
\[
 \begin{split}
 \sqrt{M L_h(\beta)}
    &\le \|D^{1/2}R P\|_{\rm HS}\\
    &\le \|D^{1/2}P\|_{\rm HS}+\sqrt h\,\|(I-R)P\|_{\rm HS}\\
    &\le\sqrt{H_Y}+\sqrt{h M\gamma}.
 \end{split}
\]
Using \(f_h\le h\) for any further mass gives the lower bound on the infimum in (2).

### Two words for the upper singular intervals

Use \(J=G*\mathbb F_2\) and \(kd\ge5\).
For a given \(\sigma\) suppose \(s(t)\ge\lambda>0\) on the first \(\sigma/d\) units of trace, up to null sets, with \(\lambda\le B\).
We show that the words in (2) with the stated disjointness can simultaneously give, to arbitrary positive additive error,
\[
 \begin{split}
       H_Y/d &\le \int_0^{\sigma/d}\log(B/s(t))\,dt,\\
       d\gamma
          &=\sum_{i\le\sigma}
               \left(1-|\langle v_i,z_i\rangle|^2/\|v_i\|_2^2\right)
                    \ \le\ 2\log(B/\lambda).
 \end{split}                                                          \tag{8}
\]
Here and below \(v_i\) is computed before clearing denominators.
Only the inequalities require an error.
The identity is exact.
It uses \(R^2=R\), orthogonality of the columns of \(Z\), and disjointness for different indices, which also makes \(H_Y/d\) exactly the cost in (5).

First work in the real part of \(M_{kd}(\mathcal N(J))\) for coefficient conjugation.
Take the successive spectral projections \(P_i\) for trace units of \(|T|\) on the \(d\) direct copies, in decreasing order, for \(i\le\sigma\).
As in [C2870 v2](Yin_C_A2870_v2.md#spectral-intervals-of-trace-one), a real subprojection splits any repeated endpoint atom as needed, and a real orthogonal \(V\) takes the first coordinate projections to these projections in order.
They correspond to intervals of length \(1/d\) in the original trace.
In the polar decomposition of the repeated \(T\), the partial isometry \(W\) is real and isometric on their ranges.
It extends to a real orthogonal by the same real comparison of the two complementary projections of equal trace.
Write \(\widetilde W\) for this extension.
Use \(V\) and \(\widetilde W V\) for the two orthogonals.

In the identity vector of column \(i\), the squared norm of the image by \(T V\) is the mean of \(s^2\) on the corresponding interval, and its inner product with the column of \(\widetilde W V\) is the mean of \(s\) there.
Indeed the column of \(V\) carries the identity expectation to the trace on \(P_i\) by traciality.
The formulas follow from \(W^*T=|T|\).
The cost using the first mean is at most the interval mean of \(\log(B/s)\) by concavity of \(\log\).
If \(a_i,b_i\) are the essential lower and upper endpoints of the singular values there, the angle term is at most
\[
             1-a_i^2/b_i^2\le2\log(b_i/a_i).
\]
Since \(b_{i+1}\le a_i\), the sum is at most \(2\log(B/\lambda)\).

By the [full approximation of C2919](Yin_C_A2919_v1.md#removing-a-diagonal-ambiguity-in-the-orthogonal-approximation), approximate both real orthogonals by dyadic orthogonal words in trace square norm.
At fixed \(d\) the finitely many norms and inner products just used converge to the stated values.
All affected image norms in the limit are at least \(\lambda\).
Finally multiply each pair of corresponding word columns on the right by a common group element, chosen successively to separate the finite unions of labels of distinct indices, including the images.
Each step avoids only finitely many group elements.
These are allowed diagonal operations on the words, and preserve the individual norms and the paired inner products.
This proves (8), also after a common denominator clearing in \(U\), since that does not change \(P\) or the volume ratio.

Take
\[
      t_0=\min(\theta,\mathrm t\mathbf1_{(B e^{-h},\infty)}(|T|)),
                   \qquad \sigma=\lfloor d t_0\rfloor .
\]
Apply (8) with \(\lambda=B e^{-h}\).
As \(d\to\infty\), using errors tending to zero, \(\gamma\to0\) and \(\beta=\sigma/d-\gamma\to t_0\).
The right side inside (2) has limsup at most
\[
              \int_0^{t_0}\log(B/s(t))\,dt+h(\theta-t_0)=L_h(\theta).
\]
This covers \(t_0=0\) by the empty selection, and proves exactness.

### The specified numbers of columns

For (3) we have \(r_d\uparrow r\) by spectral integration.
The inequality \(1-(1-x)^d\le dx\) for \(0\le x\le1\) gives
\[
             r_d\le\mathrm t\mathbf1_{[\lambda,\infty)}(|T|)+1/(2d),
                      \qquad \lambda=B/\sqrt{2kd^2}.
\]
Indeed the total mass below the cutoff is at most \(k\), and the integrand there is at most \(1/(2kd)\).
It follows that \(\sigma_d/d\le\mathrm t\mathbf1_{[\lambda,\infty)}(|T|)\).
By (8) the angular sum approaches values at most \(\log(2kd^2)\), strictly within (4).
The first line of (8) gives \(C_d\le L\), by letting the approximation error tend to zero.
Each feasible cost is nonnegative.

Conversely every feasible pair has \(\gamma\le(2+\lceil\log_2(2kd^2)\rceil)/d\) and \(\alpha=\sigma_d/d-\gamma\).
In particular \(\alpha\to r\) uniformly over the choices for this input.
Use (1) at fixed \(h\) and take a sequence of costs within \(1/d\) of the infima.
Then \(L_h(r)\le\liminf_d C_d\).
Taking \(h\to\infty\) proves (6), without assuming any convergence rate for \(r_d\).

If \(\mathcal P_G(T)\ge-F\), a cost at most \(k\log(2b)+F+1\) can be achieved for every \(d\).
Conversely costs at most \(C\) for every \(d\) give \(\mathcal P_G(T)\ge-C\).
The bound on the cost in integer multiples of \(\log 2\) is checked by taking the product of the rational ratios \(B^2/\|v_i\|_2^2\) and comparing with a power of two.
The other tests are rational, including (3) with its unnormalized original trace.
The integer ceiling in (4) uses only comparisons with powers of two.
These arguments concern the original group even when the words are taken in the free product, where equality follows from the original word tests by reduction.

### A missing right translation

Let \(g\) have infinite order, \(T=1-g\) and \(B=2\).
Use \(d=m=1\) and take the single input column at the identity, with image \(Y=1-g\).
Try the normalized column \(Z=(1-g)/\sqrt2\) for the output test.
Its translates by any subgroup excluding \(g\) are orthonormal since the two-point supports are disjoint.
For the full group the equation in (7) for column functions fails at \(g\).
Here \(r=1\) because a square-summable vector invariant by \(g\) vanishes on every infinite orbit.
We have \(\alpha=1\) and \(H_Y=\log2-\tfrac12\log2\).
But \(L>H_Y\) by strict concavity of \(\log\) on the spectral law of \(|T|^2=2-g-g^{-1}\), which has mean two and positive variance.
Thus (1) under the weaker hypothesis would fail for large \(h\).

## Current assessment

[Selected decision](#decision-reviewed-output-volume)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T16:48 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A comparison over the actual output, exact infimum at every cutoff and trace parameter and the two-word criterion with prescribed selection size. |
| argument | [Argument](#argument) | Full translation identity, compressed volume, spectral submeasure, paired orthogonals, angle sum, finite rank approximation and the missing translation. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Dyadic words, trace-unit spectral intervals, real projections and real comparison in the free product factor. |
| dependency | [C2919](Yin_C_A2919_v1.md#decision-reviewed-three-translates) | Full approximation of real orthogonals by the words, and the log volume interpretation. |
| support | [C1203](Yin_C_A1203_v1.md#decision-reviewed-integral-frames) | Earlier translated integral frame tests. |
| support | [C2874](Yin_C_A2874_v1.md#decision-reviewed-copied-index) | Balanced translations and exterior volume. |
| support | [Ope26k](../literature/pdf/Ope26k.pdf#page=27) | Motivation from the one-point log volume in section B1, without transferring a regular trace conclusion. |

### Decision reviewed-output-volume

| Field | Value |
| --- | --- |
| date | 2027-01-01T16:53 |
| status | proved |
| reason | The relative volume and output error recover each truncated singular interval. Two dyadic orthogonal words with a computable number of selected columns suffice for the exact upper cost test even with a kernel. The subgroup example verifies the need for the translation identity in the comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A comparison over the actual output, exact infimum at every cutoff and trace parameter and the two-word criterion with prescribed selection size. |
| argument | [Argument](#argument) | Full translation identity, compressed volume, spectral submeasure, paired orthogonals, angle sum, finite rank approximation and the missing translation. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Dyadic words, trace-unit spectral intervals, real projections and real comparison in the free product factor. |
| dependency | [C2919](Yin_C_A2919_v1.md#decision-reviewed-three-translates) | Full approximation of real orthogonals by the words, and the log volume interpretation. |
| support | [C1203](Yin_C_A1203_v1.md#decision-reviewed-integral-frames) | Earlier translated integral frame tests. |
| support | [C2874](Yin_C_A2874_v1.md#decision-reviewed-copied-index) | Balanced translations and exterior volume. |
| support | [Ope26k](../literature/pdf/Ope26k.pdf#page=27) | Motivation from the one-point log volume in section B1, without transferring a regular trace conclusion. |
| review | [R2923](../audits/reviews/Yin_R_A2923_v1.md#finding) | Independent review of both volume estimates, full orthogonal approximation, angles, transfer at the prescribed sizes, counterexample and source use. |
