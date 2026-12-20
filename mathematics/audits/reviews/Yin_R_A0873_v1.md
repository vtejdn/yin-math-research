---
author: Yin
---

# First cohomology and the Marchenko–Pastur law

## Finding

On 2026-12-20T09:37 UTC I independently reviewed for Yin the full [statement](../../claims/Yin_C_A0916_v1.md#statement) and [argument](../../claims/Yin_C_A0916_v1.md#argument) registered in the [initial decision](../../claims/Yin_C_A0916_v1.md#decision-initial) at 2026-12-20T09:32 UTC.
I was the reviewing agent in a separate context and took no part in developing the proof.
I read the claim first, then its mathematical inputs at their uses and the relevant Task contracts for scope.
I received no prior finding on this claim, development discussion or author defense.

The harmonic normalization, both covariance limits, the continuous test functions and the actual support limits hold for the stated generating unitary representations and arbitrary affiliated families.
I use the tracial state of the standard circular family, so \(\sigma(I)=1\) as required already by \(f=1\).
I verify (2) for the regular representation with its canonical group trace.
The words “regular representation” in (2) must include that trace convention.
Keeping an arbitrary faithful normal tracial state on the same regular algebra can make (2) false.

### Harmonic representatives and the regular example

The [one-sided calculation](../../claims/Yin_C_A0841_v1.md#why-the-regular-trace-transfers-the-whole-fox-matrix) uses the left prefixes and the negative prefix including the inverse letter, in agreement with [Fox, pp. 549–550, (1.2)′, (1.5)–(1.6), (2.1)–(2.2)](../../literature/pdf/Fox53--journal.pdf#page=4).
For each word the coefficient row is bounded after undoing the positive weights.
Vanishing on all identity words enforces agreement on any two representatives by applying the rule to their quotient, including redundant inverse coordinates.
By the [affiliated inverse identities](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns), a row kills a column \(x\) exactly when it kills \(xx^\dagger\).
This permits the full meet of kernels, even for infinitely many relators.
The identities \(LL^\dagger=J\) and \(J\le K\) give the entire inner summand, including the case of invariant vectors.
Symmetry gives \(\sum_s p(s)u_s^*b(s)=-\sum_s p(s)b(s)\), so \(P=K-J\) selects the harmonic columns.

For \(x\in U^d\), the class of \(b(\cdot)x\) vanishes exactly when \(PBx=0\), equivalently \(qx=0\) since \((PB)^\dagger PB=q\).
This intrinsic kernel gives the maximal projection in the statement and identifies the image of the class map with \(qU^d\) independently of the walk.
The bounded partial isometry \(V=PBH^\dagger\) has the same right column span as \(PB=VH\).
The identities \(PV=V=Vq\), \(V^*V=q\) and \(JB=LL^\dagger B\) give all of (1) after unweighting, with bounded values on each finite word.

For \(B=P\) the polar factors and the initial projection are all \(P\).
The [PT11 source unit](../literature/PT11/Yin_U001.md#rank-dense-and-affiliated-cohomology) and [arXiv v2, p. 6, Theorem 2.2 and Remark 2.3](../../literature/pdf/PT11--arxiv-v2.pdf#page=6) apply to this countable group with left action and right module dimension for the canonical trace.
Theorem 2.2 in degree one suffices.
The bounded summand \(P(LG)^m\) is rank dense in \(PU^m\) by cutting each column on the right by spectral truncations of its modulus.
Thus its summed projection trace gives exactly the dimension used there.
For finite \(G\), averaging the cocycle makes every class inner.

To test the trace qualification, let \(G=F_2\times C_2\), let \(t\) generate \(C_2\) and put \(e_\pm=(I\pm\lambda_t)/2\).
On \(e_-\), centrality of \(t\) gives \(2b(g)=(I-u_g)b(t)\), so every class vanishes there.
On \(e_+\), \(b(t)=0\) by \(t^2=1\), and the two free generators have arbitrary values.
The inner column there has full initial support \(e_+\) since an infinite order generator has no fixed vector in \(\ell^2(G)\).
Consequently the center-valued dimension is \(2e_+-e_+=e_+\).
The canonical trace gives \(\beta_1^{(2)}(G)=1/2\), whereas the faithful normal tracial state with density \((3e_++e_-)/2\) relative to it gives \(3/4\).
This distinction affects only the identification with the group Betti number.

### Covariances, moments and support

For times \(i<j\), conditioning on all steps before \(j\) fixes the earlier increment, the inserted matrix and the prefix of the later increment.
Both \(a(s_j)\) and its adjoint then average to zero.
This kills the two orders of the mixed terms in both maps.
At one time the outer conjugation in the first map averages to \(\mathcal T^{j-1}\), and the inner conjugation in the second averages to its adjoint, equal to it by symmetry.
The Cesàro limit on bounded inputs lies in \(M\) by the uniform norm bound and weak-star compactness.
The weighted sum of squared conjugation differences vanishes on fixed vectors, hence the bounded limit commutes with the generators.
Pairing with \(Z\) identifies it with \(E_Z\), even for a periodic walk.
By [AP18, §9.1, Theorem 9.1.2, Remark 9.1.3 and Proposition 9.1.6](../../literature/pdf/AP18.pdf#page=146), this expectation acts on \(L^2\) by orthogonal projection and is cyclic on bounded products.
Cyclically exchanging the rectangular entries under the summed diagonal gives \(E_Z(\sum_j(qY)_{jj})\), while centrality of \(E_Z(X)\) gives \(E_Z(X)q\).
The finite first-step multipliers and the contractions \(C_n\) give uniform operator and \(L^2\) bounds, so these limits apply to the varying moments in the induction.

The [first-pair expansion](../../claims/Yin_C_A0874_v2.md#the-two-resolvents) uses the [NS06 circular normalization](../literature/NS06/Yin_U003.md#inspected-passages).
I checked [(11.8)](../../literature/pdf/NS06.pdf#page=193), [Theorem 11.16](../../literature/pdf/NS06.pdf#page=200) and [Definition 11.22 and Example 11.23](../../literature/pdf/NS06.pdf#page=204).
Only equal triples with opposite adjoints pair, with weight one.
The enclosed alternating word gives the opposite moment in the original coefficient order.
The factor \(1/(ln)\) leaves \(k\) input blocks or \(l\) output entries summed with factor \(1/l\).
Thus the two limiting maps send \(Q\) to \((k/l)\beta I_l\) and \(I_l\) to \(Q\), respectively.
The zero-order substitution is valid by \(D_nQ=D_n\) and the two-sided support of \(\mathcal R_n(X)\) under \(Q\).
On a central part with \(Q=0\) the output law is \(\delta_0\).
The Catalan bound controls the actual norm since any nonzero spectral projection strictly above the bound would violate the faithful normalized trace estimate at sufficiently high order.
At each fixed order multiplication by uniformly bounded factors preserves the \(L^2\) limit, giving (10).

For \(v>0\), division of \(1-y^2\) by \(A+By\) gives \(A/B^2-y/B+(1-A^2/B^2)/(A+By)\).
The cosine substitution therefore gives the stated half-difference of \(A\) and \(\sqrt{A^2-4v}\).
Monotone convergence gives continuous mass \(\min(1,v)\), including at \(v=1\), and \(v=0\) gives only the atom.
The transform satisfies \(tX^2+(1+t(v-1))X=1\) with \(X(0)=1\), precisely the elimination of \(R\) in (10) at \(z=-t\).
The bound \(v\le kd/l\) and the norm estimate give a common compact interval for polynomial approximation.
The direct calculation matters because [NS06, p. 204, (12.14)–(12.15)](../../literature/pdf/NS06.pdf#page=221) as printed insert an extra factor \(v\) at jump one for \(0<v<1\), giving total mass \(1-v+v^2\).
The claim uses the correct density and does not rely on that printed formula.

Every central cut commutes with the polar partial isometry in the amplified product.
The cut output and input supports have equal summed traces, bounded by the cut traces of \(I_l\) and \(Q\), respectively.
Testing all such cuts proves \(z_n\le \min(l,k\beta)\).
The continuous minorants give the matching scalar lower limit by first taking \(n\to\infty\) and then increasing \(t\).
The positive difference from the central upper bound has trace equal to its \(L^1\) norm.
Division by \(k\) yields precisely (6) and the asserted central limit.

### Source and scope limits

I accept the cited external inputs at these checked interfaces without re-auditing their full proofs.
The density discrepancy is outside the circular input used in (9).
This review concerns free combinations of walk endpoints.
It gives no single-word law, integrality conclusion or completion assessment for [A0009](../../tasks/Yin_T_A0009_v1.md#contract), [A0004](../../tasks/Yin_T_A0004_v2.md#contract) or [A0005](../../tasks/Yin_T_A0005_v1.md#contract).

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0916_v1.md#statement) | All families and walks, the regular example with its necessary group trace convention, and all rectangular sizes in (1)–(6). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0916_v1.md#argument) | Whole argument and direct inputs through the central support limit, with the trace limitation on (2) and the independent density check. |
