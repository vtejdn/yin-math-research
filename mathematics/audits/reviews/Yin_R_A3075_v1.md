---
author: Yin
---
# Two fixed tensor positions and the logarithmic moments

## Finding

At 2027-01-02T11:31 UTC an isolated agent acting for Yin independently checked the full [statement](../../claims/Yin_C_A3080_v1.md#statement) and [argument](../../claims/Yin_C_A3080_v1.md#argument) of C3080 v1.
The reviewer had no part in developing the proof.
The initial inputs were the fixed claim, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical passages cited below and the applicable rules.
No development discussion, prior assessment of the claim or earlier review was consulted.

The argument establishes (1)–(5) and the stated consequences, with the separating example at \(q=1\) as in the final paragraph of the proof.
I found no missing mathematical step or unresolved source use within this scope.
I checked the applicability of the upstream results at their indicated uses, without independently auditing their full proofs or assessing Task completion.

### Tensor rules and source scope

I checked [Ope26k, pp. 5–7](../../literature/pdf/Ope26k.pdf#page=5), including the displayed Theorem A.1 on p. 6, in the 9 December 2026 preprint identified by [C3014](../../claims/Yin_C_A3014_v1.md#the-source-and-its-use).
I accept the stated rules in parts (1)–(3) for this application without reviewing the existence proof.
The placements are finite, \(\mathbb Q(\mathrm i)\) has one infinite place of weight one and the individual rules apply throughout the supports.
The width is \(d\).
Integer unimodular maps and their inverses contract the finite maximum norms and are geometric restrictions, so reduction to the identity gives \(d\log(r+2)\).
Over the complex completion the two isometries of a singular value decomposition and their adjoints allow passage in both directions.
Combining \(\lambda\log\sigma_j\) at scale \(d+\lambda/2\) yields exactly (4).
When \(d=0\), grouping the legs and deleting the zero off-diagonal coordinates gives a vector of the singular values, with width zero and infinite-place scale \(\lambda/2\).
The product inequality therefore reduces to \(P_\infty\ge\mathscr H\) since all finite contributions vanish and the infinite value is deterministic.

### Integral changes

In the [C3013 construction](../../claims/Yin_C_A3013_v1.md#a-single-central-variable), only \(u_h\) and \(u_h^*u_h\) supply the highest powers \(L\) and \(2L\), each with coefficient \(-1\).
Thus \(D^\ell X\) has the unique leading coordinate claimed, including at \(\ell=0\).
In every nonzero chain of changes the positive integral heights strictly decrease, and each step has finite support.
This proves both local nilpotence and finite closure for the pair of substitutions.
They agree after quotienting by \(V\) because \(B(1-v)\) and its adjoint vanish there.
The same holds in every indicated representation by [C3012](../../claims/Yin_C_A3012_v1.md#the-extra-factors), where \(v\) is the first generator of \(V\).
No substitution depends on \(m,q,r\) or the weights.
The leading term of \(-tP_n^2\) gives the next degree \(2n-1\) with unit leading coefficient.
The resulting triangular minor stays unimodular under (1), since \(C_{2n}/C_n=2m^n\).

### Scalar responses and comparison of laws

The coefficient budget gives \(\|X\|\le2b+3h\le2\sqrt m\).
The larger budget for the series in C3013 is unnecessary for the column and multiplier calculations.
The [doubling identity in C3079](../../claims/Yin_C_A3079_v1.md#nested-kernels) gives the stated \(n^2m^{n-1}\) scaling by induction.
At \(z=e^{2\mathrm i\theta}\), [C2689's geometric sum](../../claims/Yin_C_A2689_v1.md#comparing-with-one-reference) gives \(F_n(z)=D_n(t)\), so the squared response is its dyadic drop with no trace normalization.
For \(0<t\le1\), \(\sqrt t\le\theta\le(\pi/2)\sqrt t\) gives the lower bound at \(\ell\), including \(t=1\).
The upper series is bounded by
\[
4(1+\ell)^{q/2}\sum_{a\in\mathbb Z}(1+|a|)^{q/2}2^{-|a|},
\]
with the sum at most seven for \(q=1\).
For a fixed admissible sequence the common polar factor leaves the square of a nondecreasing nonnegative scalar sum under the summed trace.
It vanishes on the kernel.
Monotone convergence and the positive mass between one and \(h\) give the comparison with \(1+J_q(X)\), including divergence.

For \(A=\operatorname{diag}(B(1-v),1)\) and \(M=1+3\sqrt h\), [C3013](../../claims/Yin_C_A3013_v1.md#retaining-the-criterion) and [C2206](../../claims/Yin_C_A2206_v1.md#reduction-and-the-restriction-to-injective-inputs) give
\[
b_A(s/M)\le b_X(s)\le b_A(Ms),\qquad b_U(s)=\mathrm t\mathbf1_{(0,s]}(|U|).
\]
The equal ranks permit these complements even with a kernel.
This shifts the negative logarithms by at most \(\log M\) in the ordered positive laws.
For the independent chord length \(c=|1-v|\) of C3012, on positive inputs \(\log^+(1/(xc))\) lies between \(\log^+(1/x)-\log 2\) and \(\log^+(1/x)+\log^+(1/c)\).
There is no atom at \(c=0\), and linear growth of \(c\) in the absolute angle near zero gives \(\mathbb E[(\log^+(1/c))^q]<\infty\) for every \(q>0\).
Its mean negative logarithmic part is at most \(\log 2\) by the zero logarithmic mean.
The power inequality in the proof thus applies for every \(q>0\) in both directions.

### Limit and quantifiers

Bounded convergence removes \(W_{r+1}\) from the last column in norm.
The last column norm is at least \(\sqrt{3h}/(2\sqrt m)\) and at most the limiting sum norm by pointwise positivity.
The restriction to the first \(r+1\) coordinates has coefficient norm at most \(e_r\), which bounds its operator norm and hence the second and all smaller singular values of the full scaled matrix by the variational principle.
The stated successive ratio for \((r+1)e_r^p\) tends to zero for each fixed \(p>0\).
This proves the limit and the supremum comparison even for \(p<1\), with an effective tail bound for rational \(p\).
At \(q=1\) the positive logarithmic part costs at most \(k\log b\), so the bounds transfer uniformly with a common budget and scale, also for a fixed group or template.
The torsion-free assertion follows by direct products.
The [unconditional scalar Gram example in C1114](../../claims/Yin_C_A1114_v1.md#statement) has divergent first moment by integration of its \(t^{-1+\eta}\) lower tail.
Zero on the same group has vanishing omitted moment and the same padded sizes can be used.
This comparison makes no claim of separation at every smaller \(q\) or of divergence for torsion-free inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3080 v1 statement](../../claims/Yin_C_A3080_v1.md#statement) | All parameters, simultaneous assertions, limits, uniform bounds, first-moment consequences and example. |
| [Finding](#finding) | [C3080 v1 argument](../../claims/Yin_C_A3080_v1.md#argument) | Whole proof including the tensor rules, lattice maps, spectral comparisons, convergence, effectiveness and cited inputs at their uses. |
