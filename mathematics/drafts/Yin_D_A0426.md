---
author: Yin
---

# Coefficient norms of integer powers with the group basis retained

For Yin on 2 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), investigate the independent-site powers of [C2935](../claims/Yin_C_A2935_v1.md#a-single-positive-coefficient) under changes of integral bases.
The question is whether keeping the multiplication and duplication of group basis vectors can bound a weighted sum of squared coefficient norms.
The initial candidate from agent-S below uses only part of the tensor data.
The verified versions use a different preparation in [C3012](../claims/Yin_C_A3012_v1.md#statement) and [C3013](../claims/Yin_C_A3013_v1.md#statement).
[C3014](../claims/Yin_C_A3014_v1.md#statement) verifies the price comparison and distinguishes finite-place data before and after the group basis pairing.
The original two-block test here is retained as a proposal only.

### The candidate

Given \(B\in M_k(\mathbb Z G)\) with \(\|B\|_{\ell^1}\le b\), use \(G'=G\times\mathbb Z^k\) with new central generators \(z_j\).
Let \(L=\operatorname{diag}(1+z_j)\) and take
\[
           X=\begin{pmatrix}B&L\\0&I\end{pmatrix},
           \quad D=XX^*,\qquad m\ge (b+3k)^4+(b+3k)^2
\]
with \(m\) integral.
For each top row \(i\) start the independent product with that row of \(X\) and use the others in any fixed order.
In the scalar coefficient \(W^{(i)}_{q^2,q}\) of C2935 augment all but the first of the \(2k\) group factors per site, calling the result \(V_{i,q}\).
This is an operation on group-ring coefficients.
Put \(N=q^2-q,\ q=2^r,\ r\ge1\).
The proposed criterion is a bound for
\[
        \sum_{r\ge1} r\,2^{-r}\sum_{i=1}^k
                          \|m^{-N}V_{i,q}\|_2^{2/q}
\]
with the ordinary group coefficient norm.
For uniformity bound the full sum independently of the input at fixed size and budget.
The denominator in the \(q\)-th term should approximate the effect of \(m/q+D^2\) by using the first \(q-1\) powers separately at each site below, and a geometric weight on all lengths above.
Compare to the squared trace Hilbert norm of \(D(m/q+D^2)^{-1}\), with an additive dimension term.
Account for the lower half of \(D\) using its row \((L^*,I)\).
One must check the order bounds after augmentation separately, since group augmentation need not extend in the regular norm.

### Information retained by the local data

Write \(c_{i,\ell}\) for the length-\(\ell\) coefficient of the single-site product with the first delay removed, before or after augmentation, as in [C2932](../claims/Yin_C_A2932_v1.md#positive-coefficients-at-a-fixed-shift-degree).
For \(\ell>0\) the proposed pivot is \(z_i^{2\ell-1}\) in the first factor, with identities elsewhere.
The other rows should have zero there at the same or earlier lengths.
If this gives a common integral basis on all finite lengths, the array at each row becomes
\[
        m^{N-\sum \ell_j}\mathbf1_{\{\sum\ell_j\le N\}} ,
                  \qquad 0\le\ell_j\le N ,
\]
using a shared unit coordinate at length zero.
Check that the two changes respect the augmentation map, by completing the lifted basis with differences of coordinates in the kernel.
Check separately which local values are invariant under these transformations in [Ope26k, Theorem A.1](../literature/pdf/Ope26k.pdf#page=5).
For a bound at infinity test interpolation of the array by \(qN+1\) simple tensors and the value of the linear functional pairing with the tensor itself.
An upper bound on the weighted sum is needed.
A lower bound at infinity would have the wrong direction for that purpose.

The common changes need not intertwine the group basis map \(\delta_g\mapsto\delta_g\otimes\delta_g\) or the translations.
The next question is which additional estimate uses those two data together with the actual coefficients, retaining the distinction between torsion-free inputs and the [divergent example with torsion](../claims/Yin_C_A1114_v1.md#statement).

### Taking one identity coefficient

The [single-column input of C3013](../claims/Yin_C_A3013_v1.md#a-single-central-variable) has \(h=k+1\) and numerical Gram supported at the last coordinate.
Use \(T_{i,q}\) of [C3014](../claims/Yin_C_A3014_v1.md#the-series-at-infinity) at \(n=q^2\).
Test the scalar obtained by taking the identity coefficient at the first site, augmenting the remaining \(q-1\) sites and summing over first rows \(i\).
The higher-dimensional basis comparison fixes the identity vector, but it does not require the coordinate at that vector to be preserved.
The numerical factors in C3012 (4) telescope after augmentation.
With \(N=q^2-q\), the first question is whether dividing this integer by \(m^N(1+1/h)^{q-1}\) gives the correct weighted series with one power of the resolvent and parameter \(m/q^2\).
For a second question allow the integer \(m\) to vary and check exactly which moments of the original Gram the resulting coefficient polynomials recover.
The remaining obstacle is a bound involving actual group multiplication or an example that survives removal of torsion.
