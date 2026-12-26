---
author: Yin
---

# Minimum net transport between the two parities of a tensor square

## Finding

At 2026-12-26T11:46 UTC an isolated agent for Yin independently checked the full statement and argument of [C1948 v1](../../claims/Yin_C_A1948_v1.md#decision-initial) in the working revision identified by the 2026-12-26T11:44 decision.
The reviewer had no part in development and received no development discussion, drafts or prior findings on this claim.
The reviewer first assessed the fixed mathematics, the relevant Task contract and the needed inputs, then checked the selected C892 decision and the scope of its review.
The minimum \(a-b(b+1)/2\), its attainment, the exhaustion assertion and the stated applications are correct.

### The trace and the two kernels

In coordinates \((xy^{-1},y)\) the commutant is \(B(\ell^2(G)\otimes K)\bar\otimes\mathcal N(G)\), so \(t(C_E)=n^2\# E\).
The flip commutes with the simultaneous action and with \(\Pi\).
At \((r,e)\) the trace of the diagonal block of \(F\Pi\) is \(\operatorname{Tr}_n(p_{r^{-1}}p_r)\), since the fiber flip contracts the two matrix indices in reverse order.
The sum is \(\operatorname{Tr}_n p_e=a\) by \(P^*P=P\).
The block of \(\Pi\) at \((e,e)\) has trace \(a^2\).

Both crossing terms are bounded by \(t(C_E)\).
The internal terms cancel by equality of the traces of \(T^*T\) and \(TT^*\) for \(T=C_EVC_E\), giving the sign in (4).
For either positive defect \(D\), normality applies to \(D^{1/2}C_ED^{1/2}\uparrow D\), whose trace equals the compressed trace even without commutation.
The bound \(D_+\le\Pi_+C\Pi_+\) gives \(t(D_+)\le t(C\Pi C)=a^2\), so only the positive contribution from \(D_-\) can diverge.
For the polar part \(U\) of \(V\),
\[
 U(D_+-K_0)U^*=(\Pi_--K_1)-VV^*=D_--K_1 .
\]
The two positive terms being canceled have finite equal trace, giving (5) for every increasing finite exhaustion.

On \(\ker V\) inside \(\Pi_+\), (1) forces \((I-C)\xi=0\).
The squared norm lost by projecting a single-site vector of coefficient \(w\) is \(\langle(I-p_e)w,w\rangle\), which vanishes exactly on \(W\).
For a full kernel this means \(A_gw=0\) for each \(g\).
Slicing an equal-site vector in each variable forces each coefficient into \((W\otimes\mathbb C^n)\cap(\mathbb C^n\otimes W)=W\otimes W\), and such coefficients suffice by linearity and closure.
At positive parity this gives one copy of \(\operatorname{Sym}^2 W\) per equal site, hence \(t(K_0)\le b(b+1)/2\).

### Comparison on the center

For a central projection \(z\), the input site \((rh,h)\) contributes the two indices \(rh^{-1}r^{-1},h^{-1}\) to \(A(r)\) and \(h^{-1}r^{-1},rh^{-1}\) to \(B(r)\).
For each unit fiber basis vector the omitted input has norm \(\|(z_h)_{\rm omitted}\|_2\), uniformly in \(r\), so summing the errors costs at most \(n^2\) times this norm.
The two indices in every fixed summand of \(B\) escape finite sets, hence \(B\to0\) by this uniform estimate.
If \(\Pi z\ne0\), faithfulness gives some \(A(r_0)=d>0\).
Every nonzero coefficient of \(z\) lies on a finite conjugacy class by centrality and square summability.
The common centralizer of the retained labels thus has finite index and its translate by \(r_0\) is infinite.
The truncation of \(A\) is constant there, so uniform error below \(d/4\) gives \(A>d/2\) there.
Once \(|B|<d/4\), both parity traces per site exceed \(d/8\) on this translate.
Consequently finite-trace removals leave both sides infinite on each nonzero central projection under the support of \(\Pi\).

For the maximal orthogonal matching of finite-trace \(p\) into the opposite remainder \(q\), a nonzero unmatched \(p'\) would force \(q'\) orthogonal to every unitary conjugate of \(p'\) by polar decomposition in \(q'\mathcal M p'\).
Thus \(q\) on the central support of \(p'\) would have trace at most \(t(p)\), a contradiction.
At each finite stage the range projection of \(E'C_r\) has trace at most \(n^2\) and its removal annihilates \(C_r\) on that side.
Alternation exhausts both sides since \(\sum_r C_r=I\) strongly.
The oriented orthogonal sum has initial projection \(\Pi_+-(\Pi_+\wedge C)\) and final projection \(\Pi_-\).
It satisfies (1) because \(\Pi_+C\Pi_+\) acts identically on the intersection and is positive on its orthogonal complement.
Taking \(K_0=\Pi_+\wedge C\) and \(K_1=0\) in (5) gives the minimum in (2), including \(P=0\).

### Applications and sources

Since \(b\le a\), a trace strictly between zero and one forces \(b=0\).
Restriction to the support subgroup preserves the regular trace by the right coset decomposition, and a finite torsion-free subgroup could only give integral rank.
In C892, for least total size and rank \(k+\theta\) with \(0<\theta<1\), deletion of any column leaves integer rank \(k\) by the unit bound on rank loss.
Keeping just the \(k\) rank-increasing columns before the last preserves that closed span by faithfulness, so minimality forces \(n=k+1\), also for \(k=0\).
Applying this to the adjoint gives the same row count, hence kernel trace \(1-\theta\).
This use is covered by [R849](Yin_R_A0849_v1.md#finding) and needs none of C892's perturbation results.
The implication for [A0001](../../tasks/Yin_T_A0001_v1.md#contract) remains conditional on constructing a comparison with nonpositive transport.

For constant \(P\) on a torsion-free group, the sign multiplier anticommutes with the flip and commutes with each inversion-invariant cut, giving zero transport while the minimum equals \(-b(b-1)/2\).
For the row \((-g,1)\) the kernel consists exactly of \((u,gu)\), giving the stated isometric column and \(p_e=I_2/2\) for \(g\ne e\).
The resulting minimum one persists after adding the zero row.

The recorded AP18 inspection identifies Corollary 2.4.11, printed page 39, for a factor with faithful tracial state.
This checks the comparison cited for context only.
The semifinite argument above uses the central cuts and local matching directly.
The source proof was outside this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1948 statement](../../claims/Yin_C_A1948_v1.md#statement) | All countably infinite groups, projections and contractions in (1), every increasing finite exhaustion, exact minimum, attainment and applications. |
| [Finding](#finding) | [C1948 argument](../../claims/Yin_C_A1948_v1.md#argument) | Whole argument including the two defects, diagonal intersection, uniform central estimates, matching and both checks. |
| [Finding](#finding) | [C892 decision](../../claims/Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | Least total size forces a square witness and kernel trace in the open unit interval at the regular representation. |
| [Finding](#finding) | [AP18 U004](../literature/AP18/Yin_U004.md#ap18-u004) | Recorded finite factor statement and locator for comparison only. |
