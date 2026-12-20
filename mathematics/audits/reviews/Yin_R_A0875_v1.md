---
author: Yin
---

# First cohomology and the Marchenko–Pastur law for rectangular free combinations

## Finding

At 2026-12-20T09:40 UTC a separate agent acting for Yin completed an initial independent review of the entire statement and argument in [C916 v2 as registered at 09:35 UTC on 20 December 2026](../../claims/Yin_C_A0916_v2.md#decision-initial).
The reviewer took no part in development or repair.
The reviewer received the fixed claim, its mathematical inputs, the applicable rules and the authorized question.
The three Task contracts served only for comparison of scope.
No proposer discussion, defense or earlier review of this claim entered the inspection.

**Mathematical finding.**
The argument establishes (1)–(6) at the declared scope, with no outstanding proof step.
Here \(u\) is a generating unitary representation as specified in the decision, and \(\sigma\) is the tracial state of the standard free circular family.
In particular \(\sigma(I)=1\) is necessary already for (4) with constant test function.
The result concerns combinations of the normalized representative with free coefficients.
It makes no assertion for a single endpoint and supplies no integrality or denominator conclusion for arbitrary group-ring matrices.

### The projection and the trace

The one-sided Fox rule gives a bounded row for each relator after removal of the weights.
For an affiliated column \(x\), a row \(F\) kills \(x\) exactly when it kills \(xx^\dagger\).
This verifies the use of the meet for infinitely many relators, including inverse consistency.
For the inner column \(L\), the identities \(LL^\dagger=J\) and \(JL=L\) give the full image \(JU^m\) over the affiliated ring even when the Hilbert space range fails to be closed.
Projection by \(P=K-J\) on \(KU^m\) has exactly that kernel.
The inverse-letter identity and symmetry give \(L^*B=-2\sum_s p(s)b(s)\), so the columns of the polar partial isometry \(V\) of \(PB\) are harmonic.
Removing the weights gives bounded generator values, and finite word expansion preserves boundedness for each fixed word.
The two normalizations in (1) follow from \(L^*V=0\) and \(V^*V=q\).

For every affiliated coefficient column \(x\), the class of \(b x\) vanishes exactly when \(PBx=0\), equivalently \(qx=0\) by the relative inverse.
Thus the kernel is intrinsic, and the map restricted to \(qU^d\) identifies this summand with the right span.
A projection whose columns belong to the kernel is dominated by \(I_d-q\), which itself gives a common inner implementer by applying \(L^\dagger\) to \(B(I_d-q)\).
This checks maximality and independence from the walk.

Finite generation gives countability for Peterson and Thom.
For the regular representation, \(PU^m\) has \(LG\)-dimension \((\operatorname{Tr}_m\otimes\tau_G)(P)\), since \(P(LG)^m\) is rank dense by common right spectral cuts of the finitely many entries.
This uses the dimension convention and rank-density property in the cited source.
Taking \(B=P\) gives \(V=H=q=P\) and yields (2), including zero cohomology.
For \(F_2\times C_2\), the sign is fixed by \((u_t-I)(-b(t)/2)=b(t)\).
After subtraction, commutation with \(t\) restricts the two arbitrary free-generator values to \(eU\), where \(e=(I+u_t)/2\).
The map from \((eU)^2\) onto \(PU^m\) has kernel the image of the inner column restricted to \(eU\).
The inner column has initial support \(e\) because a regular vector fixed by one free generator vanishes on each infinite orbit.
The two comparisons of support traces therefore give \(r_Z(P)=2e-e=e\).
The canonical trace gives \(1/2\), while assigning weights \(w,1-w\) to the normalized central cuts gives \(w\) for any \(0<w<1\).

### Covariances, pairing and convergence

With \(\Delta_i=u_{w_{i-1}}a(s_i)\), conditioning just before the later step kills both mixed products \(\Delta_iY\Delta_j^*\) and \(\Delta_i^*X\Delta_j\) for \(i\ne j\).
The diagonal terms at step \(i\) give \(\mathcal T^{i-1}\eta_1\) and \(\eta_1^*(\mathcal T^*)^{i-1}\), respectively, with \(\mathcal T^*=\mathcal T\) by symmetry.
The Cesàro multipliers on \([-1,1]\) are bounded by one and converge to the indicator of \(1\), including at \(-1\).
The weighted sum of squared conjugation differences is \(2\langle (I-\mathcal T)X,X\rangle\) for the step law.
Thus the bounded limit commutes with the generators, and preservation of pairings with the center identifies it with \(E_Z(X)\).
Cycling the entries under \(E_Z\) gives \(E_Z(\eta_1(Y))=E_Z(\operatorname{Tr}_d(qY))\), while \(\eta_1^*(E_Z(X))=E_Z(X)q\).
The fixed first-step maps and the contractions \(C_n\) give the uniform bounds needed for varying inputs in \(L^2\).

Matching a circular letter fixes all three indices and contributes \(p_n(g)/(ln)\) from the two scalar coefficients.
The surviving blocks are \(Y_{jj}\) on the input side and \(X_{ii}\) on the output side.
There are \(k\) and \(l\) summands respectively, each with the factor \(1/l\) after accounting for \(1/n\) in (7).
The first pair encloses the opposite moment in the indicated order, and \(D_nQ=D_n\) implies \(Q\mathcal R_n(X)Q=\mathcal R_n(X)\), justifying \(R_0=Q\) also for an empty trailing word.
The Catalan bound on both recursions controls the normalized output trace moments by \((4C)^h\).
Any nonzero spectral projection above \(4C+\epsilon\) would violate this for large \(h\) by faithfulness.
Uniform boundedness now justifies products in the \(L^2\) induction.
The limiting maps send \(Q\) to \((k/l)\beta I_l\) and \(I_l\) to \(Q\), giving (10) even on the central part where \(q=0\).

In the integration step the angular integral is \(\pi(A-\sqrt{A^2-B^2})/B^2\) for \(v>0\).
Its prefactor \(2v/\pi\) gives the displayed half-difference.
Monotone convergence at \(s=0\) gives mass \(\min(1,v)\), including the singular endpoint \(v=1\), and \(v=0\) gives only the atom.
The full transform \(X\) satisfies \(tX^2+(1+t(v-1))X=1\) with \(X(0)=1\), which checks the sign and first moment in (10).
The spectral bound and \(h_v\le(1+\sqrt{kd/l})^2\) give a common compact interval for polynomial approximation, proving (4) for all stated tests.

For each central projection \(h\), the polar partial isometry intertwines the two amplifications of \(h\).
Writing \(T_n\) for the input support and \(\phi=\tau\otimes\sigma\), one gets
\[
  \tau(hz_n)=(\operatorname{Tr}_l\otimes\phi)(hS_n)
    =(\operatorname{Tr}_{kd}\otimes\phi)(hT_n)
    \le (\operatorname{Tr}_{kd}\otimes\phi)(hQ)=k\tau(h\beta).
\]
Testing the positive spectral set of \(z_n-k\beta\) and using \(S_n\le I_l\) gives the claimed central upper bound.
The continuous minorants give the matching scalar lower bound by taking \(n\) to infinity first and then \(t\) to infinity.
The \(L^1\) error before division by \(k\) is precisely \(\tau(\min(l,k\beta))-\tau(z_n)\), which tends to zero.
This verifies convergence of actual ranks, including at the threshold \(\gamma=1\).

### Sources and limits of inspection

The cited inputs suffice at their actual uses.
The reviewer checked the project arguments at the specified passages, [Fox (1.2)′, (1.5)–(1.6) and (2.1)–(2.2)](../../literature/pdf/Fox53--journal.pdf#page=4), the [relative inverse convention](../literature/JZ19/Yin_U001.md#regular-closure-definitions), [Peterson and Thom, arXiv v2, p. 6](../../literature/pdf/PT11--arxiv-v2.pdf#page=6), and the expectation and center-valued trace results in AP18.
Theorem 2.2 in degree one suffices for (2).
Remark 2.3 requires no additional subgroup argument here.
For the circular moments the reviewer checked NS06, printed pp. 176, 183 and 187, including (11.8), Theorem 11.16, Definition 11.22 and Example 11.23.
These established inputs are accepted at the indicated statements and applications without a new full audit of their source proofs.

A separate normalization error in the book does not enter (9).
In the [publisher-layout NS06, p. 204, (12.14)–(12.15)](../../literature/pdf/NS06.pdf#page=221) at jump one and \(0<v<1\), the density in (12.15) already integrates to \(v\).
The extra multiplier in (12.14) would give total mass \(1-v+v^2\).
The claim correctly obtains (5) by direct integration and uses only the circular cumulants and mixed moments from NS06 in its pairing argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C916 v2 statement](../../claims/Yin_C_A0916_v2.md#statement) | All families, walks, generating representations, canonical group trace, reweighting, rectangular sizes, tests and rank limits. |
| [Finding](#finding) | [C916 v2 argument](../../claims/Yin_C_A0916_v2.md#argument) | Whole proof from the affiliated quotient through both covariance limits, pairings, uniform bounds, identification and the central support comparison. |
| [Finding](#finding) | [C841](../../claims/Yin_C_A0841_v1.md#why-the-regular-trace-transfers-the-whole-fox-matrix) | One-sided word rule, descent, inner column and regular representation. |
| [Finding](#finding) | [PT11 U001](../literature/PT11/Yin_U001.md#rank-dense-and-affiliated-cohomology) | Right module dimension, rank density and Theorem 2.2 and Remark 2.3 in degree one. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Relative inverses and the exact affiliated image and kernel summands. |
| [Finding](#finding) | [AP18, §9.1](../../literature/pdf/AP18.pdf#page=146) | Theorem 9.1.2, Remark 9.1.3 and Proposition 9.1.6, printed pp. 140–142. |
| [Finding](#finding) | [C874 v2](../../claims/Yin_C_A0874_v2.md#the-two-resolvents) | Ordered first-pair expansion and the rectangular adaptation in (9). |
| [Finding](#finding) | [NS06 U003](../literature/NS06/Yin_U003.md#inspected-passages) | Free circular normalization and mixed moments only. |
| [Finding](#finding) | [A0009](../../tasks/Yin_T_A0009_v1.md#contract) | Scope comparison with the one-sided cohomological and spectral setting only. |
| [Finding](#finding) | [A0004](../../tasks/Yin_T_A0004_v2.md#contract) | Scope comparison with the canonical trace and unrestricted matrix quantifier only. |
| [Finding](#finding) | [A0005](../../tasks/Yin_T_A0005_v1.md#contract) | Scope comparison with the bounded-torsion denominator question only. |
