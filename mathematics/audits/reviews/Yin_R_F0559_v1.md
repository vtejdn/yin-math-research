---
author: Yin
---

# Agreement of many columns and measurability of the exceptional area

## Finding

At 2026-12-26T05:27 UTC an isolated agent outside proof development independently reviewed the full [F0556 v1 candidate](../../claims/Yin_C_F0556_v1.md#decision-columns-candidate) of 2026-12-26T05:24.
The initial inputs were the fixed candidate, the mathematical inputs bound below and the applicable rules.
The reviewer received no development discussion, author defense or prior review finding.
The checks cover the entire deduction and the interfaces of the cited estimates, without a new proof audit of their underlying chains or a completion review of either Task.

**Verdict.** The simultaneous fixed-point implication, including zero error and the change of gauge, passes.
The area assertion fails if “pointwise measurable data” requires only measurability for each fixed point, even when every sample path is measurable.
It holds for jointly measurable data with the stated pointwise independence and common bounds.
The full claim under the weaker reading cannot be accepted.

### Frozen data and the common change of basis

The split at \(K\) uses only the independent matrix \(C\).
On the rank test, the images of \(C_1\) and \(C_1^{\mathsf T}\) absorb both discarded terms, so \(U_0 F,V_0 G\) take values in \(W_0\) of dimension at most \(3\rho n\).
For fixed \(I,Q,B\), the additional image for \(P_2\) uses only \((V_0)_{I,B}\), hence only edges meeting \(I\) besides the independent data.
The first block in (5) vanishes, and the second is \(P_2(V_0)_{I,B^c}(PF-G)_{B^c}\).
Its Hilbert–Schmidt norm has the claimed bound because \(\|V_0\|\le n^2+K\).
Enumerating \(B\) avoids any conditioning on the witness.

The choice of cells in F0554 permits sizes at most \(n/100\) before choosing \(\beta,h,\rho\).
Thus \(|J|\le(1/100+\rho+\theta)n\), and every eligible Gram matrix is positive with inverse square root of norm at most \(M_n\) by (1).
For each column \(y\) of \(Z\), extend its unit restriction \(y_{J^c}\) by zero.
Leakage bounds its image under \(X\) off \(J_1\) by \(C_\theta\), and \(C_0\) contributes at most \(K\).
Projecting the equation on \(J^c\) therefore bounds the distance in F0547 (8) by \(C_\theta+K\).
For each fixed \(J,J_1\) the removed space uses only data allowed at \(Q\), with total dimension plus \(|J|\) bounded by \(2|J|+(4\rho+\theta)n<n/10\).
The rectangle is fresh in this test, regardless of the larger exposure used separately for (4).
All additional choices of sets cost a fixed exponential factor allowed by the respective tests.

With \(k=\lfloor\theta n/(2h)\rfloor\), at most \(h(k-1)<m\) rows of \(J\setminus Q\) can violate the coordinate bounds in any column for large \(n\).
Some added row \(l\) thus satisfies \(\|Z_l\|\le\sqrt h\,C'/\sqrt n\).
For each \(i\in J^c\), minimality followed by \(\log u\le u-1\) on the eigenvalues gives
\[
  1\le\det(I_h-Z_i^*Z_i+Z_l^*Z_l)
    \le\exp(\|Z_l\|^2-\|Z_i\|^2).
\]
This bounds every retained row and gives a single admissible \(E=J^c\) with identity Gram matrix for F0552.

### Thresholds and gauge

In F0552 take \(\kappa=1/2\), \(p=n\), \(D=1\), \(2|I|\) output rows, \(I'=I\cup Q\), \(H=C_0\) and \(W=W_0\).
The drift residual vanishes, and the polynomial residual is at most \((n^2+K)M_n t\).
At \(r=n^3(n^2+K)M_n t>0\) the bound on the count at or above \(r\) controls the strict count.
For \(t=0\) the simultaneous bound at every positive \(r\) controls ordinary rank by taking \(r\) down to zero at fixed size.
Restoring the blocks adds at most \(3\rho n+4\rho n\) in rank, leaving excess at most
\[
       (11\rho+1/h+\beta/10)n <\beta n .
\]
The choices of \(h,\rho\) precede \(K\), while the fixed row bound may depend on \(K\).
The scale multiplier has logarithm \(o(n)\), so \(r\le e^{-an/2}\) eventually.
F0554 applies once to \(C_0\) for all witnesses and supplies both outputs with tolerance \(\delta/2\).
Restoring \(C_1\) adds at most \(2\rho n\) to the defect count at the same enlarged threshold.
The scalar interval is unchanged.

Under the stated pullback, \(UF=D_n^{-1}U'F'\), \(VG=D_nV'G'\) and \(G-PF=D_n(G'-P'F')\).
The output space costs at most twice its original dimension, covered by the stated reduction of \(\rho\).
The restricted singular values are unchanged and \(V'-U'=D_n^{-1}(VZ_n-Z_nU)D_n^{-1}\), giving the asserted gauge without another choice from the laws.

### Pointwise measurability and closure

Take the unit square \(S\) and let \(\Omega_0\) consist of all countable subsets \(A\) of \(S\).
Declare a set null if it is contained in \(\{A:D\not\subseteq A\}\) for some countable \(D\subset S\).
These sets form a proper \(\sigma\)-ideal by taking countable unions of the \(D\)'s and observing that \(A=D\) contains \(D\).
On the \(\sigma\)-algebra of null sets and their complements give these classes probability zero and one respectively.
For each fixed \(s\), almost surely \(s\in A\), while every \(A\) has area zero.

On a product space add a zero-diagonal Hermitian \(X\) with independent strict uppers taking \(\pm i/\sqrt n\) equiprobably.
This satisfies (L-off), \(X^{\mathsf T}=-X\) and \(\|X\|\le\sqrt{n-1}\).
Use the auxiliary family
\[
                C_s=\mathbf 1_{\{s\notin A\}}(I_n-X).
\]
Each coordinate is zero almost surely.
The \(\sigma\)-algebra generated by all these coordinates is trivial modulo null sets, hence independent of \(X\) even as a family.
Each sample path in \(s\) is measurable.
For any proposed \(h,\rho\), take \(K^2>2/\rho\) with \(K>0\).
The rank test holds everywhere since \(\|I_n-X\|_{\rm HS}^2=2n-1\).
Take \(M_n=1\), \(P=I_n\), \(t=0\), \(B=Q=\varnothing\) and \(F=G\) a deterministic Vandermonde matrix on \(n\) distinct nodes with \(h\) columns.
For large \(n\) every allowed restriction has full column rank, so one common rescaling gives the singular value bound in (1).
Use \(W=\operatorname{ran}F\), admissible since \(h\le\rho n\) eventually.
For every sample and every \(s\notin A\) one has \(U=I_n\), \(V=-I_n\), both range conditions and (2), yet \(VZ_n-Z_nU=-2Z_n\) has rank \(n\).
Failure has full area on one sheet for all large sizes.

For closure require joint measurability in the sample and planar point, or otherwise ensure the failure event is product measurable for integration.
I checked Coste's October 2002 text, Theorem 2.6 on printed p. 28, including its reduction to projection and complements, taking the projection theorem as established.
At each size, real and imaginary parts, orthogonal projections for subspaces, finite set choices and singular value tests using unitary diagonalization of Gram matrices give first-order real formulas, including the witness and scalar quantifiers.
The theorem gives a Borel test on the finite data.
Joint measurability then permits integration of the uniform exponential bound on failure intersected with the norm and rank tests.
The expected sum of the exceptional areas over sizes and finitely many sheets is finite.
Also \(\mathbb P(\|X\|>n^2)\le(n-1)/n^4\), so the common norm test holds eventually almost surely for every coupling.
This verifies the stronger hypothesis's sufficiency and identifies where the weaker one fails.
Any revised statement requires review at its own fixed version.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0556_v1.md#statement) | All quantifiers, both bounds, gauge and exceptional area, with the pointwise counterexample above. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0556_v1.md#argument) | Constant order, drift split, exposure, projections and residual. |
| [Finding](#finding) | [Cap](../../claims/Yin_C_F0556_v1.md#cap) | Common erasure, rectangle, order statistic and Gram exchange. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_F0556_v1.md#rank) | Thresholds including zero, rank restoration, phases, gauge and integration. |
| [Finding](#finding) | [Model](../../tasks/Yin_T_F0013_v2.md#input-model) | Off-diagonal normalization, independence and Lindeberg condition. |
| [Finding](#finding) | [Planar question](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope and arbitrary coupling only. |
| [Finding](#finding) | [Phase fitting](../../claims/Yin_C_F0554_v1.md#statement) | Both outputs at reduced tolerances, fixed gauge and simultaneous thresholds. |
| [Finding](#finding) | [Cells](../../claims/Yin_C_F0554_v1.md#argument) | Main and auxiliary sizes before the rank allowance. |
| [Finding](#finding) | [Frozen estimate](../../claims/Yin_C_F0552_v1.md#statement) | Admissible list, covariance, residual, parameter cost and simultaneous scale. |
| [Finding](#finding) | [Leakage](../../claims/Yin_C_F0399_v1.md#proof) | First estimate for zero-extended adaptive columns. |
| [Finding](#finding) | [Rectangle](../../claims/Yin_C_F0547_v1.md#exterior) | Test (8), allowed exposure, dimensions and order statistic. |
| [Finding](#finding) | [Exchange](../../claims/Yin_C_F0547_v1.md#frame) | Direction of determinant comparison and row bound. |
| [Finding](#finding) | [Coste](../literature/Cos00/readme.md#ordered-real-field) | October 2002, Theorem 2.6, finite-data Borel test and its measurability limit. |
