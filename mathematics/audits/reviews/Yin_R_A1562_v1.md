---
author: Yin
---
# Fixed spectral quantiles and displacement estimates

## Finding

At 2026-12-24T07:17 UTC I found the full statement of [C1602 v1 through its initial decision](../../claims/Yin_C_A1602_v1.md#decision-initial) proved, including (1)–(3) and both group applications.
I reviewed the proposal for Yin in an isolated agent context with no role in its development.
I read the fixed proposal and the necessary mathematical inputs, then checked the applicable findings on the prerequisites.
I received no proposer discussion, defense or earlier review of this submission.

### Tensor tests

The kernel of the stack is the intersection of the coordinate kernels, with projection \(P^{\otimes k}\).
The right support \(S\) of \(Y\) is the difference of this projection and the kernel projection of \(Z_J\).
Thus its trace is \(a_J\), and faithfulness together with the alternating Gram expansion detects exactly the independent lists.
In that expansion each relative permutation occurs \(k!\) times.
The coefficient unitary preserves the alternating tensor up to phase and gives row norms at most \(\sqrt k\) by the unit norm bound on each \(r_e\).

If \(q=\tau(1-F)<p\), the lost dimension is
\[
 n^k-(n-q)^k\le k n^{k-1}q<d/2.
\]
Hence \(S\wedge F^{\otimes k}\) has trace greater than \(d/2\) by the projection dimension inequality.
Within the positive support of \(|Z_J|\), its intersection with \(\mathbf1_{[u,\infty)}(|Z_J|)\) still has positive trace since the omitted part costs at most \(d/4\).
On this intersection \(Z_J\) acts by its last row alone, with norm at most \(k! k^{(k-1)/2}\theta\le u/2\), a contradiction.
This checks the open endpoints in (2), including \(k=1\).
The choices in (1) exist by normality and finiteness of the traces.

### Circuit and compression

The squared Hilbert norm of each unit combination is at least \(\theta^2p\).
Deleting any coefficient of modulus less than one from the normalized circuit leaves independent vectors with coefficient norm at least one.
Thus each coefficient has modulus at least \(\theta\sqrt p\).
Centering at one endpoint leaves an independent list, and in the direction of the other endpoint its coefficient norm is at least \(\theta\sqrt p D\).
By (2) the absolute value of the corresponding row exceeds \(\lambda=\theta^2\sqrt p D\) on a spectral subspace of trace at least \(p\).
That subspace has zero intersection with \(|X|\le\lambda\) by the quadratic form comparison.
Polar decomposition therefore gives \(\tau(F_0)\ge p\).

The twisted action of \(R\) commutes with right translations and its diagonal vector states at the identity equal \(\tau(R)\) by the intertwiner in [C1600](../../claims/Yin_C_A1600_v1.md#a-differentiated-relation).
Consequently \(0\le K\le1\) and \(\tau(K)=l\tau(R)\le p/2\).
The squared norm uses the projection before compression, so the trace pairs \(XX^*\) with \(1-K\) just once.
Positivity of this pairing gives the lower bound \(\lambda^2(p-\tau(K))\) without commutation.
Together with C1600 (5) this gives \(\sqrt E\ge t\theta^2pD/(\sqrt2 s)\).
The upper estimate covers \(D=0\), including empty \(T\) and the absence of independent lists.
In each unitary representation the two forms are \(E\) and a sum of at most \(|T|\) squares bounded by \(D^2\) apiece, giving the stated full algebra order.

### Constants and consequences

The proposed exponential cuts satisfy (1) by integrating \(-\log x\) on each punctured interval.
The resulting \(c\) equals \(p\exp[-3-(2s/p+8/d)M]/(8s(s!)^2s^{2s})\).
For locally indicable groups each finite power has the same property by coordinate projection.
With trivial kernel and coefficients in \(\mathbb Z[i]\), C1436 gives integral ranks and the scalar projection gap of C1590 is one.
The [computable lists and constant](../../claims/Yin_C_A1588_v1.md#two-lists) in C1590 (4) apply to finitely many expressions at fixed \(m,n,s\).
Their used kernel tests have [polynomial entries](../../claims/Yin_C_A1582_v1.md#finite-data) in the parameters and conjugates after trivializing the words.
At positive rank the product of nonzero singular values dominates the modulus of any maximal rank minor by taking the exterior power.
Hence this product is at least one, so the negative logarithmic part is bounded by the positive part, with rank zero contributing zero.
The polynomial norm bound gives the claimed computable exponent after absorbing fixed factors into powers of \(2+\|A\|_1\).

Without a nonintegral rank witness all the torsion-free power tests admit \(d=1\).
For integral matrices of bounded size and coefficient sum only finitely many patterns occur, with \(p\) bounded away from zero.
For each successively smaller common cut \(u=t\), a sufficiently small ratio forces some test to fail (1).
Passing to a repeated pattern gives fixed positive mass approaching zero, unchanged on the marked subgroup.
This contradicts uniform punctured mass decay under continuous nullity in C1398, even with its closed upper endpoint.
It forces unbounded negative logarithmic parts while the positive parts stay bounded.
Zero padding preserves both parts for the [square matrix question](../../tasks/Yin_T_A0006_v2.md#contract).
In the other alternative an integral matrix with nonintegral rank violates complex strong Atiyah, so C1114 supplies divergence for a matrix on some torsion-free group.
Either outcome precludes a uniform lower bound across the torsion-free class.

I found no missing source at the invoked interfaces.
I used the accepted prerequisite results at the scopes below without reauditing their entire dependency chains.
This finding concerns C1602 alone and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1602_v1.md#statement) | All quantifiers, tensor tests, constants, affine and full algebra inequalities, and group consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1602_v1.md#argument) | Whole proof from the alternating tensor through finite compression, effective bounds and the torsion-free alternatives. |
| [Finding](#finding) | [C1600](../../claims/Yin_C_A1600_v1.md#decision-reviewed-affine-kernels) | Circuit normalization and centering, upper bound, twisted action, estimate (5) and quadratic forms. |
| [Finding](#finding) | [C1436](../../claims/Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Rank denominator one over locally indicable powers with trivial kernel. |
| [Finding](#finding) | [C1590](../../claims/Yin_C_A1590_v1.md#decision-reviewed-conditional-comparisons) | Formula (4) with trivial kernel, projection one, gap one and Gaussian integer parameters. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Conditional torsion-free matrix with divergent negative logarithmic integral. |
| [Finding](#finding) | [C1398](../../claims/Yin_C_A1398_v1.md#decision-reviewed-quantile) | Continuous nullity implies uniform decay of the small positive mass of each fixed integral pattern. |
