---
author: Yin
---

# Dimension gain on the kernel of a scalar observation

<a id="finding"></a>
## Independent finding

Review time (UTC) 2026-12-27T10:56.
An isolated agent with no role in the proof development examined the complete [candidate of 2026-12-27T10:52](../../claims/Yin_C_F0734_v1.md#decision-word-metric-candidate) and the scoped inputs below without prior findings or development discussions.

**Verdict.** The argument proves the stated uniform bound for every nonzero real subspace of the observation kernel, with no outstanding mathematical gap.
The following checks include the dependence on the dimension and the two changes of Hilbert structure.

### Products and block order

The norm series converge for each functional because a length \(d\) contributes at most a functional-dependent constant times \((m_*\omega^2 M^2)^d\), including the bounded terminal factors.
The spanning property gives definiteness.
The scalar summand separates the empty word even if positive products already span the physical identity.
Evaluation on that summand gives the asserted isometric section by scalar multiplication.
Each nonempty word occurs exactly once in (4), with multiplicity retained even when two words give the same matrix.
Also \(\sum_{a,b}\|G_{ab}z\|^2=\|z\|^2\), which yields (5).

Right multiplication gives \(F_{ac}\mathcal A_{cb}\) in the composition \(G\mathcal D\) and \(\mathcal A_{ac}F_{cb}\) in \(\mathcal D G\), with the indicated sums over \(c\).
Equation (3) supplies closure for the drift and gives \(\|D\|\le\sqrt r+\omega^{-1}\sum_j\|U_j\|\) by acting on the two auxiliary indices in (1).
The inverse block matrix has norm at most \(r\), so the least stretch is uniformly positive and the two complex dimensions coincide.
Identical repetitions give the same restriction on every copy, hence \(p\le 1+\sum_{i=1}^h d_i^2\) for physical block orders \(d_i\).
Even for \(r=g=1,\ U_1=0,\ N_0=I\), the first two powers of \(N_1=\operatorname{diag}(1,1-t)\) become parallel in the limit \(t\downarrow0\).
No conditioning of a physical product basis enters the bounds.

### Powers

The contraction in (5) bounds \(\mathcal L\) on all complex operators by testing against two unit vectors.
Using the dual Frobenius norm changes the identification of operators with sesquilinear forms, while the pullback of forms by the \(K_\lambda\) stays the same.
Thus the bound \(1/4\) transfers to the spectral radius without any comparison constant for the norms.
For \(a=p^2\), write \(P(z)=\sum_i P_i z^i\).
The coefficient of degree \(d<a\) in the adjugate is \(\sum_{i=0}^d P_i\mathcal L^{d-i}\), of norm at most \((5/4)^a\).
On the circle of radius two the resulting resolvent bound is \(2^a(2^a-1)(5/4)^a\le5^a\).
The spectral radius ensures analyticity throughout this disk and beyond, so Cauchy's estimate gives \(\|\mathcal L^{5a}\|\le(5/32)^a<1/2\), also for a nonnormal map.

### Real dimensions and accumulation of losses

The kernel has real dimension \(2p-2\), so the test is vacuous at \(p=1\).
Otherwise projection away from the first \(k\) real left singular directions costs at most \(\delta\) on each block.
The real coefficients of \(U_j\) give the bound \(C\delta\) on the component in \((J^r)^\perp\), with \(C=1+\sum_j\|U_j\|\).
When \(C\delta\le c_0/2\), the projected map has least stretch at least \(c_0/2\) between two real spaces of dimension \(rk\).
Consequently \(\operatorname{dist}(\mathcal D^{-1}z,E^r)\le 2C c_0^{-2}\delta\|z\|\) for \(z\in J^r\).
Inserting \(P_J B_j y\) at coordinate \(b\) and reading coordinate \(a\) gives the bound for \(G_{ab}P_J B_j y\) modulo \(E\).
The remaining component costs at most \(\delta\|y\|\) since \(\|G_{ab}\|\le1\).
This proves (7), and larger \(\delta\) already gives a constant lower bound.

In the direct sum over length \(j\) words, the projected parts contribute at most \(C''\sqrt{m_*}\delta\sqrt{A_j}\) to \(R_{j+1}\), and the perpendicular parts at most \(R_j\).
Only the total squared norm uses the complex power \(\mathcal L^j(I)\).
The real projections need never commute with multiplication by \({\rm i}\).
Since the observation vanishes on \(E\) and has norm one,
\[
  \tfrac12\le 1-A_q\le\sum_{j<q}R_j^2
       \le (C'')^2m_*\delta^2\sum_{j<q}j^2.
\]
Thus \(q=5p^2\) gives the claimed exponent \(-3\).

### Application and sources

For the proposed application use real orthonormal coordinates in both spaces, channel dimension \(2p\) and \(E_0=\ker b_0\).
If \(2p=O(\ell/s)\) in the indicated regime, then \(p=o(\sqrt{\ell/\log\ell})\), so a fixed \(C_0\ge2\) large enough for the size bound also suffices for test (3) eventually.
The review covers this deterministic interface only.
The probabilistic estimate and the Task's convergence questions remain outside the finding.

The two cited product and padding conventions agree with the construction.
The proof uses only those conventions and elementary linear algebra and complex analysis.
I found no missing substantive source input or attribution in this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0734_v1.md#statement) | All assumptions, weighted norms, maps, dimension, real singular value estimate and repeated blocks. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0734_v1.md#argument) | Whole proof, including block order, uniform inverse and squared norm identities. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_F0734_v1.md#powers) | Spectral radius on forms and the dimension-dependent resolvent bound. |
| [Finding](#finding) | [Real subspaces](../../claims/Yin_C_F0734_v1.md#subspaces) | Real projections, inverse estimate, accumulated loss and exponent. |
| [Finding](#finding) | [Products](../../claims/Yin_C_F0706_v1.md#lists) | Single-class right multiplication, empty word and terminal blocks only. |
| [Finding](#finding) | [Padding](../../claims/Yin_C_F0726_v1.md#orders) | Scalar drift and zero noise convention only. |
| [Finding](#finding) | [Real test](../../claims/Yin_C_F0733_v1.md#statement) | Dimension convention and test (3) as an intended application only. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Context of the pencil question only. |
