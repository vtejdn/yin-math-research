---
author: Yin
---
# A common sequence of sections for logarithms and ranks

## Finding

At 2026-12-23T21:21 UTC I independently reviewed [C1482 v1 through its initial decision](../../claims/Yin_C_A1482_v1.md#decision-initial) for Yin.
I had no role in the proof development.
I received the fixed proposal first and checked the relevant contracts, mathematical prerequisites and source records at their invoked scopes in isolation from development discussions, defenses and prior findings on the proposal.
The whole statement and argument pass, including the singular cases and both equivalences.

### From the two endpoints to the spectral count

With the transported variables the last coefficient is \(E=s^{-n}bs^n A_2\), in that order.
Constant extension of the pair \((u_0,Du_0)\) identifies \(\ker(D+E)\) with the path kernel by a bounded map with bounded inverse.
The interpolating extension has only \(n\) residuals \(-M_n u/n\) and its input norm dominates \(\sqrt{n+1}\|u\|\).
Thus the image is closed and the ratio of norms is at most \(t/\sqrt{n(n+1)}\) on the indicated spectral subspace.
C448 (4) applies to this right invariant image.

For the converse, subtracting the first endpoint residual from the last and then subtracting \(v_n-v_0+E(u_n-u_0)\) recovers \(M_nu_0\).
The two endpoint residuals cost at most \(2e\) and the increments cost at most \((1+\|E\|)\sqrt n\,e\).
Also
\[
  \|\xi\|\le\sqrt{n+1}\big((1+\|D\|)\|u_0\|+e+2\sqrt n\,e\big).
\]
On the kernel of the projected evaluation the spectral lower bound on \(u_0\) therefore gives \(\|\xi\|\le C_1 ne/t\) with \(C_1\) independent of \(n\) for \(0<t\le1\).
At the threshold in (5) this forces \(\|\xi\|\le\|\xi\|/2\).
Polar decomposition gives the trace comparison even without closed range of that projection restricted to the path subspace.
Both comparisons count zero first and remove equal nullities, so they also cover \(M_n=0\) and \(n=1\).

### The sections and the integral

In C1474 (1) the representatives \(z^x\) give the column index \(x+d\) for displacement \(d\).
At row residues \(0,3,6\) modulo twelve the allowed displacements into \(C_n\) are respectively \(\{1,13\},\{-2\},\{-5\}\).
Their actual ranges give exactly the \(n\) steps and the two ends of (4).
Modulo three the column sets \(R_n,\ V_n\cup C_n,\ V_n+S\) are disjoint.
The identity rows isolate the selected columns as in C1478, with \(2k\) zero scalar rows discarded across the two ends.
The dominant coefficient of \(B\) bounds both \(B\) and \(B^*\) below by one, so the remaining whole row block has full row rank \(2k|V_n|\) and a gap.
The identities contribute \(2k|F_n|\), and the path contributes \(2k(n+1)-\nu(M_n)\).

The interval shear leaves triangular exterior blocks of widths eight and thirteen with invertible diagonal entries \(cI\) and \(I\).
Their sizes and entries are independent of \(n\), giving the asserted gap and extra rank \(42k\) beyond the interval identity.
Relative to the right endpoint of \(I_n\), the interval columns end at \(13\) and the translated columns start no earlier than \(40-8-8=24\).
The new sites extend at most \(12n+59<200n+100\) past that endpoint and number \(O(n)\).
This proves nesting, and the added sites change each fixed translation boundary by at most \(O(n)\) against the quadratic interval size.

For either shear, apply the high spectral tail inequality of C1311 to the shear and its inverse, then subtract the strict upper tails from the common rank.
This gives the positive counts at thresholds differing by at most the factor \(1+\|B\|\), including atoms at the threshold.
The strict choice of \(H\) keeps the rescaled threshold below the other blocks' gaps and ensures \(2C_1(1+\|B\|)t\le1\) in (5).
Consequently (2) holds for the counts, with upper mass at most \(k\).
Integrating the two bounds gives the cutoffs \(H^{-2}\) and \(1\) for \(M_n\).
The intervening integral is at most \(2k\log H\) even if the integral below \(H^{-2}\) is infinite.

### The two equivalences and sources

A fixed template has a uniformly bounded positive logarithm by its coefficient norm.
For the reverse implication in (3), C561 (2) allows arbitrary tuples in \(V_*\) with the same omitted-zero infimum.
One can enumerate their subgroup relations by listing proofs from the ambient presentation.
For any finite marking length, projection kills the marked subgroup and maps the two lists of C413 to free lists of distinct conjugates.
The HNN embedding thus applies, preserves torsion-freeness by the tree action, and recovers every marked element by (6) with its own index.
The resulting recursive two-generator marking occurs on the positive odd orbit of C413.
Right cosets preserve the regular distributions throughout.

Each substituted letter adds one row and one column, with unitary diagonal also for the inverse-letter equation.
The triangular inverse is bounded by a fixed finite sum of products of bounded entries, so the two elimination factors and their inverses have bounds uniform in the tuple.
The high-tail comparison in both directions gives an additive cost in \(L_-\) at most the enlarged dimension times the logarithm of the common distortion factor.
The pivot itself has uniformly bounded \(L_-\).
This checks the transfer back to the original template even with kernel.
In the forward direction the orbit matrices already evaluate a single two-letter template.

The finitely presented torsion-free \(U\) is itself tested by A0004 and contains every potential finitely presented counterexample by C413.
If A0004 fails, C413 therefore supplies dense actual nullities in the unit interval for one triple.
On the interior the rank formula takes \(x\) to fractional part \(1-x\), giving density up to both endpoints.

I found no missing source at the invoked scope.
I used the accepted project inputs below, including the recorded [HNN normal form](../../claims/Yin_C_A0377_v3.md#normal-form-source) and [tree action](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) underlying C413.
This review checks their applicability without re-auditing the original external proofs.
The equivalences leave the uniform bound and the rank conjecture undecided.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1482_v1.md#statement) | All site sets, uniform comparison constants, ranks, positive counts, omitted-zero integrals, equivalences and conditional density. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1482_v1.md#argument) | Whole proof from the path through the section decomposition, spectral bounds, template transfer and rank test. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Universal group, finite marking lists and formula (6), odd orbit and conditional density of actual nullities. |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Equality (2) for square integral templates on arbitrary torsion-free markings. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Closed invariant subspace estimate (4) including zero. |
| [Finding](#finding) | [C1311](../../claims/Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Product tail inequality applied to bounded invertibles in both directions. |
| [Finding](#finding) | [C1474](../../claims/Yin_C_A1474_v1.md#decision-reviewed-scaled-sections) | Whole row convention (1) for the direct product and the row Gram compression. |
| [Finding](#finding) | [C1478](../../claims/Yin_C_A1478_v1.md#decision-reviewed-prescribed-section-limits) | Identity rows and isolation of the prescribed column block. |
| [Finding](#finding) | [A0006](../../tasks/Yin_T_A0006_v2.md#contract) | Meaning of the fixed-template uniform assertion for torsion-free groups only. |
| [Finding](#finding) | [A0004](../../tasks/Yin_T_A0004_v2.md#contract) | Quantifiers for complex kernels in finitely presented torsion-free groups. |
