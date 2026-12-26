---
author: Yin
---

# Input loss for rectangular relative inverses and the coset limit

## Finding

At 2026-12-26T15:28 UTC I independently reviewed for Yin the entire statement and argument of [C1970 v1, initial decision of 2026-12-26T15:26 UTC](../../claims/Yin_C_A1970_v1.md#decision-initial).
I was an isolated agent with no role in developing the proof.
I formed my findings from the fixed mathematics, the [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the pertinent arguments of the direct inputs, without drafts, development discussion, author defenses or prior verdicts on C1970.
I then checked the selected decisions and review scopes of the dependencies.

**The argument establishes (1)–(4) and the stated consequences.**
The identification with loss on actual subgroup inputs uses the fixed free product and the finitely generated torsion-free group of C1953.
The algebraic comparison itself allows torsion.
These results leave the universal deletion question of A0003 open.

### The two directions of (1)

The matrix involution is proper, and \(D_J\) is closed under adjoints by induction on rational expressions.
Thus \(C^*C\) has the same kernel as \(C\).
For an injective rational matrix every initial set of columns has zero kernel, so every leading Gram block is an affiliated unit by properness and finiteness.
Its scalar Schur pivot is a unit with inverse in \(D_J\), so induction gives the rational Gram inverse even for unbounded entries.
The relative inverses in \(R_J\) identify matrix ranks with both support ranks by factorization both ways.
In particular adjoints preserve any indicated Sylvester rank, and the row of two orthogonal projections identifies the rank of their sum with that of their block sum.

Write \(\rho\) for such a rank and use it to define \(\kappa_J\) in (1).
For \(W=I_m-AZ\), the identity \(x=AZx\) on the kernel gives \(P_W\le p\).
The kernel projection of \(Wp\) is \(I_m-p+P_W\).
Since \(WA=WpA\) and \(Wp=WA A^\dagger\), the successive bounds for any feasible factorization are
\[
 \rho(A)-\kappa_J(p)\le \rho(A)-\rho(P_W)=\rho(WA)
 \le \rho(A^\dagger-Z)\le \rho(C).
\]
Here the middle inequality uses \(WA=A(A^\dagger-Z)A\).

Conversely let \(K=P_C\le p\), \(S=AA^*\) and \(B=S^3\).
The stacked column of \(B,C\) is injective because their kernels lie in the orthogonal summands \(I_m-p,p\).
Hence \(v=(B^2+C^*C)^{-1}B\) is rational.
The map \(D=I_m-vB=(B^2+C^*C)^{-1}C^*C\) has kernel projection \(K\) and fixes \(\ker B\) pointwise.
If \(BDx=0\), then \(D(x-Dx)=0\), so \(\ker(BD)\) is exactly the orthogonal sum of \(\ker B\) and \(\ker C\).
For \(C_0=S-S^3vS\) one has
\[
 C_0S^2=BD,\qquad C_0S^2(S^\dagger)^2=C_0,\qquad
 A^*(S^\dagger)^2C_0=A^\dagger-A^*SvS .
\]
Thus \(\rho(C_0)=\rho(A)-\rho(K)\), and on \(p\) its kernel is the image of \(K\) under \(S^2\), which is invertible there.
This proves the reverse bound for each test, including \(K=0\) and \(A=0\).
Equality of the optima forces equality through the successive bounds for an optimal factorization, and any optimal residual or approximation yields a maximizing \(P_W\).
Conversely a maximizing \(K\) gives an optimal factorization.
Applying the same argument to \(A^*\) transports the result to \(q\) via the adjoint bijection on approximants.
For the group trace, attained zero error forces \(A^\dagger=Z\), and rationality permits \(C=0\).

### Full loss and the graph

Radical entries make \(I_m-AZ\) invertible since each diagonal pivot is one minus a radical element and the Schur correction remains in the ideal.
If \(A_{ij}\) lies outside a maximal left ideal, adjoining it to that ideal gives \(1-zA_{ij}\) in the ideal for some \(z\).
This nonunit remains a nonunit in \(U_J\) by division closure and has nonzero kernel by finiteness.
For a nonzero kernel column \(x\), \(zA_{ij}x=x\) ensures \(Ae_jx\ne0\) and \(W Ae_jx=0\) with \(Z=e_jze_i^*\).
Faithfulness gives strict rank improvement.
Only the elementary unit test of C788 enters this argument.

For (2), a feasible factorization gives the graph of \(Z\) on \(\ker C\) as a rational kernel of rank \(m-\rho(C)\).
Conversely a rational kernel of \([A_1,B_1]\) inside the graph contains no nonzero vertical column, so \(B_1\) has a rational left inverse \(L\) by Gram elimination.
Substituting \(y=-LA_1x\) leaves exactly \((I-B_1L)A_1x=0\).
The selector and graph column are inverse on the two modules and belong to \(R_J\), so the two kernel projections have equal rank even for the abstract ranks.
With these \(Z,C\), agreement on \(\ker C\) gives \(Y-Z=(Y-Z)C^\dagger C\).
This proves (2) and the asserted graph formula by subtraction from \(m\).

### Dimensions over cosets

Direct sums of tests give superadditivity, with dimensions bounded by the total input width.
Taking blocks of a fixed size and imposing zero on the remaining inputs proves convergence to the supremum per copy, hence scaling under any finite amplification.
An invertible rational matrix \(V\) carries \(\ker C\) onto \(\ker(CV^{-1})\) with equal dimension, and the inverse change recovers every test.
This gives independence of representatives over \(H\).
Subgroup inclusion preserves kernels and trace by the identical copies of the subgroup representation on right cosets.
Diagonal conjugation over \(G\) therefore gives the upper bound \(\bar\kappa_H(P_F)\le |F|\bar\kappa_G(p)\).

For the lower bound fix \(k\) and a test of dimension \(h\) over \(G\).
Only finitely many group letters occur in the rational expressions, and subgroup inclusion reflects invertibility by preservation of both supports.
Thus the block sums, triangular products and scalar Schur complements of C131 v2 yield C1969 (7) for a countable group.
The map \(x\mapsto(x,T^{-1}\beta x)\) on the original kernel gives an affiliated inverse to the selector on the solution module.
Thus the system has nullity \(h\) and input width \(h+r\) if its rank is \(r\).
Its restricted closed range lies in the global closed range and is supported on \(SF\).
The compression of the global range projection to those cosets dominates the restricted range projection and has \(H\)-trace \(|SF|r\) by right translation of the identity vector.
Subtracting from \(|F|(h+r)\) gives \(|F|h-|SF\setminus F|r\) as a lower bound for the restricted nullity.
This part of C1968 requires no commensuration.

Keeping all outputs makes zero extension of Hilbert solutions exact, so the restricted auxiliary block is injective by injectivity of \(T\).
The same elimination as for the graph preserves the full restricted nullity over \(U_H\).
The resulting kernel projection is the left support of the selector times the restricted kernel projection.
Its Hilbert range is the closure of the coordinate image, so it retains the closed global range condition after zero extension.
Normality identifies this condition on \(F\) with \(P_F^{\oplus k}\) up to permutation.
Hence the normalized lower bound is \(h/k-|SF\setminus F|r/(k|F|)\).
For each fixed test the error tends to zero along every left Følner sequence, including in finite quotients.
Taking the supremum only after the lower limit proves (3).

The rational changes of coordinates in the statement identify the sizes over \(H\) with those for repeated copies of \(p\).
Under entrywise commutation, left translation carries the reducing identity coset to each \(gH\) with identical restriction of \(p\), so the argument also gives (4) without normality.
Subtracting the common limit from the preserved rank of \(A\) gives the limiting loss.
For a nonzero kernel in a direct sum, either the second block has nonzero kernel or its elimination gives one in the first summand.
Induction and padding by identity equations give the equivalence of zero size for one copy and zero limiting size.
This proves the full-loss and radical assertions without inferring general one-copy equality or attainment from a limit.

### Sources and limits

The six selected dependency decisions cover the uses above.
C131 v2 selects a self-review, and the other five select independent findings.
I checked the required matrix arguments directly and used the reviewed characterization in C1953 (2) for the actual input interpretation, with \(Y=A^\dagger\) over \(R_J\) and \(m\) input coordinates.
C1954 (5) gives the comparison for \(A=bI_k\) with equal central supports and supplies no premise for the rectangular argument.
I found no missing source at these interfaces and did not re-audit the underlying literature.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1970_v1.md#statement) | All quantifiers, (1)–(4), attainment, ranks, actual inputs, the graph and both subgroup hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1970_v1.md#argument) | Whole proof including (5)–(6), the radical test, elimination, both coset estimates, limits and one-copy consequences. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Relative inverses, supports, graph modules, subgroup preservation of kernels and trace. |
| [Finding](#finding) | [C131 v2](../../claims/Yin_C_A0131_v2.md#decision-division-closure-criterion) | Scalar Schur pivots for rational Gram inverses and finite pencil realizations. |
| [Finding](#finding) | [C1953 v1](../../claims/Yin_C_A1953_v1.md#decision-reviewed-input-closures) | Actual input closures in (2), substitution in (7) and radical pivots. |
| [Finding](#finding) | [C788 v1](../../claims/Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) | Radical unit test via maximal left ideals and finiteness. |
| [Finding](#finding) | [C1969 v1](../../claims/Yin_C_A1969_v1.md#decision-reviewed-kernel-transfer) | Elimination, finite direct sums, system (7), zero extension and the closure of the selected image. |
| [Finding](#finding) | [C1968 v1](../../claims/Yin_C_A1968_v1.md#decision-reviewed-central-coamenable) | Trace comparison with all output cosets retained, independent of the finite orbit application. |
| [Finding](#finding) | [C1954 v1](../../claims/Yin_C_A1954_v1.md#optimal-loss-on-a-central-summand) | Comparison only with the central case of the three infima in (5). |
