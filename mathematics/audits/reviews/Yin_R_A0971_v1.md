---
author: Yin
---

# Rank-controlled stationarity, a square array of left multiples and kernels over arbitrary extensions

## Finding

At 2026-12-20T19:31 UTC I independently checked for Yin the full [statement](../../claims/Yin_C_A1013_v1.md#statement) and [argument](../../claims/Yin_C_A1013_v1.md#argument) of [C1013 v1 registered at 2026-12-20T19:28 UTC](../../claims/Yin_C_A1013_v1.md#decision-initial).
I was an isolated Codex reviewer with no role in proof development.
I received the claim, the specified mathematical inputs, the applicable rules and the [Task contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I formed my findings from the mathematics before comparing the cited inputs with their own review records.
I saw no prior verdict on C1013, proposer discussion or defense.

The proof establishes (2), (4) with the stated cost and converse bound, and (5) and (6) in the stated generality.
This finding concerns the intermediate claim only.
The source attribution of the metric order argument is addressed below.

### Projections, rank and variation

I read the corner projections and the factors in (1) as matrices over \(E\), as obtained by differentiating the given polynomial.
In [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) the orthogonal column remainders for a matrix \(F\) give \(FB=FF^\dagger\) over the ring, even for zero remainders.
The same construction for \(F^*\) gives \(F^\dagger F\), so \((F^\dagger F)B=F^\dagger\) is over the ring.
On affiliated columns these supports give the actual image and the complement of the kernel.
Polar decomposition gives them equal summed trace.

A rank-small difference vanishes off a projection of that small trace.
Thus the [completeness argument of C977](../../claims/Yin_C_A0977_v1.md#equality-in-the-original-factor) gives a measure limit.
For [lower semicontinuity in C973](../../claims/Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set), the intersection of the limit's singular subspace for \([\delta,L]\) with an error cut of norm at most \(\delta/2\) loses at most the discarded trace and excludes the approximant's kernel.
Exhausting the support proves the lower bound, also for rectangular matrices.
With one term of a Cauchy tail fixed, its rank bound against the rest of the tail therefore persists against the limit.
Entry compression and summing entry ranks give equivalence with entrywise rank convergence at fixed sizes, and the corner equations pass to the limit.
Normality gives increasing finite joins with traces tending to the trace of any prescribed join, so rank closedness retains it.
No factor or separability hypothesis enters these steps.

For \(z\in Z\), invariance of the image and kernel under \(y\) and \(y^*\) for every \(y\in E\) makes the corresponding projections central in \(E\).
Since \(z\) commutes with \(z^*\), the initial and final supports agree, and inversion on that common support commutes with the compressed ring.
This proves centrality of the relative inverse without an assumption about the ambient center.

For (7), the right support \(e\) of \(D\) satisfies \(De=D\), \(e\le P\) and \(\dim e=r\).
For an unstarred occurrence the input \(q_jR_\alpha e\) is fixed by \(q'_j\) and its image under \(H_j\) is fixed by \(p'_j\).
For a starred occurrence \(p'_j\) fixes \(p_jR_\alpha e\) and \(q'_j\) fixes its image under \(H_j^*\).
The same compression therefore preserves both kinds of terms on \(e\).
If \(n_j\) occurrences use \(j\), each side of the compression has dimension at most \(n_jr\).
The rank of \(H'_j\) is bounded by the smaller of these dimensions, giving \(mr\) in total, including unused variables.

For rational \(s\ne0\) the right multiplier in [C976](../../claims/Yin_C_A0976_v1.md#a-first-variation) has inverse \(I-P+sP\).
The constant term on \(P\) vanishes, and all terms of degree at least two still have a positive power of \(s\) after rescaling.
The limit has image \(\operatorname{im}T+\operatorname{im}(T'_X(H')P)\) because the two input summands are independent.
On this sum \(Q\) has kernel \(\operatorname{im}T\) and image containing \(\operatorname{im}D\).
Lower semicontinuity along rational \(s\to0\) gives a rank gain strictly greater than \(r/\gamma\) since \(\gamma>1\).
The cost is at most \(mr\), so the new tuple lies strictly above the old one.
All evaluations use rational scalars, which belong to \(E\) by inversion of positive integers.

Write \(f(X)=\operatorname{rk}T(X)\).
Telescoping each monomial bounds \(|f(X)-f(Y)|\) by a finite constant times \(d(X,Y)\).
For \(a<b\), transitivity gives \(d(X_a,X_b)\le\gamma m(f(X_b)-f(X_a))\).
The bounded increasing ranks give a Cauchy sequence, and continuity gives \(X_a\preceq X\) at its limit for each \(a\), including \(a=0\).
If \(X\preceq Y\), then \(f(Y)\le f(X_{n+1})+1/(n+1)\) for every \(n\), forcing \(f(Y)\le f(X)\) and \(d(X,Y)=0\).
The strict improvement just checked is impossible there.
This also covers constant rank.
In the example following (2) both kernels at zero are the second coordinate and the derivative has zero lower right entry, while at the identity the matrix is invertible.

### Central coefficients and the two kernels

Each block of \(W\) contributes one occurrence, so \(m=l^2\).
On the corner a variation of \(x_j\) has only column \(j\), with blocks \(pYpA_i\).
In \((QW'P)_{\alpha\beta}\) the factors \(Q_{\alpha i}\) and \(A_i\) absorb the two copies of \(p\), giving (8) for every \(Y\in M_b(E)\).
The complementary corner contributes zero.

Left multiplication by \(I_l\otimes Y\) carries each generating range of \(H\) into another such range.
The kernel argument in the proof extends invariance to the join, and the same assertion for \(Y^*\) gives commutation.
The matrix units force each block of \(H\) to be a repeated scalar, and commutation with diagonal copies of \(E\) puts that scalar in \(Z\).
Taking adjoints in (8) gives, for fixed \(j,\beta\) and all \(\alpha\),
\[
 \sum_i P_{j\beta}^*A_i^*Y^* Q_{i\alpha}=0 .
\]
Thus the row \([P_{j\beta}^*A_i^*]_i\) kills the range of every \((I_l\otimes Y^*)Q\), hence \(H\).
Taking the adjoint of column \(k\) of the row product gives precisely the coefficients \(h_{ik}^*\) in the proof.
By (3) the corresponding support join annihilates \(P_{j\beta}\), including the vacuous zero corner.
Joining over \(k\) gives \(cP=0\), whereas \(Q\le H=cH\) gives \(cQ=Q\).
Since \(c\) commutes with \(W\) and its adjoint, the defects on the square corner \((cp)^{\oplus l}\) have equal traces.
Faithfulness gives \(Q=0\), then \(P=0\) on the full corner.
The relative inverse now supplies both inverse identities over \(E\), and the final rank \(l\dim p\) gives the claimed cost from (2).

The image of \(z_i p\) is exactly the summand \((\operatorname{supp}z_i)p\) by the central relative inverse.
Their sum gives rank \(\dim(cp)\) for the row, preserved on multiplication by \(W\) since multiplication back by its corner inverse recovers the row.
Each resulting block \(x_j\sum_i z_i A_i\) has rank at most that of the sum, giving the factor \(l\) by concatenation.
This proves the stated necessary bound.

### All left modules and the monic tests

In [C982](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) conjunction uses separate witnesses, and the universal left module modulo the first system's rows supplies the column shear giving equality for an implied second system.
The triangular bound then gives monotonicity.
The graph calculation cancels the intermediate witness rank under projection and gives the image dimension as the domain dimension minus the kernel dimension.
These arguments require only the [initial rank inequalities in C820](../../claims/Yin_C_A0820_v1.md#right-submodules-and-the-value-of-a-system).

On every left module, multiplication by the corner inverse recovers every tuple in \(K(N)^l\) from its \(W\)-image.
Consequently this image has dimension \(l d_\sigma(K)\).
The intermediate columns \(\sum_j x_j B_h\xi_j\) belong to \(pN^b\).
Commuting each \(t_{ih}\) past the entries of \(x_j\) puts the image inside that of \((t_{ih} I_b)_{i,h}\) on \((pN^b)^k\).
The latter dimension is at most \(k\sigma(p)=k\dim p\).
These are finite formulas on all modules, with no need for the maps to be \(S\)-linear, the \(t_{ih}\) to commute mutually or \(S\) to have an adjoint.

For powers, put \(e_i=\operatorname{supp}z_i\) and \(d_i=e_i\prod_{a>i}(1-e_a)\).
The \(d_i\) are disjoint with join \(c\).
On \(d_i p\) the combination is \(z_i\) times the evaluation of
\[
 u^{i-1}+\sum_{a<i}d_i z_i^\dagger z_a u^{a-1}.
\]
This polynomial is monic over \(Z\) on the whole ring and has degree less than \(l\), including degree zero.
The inverses on the cuts combine on \(cp\).
For the kernel in (6), \(T-tp=(T-tp)p\), so its image on \(pN^b\) has dimension \(\sigma(T-tp)\).
Commutation gives the power equations on the kernel inside \(pN^b\), hence (5) with \(k=1\) bounds its dimension.
For \(l=1\) the power equation imposes no extra restriction and the inclusion suffices.
The defect is nonnegative by the product bound and vanishes if the estimate holds for every \(l\).
The conclusion concerns full rank in the extension and requires no invertibility criterion there.

### Source coverage

I compared the preceding checks with [R791](Yin_R_A0791_v1.md#finding), [R935](Yin_R_A0935_v1.md#finding), [R931](Yin_R_A0931_v1.md#finding), [R934](Yin_R_A0934_v1.md#finding), [R940](Yin_R_A0940_v1.md#finding) and [R773](Yin_R_A0773_v1.md#finding) at the cited interfaces only.
I accepted the recorded inspections of [JZ19, Propositions 3.2 and 3.4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for relative inverses, [FK86, Sections 1.2 and 1.4–1.5](../literature/FK86/Yin_U001.md#measure-topology-interface) for finite trace measure convergence and completeness, and [JZLA20, Section 2.4](../literature/JZLA20/Yin_U001.md#rank-and-closures) for the Sylvester axioms.
I did not re-audit the original source proofs.
The maximality step for \(-f\) with slope \(1/(\gamma m)\) suggests an attribution to Ekeland's variational principle.
The assigned inputs contain no verified locator for that identification, which I referred to the responsible agent for a source check.
The local order argument proves the needed assertion independently, so this outstanding attribution leaves no mathematical premise unresolved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1013_v1.md#statement) | All ring and corner hypotheses, (1) through (6), the example, both costs, the converse bound and the all-degree conclusion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1013_v1.md#argument) | Whole proof including (7), (8), the order limit, central supports, both kernel comparisons and the monic tests. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Support and relative inverse conventions. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Matrix relative inverses and exact images on affiliated columns. |
| [Finding](#finding) | [C977](../../claims/Yin_C_A0977_v1.md#equality-in-the-original-factor) | Passage from a rank Cauchy sequence to its rank limit. |
| [Finding](#finding) | [C976](../../claims/Yin_C_A0976_v1.md#a-first-variation) | Singular input scaling and the increment of the image dimension. |
| [Finding](#finding) | [C973](../../claims/Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set) | Lower semicontinuity by spectral cuts. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Finite trace and the complete topological star algebra of affiliated operators. |
| [Finding](#finding) | [C982 statement](../../claims/Yin_C_A0982_v1.md#dimensions-of-projected-equations) | Dimension convention for finite projected equations. |
| [Finding](#finding) | [C982 argument](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) | Monotonicity, products, image and kernel dimensions on all modules. |
| [Finding](#finding) | [C820](../../claims/Yin_C_A0820_v1.md#right-submodules-and-the-value-of-a-system) | Elementary rank inequalities before regularity enters. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#rank-and-closures) | Rectangular Sylvester rank axioms. |
