---
author: Yin
---
# Independent review of slow logarithmic tails and determinant degrees in solvable groups

## Finding

At 2026-12-22T05:03 UTC I found that the [argument of C1233 v1](../../claims/Yin_C_A1233_v1.md#argument) proves its [full statement](../../claims/Yin_C_A1233_v1.md#statement) at Git blob `9192e7bad2d2eda8fee88a62169dd276c109bfff`.
The fixed word works for every prescribed rate, with the marked group allowed to vary.
Under the rational evaluation hypothesis the construction realizes each computably enumerable degree while retaining a decidable word problem and effective separating quotients.
This finding makes no Task completion assessment.

I reviewed the proof for Yin in an isolated Codex context and took no part in development or repair.
I received the fixed input and scope without proposer dialogue or defenses.
I formed my initial findings from the statement, argument, mathematical inputs and cited passages before consulting the assessment tables and earlier proof reviews.

### Orders and finite quotients

The bilinear terms take values in central coordinates, and the shear on \(Z\) adds exactly the extra \(A_i C'_j\) produced by shearing \(H\).
Translation preserves every difference and commutes with the shear.
Conjugates and the two successive commutators generate the unit entries at every pair.
The quotient by \(P,Z\) is an extension of a free abelian group by \(\mathbb Z^2\), so finite subgroups lie in the abelian coordinates \(P,Z\) and have only \(2\)-power torsion.
The class-two base and abelian shift quotient give derived length at most three.

Every folded output modulus divides \(2^{D_0}\).
At a nonzero residue the valuation is constant on its lifts, while at residue zero even a nonzero lift has order divisible by two or infinite order.
Thus the bilinear terms factor through the two folded sums, and \(2^{D_0}\) iterations of the shear act trivially.
Lifting individual coordinates proves surjectivity.
After a large enough period separates the finitely many indices, increasing \(D_0\) detects nonzero entries even at infinite order.
Both shift exponents are detected by the corresponding cyclic quotients.
In each wreath factor a finite support likewise separates on a sufficiently large cycle, and a finite subgroup projects trivially to the shift.

### Cyclic fibers and the infinite row

The lists give independent \(b,z\) coordinates and an unrestricted \(w\)-exponent.
For infinite order the pair \(w,b\) realizes \(a,R\) of C1206 with conjugation \(b\mapsto zb\).
Conjugating \(T_j\) by \(w\) places the weight to the right of the shift.
The function \(\log|2(1-u)|\) is square integrable and has mean \(\log 2\).
The nonzero-mean estimate in C1206 (9) makes the correction in C1206 (6) tend to zero.
The resulting finite full logarithm gives injectivity.

For finite \(m\), the forward shift conjugates the diagonal to \(\zeta b\), including at the wrap.
The phase average eliminates the nonzero multiples of \(m\) in the shift exponent, and averaging \(\lambda,\zeta\) then enforces the two independent congruences.
When \(\zeta\) has order \(d\), the powers \(\zeta^{-i}\) run through each \(d\)-th root \(m/d\) times.
This accounts for the imprimitive characters and the divisor \(d\) in (3) after normalization by \(m\).
The determinant has at most one exceptional phase, and \(|1-r e^{\mathrm i\theta}|^2\ge\sin^2\theta\) justifies the boundary logarithm integral.
The upper bound five on singular values controls the positive parts, so the finite determinant integral controls all negative parts as well.

Exactly half the central characters are primitive, including for \(m=2\).
Their determinant is one, but the path across the cut cycle contributes an inverse entry of modulus \(2^{m-1}m\) with no shorter path to the same endpoint.
One singular value in each such block gives mass at least \(1/(2m)\).
The general summand is bounded by \(\log 4\), and for \(m\ge4\) only the single order-one character needs a bound exceeding \((3/2)\log 2\).
These checks give (2)–(4).

### Interval trace, determinant and lower bound

In C1228 (8) one fair row suffices here.
At each possible origin position the two starts and \(j\) intervening nonstarts have probability \(2^{-j-2}\).
The sum over positions already gives the full interval trace, with \(\sum_j(j+1)2^{-j-2}=1\).
The only forward path to the final site has coefficient \(d^j\), and the backward path returns with coefficient one.
At \(j=0\) both transfers are identities on the single site.
The start entry of \(P=Vc_0V^*\) is \(d^jc_0d^{-j}\), so the ordered commutator gives exactly \(b_{0j}\).

The successive residual equations of C1228 (10) use only bounded group ring entries and give the claimed Schur complement on every interval.
The pivot is invertible there, and unit triangular factors split into shears.
Each shear has logarithmic determinant zero by the inverse sign conjugation and multiplicativity.
I checked the finite-tracial adaptation in FK52-U001 for the normalized matrix trace, including its positive approximation argument for bounded factors lacking bounded inverses.
Undoing the normalization leaves precisely \(L_{m_j}\) in summed trace.
All inversions for elimination are on fixed finite intervals.
The common bound on \(M_j\) controls the positive integral by a constant times \(l(j+1)\), and \(L_{m_j}\ge0\) gives the same bound on the negative integral.
Thus both sums converge and the zero kernel on each interval gives zero kernel globally.

The graph lift has the input as its last component, so it preserves closedness and trace dimension and cannot decrease norms.
The strict enlargement of the output threshold makes projection of this graph injective even at an atom of the original closed window.
The disjoint lamp patterns in C1228 (11) give diagonal trace \(2^{-l}\) per unit.
The scalar complement contributes only its share of the global \(2\log h_0\), giving (5) after squaring.
The strict inequality \((h_0 2^{1-m}/m)^2<2^{-m}\) permits the open window in (6), whose lower mass is \(2^{-l}2^{-j-2}/(2m)\).
The register count and a common denominator can both be fixed before imposing any orders.

### Rates and computability

Integrability of the negative logarithm gives \(tF_B(t)\to0\) by restriction to the shrinking spectral interval.
At the even choices of \(k\), multiplying (6) by \(\log 2\) and dividing by the prescribed bound for \(g\) gives a ratio exceeding \((\log 2)2^{j-l-3}\).
The lower bound \(M_k\ge j^2\) forces the thresholds to infinity.
The certified upper test for \(g(2^{-M_k})\) succeeds eventually with the stated fixed precision for each \(j\), without a convergence modulus for \(g\).

For odd \(k\), an enumeration later than \(|r|\) forces the order to exceed \(|r|\).
This suffices for divisibility of nonzero \(r\) and for the truncated orders of all finite quotients.
The word test needs only these divisibility decisions.
Membership in \(E\) additionally determines whether to wait for the first enumeration time, making each term of (5) computable with a uniform geometric remainder.
The zero cases in (3) are exact congruence tests.

In the converse direction, the Lipschitz bound \(2^{r+1}\) times the binomial standard deviation at most \(K/(2\sqrt n)\) gives the claimed uniform Bernstein error.
Trace evaluation uses only the word test.
On \((0,2^{-m})\) truncation increases the base-two logarithm by at least \(m-r\), hence at least \(m/2\) when \(m\ge2r\).
The strict oracle search terminates by convergence from above.
Its chosen tolerance in (7) would force \(m_j F_B(m_j\log 2)<2^{-l-j-4}\) for a finite row with \(m_j\ge2r\), contradicting (6).
Thus \(2r\) bounds every possible enumeration time for the test.
A modulus in natural logarithmic time would bound every possible enumeration time by twice its threshold at \(h=l+j+5\), since \(\log 2>1/2\).
Computing \(\exp D\) from \(D\) and taking the logarithm of the positive determinant preserve the degree in both directions.

### Evidence and source scope

Restoring the initial selectors and omitting the appended decisions reproduced the proposal hashes in [R1157](Yin_R_A1157_v1.md#finding), [R1178](Yin_R_A1178_v1.md#finding), [R1156](Yin_R_A1156_v1.md#finding) and [R1068](Yin_R_A1068_v1.md#finding) for C1206, C1228, C1205 and C1114 respectively.
I checked the invoked arguments of C1206 and C1228 and used the unchanged source inspection in R1156 for FK52-U001 at its recorded blob.
I did not re-audit the 1952 article.
C1205 supplies the cyclic comparison only, since the finite even-order calculation here uses a separate Haar wrap phase.
For the unrestricted comparison, C1114 (1) at \(t+1\) places its closed window strictly inside the open window at \(t\), and its negative logarithmic integral diverges.
I used R1068 for that earlier result.

I checked Grabowski, arXiv 1409.3212v3, pp. 2–3, directly.
Conjecture 3 asks for the strict open-interval bound on a sequence tending to zero and specifies computation at rational inputs.
Taking \(S=B\) and \(\epsilon=2^{-m_j}\) along the prescribed subsequence gives that bound eventually.
I found no missing source input at these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1233_v1.md#statement) | All group properties, fixed word, injectivity, finite determinant, rate, effective quotients, both degrees and the modulus obstruction. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1233_v1.md#argument) | Whole proof from the coordinate groups through (2)–(7), prescribed rates and both oracle reductions. |
| [Finding](#finding) | [C1206](../../claims/Yin_C_A1206_v1.md#decision-reviewed-rotation-tail) | Infinite Heisenberg row, weight \(2(1-u)\), injectivity and full logarithm. |
| [Finding](#finding) | [C1228](../../claims/Yin_C_A1228_v1.md#decision-reviewed-prescribed-tails) | One fair row, summed interval trace, forward and backward transfers, register elimination and scalar matrix units. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity at each finite interval, including factors without bounded inverses and conversion to summed trace. |
| [Finding](#finding) | [C1205](../../claims/Yin_C_A1205_v1.md#a-cyclic-matrix-for-each-character) | Comparison with the odd-order cyclic blocks and the effect of replacing their wrap by an independent phase. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Unrestricted comparison, endpoint shift in (1) and divergent negative logarithmic integral. |
| [Finding](#finding) | [Gra15](../../literature/pdf/Gra15--arxiv-v3.pdf#page=2) | Conjecture 3, pp. 2–3, open spectral window, sequence, strict inequality and rational evaluation convention. |
