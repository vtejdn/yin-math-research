---
author: Yin
---

# Independent review of the partial isometry coordinates for Haagerup spaces

## Finding

At 2026-12-22T08:43 UTC I found that the [argument of C1259 v1](../../claims/Yin_C_A1259_v1.md#argument) establishes its [statement](../../claims/Yin_C_A1259_v1.md#statement) for every \(0<p<\infty\), including the uniform continuity assertions on bounded sets.
I read both nonadditivity assertions under the stated assumption that the algebra is nonzero.
I reviewed Git blob hash `eb4f48ad5429378ef4869d8febb05de4efd8c92c` for Yin in an isolated agent context with no role in developing the proof.
I formed initial findings from the mathematics and necessary inputs before consulting assessment rows and the [independent review of C1257](Yin_R_A1208_v1.md#finding).
I checked that the statement and argument used from C1257 are unchanged from that review and inspected the steps used here.
This finding makes no Task completion judgment.

### Range and normalization

The action carries the polar decomposition to the polar decomposition, hence fixes the polar part.
The cut at \(r\) moves to the cut at \(e^{s/p}r\) under \(\theta_s\).
Applying Hiai (11.7) to \(|x|^p\) at \(r^p\) gives (5) for every positive exponent, since homogeneity and measurability place this power in \(L^1\).
This argument covers \(p<1\) even though Hiai's Lemma 11.12 starts at one.

For the inverse, nested initial projections give the norm identity for \(v_s-v_t\) and thus the strong limit on each vector.
Taking squared norms identifies \(u^*u\) with the join, and bounded strong convergence permits translation of the ultraweak limit to show that \(u\) is fixed.
The continuous core has the slice of C1257 because each strictly positive spectral value of its injective generator contributes an interval of length one.
The decreasing translates of \(e\) give the cuts of \(d\) at \(\ell(t)\) by C1257 (2).
Their meet has trace zero, so the singularity at one carries no spectral mass.
The transformation to \(H\) sends the threshold \(\ell(p\log r)\) to \(r\).
Its tail traces are \(r^{-p}\tau(e)\), and its support is the join of the translates.
Thus \(uH\) is measurable with polar part \(u\), and (3) recovers it uniquely, including at zero.
For a projection the limiting polar part is exactly the support.

At \(p=1\), writing \(d=H/(1+H)\) gives \(g_n(d)=nH/(n+1+H)\) by spectral calculus.
These regularizers yield the same increasing weight limit as (9.3), since the extra factors \(n/(n+1)\) increase to one.
The bounded slice average is \(h\) by bimodularity and (1) of C1257.
Its evaluation by (11.1) therefore agrees with the evaluation by C1257 (5)–(7), namely \(\tau(ehe)\).
The linear isometry of the predual in Theorem 11.5 and Definition 11.6 applies also to differences of states, and (2) fixes their trace-one normalization.

### Uniform continuity

Equation (5) converts the measure neighborhood test exactly to \(\|x\|_p^p\le\epsilon^p\delta\).
The sum rule gives the displayed quasi-triangle bound even below one.
Products of a sequence converging to zero in measure with a sequence bounded in measure converge to zero by first splitting the trace tolerance and then choosing the size tolerance.
This justifies both the resolvent identity estimate and polynomial telescoping for (6) in the algebra of measurable operators.
The variance bound gives uniform approximation, and the factor \(B_x\) has norm at most \(1/2\).

The cutoff loses only the bands \((1,1+\eta)\) and \((L,\infty)\), whose traces give (7).
For fixed cutoffs the difference has norm at most two and initial support of trace at most \(2M\), by the polar decomposition of \((1-e)f\) for the two initial projections \(e,f\).
Splitting its square at size \(\epsilon\) gives \(2M\epsilon^2+4\delta\).
This proves the forward implication without an assumption of finite trace on the core.

For the inverse, nesting gives the claimed squared distance of the integrands.
On \([a,L]\) the mesh error is supported on a projection of trace at most \(Ma^{-p}\), so the scalar truncation formula passes to \(L^2\).
Trace scaling contributes precisely \(r^{-p/2}\) to the norm estimate, integrable on this interval even at \(p=2\).
The two residuals cost at most \(2a\) in size and \(2ML^{-p}\) in trace tolerance.
The truncated difference tends to zero in measure, proving the reverse implication.
The mass identity transfers boundedness in both directions, so the two tests on pairs of sequences suffice for uniform continuity.

### Matrix levels and operations

The diagonal sum weight is faithful and normal, and its finite left ideal consists of matrices of entries from the original finite left ideal, hence is ultraweakly dense.
The transpose in the Tomita operator \(S\) cancels in \(S^*S\).
The modular action is therefore entrywise, the implementing translations are diagonal, and (10.5) followed by the diagonal regularizations of \(A^{-1}\) gives the summed trace at every finite matrix level.
Polar decomposition gives the adjoint, block sum and unitary identities.
The threshold \(1/|c|\) gives the negative sign in (4), while the power \(p/q\) preserves the unit cut and gives the required new homogeneity.
Composition gives bounded-set uniform continuity for the exponent change.
Doubling a nonzero input requires a doubled partial isometry for additivity of \(J_p\), which is impossible, and \(2^{p/q}\ne2\) for \(p\ne q\).

### Sources

I checked the cited Hiai statements and their applicability in arXiv v1 and accepted these established inputs without re-auditing their full proofs.
The modular action uses p. 64 (C), and the correspondence for bounded functionals uses (11.1) with the scope explained in [U003](../literature/Hia20/Yin_U003.md#weights-and-the-reference-on-page-104).
In [Remark 11.9](../../literature/pdf/Hia20--arxiv-v1.pdf#page=107) the printed threshold \(e^{-s/p}\lambda\) conflicts with homogeneity and (11.2).
The claim uses the correct positive sign and does not rely on that remark.

The two introductory attributions agree with the originals at their stated scopes.
Haagerup and Størmer use Lebesgue measure in Section 3 and the strict cut at one for bounded normal positive functionals.
Ricard's theorem concerns the Mazur map on the unit ball for \(1\le p,q<\infty\).
Neither comparison supplies a proof input here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1259_v1.md#statement) | All finite positive exponents, common range, positive cone, bounded-set uniform continuity, states, operations, matrix levels and nonadditivity. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1259_v1.md#argument) | Whole argument including reconstruction, the bounded functional identification, both continuity estimates and finite amplifications. |
| [Finding](#finding) | [C1257](../../claims/Yin_C_A1257_v1.md#decision-reviewed-decreasing-projection) | Bounded integral, slice, cut and endpoint formulas, regularization and trace compression in (1)–(7). |
| [Finding](#finding) | [Hia20 U003](../literature/Hia20/Yin_U003.md#hia20-u003) | Core and trace conventions, measurable action, (11.1), predual isometry, homogeneous spaces and tail formula on pp. 99–109. |
| [Finding](#finding) | [Hia20 U002](../literature/Hia20/Yin_U002.md#hia20-u002) | GNS, Tomita and modular action formulas for the diagonal sum weight on pp. 64–66. |
| [Finding](#finding) | [Hiai (9.3)](../../literature/pdf/Hia20--arxiv-v1.pdf#page=83) | Resolvent regularization with trace as reference weight. |
| [Finding](#finding) | [Hiai, Theorems 10.13 and 10.15](../../literature/pdf/Hia20--arxiv-v1.pdf#page=96) | Integrated action, dual weight, fixed algebra, generator and construction of the amplified trace through p. 100. |
| [Finding](#finding) | [Hiai, Section 4.1](../../literature/pdf/Hia20--arxiv-v1.pdf#page=33) | Spectral neighborhood criterion, measurability, algebra operations and topology on pp. 33–36. |
| [Finding](#finding) | [Hiai, Theorem 11.25(a)](../../literature/pdf/Hia20--arxiv-v1.pdf#page=112) | Banach norm in the range from one upwards. |
| [Finding](#finding) | [Haagerup and Størmer](../literature/HS90/readme.md#yin) | Comparison with the mass and projection range in Lemmas 3.1 and 3.5, journal pp. 189–193. |
| [Finding](#finding) | [Ricard](../literature/Ric15/readme.md#unaudited-discovery-overview) | Comparison with the Hölder estimate between exponents in the theorem on p. 1 of arXiv v3. |
