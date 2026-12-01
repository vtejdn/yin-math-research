---
author: Yin
---

# Independent review of critical Wigner determinants in the free resolvent

<a id="free-resolvent-critical"></a>
## Finding on the matrix and scalar conclusions

Review performed on 2026-12-01T21:43 UTC for Yin.
I had audited earlier whole-dyadic critical-amplitude restorations but did not develop this arbitrary free-resolvent norm comparison or its argument on connected components.
I used the fixed v8, its necessary fixed predecessors and the selected published-source passages, without working drafts or an existing finding about this revision.
For each fixed point with a free resolvent gap and no real-amplitude free pulse eigenvalue for each unbounded color, the original \(q\)-square matrix polynomial has the stated ordinary limit in probability through all dimensions and almost surely along all dyadics, and the full almost-sure limsup under each coupling.
Its normalization is \(1/(qN)\) and its target uses the normalized matrix trace.
The algebraic exceptional container is proved on the unbounded component of the free resolvent, and the two-part pointwise test applies also to other components.

### A single-size estimate from the bounded genuine reference

I inspected pp. 4, 8 and 17–18 of the [retained 79-page Anderson arXiv v3](../../literature/pdf/And13--arxiv-v3.pdf).
The fixed clipped symmetric real upper coordinates have zero mean, positive remaining variance after taking \(h\) large, finite fourth moments and become standardized upon division by \(\sigma_{j,h}\).
A bounded nonsymmetric real color is unchanged for large \(h\).
The reference sets all diagonals to zero.
Anderson's initial hypotheses (1)–(5) on p. 4 therefore hold, including independence of the constant imaginary coordinate.
To use the actual bounded calculation in Section 2.5.3, place the real reference colors at the even \(\ell\) and supply independent unit-variance bounded purely imaginary strict-upper colors with zero diagonals at the unused odd \(\ell\).
The test polynomial \(F\) uses only the even colors, and these choices meet (6)–(8) of Proposition 1 on p. 8 as well.

For the selfadjoint matrix polynomial \(F=(P-zI)^*(P-zI)\) the free law is supported above \(\delta>0\).
Choose a smooth nonnegative cutoff equal to one on the part of a sufficiently large bounded interval straying from a fixed neighborhood of the free support, including \([0,\delta/2]\), and with compact support away from the free law.
The source on pp. 17–18 defines \(Y_N=qN\int\phi\,d\mu_F^N\) and establishes \(\sup_N N\,\mathbb E Y_N<\infty\) before the almost-sure comparison.
Markov therefore bounds the probability of one eigenvalue in the required bounded gap by \(O_{h,F,\delta}(1/N)\).
This uses only the one-size reference law; the source's separate increment estimate relating \(N+1\) to \(N\) is unnecessary.
The cited source was used at the level of these statements and its displayed intermediate estimate rather than a new audit of its complete proof.

### The original conditional-small array and its inverse

At original flags \(|\xi|>T=K\sqrt N\) only an independent conditional-small substitute contributes to the \(|\xi^0|\le h\) part; the unconditionally clipped reference there is zero.
Three incident flag edges have probability \(O_K(N^{-1/2})\) after summing choices of vertex and neighbors, so the resulting normalized discrepancy costs at most \(2h/\sqrt N\) in operator norm on the guard.
The intermediate piece \(h<|\xi^0|\le \sqrt N/\log^3(N+3)\) consists of independent symmetric upper coordinates with normalized variance at most \(C/(hN)\) by the cubic tail and conditional denominator near one.
After fixed rescaling by \(\sqrt{C/h}\) the even-walk core proof applies at the same logarithmic upper bound up to a fixed \(h\)-dependent constant.
Undoing that factor bounds the middle norm by \(3\sqrt{C/h}\) off a summable failure.
Above the intermediate threshold and below \(T\), the conditional tail still gives triple-degree failure \(O_K(N^{-1/2}\log^{27}(N+3))\) and norm at most \(2K\).
The standard-deviation correction costs at most \(3|1-\sigma_{j,h}|\) on the bounded reference guards.
The two-moment diagonal union bound tends to zero and is dyadically summable at each fixed tolerance.
Thus, first taking \(h\) large and \(K\) small at the desired fixed tolerance and then \(N\) large gives exactly the claimed norm proximity and probability modes.
The bounded colors require just the true diagonal correction.

Polynomial telescoping on a common norm ceiling preserves half the reference singular gap at the required tolerance.
Although this proof coupled the two samples and used their flags, the resulting norm and inverse inequalities on \(W^0\) alone define a measurable event depending only on the independent background.
It is this event which can be used when subsequently sampling the original tails.
On the compact singular-square interval, polynomial approximation of the log together with the original anchored-word bounds gives the ordinary background value.
The physical and linearized inverses differ by fixed triangular polynomial multipliers.
The compression to the Fock vacuum and the finite-rank update have determinant \(\det(I+t C_j M(z))\); its vanishing is equivalent to existence of a physical pulse eigenvector, using the invertible original affine pencil and its unit auxiliary Schur pivot.
The two-site reflection consequently yields \(p_{j,z}(t)p_{j,z}(-t)\) on each retained pair.
The previous growing-word and two-stage original restoration requires precisely this bounded background, its ordinary target and polynomial-rate sampled blocks, and the real-root exclusion.
This returns all original amplitudes and the stated dyadic costs for arbitrary fixed matrix size \(q\).
The full-dimensional pathwise upper estimate applies either by the linearized determinant identity with the original trace scaling or by the Hermitian singular-value comparison.

### Zero-set and connected-component scope

For the Hermitized linear pencil a true free spectral interval around zero gives \(-\operatorname{Im}\operatorname{tr}G_z(x+iv)=O(v)\) at a smaller interval.
Conversely integrating that inequality against \(x\) on the interval leaves at most \(O(v)\); each spectral value on the half-sized central interval contributes a uniformly positive amount through the Poisson kernel.
There is no spectral mass there, and the finite matrix trace is faithful.
This supplies a first-order resolvent membership test via the earlier Herglotz-branch finite Dyson system.
Its limiting inverse for admissible \(z\), the real amplitude test and the quantifiers for isolated zeros are semialgebraic over the field of the real and imaginary coefficient parts.
The statement for algebraic input data follows by real quantifier elimination with the relevant unbounded color indices specified.

At fixed \(t\), the determinant \(p_{j,z}(t)\) is holomorphic in \(z\) on the physical free resolvent because the physical word-chain depends on \(z\) holomorphically.
The isolated zeros form a semialgebraic discrete fiber and are therefore finite.
The projection of these isolated-zero triples has dimension at most one.
On the unbounded connected component, fixing \(t\) and taking \(|z|\) large makes the bounded free perturbed operator invertible; the analytic determinant cannot vanish identically on this component.
The identity theorem therefore includes every exception there among the isolated zeros.
A quantifier-free description of their projection gives a nonzero polynomial container: away from the zero sets of its nonzero sign polynomials the description is locally constant and cannot select a point of an empty-interior set.
No such identity-theorem conclusion on a potentially bounded component is needed.
Finally the cyclic inverse at \(A^{1/2}B A^{1/2}\) contains the spectrum of \(AB\) in the real line even with \(\ker A\ne0\); every nonreal point of the complement of this compact real spectrum belongs to its unbounded component.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Critical free resolvent](#free-resolvent-critical) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Critical free resolvent](#free-resolvent-critical) | [Exact v8 theorem](../../claims/Yin_C_F0380_v8.md#statement) | Original matrix and scalar points, moment and pulse conditions, entire dyadic sequence and unbounded-component container. |
| [Critical free resolvent](#free-resolvent-critical) | [Actual bounded gap](../../claims/Yin_C_F0380_v8.md#argument) | Standardized independent reference, unused odd colors, Anderson one-size cutoff count and normalization. |
| [Critical free resolvent](#free-resolvent-critical) | [Conditional-small norm comparison](../../claims/Yin_C_F0380_v8.md#conditional-small) | Small flagged discrepancies, symmetric tail-variance core, sparse large graph, true diagonals and measurable background gap. |
| [Critical free resolvent](#free-resolvent-critical) | [Actual pulses and all dimensions](../../claims/Yin_C_F0380_v8.md#original-return) | Unit pivot, true original colors, growing-cap terminal return and scalar or matrix normalization. |
| [Critical free resolvent](#free-resolvent-critical) | [Exterior algebraic criterion](../../claims/Yin_C_F0380_v8.md#exterior) | Gap test, isolated fibers, effective quantification and scope of holomorphic nonidentity. |
| [Critical free resolvent](#free-resolvent-critical) | [Anderson fixed-edition input](../literature/And13/Yin_U001.md#and13-u001) | Selfadjoint matrix polynomial spectral inclusion for the bounded real reference; exact inspected original passages are listed in the finding. |
| [Critical free resolvent](#free-resolvent-critical) | [Fixed-core tail norm](../../claims/Yin_C_F0373_v5.md#core-norm) | Upper variance after the fixed \(h\)-dependent rescaling and bounded magnitude needed by the even-walk estimate. |
| [Critical free resolvent](#free-resolvent-critical) | [Whole dyadic critical comparison](../../claims/Yin_C_F0380_v6.md#moments) | Growing-word tolerances, true two-moment diagonals and all-dyadic budgets. |
| [Critical free resolvent](#free-resolvent-critical) | [Matrix physical return](../../claims/Yin_C_F0380_v7.md#return) | Fixed word-chain, normalized determinant, conditional amplitudes and original full sequence modes. |
| [Critical free resolvent](#free-resolvent-critical) | [Algebraic sign container](../../claims/Yin_C_F0380_v5.md#curve) | First-order real parameters and finite-sign control of an empty-interior projection. |
