---
author: Yin
---
# The logarithmic trace norm bound on torsion-free groups

## Finding

At 2026-12-30T13:31 UTC an isolated agent for Yin, uninvolved in developing the proof, independently reviewed the full statement and argument of C2549 v1.
The reviewer received the fixed mathematical text, the original [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the specified mathematical inputs without prior verdicts or development discussion.
Both (1) and (2) hold as stated, including uniformity in the group and the rectangular dimensions.
They control coefficient complexity from the unnormalized trace norm and leave the omitted-zero determinant questions open.

### Ordered groups

Testing against a group unitary bounds each coefficient by \(M\), so \(M\ge1\).
The polynomial majorant exists by approximation with error \(\|B\|_2/2\) followed by a shift of that size.
For \(Q=I+J\), retaining half the identity coefficient and all strictly negative terms gives \(J+J^*=P\), and the norm-convergent inverse series stays in the nonpositive semigroup.
The estimate \(QPQ^*\le2P+4JJ^*\le4(QQ^*-I)\) gives the left defect in (4).
For the polynomial in \(B^*B\) the corresponding estimate is \(Q^*PQ\le4(Q^*Q-I)\), giving the right defect with the same support orientation.
Polar decomposition bounds \(|\langle u,Bv\rangle|^2\) by \(\langle u,|B^*|u\rangle\langle v,|B|v\rangle\).
Thus (4) and two-dimensional Cauchy–Schwarz give contractivity of \(UTV+B/4\).

Expanding the error as \((U-I)TV+T(V-I)\) gives the claimed \(4\|B\|_2\) bound.
Bi-invariance keeps every translated old coefficient at or below its old index, also after taking norm limits.
Only the preceding mass \(W\) enters the pairing error, at most \(4\sqrt{WA}/D\le A/(8D)\), including zero error at the first singleton.
Since \(A\ge D\), trace duality allows at most \(8M\) full blocks.
After \(j\) blocks the cumulative mass is at most \(M^2(1025^j-1)/1024\) by the last coefficient bound.
The unfinished tail costs at most a factor \(1025\), proving (3).

### Extraction and constants

Interpolation of moments one and four and the coefficient bound \(M^2r_g\) for \(f^*f\) give energy at least \(2N^3/k\).
Discarding small multiplicities leaves at least \(N^2/k\) edges.
The neighborhood estimate yields \(|T|\ge N/(\sqrt2 k)\) and \(b(T)\le |T|^2/50\), so at most a tenth of \(T\) is removed.
For each fixed endpoint pair in \(D^2\) there are at least \(3|T|N^2/(5\cdot10^4 k^4)\) walks, allowing repetitions.
The alternating labels recover the walk once their product selects the representative pair.
Dividing \((kN)^4\) by the stated lower bound and using \(2\cdot10^5\le2^{18}\) proves (5).

The identity \(ab^{-1}=cd^{-1}\iff a^{-1}c=b^{-1}d\) justifies changing the side of the differences.
Discarding \(I(g)<n/(2L)\) loses at most \(n^3/(2L)\) in squared mass, giving (6) by averaging.
The product of the displayed entries determines the chosen representation, after which each \(x_i\) is recoverable in order.
Hence \(|P^m|(n/(2L))^m\le n^2(Ln)^{m-1}\), including \(m=1\).
The disjoint translate bound is \(32L^9n/(n/(2L))=64L^{10}\), and symmetrizing the centers inside \(P^4\subseteq A^3\) gives (7).

I accept [Gupta, arXiv:2612.19666v2, Corollary 1.2 (1)](../../literature/pdf/Gup26.pdf#page=2) for this step.
I checked the conventions and statement on pp. 1–3 and the [global deduction](../../literature/pdf/Gup26.pdf#page=33).
Here \(K=129L^{10}\) is already an integer at least two, and (7) supplies the required symmetric centers containing the identity.
The bound is \(2^{u^{23\,120\,000}}\) left cosets, with \(u=\max(2^{32},\lceil\log_2 K\rceil)\).
Torsion-freeness kills the finite normal subgroup, and right multiplication by \(b\) replaces the resulting subgroup by its conjugate.
Thus some left coset contains at least a fraction \(1/(4kL\,2^{u^r})\) of \(S\).

The last nontrivial iterated commutator with \(x\) would have \(n\)-th power trivial if \(x^n\) were central.
Thus the central quotient is torsion-free, and centrality makes the order on ties invariant on both sides.
The subgroup polar test retains exactly the coset coefficients and has the same norm in the ambient representation by right coset decomposition.
This proves (8) using (3).
With \(t=\log M\ge0\), one has \(\lceil\log_2 K\rceil\le347+866t\) and \((1+t)^re^{-t}\le r^r\).
The other logarithmic terms total at most \(20\log 2+11\log 3+68t+(8M+1)\log1025<300M\).
These bounds give the stated \(C\).

### Consequences and source coverage

For \(a\) active rows the signed test has squared operator norm at most \(a\) even if all rows use the same column.
It pairs to at least \(a\) by integrality.
Polar decomposition gives \(\mathrm t|Y^*|=\mathrm t|Y|\) for the respective diagonal sums, so at most \(M^4\) positions survive the row and column tests.
Each has trace norm at most \(M\), hence at most \(\exp(CM)\) terms of modulus at most \(M\), proving (2).
For the interval example, integrating the majorant on either side of \(\pi/N\) gives \(M\le1+\log N\), including \(N=1\).
The cyclic examples have trace norm two for arbitrarily large support, ruling out uniformity over all discrete groups.

The [C2510 v1 extraction](../../claims/Yin_C_A2510_v1.md#factoring-newly-occurring-elements) applies qualitatively by the recorded statements of [Tao, Theorem 5.2](../literature/Tao08c/readme.md#yin) and [Breuillard, Green and Tao, Corollary 1.7](../literature/BGT12/readme.md#yin).
For \(S^{-1},S\) the collision parameter is \(M^6\), and the positive lower fractions for both subsets absorb the change to their geometric mean in the product bound.
Inversion converts the right cosets covering the first subset to left cosets meeting \(S\).
The references to [Gardam](../literature/Gar23/readme.md#yin) for the order and to [Bloom and Green, pp. 5–7](../../literature/pdf/BG26.pdf#page=5) for the test method match the uses here.
The ordered test and explicit counting losses are proved locally.
I found no missing mathematical input in this scope.
I did not audit the complete external proofs, the separate Gupta source record or the discovery history.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2549_v1.md#statement) | All scalar and rectangular hypotheses, uniform bounds, constants and sharpness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2549_v1.md#argument) | Entire proof, source applications, qualitative alternative and torsion example. |
