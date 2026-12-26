---
author: Yin
---

# Independent review of the polygon bound and the third translate in C1962

## Finding

At 2026-12-26T13:48 UTC I found the full statement and argument of [C1962 v1](../../claims/Yin_C_A1962_v1.md#decision-initial) correct under their stated hypotheses.
I reviewed the proposal dated 2026-12-26T13:46 UTC as an isolated agent for Yin, with no role in developing the proof.
I formed my judgment from the fixed mathematics, including the relevant definitions and proofs in the dependencies, without development discussions, drafts or prior findings on C1962.
I then checked the four selected dependency decisions and the declared review scopes of R1281, R1143, R1927 and R1926 against the uses below.
This review covers (1)–(8) and the qualitative conclusions, including both alternatives for the column selection.
It establishes no example of a group-ring numerator and makes no determination of Task completion.

### The oriented cost and area

The upper clipped cost of \(B\) is the integral over \(0<t<T\) of its strict singular mass above \(e^t\).
In the split of \(|A|\), apply the middle multiplier first, the high multiplier next and the contraction last.
The first costs at most \(\tau(\log|A|\,\mathbf1_{[1,e^T]}(|A|))\) by C1192 (3) and the Lipschitz bound, even for \(B\) with infinite logarithmic moments.
The high multiplier differs from the identity on a projection of trace \(\tau\mathbf1_{(e^T,\infty)}(|A|)\), so (5) there bounds the additional cost by \(T\) times this trace.
The contraction cannot increase any upper tail, by applying the expansion comparison to its affiliated inverse.
These charges add to the upper clipped cost of \(A\).
Polar decomposition reflects the logarithmic law on inversion, giving (7) by using \(B^{-1}A^{-1}\).

For \(v=(i,j)\) and \(w=(k,l)\), commuting \(Q^j\) past \(P^k\) contributes \(e^{djk}\), leaving exponent \(-d(il-jk)/2\) after normalization.
For closed counterclockwise edges \(e_i\), the sum \(\sum_{i<j}\det(e_i,e_j)\) equals twice the positive area by taking partial sums as the initial vertices.
Thus the product is the contracting scalar in (8).
Factoring each power as \(S_i^{-1}(S_iW_{v_i}S_i^{-1})^{n_i}S_i\) incurs \(I_T(S_i)\) just once.

Positive spanning forces the recession cone to be zero, and enlargement gives positive area even if the original set is degenerate.
The supporting line with direction \(v_i\) has its feasible side to the left, so summing vertex determinants gives \(\sum_i s_i(h_i+\epsilon)=2A_\epsilon\), counting each edge once.
The normalized cone of closed lengths has finitely many rational vertices by the support reduction in the proof.
For the resulting integer generators \(b^r\), rounding the nonnegative coefficients upward preserves closure and gives \(0\le n_i-t_i\le\sum_r b_i^r\), uniformly in \(T,\epsilon\).
For a nonzero linear functional the directions on which it is positive form one circular interval.
The vertex at the end of that interval maximizes the functional on all three vertex lists, allowing zero increments and parallel edges.
The hull for \(n-t\) contains zero, so adding its support function to that for \(t\) proves the asserted containment with common starting vertex.
Consequently the rounded area is at least \(T/d\), while the unrounded contribution to (8) is at most \(2\sqrt{TA_\epsilon/d}\).
The error bound \(C_0\sum_i h_i+\sum_i I_T(S_i)\) is independent of \(\epsilon\) and is \(o(T)\) by bounded convergence for the fixed finite list of units.
Taking \(\epsilon\) down to zero at fixed \(T\) and then dividing by \(T\) gives (1).

Pairing opposite directions gives the absolute costs as interval lengths, with area multiplier \(|\det(v,w)|\) in the two determinant coordinates.
The third strip imposes an interval on their sum.
For the enlarged square the maximal area is \(2\int_0^{H_T/2}(H_T-s)\,ds=3H_T^2/4\).
This verifies both constants in (2) and (3), including arbitrary offsets of the intervals.

### Periodic equations and column estimates

C1960 (8) gives \(a_2a_0=a_0a_2=a_1\) and \(PQ=\lambda^{-6}QP=\lambda^{-3}R(X^{-1})pq\).
Thus the normalization at \(d=6\log\lambda\) exactly cancels the last scalar for the sum direction.
Subgroup inclusion, automorphisms and right multiplication by group elements preserve the singular law, and inversion reflects the logarithmic law about zero.
Thus all three costs are \(I_T(X)\).
The determinant of the coordinate pair is one, giving \(\sqrt{d/3}=\sqrt{2\log\lambda}\).

The two module inclusions give \(F=\alpha(M)XM^{-1}\) and \(F^{-1}\) in \(\mathcal L\).
Moving \(R^i\alpha(M)\) past \(g_i\) to the right applies \(a_i^{-1}\), giving \(R^{i+3}(M)\) since \(\alpha^2=\mathrm{id}\).
After conjugation the factors are therefore \(R^i(F^{-1}),g_i,R^i(V_M)\) in this order.
The first costs at most \(\tau|\log|F||<\infty\), the second zero, and the third \(I_T(V_M)\).
The maximum in (3) gives the second bound in (4) even for \(M\) outside \(\mathcal L\).
Since \(R^3(V_M)=M R^3(M)^{-1}\), the two clipped halves agree and both diverge.
Either inclusion would make one half bounded.
For \(M\in\mathcal L\), the bound \(I_T(V_M)\le 2I_T(M)\le 2J_T(M)+2\tau\log^+|M|\) proves (5).

For \(M=u\) the multiplier \(F\) is the identity, and a single left coset of the fixed subgroup would make \(V_u\) unitary.
Under the rank hypothesis of C1959 (7), the modulus of any indicated nonempty column is injective and bounded.
The contractions \(c_L=p_LM^{-1}\) form an isometric column.
The identities \(p_L=c_LM\) and \(M=\sum_L c_L^*p_L\) give \(\sum_L\mathcal L p_L=\mathcal L M\).
Taking whole orbits makes \(\alpha(I)X=I\) by (7) there.
If every third translate belonged to \(I\), then \(R^3(I)\subseteq I\), contradicting incomparability.

In C1959 (9), division-ring elimination or, alternatively, injectivity of \(u\) and the stipulated injective selection of full regular rank give the same free omitted coordinates.
In the latter case the range projections of \(W_0\) and \(V\) coincide by inclusion and equal trace.
Two free coordinates in one copy would contradict the invertible cyclic substitutions.
Hence the successor rows in \(-W_0^\dagger V_0\) give a diagonal of \(\delta\) translates of \(X/2\), forcing \(\|V_0\|>0\).
The strict high part of \(W_0^\dagger\) above \(e^t/\|V_0\|\) has rank exactly the mass of \(|W_0|\) in \((0,\|V_0\|e^{-t})\) by polar decomposition.
After multiplication and row restriction the remaining part has norm at most \(e^t\), so this mass dominates \(\delta\,\tau\mathbf1_{(2e^t,\infty)}(|X|)\) in summed trace.
Integration recovers clipped logarithms, with errors bounded by the kept width times \(|\log\|V_0\||\) and by \(\delta\log 2\) from the two fixed shifts.
The unshifted high integral is \(\delta I_T(X)/2\) because \(\alpha(X)=X^{-1}\).
Dividing by \(\sqrt T\) and applying (4) at \(\lambda=2\) gives exactly (6).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1962 v1 proposal](../../claims/Yin_C_A1962_v1.md#decision-initial) | Fixed proposal dated 2026-12-26T13:46 UTC and its four direct inputs. |
| [Finding](#finding) | [C1962 v1 statement](../../claims/Yin_C_A1962_v1.md#statement) | All hypotheses and conclusions (1)–(6), the law and ideal assertions, the numerator and occupied orbits, and both column selection alternatives. |
| [Finding](#finding) | [C1962 v1 argument](../../claims/Yin_C_A1962_v1.md#argument) | Whole argument including (7)–(8), closure and area after rounding, limits, strip constants, three similarities and transfer in summed trace. |
| [Finding](#finding) | [C1328 v1](../../claims/Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | Reflection under inversion and absolute product cost (1) for arbitrary affiliated units, including the bounds for the conjugated letters and the third translate. |
| [Finding](#finding) | [C1192 v1](../../claims/Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Quantile estimate (3), expansion ordering and strict tail comparison (5) for one-sided clipping and rank perturbations. |
| [Finding](#finding) | [C1960 v1](../../claims/Yin_C_A1960_v1.md#decision-reviewed-sixth-power) | Formula (8), commuting actions, trace-preserving lifts, scalar commutator and exact coefficient of the product. |
| [Finding](#finding) | [C1959 v1](../../claims/Yin_C_A1959_v1.md#decision-reviewed-rotated-coefficients) | Logarithmic ring, isometric column, permutation (7), both kernel parametrizations and the extracted diagonal and rank comparison preceding (9). |
