---
author: Yin
---
# Independent review of the dyadic loss comparison in C2767 v1

## Finding

At 2026-12-31T15:46 UTC an isolated agent for Yin reviewed the complete statement and argument of C2767 v1.
The reviewer had no part in developing the proof and received the fixed mathematical text, the specified input passages below and the Task contract without development discussion or prior findings.
I find the claim valid at its stated scope, including the absolute difference estimate for divergent series and the obstruction for collections chosen separately at each occurrence.
I checked the cited mathematical interfaces at the indicated versions, taking their results as inputs.
This review does not certify their underlying proofs, external source completeness or completion of A0006 v2.

**Regular and finite measurements.**
The square injective \(T\) has dense range by equality of the two support traces, so \(Z^{-1/2}TT^*Z^{-1/2}\) is injective.
The correspondence of the eigenspaces at one for \(WW^*\) and \(W^*W\) then excludes a kernel of \(D\).
In passing from \(I-WW^*\) to \(D\), the difference of the summed traces on a continuous function \(g\) is \((m-1)g(1)\), by cyclicity on powers of \(WW^*\) and approximation.
This gives the correction in (1) after cancellation of the two congruence terms and the vanishing correction for the logarithm by regularization.
The resolvent integral in the proof gives both bounds in (9), and its adjacent endpoints telescope before monotone convergence in (2).
The coefficient Gram matrices are positive definite on the actual span of the independent columns, so the determinant ratio uses every generalized eigenvalue with multiplicity.
Each Smith factor divisible by \(p^a\) contributes one dimension to the reduced image in C1203 (6), and the other factors contribute zero.
This accounts for the complete signed difference for \(2Q_{V,j}\) and \(Q_{V,j+1}\), including the scalar factor at two.
For the coordinate window the norm bound \(2K^2\) on \(Z_V+X_V\) and the integer lower bound on \(\det X_V\) give the asserted total cost.

**First transformation.**
The sign sum is attainable since \(d\) is an even square with \(d\ge 3\sqrt d\).
The estimate \(2\sqrt d\) uses orthogonal input spaces in the cancellation case and orthogonal output spaces in the other case.
Thus the constant coefficient dominates the other terms, giving the inverse bound and preserving the gap and the entire kernel projection on extending to the free product.
The sign sum gives augmentation one, \(P-1\) has every coefficient divisible by \(q\), and the bound on the absolute coefficient sum counts all \(d\) terms.
Both free products preserve torsion-freeness by cyclic reduction.

After contraction of the identity edges, cancellation of successive inverse free letters with trivial intervening \(H\)-factor traverses the same labelled edge twice in opposite directions.
Thus the incidence graph on any finite support is a forest.
The coset degree excess is \(N-p\), so the sites left after deletion have cardinality at most \(4N/d\).
Each leaf receives only one translate in its right coset, where the integral one-site Gram determinant and the other \(m-1\) eigenvalue bounds give least singular value at least \(K^{1-m}\).
The resulting estimate (10) iterates with \(A\sum_{i<n}C^i=(C^n-1)/R\).
The strict spectral subspace below \(C^{-2n}\) therefore intersects the space vanishing on \(F_n\) trivially, even for an arbitrary block span.
The intervals \([C^{-2(n+1)},C^{-2n})\) and the separate endpoint one give (5) since \(4C^{2s}/d<1/2\).
For either transformation the power mean applies to the pooled list, with \(f_j(t)\le 2^{-j}t^{-1}\), so only the aggregate support ratio is needed.

**Second transformation.**
Choosing \(a\) as height generator gives \(P=1+q(1-ba^{-1})a\) with \(ba^{-1}\) in the height kernel.
C513 (2) applies with constant coefficient one, giving injectivity and nonnegative logarithmic determinant.
The output norm controls \(\|y\|\) and \(\sqrt\delta\|x\|/(1+R)\).
The minimization over \(x\) uses the closed range of \(L^*\), with residual \(BPy\) and Schur complement \(1+P^*DP\).
The map \(B\) is an injective contraction with one input because \(B^*B=D\).
For the finite problem projection onto \(y\) preserves the dimension of the strict lower spectral subspace and leaves its support inside \(F\).
Every nonzero projected vector satisfies \(\|BPy\|<\sqrt{2u}\|y\|\).
This matches C2761 (4) with \(k=h=1\), the two opposite signs and \(t=\frac12\log(1/(2u))\).
As \(t\) grows, the minimum in that exponent divided by \(t\) tends to infinity, including when \(p(t/2)=0\).
The bound \(C_d|F|u^d\) extends away from zero by dimension, and \(d=s+1\) gives a summable dyadic bound for each \(s\) on the same system.
The threshold may depend on the input operator.

For (6), comparison with \(R^2D\) uses the tracial law of \(D^{1/2}PP^*D^{1/2}\) and the decreasing resolvent integral.
With \(\epsilon=2^{-N-1}\), the sum of the negative parts through \(N\) is bounded by the trace of the scalar comparison in (9), at most \(\log R^2\) since \((R^2t+\epsilon)/(t+\epsilon)\le R^2\).
The other direction uses \(Y+\epsilon\ge P^*(D+\epsilon/R^2)P\).
Multiplicativity gives a finite logarithmic trace on the right even without a bounded inverse for \(P\).
Together with \(\widehat D\ge Y/(1+R^2)\) this bounds the signed partial sum above by \(2\log 2+2\log R+\log(1+R^2)\).
Adding twice the negative part bound gives exactly the constant in (6) before passing to the limit.
No difference of infinite totals occurs.

**Uniformity and obstruction.**
In \(\tau\log D=2\mathcal P_H(T)-\mathrm t\log Z\) only the upper bound \(2m\log K\) for the trace of the logarithm of \(Z\) is needed in the forward direction.
Conversely (1), (2) and (6) transfer a regular sum bound with \(q=2\) and, for the first family, \(s=1\).
The resulting size and coefficient bounds are independent of any common output gap or uniform inverse moment constants.
The injective tests in C1697 (1) are included, which accounts for the extension to singular squares with the omitted-zero convention over torsion-free groups.

For the wreath input, (9) compares the losses to C2170 v2 (4), with a fixed shift \(2\log R\) in the resolvent parameter for the lower bound in (6).
This gives the lower bound \(c/(1+j)^2\) at each index, and summability follows from the original upper estimate and (6).
In the first construction choose \(s\ge1\) with \(s>\gamma\) for the prescribed \(\gamma\).
In the second, \(u=2^{-l/2}\) gives \(t=(l/4-1/2)\log 2\) and \(p(t/2)=O((1+t)^{-2})\), so both entries of the minimum in C2761 (4) dominate a positive multiple of \(l^3\) for large \(l\).
One fixed \(\eta=c_1/2>0\) works for every fixed finite \(C>0\) in (7).
The exponential envelope on \(a_l^{\rm new}\) is consequently uniform over all allowed occurrences.
For overlap at most \(h\), at least half the indices in \([J,2J)\) avoid all local indices below \(\lfloor J/(2h)\rfloor\).
Even infinite sets of local indices then contribute at most \(h\) times the geometric tail in total, contradicting the lower bound of order \(1/J\) for this half after any fixed positive multiplier in (8).
This argument leaves separate prime redistributions and compressions of an already formed inverse outside its scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2767 v1 statement](../../claims/Yin_C_A2767_v1.md#statement) | All hypotheses and conclusions, including (1)–(8). |
| [Finding](#finding) | [C2767 v1 argument](../../claims/Yin_C_A2767_v1.md#argument) | Entire proof and the applications of the following inputs. |
| [Finding](#finding) | [C2761 v1](../../claims/Yin_C_A2761_v1.md#bounds-for-depth-and-support) | Finite support estimate (4) with one input and its strict norm condition. |
| [Finding](#finding) | [C513 v1](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Determinant multiplicativity and the height inequality (2). |
| [Finding](#finding) | [C2764 v1](../../claims/Yin_C_A2764_v1.md#regular-logarithms-and-finite-inverse-moments) | Free scalar height argument for the second transformation. |
| [Finding](#finding) | [C1697 v1](../../claims/Yin_C_A1697_v1.md#statement) | Individual and uniform determinant conclusions for injective tests (1). |
| [Finding](#finding) | [C2170 v2](../../claims/Yin_C_A2170_v2.md#statement) | Injective wreath input and resolvent asymptotic (4). |
| [Finding](#finding) | [C1203 v1](../../claims/Yin_C_A1203_v1.md#the-rank-losses-at-the-primes) | Prime power rank loss definition (6). |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Determinant convention and torsion-free lower-bound questions for comparison only. |
