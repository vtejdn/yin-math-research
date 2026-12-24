---
author: Yin
---

# Individual and uniform spectral tests with two integral columns

## Finding

At 2026-12-24T19:59 UTC I found the full argument of [C1760 v1](../../claims/Yin_C_A1760_v1.md#decision-initial) valid given the stated two-column theorem of C1759 v1.
The [initial decision of C1759](../../claims/Yin_C_A1759_v1.md#decision-initial) leaves that input open.
Acceptance of C1760 requires separate resolution of this dependency with the same formulas and column construction.
I found no further gap or required correction.

I reviewed the proposal of 2026-12-24T19:57 UTC for Yin in a separate agent context with no role in its development.
I read the submission, then its mathematical inputs at the cited scopes, without development dialogue, defenses or prior findings on the submission.
I checked the interfaces of the established inputs and the scope of their selected evidence.
For C1759 I used the submitted statement and checked the column comparison directly.
This finding covers the deductions in C1760 and supplies no independent verdict on the proof of C1759 or on Task completion.

### Individual tests

Since \(\nu(T)+r(T)=l>0\), the nullity formula excludes \(q=4\nu(A)>2\) for injective \(K\), even for \(T=0\).
Integral nullity therefore forces \(q=0\), and the gap of \(G_1\) works for every positive weight by order.
It gives every individual integrability bound since each spectral measure is finite.

At a rank failure C1603 supplies arbitrarily small positive summed nullity \(\delta\) in the appropriate test class.
For \((x,y)\subset(1/4,1/2)\) and \(\delta<y-x\), taking \(\lfloor x/\delta\rfloor+1\) copies places the sum strictly inside.
At multiplier two, C560 preserves that sum and gives a Gram factorization by stacking the two factors in (4).
Identity padding preserves both augmentation and nullity.
The extra direct factor is finitely presented and torsion-free, as is the output group in the first row.
C413 permits the indicated embeddings, and right cosets preserve the regular laws with their original trace normalization.

For \(1<q<2\) both chosen weights are injective and so are the resulting tests.
The cyclic distribution is \(2\arcsin(\sqrt t/2)/\pi\) for \(0<t<4\).
In C1759 (3) the limiting coefficient of \(\sqrt t\) is \(\mathrm t_P(D^{-1/2})/\pi>0\) since \(D\) is bounded above and below in a corner of trace \(q-1\).
This also forces divergence of the inverse half moment.
With central order one, C1396 gives the required integral Gram weight in each row, after restricting a witness to its finitely generated support when necessary.
C1759 (2) translates \(v\) by \(\log L\), preserving the lower bound up to a constant.
The moment integral dominates a positive multiple of \(\int^\infty v^{p-2+\gamma}\,dv\), which diverges for a permitted \(\gamma>1-p\).
At order one every permitted \(\gamma\) works, so C1759 (4) applies to the truncated logarithms and gives exactly the prescribed multiplier \(q-1\).

### Uniform tests

For integral coefficients the bound on their absolute sum bounds the number of signed occurrences.
After fixing their pattern, passage to the marked limit preserves torsion-freeness and continuity of rank preserves injectivity.
Moments on a common compact interval determine weak convergence, excluding any fixed mass on intervals shrinking to zero.
This argument needs no presentation or Gram factorization of the limit.
For a common norm bound \(M\ge1\), the summed singular mass of \(B/M\) through one common positive cutoff is therefore at most \(1/2\).
C1699 (2) applies with \(N=4m\), one last column and margin \(1/2\).
The lower comparison factor for \(F_1F_1^*\) against \(E_1E_1^*\) is \(N^2(4-2\sqrt3)^2\).
Taking the minimum over the finitely many sizes gives a common gap, and the total mass after division by \(l\) is \(4m\).

Conversely the individual implications apply at each fixed complexity, using finiteness of the positive logarithm for each bounded matrix.
If continuity fails, C1398 gives at least \(7/8\) in summed trace even after padding, with bounded complexity.
Four copies give at least \(7/2\) below or at \(s_i^2\) for \(B_iB_i^*\).
Removing the two column ranges costs at most two in trace when \(l=1\).
The remaining subspace meets the spectral space of \(K_i\) above \(s_i^2\) trivially by the form bound, proving \(b_{K_i}(s_i^2)\ge3/2\) by injectivity.
This excludes a common gap and uniform cyclic decay and forces moments at least \((3/2)|\log s_i^2|^p\).
Only this fixed cyclic sequence needs a uniform upper norm bound to exclude a lower bound for \(\mathcal P/l\).

### Consequences and sources

C1604 supplies the passage from finite presentations to all torsion-free groups under continuity.
The [division ring criterion used in C131](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) applies to arbitrary torsion-free groups.
In a division ring relative inversion agrees with inversion off zero and sends zero to zero, giving equality of the closures.
For finitely generated groups the witnesses of C131 (1) match the [deletion question](../../tasks/Yin_T_A0003_v3.md#contract), including unbounded \(u\).
I found no missing substantive source at the invoked scopes.
I relied on the recorded source interfaces without a fresh audit of external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1760 statement](../../claims/Yin_C_A1760_v1.md#statement) | Both rows, all individual and uniform tests, examples, exponents, prescribed ratios and conditional consequences. |
| [Finding](#finding) | [C1760 argument](../../claims/Yin_C_A1760_v1.md#argument) | Whole deduction through the fixed cyclic obstruction and closure consequences, subject to the C1759 input. |
| [Finding](#finding) | [C1759 initial proposal](../../claims/Yin_C_A1759_v1.md#decision-initial) | Submitted formulas (1)–(4) as premises and comparison of the first column with the last free unitary column. |
| [Finding](#finding) | [C1603](../../claims/Yin_C_A1603_v1.md#decision-reviewed-single-moving-power) | Formula (2) for small positive nullities in both classes. |
| [Finding](#finding) | [C560](../../claims/Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Formulas (1) and (4) at multiplier two and the group enlargement. |
| [Finding](#finding) | [C1396](../../claims/Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Formula (1) at central order one and both presentation scopes. |
| [Finding](#finding) | [C1699](../../claims/Yin_C_A1699_v1.md#decision-reviewed-free-columns) | Formula (2) for a single free column with a common margin. |
| [Finding](#finding) | [C1398](../../claims/Yin_C_A1398_v1.md#decision-reviewed-quantile) | Gram restriction and bounded families at failure of marked continuity. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Universality of the fixed group. |
| [Finding](#finding) | [C1604](../../claims/Yin_C_A1604_v1.md#decision-reviewed-two-coordinate-tests) | Implication from condition 1 to condition 2 in “All coordinates and all actions”. |
| [Finding](#finding) | [C131](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Division ring criterion, relative inverses and the finite-rank witnesses in the finitely generated setting. |
