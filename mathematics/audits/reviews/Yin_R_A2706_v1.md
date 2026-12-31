---
author: Yin
---

# Independent review of the fixed commutator in C2721 v1

## Finding

At 2026-12-31T10:10 UTC I found the full statement and argument of C2721 v1 valid, including the effective estimates and the equivalences for the specified graph rows.
I performed the initial review as a separate agent uninvolved in proof development.
I read the claim's mathematical text and the A0006 v2 contract, then checked the cited row and graph calculation in C2210 v1.
I received no development discussion, author defense or prior assessment of this argument.

### The projection and the two traces

Dividing the row by \(D\) gives the scalar equation \((1+t\zeta)y=(\zeta+t)x\) in the joint spectral variables.
The quotient is unimodular off a Haar null set in each fiber, including at \(t=1\), where it equals one almost everywhere.
This proves the graph formula with the stated lower left block by projecting onto the range of \(x\mapsto (x,V_t x)/\sqrt2\).
It requires no bounded inverse on the whole product.
The commutator vanishes on the zero spectral subspace of \(|A|\).

The two signs separate the arc families, and successive upper endpoints in each family fall below the preceding lower endpoint.
Within each pair the two off-diagonal parts of the commutator with the rank one projection send orthogonal domains into orthogonal ranges.
Unitarity gives both parts the norm \(d_n\), since the two scalar means for \(V\) and \(V^*\) are conjugate.
For \(Z\), keeping the first \(n-1\) pairs costs rank at most \(2(n-1)\) with remainder norm at most \((5/4)e^{-n}\), giving (1) at \(j=2n-1,2n\) without any ordering assumption on the variances.
For \(P_t\) the two block entries give four values \(d_n/2\) per pair, so the normalized count and moment in (2) contribute exactly \(\mathbf1_{\{d_n>2\lambda\}}\) and \(d_n^p\).

### Uniform errors

For \(0<\sigma\le1\) write \(s=-\log\sigma\).
With \(c=1/10\) the denominator estimate follows from the quadratic identity for \(t\ge1/2\) and from \(1-t>x\) otherwise.
The errors relative to \(1\) and \(-1\) are bounded respectively by \(40e^{-2s}/x\) and \(20xe^{2s}\).
Thus the exterior sums of \(d_n^p\) together are bounded by
\[
 H_p=\frac{40^p}{1-e^{-2p}}+\frac{25^p}{1-e^{-p}}.
\]
For \(s\le n\le2s\) the equal arc weights cancel the constant terms.
The absolute mean is at most \(20e^{-(2s-n)}+(25/2)e^{-2(n-s)}\).
Squaring and summing bounds the total deficit \(\sum(1-d_n^2)\) there by
\[
 M=800\big((1-e^{-2})^{-1}+(1-e^{-4})^{-1}\big).
\]
The number of middle indices differs from \(s\) by at most one, also when \(s=0\).
Each missed index, including equality at the threshold, costs at least \(1-4\lambda^2\) in this deficit.
Consequently the count error is at most \(1+M/(1-4\lambda^2)+H_1/(2\lambda)\).
The moment error is at most \(1+\max(1,p/2)M+H_p\) by comparison of \(1-u^{p/2}\) with \(1-u\) on \([0,1]\).
These bounds cover \(\sigma\ge1\) as well, since then \(t\le0\), \(\Re\zeta<0\) on the arcs and \(d_n\le(5/4)e^{-n}\).

The commutator and its Borel spectral data for the absolute value are measurable operator fields in the spectral algebra of \(|A|\) tensored with \(\mathcal B(\mathcal H\oplus\mathcal H)\).
The sum trace on the original matrix factor gives precisely \(\mu_A\).
For the positive powers and spectral projections, summing finite diagonal traces in a circle basis and taking increasing limits gives the asserted integrals by normality.
Multiplication by any common spectral cutoff commutes with both projections.
Integrating the two inequalities separately therefore charges only the positive spectral mass in the cutoff and remains valid for infinite logarithmic integrals.

### General projections and the lower-bound questions

Multiplying the resolvent identity on both sides by \(1+tZ\) leaves \((1-t^2)[Q',Z]\).
The norm loss from the two inverses and this scalar is \((1+|t|)/(1-|t|)=e^{2|\log\sigma|}\).
The separate norm cap one follows from the off-diagonal form relative to \(Q'\).
For \(C_0>0\) the sum of the \(p\)-powers for \([Q',V_t]\) is thus at most
\[
 1+\frac{2|\log\sigma|+\log^+ C_0}{c_0}+\frac1{e^{pc_0}-1}.
\]
The two adjoint blocks up to sign contribute a factor \(2^{1-p}\) in (3).
The same estimate applies with \(C_0\) enlarged to one when it vanishes.

For group rings the row has integral coefficients of total absolute sum at most \(4(k+\|A\|_{\ell^1}^2)\) by submultiplicativity.
Both \(r(A)\le k\) and \(L_+(A)\le k\log(1+\|A\|_{\ell^1})\) hold uniformly.
Hence (2) transfers bounds both ways for the original unnormalized omitted-zero logarithm, including the zero matrix.
The supremum version uses (3) with \(C_0=2,c_0=1/2\) and the moment bound for counts in one direction, and the admissible fixed \(Q\) in the other.
This proves equivalence of the tests without asserting the additive asymptotic (2) for arbitrary \(Q'\).
The estimates apply pointwise to fixed groups, varying groups and fixed template evaluations, and taking a direct product with \(\mathbb Z\) preserves the torsion-free restriction.
Fixed rational parameters suffice for computable transfers.
The existence of the requested lower bounds remains open in this reduction.

The cited C2210 passages identify the correct row and graph.
The weighted height identity there serves as background only.
I found no missing substantive source input to C2721 and did not review other C2210 results or the historical claims in the Task contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2721 v1 statement](../../claims/Yin_C_A2721_v1.md#statement) | All hypotheses and conclusions, including localization, parameter ranges, effectiveness and supremum tests. |
| [Finding](#finding) | [C2721 v1 argument](../../claims/Yin_C_A2721_v1.md#argument) | Whole proof of (1)–(3) and both directions of the group-ring transfers. |
| [Finding](#finding) | [C2210 v1 integral questions](../../claims/Yin_C_A2210_v1.md#the-integral-questions) | Identification of the integral row (2) and the role of (3) as background. |
| [Finding](#finding) | [C2210 v1 graph](../../claims/Yin_C_A2210_v1.md#an-exact-example-for-every-square-matrix) | Graph unitary and projection blocks, including the zero atom. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention, individual, complexity and template quantifiers for this reduction only. |
