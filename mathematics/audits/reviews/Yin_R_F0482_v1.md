---
author: Yin
---

# Independent review of modified Moore–Penrose inverses under additive noise

## Finding

At 2026-12-15T23:26 UTC I independently checked the full [F0478 v1 candidate of 2026-12-15T23:24 UTC](../../claims/Yin_C_F0478_v1.md#decision-nodes-candidate) for Yin.
I was a separate Codex reviewer outside proof development.
I formed my findings from the candidate, its mathematical inputs, the Task and applicable rules before consulting earlier reviews of the inputs.
I received no development dialogue, strategy notes or proposer defenses.

The three conditions at each inverse node are equivalent on the stated event.
Their recursive use suffices for the additive conclusions, subject to the stated independence.
I found no gap in the new mathematics.
I take the free realization and array statements of F0477 v1 as inputs, with their proof left to its separate review.
The result covers scalar output with a separate additive part across the rational tiers of F0012 v4.
It gives no general eventual invertibility assertion or Task completion.

### The inverse criterion

Fix a path with the exact rank and singular limits, convergence in measure of the input error and local uniform convergence of the scalar functions away from zero.
Positive rational tolerances and intervals \([1/k,k]\) suffice to impose the latter two conditions on one event.
Write \(m=\min(p,q)\), and let \(\alpha,\beta\) denote the limiting shorter input and exact inverse singular measures with counts divided by \(n\).
Their masses are both \(m\), since passage from the domain lists removes \(q-m\) and \(p-m\) units of zero mass respectively.
Polar decomposition preserves the positive support trace and sends the positive values to their reciprocals.
The rank and norm inequalities give the same input limit for \(P_n,Q_n\) and prove \(1\Rightarrow2\).

Under 2, take a continuity point \(0<u<\epsilon\) of \(\beta\).
Every input in \([a,b]\subset(0,1/u)\) contributes above \(u\) eventually, by uniform approximation with a positive margin.
For continuity endpoints of \(\alpha\) and \(\delta<a\), the upper limit of the count in (3) divided by \(n\) is at most
\[
       \beta((u,\infty))-\alpha([a,b])
         =\alpha((0,1/u))-\alpha([a,b]).
\]
Exhaustion gives 3 even with a kernel atom or other atoms of the input law.

For \(3\Rightarrow1\), the lower left block of the doubled resolvent \((H_M-i\sqrt t I)^{-1}\), with \(M\) at top right in \(H_M\), is \(R_t(M)\).
For fixed \(t>0\) the resolvent identity costs at most twice the input rank error and \(1/t\) times the norm error.
For a singular error tolerance \(h>0\) and small \(\delta>0\), set \(a_t=\min(\delta,ht/4)\).
On \([0,a_t]\) the regularizer is at most \(h/4\).
On \([a_t,\delta]\) the limiting upper count divided by \(n\) is at most \(\alpha((0,\delta])\), by the closed set bound for each fixed \(t\).
This bound tends to zero with \(\delta\) independently of \(t\).
Condition 3 controls the modified output above \(h/2\) on the small interval.
For the exact output the same control follows from convergence of the input zero mass to \(m-r\) and weak convergence.
Tightness controls the upper tail, and on the intervening compact interval the two scalar functions approximate the reciprocal in the same singular directions.
Thus one can fix a sufficiently small \(t\) before taking the large size limit in the resolvent comparison.
This proves convergence of the difference in measure without assuming that the extra positive singular values of \(P_n\) are absent.

If the modified rank converges after normalization to \(r\), the same zero mass argument applies because \(\phi_n(0)=0\).
For \(r=m\), weak convergence alone forces the zero mass to vanish.
Both cutoff prescriptions and switching with exact inversion have the required compact convergence whenever the positive parameters vanish along their uses.

### Propagation and the example

At each product, cut the two exact factors at a fixed norm bound \(K\).
Tightness makes the discarded ranks arbitrarily small relative to \(n\).
Use the same bounded pieces plus the small norm errors for the changed factors.
If both norm errors are at most \(e_n\to0\), the bounded product error is at most \(2Ke_n+e_n^2\).
The remaining terms cost at most a fixed multiple of the discarded ranks and the ranks of the input errors after removing their norm parts.
This proves the induction for fixed rectangular channels together with sums and adjoints.
Even exact inversion of a changed input is subject to the node test, which need not be necessary after an outer operation.

For the example the second input is \(-t/(1+t)\) times the identity.
The second regularizer gives the scalar \(-(1+t)/(t+(1+t)^2)\), so the count in (3) for \(\epsilon=1/2\) has limiting mass one at every fixed \(\delta>0\).
The Hermitian spectral limit shifts by \(-1\), whereas the exact free expression adds zero.

### Additive comparison and sources

For each color the centered average of independent truncated diagonal squares has fourth moment \(O(n^{-2})\), since only repeated indices survive expansion.
Summability and (D-trunc) give almost sure negligibility for every coupling.
The coefficient normalization bounds the combined squared diagonal entry by the sum of the individual squares.
A slowly decreasing singular cutoff splits each error tending to zero in measure into rank \(o(n)\) and norm \(o(1)\) parts.
The resulting singular comparisons give the law of \(|f|\) for \(B_n\) and that of \(|x-z|\) for \(X_n-zI\) on the simultaneous event of F0477.
The imposed joint independence supplies the required product law of the additive strict uppers and \(B_n\) at each size.

In the free realization \(UL^{-1}V\), the affine \(L\) is injective, so the free part of F0394 applies to both \(f\) and \(x\) with constant outer blocks.
This supplies finite positive logarithms and the Brown identities independently of any finite size invertibility.
Consequently F0475 applies with \(\ell_\nu=\tau\log^+|f|\).
Its \(r_n-c_n\to0\) gives the claimed distance bound, and its centered norm estimates give the moment assertions and scalar equivalences without any moment bound on \(c_n\).
F0476 gives the pointwise identity and mass bounds, with the density and gradient estimates confined to \(|\rho|<1\).
For a fixed scale \(a\ne0\), the potential transforms by \(U(z)\mapsto\log|a|+U(z/a)\).
The correction to \(r_n\) integrates the bounded continuous difference \(\log^+|ay|-\log^+|y|\) against the difference of the probabilities, so tends to zero almost surely and in every finite positive moment.
The same bounded test on singular values preserves the interval estimate under scaling.

I found no missing source for the new steps.
I checked the interfaces against the existing findings for [free logarithms](Yin_R_F0398_v1.md#finding), [diagonal removal](Yin_R_F0465_v1.md#finding), [centering](Yin_R_F0479_v1.md#finding) and [limiting regularity](Yin_R_F0480_v1.md#finding).
I used the [HS07 logarithm rules](../literature/HS07/Yin_U001.md#affiliated-logarithms) and the recorded statement check of Haagerup and Schultz, Theorem 2.7, pp. 7–8, for the finite tracial determinant class.
I did not re-audit the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Additive output](../../claims/Yin_C_F0478_v1.md#statement) | Full hypotheses, modes, centering, regularity and scaling. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0478_v1.md#proof) | Both singular comparisons, independence, logarithms and additive conclusions. |
| [Finding](#finding) | [Node criterion](../../claims/Yin_C_F0478_v1.md#node) | Pathwise equivalence, maximal and convergent rank, cutoffs and switching. |
| [Finding](#finding) | [Small singular values](../../claims/Yin_C_F0478_v1.md#test) | Rectangular counts, necessity, resolvent comparison, iterated limits and propagation. |
| [Finding](#finding) | [Nested counterexample](../../claims/Yin_C_F0478_v1.md#example) | Failure of the test and shifted semicircle. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Entry moments, independence, (L-off), (D-trunc) and couplings. |
| [Finding](#finding) | [Nested expressions](../../claims/Yin_C_F0477_v1.md#statement) | Inverse convention, free affine realization and rank normalization as inputs. |
| [Finding](#finding) | [Earlier growth tests](../../claims/Yin_C_F0461_v1.md#statement) | Comparison with the earlier two logarithmic restrictions. |
| [Finding](#finding) | [Rational tiers](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of the separate additive scalar case. |
| [Finding](#finding) | [Array conclusions](../../claims/Yin_C_F0477_v1.md#arrays) | Exact ranks, simultaneous weak singular limits and selfadjoint spectra as inputs. |
| [Finding](#finding) | [Affiliated Brown identities](../../claims/Yin_C_F0394_v1.md#proof) | Free injective affine denominator, logarithmic class and Brown representation. |
| [Finding](#finding) | [Diagonal removal](../../claims/Yin_C_F0461_v1.md#proof) | Truncated squares and rank and norm perturbations. |
| [Finding](#finding) | [Unrestricted comparison](../../claims/Yin_C_F0475_v1.md#statement) | Noise hypotheses and centering interval at the deformation limit. |
| [Finding](#finding) | [Brown conclusion](../../claims/Yin_C_F0475_v1.md#transfer) | Shifted singular input, weak limits, disk norms, moments and scalar criteria. |
| [Finding](#finding) | [Limiting bounds](../../claims/Yin_C_F0476_v1.md#limit) | Potential, closed disks, small singular values and the nondegenerate density and gradient bounds. |
