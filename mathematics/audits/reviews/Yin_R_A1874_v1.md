---
author: Yin
---
# Independent review of the expansion at zero retention

## Finding

At 2026-12-26T05:14 UTC I completed the mathematical check of the [initial decision of C1909 v1](../../claims/Yin_C_A1909_v1.md#decision-initial) dated 2026-12-26T05:13 UTC for Yin.
I was an isolated reviewing agent outside proof development.
I formed my findings from the fixed statement and proof, the relevant Task contracts and the mathematics of the cited Claims before consulting the selected decisions and review findings for those inputs.
I received no development discussion, author defense or earlier verdict on C1909.
The full argument establishes (1)–(5) at the stated scope, including the uniformity in the number of sites and the closed interval of thresholds.

### Coefficients and lower bound

Each column of the positive contraction \(Y^*Y\) has squared norm at most one, so the strict edge test gives degree at most \(\Delta=4m^2/\gamma^4\).
In a disconnected minimal dependent set every component would be independent and have Gram matrix at least \(\gamma^2 I\).
The off-component row and column sums are at most \((m-1)\gamma^2/(2m)\), too small to destroy positivity.
Eliminating a nonzero coordinate by a proper subrelation decreases the support, hence all relations on at most \(m\) sites split over components.
The summands belong to mutually orthogonal input coordinate spaces.
For each fixed component the alternating sum over the other sites is zero if there is another component.
This proves the cancellation in (1), including sets containing isolated zero columns.

The ordered tree encoding costs at most \(4^{j-1}\) shapes and \(\Delta^{j-1}\) choices of edges through a given root.
Every surviving summand has norm at most \(2^j\) and at most \(j\) entries in any row or column.
The resulting uniform absolute row and column bounds give a bounded selfadjoint sum, with stabilization on finitely supported vectors.

In the finite experiment a component occurs precisely when its sites are selected and its exterior neighbors omitted.
The associated kernel projections have orthogonal ranges contained in the full selected kernel.
For any configuration function, expanding the probability of \(A'\) at degree \(j\) counts its supersets \(S\) of size \(j\) with sign \((-1)^{j-|A'|}\).
Thus (4) and the upper cutoff have the same coefficients through degree \(m\), since both configuration functions equal \(K_{A'}\) for \(|A'|\le m\).
The empty configuration contributes zero.
On \(|z|\le 1/(32\Delta)\), the absolute component weights through any site sum to at most
\[
   \frac{|z|e^{1/32}}{1-4\Delta |z|e^{1/32}},
\]
using \(|\partial S|\le j\Delta\).
Cauchy–Schwarz applied to the two restricted test vectors bounds the operator norm by this same quantity.
The Cauchy coefficient bounds therefore give a tail at most \(C_0(32\Delta p)^{m+1}\) when \(32\Delta p\le1/2\), for an absolute \(C_0\).

### Upper bound and passage to the limit

The smoothing densities have total support radius \(1/6\) under convolution, so the cutoff is one through \(1/3\), including the endpoint, and vanishes from \(2/3\) onward.
Put \(k=2m+2\) and \(b=6(k+2)\).
The uniform factors give the Fourier bound by an absolute constant times \(\min(1,(b/|u|)^{k+2})\).
On \(|u|\le b\) the weighted integral costs \(O(b(1+b)^k)\), and outside it costs \(O(2^k b^{k+2}\int_b^\infty u^{-2}\,du)\).
Both fit \((C_1m)^k\) for an absolute \(C_1\) since \(m\ge1\).
This verifies (5) with enough integrability for all derivatives used.

For \(0\le w\le1\) the site projection is onto the unit vector \((w,\sqrt{1-w^2})\).
The product vector gives independent bits of probability \(w^2\), including the deterministic law at zero.
Even functional calculus on the input block uses the square root of the compressed Gram matrix, and the two masks remove the unselected zero block.
For complex \(w\) both off-diagonal blocks of \(H\) use the analytic \(D(w)\).
The uniform derivative bound follows from the direct sum over sites and the positive distance to the branch points on \(|w|\le3/4\).
For real \(w_0\in[0,1/2]\), the derivative in \(s\) of \(\|\exp(siuH(w)/\gamma)v\|^2\) is bounded above by the same squared norm times \(2|u|\|H(w)-H(w_0)\|/\gamma\).
This yields a uniform bound on the sandwiched exponential on the disk of radius \(r=\gamma/(8(1+|u|))\) about \(w_0\), contained in \(|w|\le5/8\).
The \(k\)-th derivative costs at most \(C_2 k!r^{-k}\).
Taylor's integral remainder cancels the factorial and uses this estimate along the real segment, even when \(w>r\).
After compression and Fourier integration the error is bounded by \(C_2(8C_1mw/\gamma)^k\).
The expectation is a polynomial in \(w^2\), so degree \(k-1\) in \(w\) retains exactly the terms through degree \(m\) in \(p\).
Since \(\gamma\le1\), one absolute \(C\) in (2) accommodates both errors and the two restrictions \(32\Delta p\le1/2\) and \(w\le1/2\).

Along an exhaustion the lower projections are dominated by the full random kernel, independently of any density of finite relations.
On the upper side the selected projections converge strongly, as do the padded Gram matrices and their continuous cutoffs by uniform polynomial approximation.
The outer selecting projections remain necessary since the cutoff is one at zero.
Continuous approximations to the closed spectral indicators give measurability, and boundedness gives dominated convergence for the cutoff matrix coefficients.
Testing first on finitely supported vectors and using stabilization in (1) gives both quadratic form bounds for the same polynomial.
This proves (2) even at \(t=0\).
Subtracting the two expected spectral projections at \(t\) and zero costs at most twice the error.

### Invariance and arithmetic

For a fixed ordered size and types, the relative labels \(g_i g_j^{-1}\) along a subsequence are constant or escape finite sets.
Constant relative labels form equivalence classes by multiplication.
Right invariance fixes the within-class Gram blocks, while square summability of the root columns forces all other entries to tend to zero.
The sum of the block kernels lies in every Gram kernel because each zero quadratic form is a squared image norm.
On its orthogonal complement the limiting Gram matrix has a positive minimum if that complement is nonzero.
If the complement is zero there are no positive singular values in the sequence.
This excludes a collapsing positive gap in either case.

Finitely many rooted connected patterns per type give finite propagation in group labels and hence entries in \(\mathbb CG\).
Each site of a representative translates to its own type root exactly once among group elements, and each translated set occurs as many times as the order of its stabilizer.
The stabilizer acts freely on the nonempty finite set, so this divisor is finite and is one in a torsion-free group.
Summing the diagonal entries over types thus gives precisely (3).
At the least support size a second independent relation would allow cancellation of a coordinate, so each dependent orbit contributes exactly the reciprocal stabilizer order.
Without finite relations every coefficient vanishes at every fixed order.

For \(j\) integral columns of rank \(r>0\), the absolute coefficient of degree \(j-r\) in the Gram characteristic polynomial is the product of the \(r\) positive eigenvalues, hence at least one.
Bounding the other \(r-1\) factors by \(R^2\) gives the scaled singular bound \(R^{-r}\ge R^{-m}\).
Rank zero needs no bound.
The projection onto \((\ker T)^\perp\) dominates \(T^*T/R^2\) and their compressions have identical kernels by the squared norm identity.
For \(L=\log(1/p)\) and \(m=\lfloor L/(8\log R)\rfloor\), eventually \(m\ge1\) and \(Cm^2pR^{4m}\le Cm^2e^{-L/2}\le e^{-L/4}\).
Since \(m+1>L/(8\log R)\), one may use \(c_R=1/(32\log R)\) for sufficiently small \(p>0\).

### Cited inputs and limits

I checked the selected decisions below and the corresponding independent findings [R1621](Yin_R_A1621_v1.md#finding), [R1865](Yin_R_A1865_v1.md#finding) and [R1628](Yin_R_A1628_v1.md#finding) at the invoked scopes.
For C1661 the [sampled nullity](../../claims/Yin_C_A1657_v1.md#statement) is the trace of the retained kernel.
Write \(k_P\) for the order of the stabilizer of the root line in C1661.
Each of the \(k_P-1\) parallel partners of the root gives a rank-one kernel on a pair with equal column norms, contributing \(1/2\) at the root and recovering \((k_P-1)/2\).
For C1901, multiplication by a bit in the basis of the constant and normalized centered bit has matrix \(d(\sqrt p)\) at \(0<p<1\).
Its squared threshold \(t^2\) on the Gram matrix agrees with \(t\) on the singular values.
These comparisons supply no extra hypotheses for (2).
For C1668 take the projection onto an interval of normalized length \(a\in(0,1)\) on the circle.
A finite relation would give a Laurent polynomial vanishing almost everywhere on that interval, forcing all coefficients to vanish.
Equation (1) there gives positive expected nullity \(p-a\) when \(a<p<1\), as claimed.

I found no missing substantive source input.
I used elementary Hilbert space, Fourier and complex analysis as background and left the earlier Claims' further dependencies at their reviewed scopes.
The estimate gives neither convergence of the infinite series nor a completion finding for [A0001](../../tasks/Yin_T_A0001_v1.md#contract) or [A0006](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1909_v1.md#statement) | All hypotheses and conclusions, including (1)–(3), the threshold interval, minimal supports and the integral choices of gap and order. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1909_v1.md#argument) | Whole proof including (4)–(5), the two dimension-independent bounds, the countable limit, invariant gap, orbit count and arithmetic estimates. |
| [Finding](#finding) | [C1661](../../claims/Yin_C_A1661_v1.md#decision-reviewed-cubic-nullity) | Comparison of the scalar quadratic coefficient with the root contribution of parallel pairs. |
| [Finding](#finding) | [C1901](../../claims/Yin_C_A1901_v1.md#decision-reviewed-sparse-concentration) | Comparison of the orthogonal bit coordinates, retention convention and positive singular threshold. |
| [Finding](#finding) | [C1668](../../claims/Yin_C_A1668_v1.md#decision-reviewed-abelian-sampling) | Equation (1) for the interval projection on the infinite cyclic group at retention above its trace. |
