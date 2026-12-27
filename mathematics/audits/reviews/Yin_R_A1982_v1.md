---
author: Yin
---

# Short cycles for product discrepancies and bounds on factorization width

## Finding

At 2026-12-27T03:59 UTC I independently reviewed for Yin the complete [statement](../../claims/Yin_C_A2015_v1.md#statement) and [argument](../../claims/Yin_C_A2015_v1.md#argument) of [C2015 v1](../../claims/Yin_C_A2015_v1.md#decision-initial), dated 2026-12-27T03:58 UTC.
The argument establishes the stated necessary conditions, including the strict inequalities, the weighted bound and the limitations of the cyclic example.
The existence of a system satisfying (1) or (2) remains open in this argument.

I worked in a separate review context and took no part in developing the proof.
I formed my mathematical findings from the fixed text, the relevant Task contracts and the cited mathematical passages before checking the selected dependency decisions and their review coverage.
I received no proof development discussion, author defense or prior verdict on C2015.

### Spectral implications

For (1) choose \(a>0\) small enough that \(aA,aB\) are contractions.
Their translates have the same individual singular laws by conjugation with the corresponding group basis permutations.
The translated pair has product \(q^{-1}(aA)(aB)\), so C1327 applies with the translated pair first and \(d=\log q\).
Both losses diverge, and injectivity permits omission of zero.
Removing the scaling adds a finite constant to each logarithmic integral, and returning from normalized to summed trace multiplies it by \(n\).
Either fixed input then violates both torsion-free bounds of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

For (2) the summed nullity per copy is at least \(3-r/s>0\).
For injective \(u\) the first two equations determine the next coordinates from the first by left multiplication by \(X/2,\beta(X)/2\) successively, where \(X=\alpha(u)^{-1}u\) in the affiliated algebra.
The third equation imposes the kernel of \(\beta^2(X)\beta(X)X-8\) on the first coordinate.
Thus nullity is at most one, and equality gives the identity needed for the tail estimate of C1922.
Width \(2s\) forces equality under injectivity alone.
Under [A0001](../../tasks/Yin_T_A0001_v1.md#contract), nonzero \(u\) has nullity strictly below one and hence zero, and integrality forces equality for the three rows at every allowed width.
If A0001 fails, C1114 supplies an integral matrix on a possibly different torsion-free group with a nonintegrable lower tail.
Augmentation gives the scalar \(\epsilon(u)\) times a matrix of determinant \(-7\) on each copy, forcing \(\epsilon(u)=0\) regardless of the rank conjecture.

### Retained paths

The support matching follows from full regular rank of \(AB\) by the vertex cover bound in C512, or from the nonzero diagonal of the target in (2).
For scores \(-m_{ik}\), the finite potential argument in C1493 needs only a perfect matching.
Strictly increasing arrow lengths outside the optimal union by a sufficiently small common amount preserves nonpositivity of cycle sums because any simple cycle using such an arrow has strictly negative sum.
Negating the resulting score bounds gives \(m_{ik}\ge a_i+b_k\), tight precisely on that union.
At each used middle index all left and right terms can be paired, so the two adjusted minima have nonnegative sum.
A retained path attains zero, forcing equality and making the retained pairs exactly the Cartesian product of the minimizers.

An ordered pair at a repeated label uses distinct terms on each side by cancellation.
Multiplicity \(l\) gives total pair weight \(l(l-1)/(l-1)=l\), hence the exact repeated count in each cell.
Without four-cycles each ordered pair on a given side has weight at most one, giving \(1-1/N<1\) on the probability simplex, including \(N=1\).
Excluding six-cycles too permits the clique reduction of C564, with bound \((1-1/k)/(l-1)\le1/l\le1/2\) for a clique of size \(2\le k\le l\).
In the split Cauchy–Schwarz estimate the first squared factor is bounded by
\[
 R\sum_j\frac{\sum_i x_iH_{ij}}{P_j}\le Rr
\]
because \(x_i\sum_j H_{ij}Q_j\) is the scaled row sum.
The analogous column bound is \(Cr\), and all retained denominators are positive.
Taking a convergent subsequence of the approximate scalings of C442 therefore gives a doubly stochastic array \(Z_*\) with \(\sum_{ik} f_{ik}(Z_*)_{ik}\ge n-\kappa r\).
Every matching in its convex decomposition has size \(n\) and uses only tight cells.
Maximizing the singleton sum over optimal matchings proves both (3) and (4), with strictness in (3) since \(r>0\).

A singleton among the minimum terms fixes the valuation of its output coefficient even after adding higher terms.
For \(p\mid q\) the translated factors in (1) preserve the minimum path cost before multiplication by \(q\), so the coefficient on the right has strictly larger valuation than a singleton would allow.
For (2) after removing the content of \(u\), the cell minimum is at most the minimum output valuation and a singleton forces equality.
The only possibilities are zero on the diagonal and one on the cyclic off-diagonal, with distinct singleton labels using distinct odd coefficients of the primitive input.
Each fraction is at most one, giving the stated cell counts on one matching, including \(2s\) under (4) at \(r=2s\).

### Ordinary rank and block scaling

For each fixed partition of the middle indices the ordinary matrix is a direct sum of products through spaces of dimensions \(|J_l|\).
Its rank is at most \(r\), and summation by labels still recovers each output coefficient.
Nonzero target cells therefore give nonzero blocks.
The unpartitioned matrix is invariant under constant basis changes.
The estimates can be reapplied to the new array after any allowed change, including a group-ring basis change in (2).
In (1) the new factors must still satisfy the discrepancy for (9).

On the product-one scaling orbit a choice of one nonzero entry per matched block has a fixed positive product of moduli.
This bounds the nuclear norm away from zero, and boundedness of that norm bounds the whole finite array.
Every fixed further product-one scaling preserves the orbit, so its action on a minimizing limit cannot decrease the norm, even after common normalization to \(n\).
Minors give \(\operatorname{rank}X_0\le\operatorname{rank}X\), hence \(n^2\le F\operatorname{rank}X\).
Each original nonzero block has a scalar multiplier converging along this subsequence, as seen at any one nonzero entry in it.
The limit multiplier may be zero.

For the balanced singular value factors the polar partial isometry is contractive, giving \(\|DLR^*\|_*\le\|DL\|_F\|R\|_F\) by trace pairing.
Thus the squared row factor norm has a minimum at the identity.
Its derivative under reciprocal scaling of two block rows is twice their mass difference, so all block masses equal one by the total \(n\).
The column argument gives the other equality in (8), and for \(n=1\) the totals suffice.
This construction precedes every choice of classes within the fixed array.
The positive and negative parts of the real part of each ordered cross term are bounded by the respective phase weights times \(\sqrt{p_xp_{x'}q_yq_{y'}}\), also for a vanished block.
Cauchy–Schwarz over the full list of pairs gives \(nc^\sigma\) without dropping repeated or diagonal coordinates.
This proves (6), and zero class sums persist under block scaling, giving (7).

### Graphs, weights and limitations

For product classes either scalar coordinate determines the other once the product is known, since the two partition indices agree and the automorphisms are bijective.
For matching classes the four-cycle exclusion bounds the quadratic form by one minus the squared probability norm.
With both exclusions the redistribution step in C442 reduces the maximum to a clique using a single class.
There each vertex has one phase and \(\max(0,-t)\le(1-t)/2\) gives the bound \((1-|\sum p_x\omega_{e(x)}|^2)/2\) including the zero diagonal.
The same calculation holds on columns.
The triangle links at the two outside vertex types record exactly these incidences with multiplicities.
Their simplicity gives the matching hypothesis, so (7) forces \(r>n\) with no four-cycles and \(r\ge2n\) with both exclusions.
Grouping by a quotient killing the target also requires these hypotheses on the resulting classes.

For (9) the two arrays of sums are proportional blockwise with the same factor \(q\) after scaling.
The upper bound on the first and the lower bound on the second give \((q^2-1)F\le n(c_1^++q^2c_2^-)\), and \(F\ge n\).
The excluded graphs would make the right side strictly less than \(n(1+q^2/2)\le n(q^2-1)\), even at \(q=2\).
For (10) the zero-sum mergers use augmentation or the prescribed zero subsums, so (7) applies even when a merger loses the matching property.

For (11) a scaled target cell has coefficient magnitudes \(b|u_z|\) in the transported order for some \(b\ge0\), including the off-diagonal factor two in \(b\).
The triangle inequality gives \(b\sum_z d_z|u_z|\le L_{ik}\) with a positive weight denominator.
Weighted Cauchy–Schwarz bounds \(L_{ik}^2\) by \((\sum d_{xy}p_x)(\sum d_{xy}q_y)\) on that cell, at most \(D_LD_R\).
Over the full array the two sums are at most \(nD_L,nD_R\), so \(\sum L_{ik}^2\le(\max L_{ik})\sum L_{ik}\le nD_LD_R\).
Thus the squared norm of all scaled target coefficients is at most \(nD_LD_R\sum_z |u_z|^2/(\sum_z d_z|u_z|)^2\).
Comparing with the lower bound \(n^2/r-nc^-\) gives (11).
For unit weights, zero augmentation gives \(\max |u_z|\le\sum |u_z|/2\), and equal magnitudes give the exact fraction \(1/m\).
These yield the stated degree restrictions under both exclusions.

In the cyclic example telescoping gives the target.
The two occupied cells in each block row contribute \(4Lp(1-p)\) together after merging, with \(L-1\) replacing \(L\) before merging.
Two neighboring powers with equal masses give a column contribution of at least one from the two cells together.
This gives both stated lower bounds on \(c^-\).
An invariant vector of translation by \(t^L\) is constant on each infinite orbit and hence zero in \(\ell^2\).
The target thus has full regular rank despite the large constants.

### Dependency coverage and comparisons

I checked the seven selected decisions against the relevant passages and their independent findings in [R1280](Yin_R_A1280_v1.md#finding), [R1887](Yin_R_A1887_v1.md#finding), [R1068](Yin_R_A1068_v1.md#finding), [R455](Yin_R_A0455_v1.md#finding), [R1452](Yin_R_A1452_v1.md#finding), [R509](Yin_R_A0509_v1.md#finding) and [R384](Yin_R_A0384_v1.md#rectangles).
I used those findings at the stated interfaces without reauditing the transitive proofs.
The other references supply comparisons only.
At inspection both references to C1959 in C2015 used the shortened fragment `every-maximal-independent-set-of-columns`.
The actual section is bound below and concerns a separate spectral estimate, so this locator defect has no effect on the proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2015_v1.md#statement) | Both discrepancy tests and all path, width, graph, partition, basis and weight quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2015_v1.md#argument) | Whole argument (1)–(11), spectral implications, incidence links and the cyclic example. |
| [Finding](#finding) | [C1327](../../claims/Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs) | Divergence of both losses for the rescaled pairs with matching marginal laws. |
| [Finding](#finding) | [C1922](../../claims/Yin_C_A1922_v1.md#decision-reviewed-orbit-products) | Complex width implication, nullity cases, cyclic substitutions, tail and augmentation. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Conditional torsion-free integral matrix on failure of complex strong Atiyah. |
| [Finding](#finding) | [C512](../../claims/Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | Finite support cover for regular rank and decomposition into matchings. |
| [Finding](#finding) | [C1493](../../claims/Yin_C_A1493_v1.md#decision-reviewed-optimal-permutations) | Finite potentials tight exactly on the union of optimal matchings. |
| [Finding](#finding) | [C564](../../claims/Yin_C_A0564_v1.md#decision-reviewed-modular-products) | Ordered pair counts, two incidence estimates and comparison with modular elimination. |
| [Finding](#finding) | [C442](../../claims/Yin_C_A0442_v1.md#decision-reviewed-rectangles) | Approximate positive scaling with a perfect matching and reduction to a clique. |
| [Finding](#finding) | [C787](../../claims/Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations) | Comparison with the two outside link hypotheses only. |
| [Finding](#finding) | [C1273](../../claims/Yin_C_A1273_v1.md#statement) | Comparison with dependence of the lifting exponent on the middle dimension. |
| [Finding](#finding) | [C1959](../../claims/Yin_C_A1959_v1.md#every-maximal-independent-set-of-columns-has-logarithmic-loss) | Comparison with the spectral condition on independent column selections. |
| [Finding](#finding) | [C1222](../../claims/Yin_C_A1222_v1.md#statement) | Context of growing sparse pencils only. |
| [Finding](#finding) | [C1999](../../claims/Yin_C_A1999_v1.md#statement) | Comparison with reproducing singular laws of cubic covers. |
| [Finding](#finding) | [C2006](../../claims/Yin_C_A2006_v1.md#statement) | Comparison with prescribed inputs and exact divisibility. |
| [Finding](#finding) | [C2008](../../claims/Yin_C_A2008_v1.md#statement) | Comparison with interval conditions for the prescribed transfer. |
