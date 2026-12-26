---
author: Yin
---

# Independent review of generic rank with sparse variable positions

## Finding

At 2026-12-26T12:24 UTC an isolated Codex reviewer for Yin examined the full [candidate](../../claims/Yin_C_F0598_v1.md#decision-sparse-candidate) dated 2026-12-26T12:16 UTC.
The reviewer had no role in the proof development and received the fixed mathematics, its specified dependencies and Task scopes, and the applicable rules and instructions.
No development discussion, author defense or prior review finding was used.

**Verdict.** For sufficiently large sizes on the stated graphs, \(\det M(t)\equiv0\) holds exactly when \(qn\) is odd and (2) has a nonzero complex solution.
The proof covers all allowed deletions and coefficient choices simultaneously.
Every nonzero solution is invertible and unique up to scaling, and in the singular case the generic nullity is one with no nonzero constant row annihilating the generic kernel vector.
The probabilistic conclusions hold with the stated conditional laws, and the constant \(2\) is sharp for summability among fixed multiples of \(\log n/n\).
I found no remaining mathematical gap in this scope.
The result leaves arbitrary discrete inputs and finer varying thresholds open and supplies no completion finding for either Task.

### The two graph properties

The order of choices works even when \(\lambda\) is arbitrarily close to \(2\) from above.
One can first make both degree tail exponents strictly larger than \(2\), so the union over \(gn\) vertices and colors has summable cost.
Conditionally on such graphs, the neighbor count in a specified part has mean at least \(2d_0\log n\).
The negative exponential moment at \(1\) gives the positive exponent \(d_0(1-2/e)\).
The labels for each bad event are disjoint from the union of the label sets of all events outside its overlap neighborhood and itself.
This proves independence from that whole collection.
Each vertex's random label occurs in \(O(\log n)\) events and each event uses \(O(\log n)\) labels, so the proposed weight \(w\) satisfies \(w(1-w)^{O(\log^2 n)}\sim w\).
I checked and accept [MT10, arXiv:0903.0544v3, Theorem 1.1, p. 1](../../literature/pdf/MT10--arxiv-v3.pdf#page=1) at statement depth for precisely this application.
I did not review its proof.

Counting directed incidences into a part gives its size lower bound \(nd_0/D_*\).
The deletion budget preserves at least \(d_0\log n/2\) neighbors per vertex in each part and color.
If expansion failed for \(s\) vertices, counting each internal edge at most twice would give at least \(d_0s\log n/4\) edges on \(v\le (L+1)s\) vertices.
This meets the forbidden density \(\zeta v\log n\).
For \(v\le\gamma n\) the binomial bound in the proof is at most \(n^{-\zeta v\log(1/\gamma)/4}\), summable after the geometric sum over \(v\).
The choices of \(\beta,\delta\) can now be followed by a positive \(\kappa\) satisfying both deletion bounds.

For the rank test, the \(k^2\) ordered nonzeros yield at least \(k^2/2\) distinct unordered pairs.
Any witness after deletion has at most \(m/10\) such pairs in the first graph, since even \(n\kappa\log n\le m/10\).
The first graph takes finitely many values, so a witness can be selected before the second draw.
The independent count has mean at least \(4m\) and variance at most its mean, giving at least \(2m\) hits with probability at least \(1/2\) for large \(n\).
Thus one can mark \(m\) pairs present only in the second graph.
Conditioning on union and intersection leaves the exclusive pairs as independent fair choices.
Each removal covers at most \(e^{-c_0m}\) of the original conditional space, since \(1/10+\log((1+e^{-1})/2)<0\).
Every later witness vanishes in both orientations on at least one of the earlier marked pairs, because more than \(m/10\) marks have moved to its first graph.
The products of the selected oriented entries therefore give a triangular evaluation matrix with nonzero diagonal over \(\mathbb C\).
Factoring through \(q\) columns bounds its rank by the dimension of polynomials of degree at most \(2m\) in \(2qn\) variables.
The logarithm of this bound is \(O(n\log\log n)=o(m)\).
This proves summability uniformly over the conditioning and all witnesses, without enumerating deletion patterns.
Restricting a deletion to any smaller graph preserves its budget, so both conclusions pass to the larger independent edge probabilities.

The rectangle test forces an edge between any two disjoint \(k\)-sets.
By (3), every surviving part after \(p\le\beta n\) vertex deletions has more than \(4k\) vertices.
If all components are smaller than \(k\), grouping them to reach between \(k\) and \(2k\) vertices gives a forbidden empty cut in an induced graph.
In a bipartite graph the same grouping on one side must contain all but fewer than \(k\) vertices of the other side, forcing the reverse forbidden cut.
Consequently one component leaves fewer than \(k\) vertices on each relevant side.
For the remainder, expansion bounds its size by \(p/L\) in the induced case and its larger side by \(p/(L-1)\) in the bipartite case.
This gives the component bound, connectivity for \(p\le6h\) and nonbipartiteness in the induced case since every independent set has size below \(2k\).

### From the differential count to two free sites

One can specialize to complex values while preserving any prescribed finite list of nonzero rational entries and minors and avoiding poles.
This specialization extends both the rank test and strict expansion to \(F\).
Strict expansion on lines excludes a common noise kernel for \(q>1\), and the transpose argument gives full noise image span.
For \(q=1\) noise activity suffices.

The \(u\)-variations span \(\ker M\) and \(dt\) is onto.
Thus \(\operatorname{rank} A_x=\operatorname{rank}dx-r\), giving exactly \(c=a+r\).
If the basis selection ends at zero span, the support has at most \(q^2k<\beta n\) sites.
For a color active on at least a \(1/g\) fraction of them, the distinct outside neighbors give more independent single-site columns of \(A_x\) than the \(q\) rows per support site available to \(dx\).
If the surviving span is nonzero, \(k\) deficient rows against the retained \(k\) bases in one color would give a witness of rank at most \(q\) with at least \(k^2\) off-diagonal nonzeros.
Each chosen functional vanishes on its neighbors among the basis sites, and the reverse entries vanish by zero extension since the row and column sets are disjoint.
The annihilator on \(V^I\) is consequently determined on the bases and the exceptional sites, yielding the stated lower bound \(b(|I|-sk-gk)\).

In the expansion of each \(x_i\) on \(I\), differentiating the coefficients gives a vector in \(U\), while varying the common basis costs at most \(qs\) dimensions in total.
For the quotient map \(\pi:F^q\to F^q/V\), every offset and variable term in \(\pi^{\oplus n}M(U^n)\) vanishes since \(B_jU\subseteq V\).
The remaining diagonal copies of \(\pi D|_U\) have joint rank \(nd\).
Intersecting \(M(U^n)\) with \(V^n\) thus costs \(nd\) dimensions, and the additional directions can raise this intersection dimension by at most \(qs+q(n-|I|)\).
If \(s<q\), combining these bounds with \(b+d\ge s+1\) yields
\[
 n\le (b+q)(n-|I|)+b(s+g)k+qs\le q(2q^2+q+g)k+q^2,
\]
contrary to (3).
Full span then gives \(c<\beta n\).

Independence of differential rows modulo \(dx_E\) gives algebraic independence over \(\mathbb C(x_E)\) by differentiating a relation of least degree.
All coefficient differentials disappear in the quotient, and characteristic zero gives a nonzero partial derivative of smaller degree.
In particular the specialization on fully selected sites \(J\) gives an upper bound on nullity.
The scalar coordinates used there jointly determine each \(z_i\) by full noise image span.
Treating them separately can only increase the dimension, and each of the \(h\) systems has at most one free scalar per component.
For a missing site with \(q\) neighbors in \(J\) in every color, the corresponding bases force \(z_i=0\) whenever \(z_J=0\).
For a fixed color, if \(s\) missing sites fail the count, their outside neighbors include at most \(p\) missing sites and at most \((q-1)s\) sites in \(J\).
Expansion then gives \(s\le p/(L-q+1)\).
With \(p\le a\), the displayed coefficient of \(p\) in the candidate is less than \(1/2\).
It follows that \(a,c\le2h\).

On \(R\) this argument now loses at most \(2h\) sites, giving connected systems and at least \(q\) available neighbors per color in \(J\cap R\) for each missing or outside site.
The resulting internal basis uses at most \(h\) parameters over \(\mathbb C(x_R)\).
Solving for an outside site uses a basis of columns from \(J\cap R\), so its matrix has coefficients in that field before solving the remaining parameter equations.
Each retained row uses at most two outside sites, and each further enlargement increases the integer deficit.
Hence \(E\setminus R\) costs at most \(2h+2a\le6h\) sites.
This leaves every color connected and nonbipartite on \(W\) and gives each site in \(E\) a neighbor there in every color.
For each basis vector separately, \(z_E^\nu\) and the coefficients \(T_i^\nu\) in \(z_i^\nu=T_i^\nu x_i\) for \(i\in W\) belong to \(K_0\).
The coefficient comparison in (6) therefore uses independence of one or two outside sites over \(K_0\) before taking \(F\)-linear combinations.
This order permits arbitrary \(v\in F^c\).
The crossing equations and injectivity of \(w\mapsto(B_j^{\mathsf T}w)_j\) prove injectivity of \(v\mapsto S(v)\).

### Gradients, proportionality and restoration

For a basis solution the variable terms in \(z^{\mathsf T}Mx\) vanish by (5).
Holding \(x_E\) fixed in \(z^{\mathsf T}Nx\) freezes \(z_E\) and the site matrices on \(W\).
Differentiation gives both cross terms of (7), with the transpose on \(N_{EW}\).
Projection of \(\operatorname{im}dx\) onto its \(E\)-coordinates gives codimension \(a-a_E\) for \(dx_W(\ker dx_E)\).
This yields (8), and the multiplier ratio in (6) changes the variable part of \(M^{\mathsf T}z\) on \(W\) to \(S(v)(Nx)_W\).
Thus an actual left kernel vector gives \(Gv=0\).
If \(Gv\) has entries in \(K_0\), its differential vanishes on \(\ker dx_E\).
Intersecting with \(\ker dv\) loses at most \(c\) dimensions of the outside image, even for a rational \(v\) depending on every variable.
On this intersection only \(H(v)dx_W\) survives on the right, giving \(\operatorname{rank}H(v)\le a-a_E+c\le4h\).

Even walks transport each \(S_iB_j\) by scalars independent of the solution.
An odd closed walk fixes the transpose sign of a nonzero product, since a second transposition squares the multiplier.
A multiplier outside \(\{1,-1\}\) therefore forces that product to vanish for all solutions.
Vanishing of an entire site would propagate to all sites by noise image span.
The same span \(\mathcal L\) of products occurs at each site and contains every off-diagonal block of \(H\).
A functional annihilating \(\mathcal L\) gives a diagonal scalar matrix that is a sum of at most \(q\) compressions of \(H\).
Its support has size at most \(4hq\), so at most \(q^2\) such functionals exclude at most \(4hq^3\) sites.
At each remaining site the symmetric projection in (11) keeps only the positive signs.
The half-coefficient shift preserves strict expansion, and the shifted drift and all noise coefficients send \(\ker S_i^{\mathsf T}\) into \(\ker S_i\).
Equal kernel dimensions and \(S_i\ne0\) force invertibility.

Comparing a second family at one invertible site and transporting by even walks gives \(\widetilde S_i=US_i\).
The common signs give \(US_iB_j=S_iB_jU^{\mathsf T}\), canceling every off-diagonal block of \(\widetilde H-\widehat U H\).
At most \(8h\) diagonal blocks can survive.
Since \(|W|\ge q\tau n-6h\), a site outside both exceptional sets exists for large \(n\).
There the same intertwining holds for \(D_i\).
For the tuple \((D_i,B_1,\ldots,B_g)\) strict expansion applied to the image and kernel in an endomorphism pair forces both maps to vanish or both to be invertible.
Over \(\mathbb C\), subtracting an eigenvalue of the first map times the identity from both maps makes the first singular, so the shifted pair vanishes.
The complex linear equations extend to \(F\) without increasing the solution dimension.
This proves proportionality under (10).
For (2) on all sites \(H=0\), so every site is invertible for every nonzero solution.

Injectivity and proportionality give \(1\ge\dim\ker G\ge r+a_E\ge1\), hence \(r=1\) and \(a_E=0\).
The same rank bound for \(Gv\in K_0^{q|W|}\) forces \(v\) into the kernel by comparison with a nonzero kernel vector.
Thus the full annihilator of \(dx_W(\ker dx_E)\), now \(\operatorname{im}G\), contains no nonzero constant column.
Differentiating a constant relation first there and then on \(E\) eliminates every coefficient.
Full row rank on \(E\) together with the outside independence gives algebraic independence at every pair.

Specializing the family from an actual left kernel vector preserves its noise equations, its vanishing rank minors and one nonzero entry.
Proportionality over \(F\) then permits a single rescaling to complex site matrices on \(W\).
The crossing equations and a complex left inverse of the joint transpose noise map recover complex matrices on \(E\).
Pairwise independence now gives the noise equations everywhere, and absence of constant relations gives \(SN+N^{\mathsf T}S^{\mathsf T}=0\) row by row.
The resulting alternating matrix has nullity one, so even rank forces odd order.
Conversely a nonzero solution at odd order makes \(SM(t)\) alternating and singular, proving both directions.

### Exact evaluation and the endpoint

Free injectivity excludes a shrunk subspace by the trace dimension of its image.
Splitting at tight subspaces preserves absence of shrinkage on restrictions and quotients, leaving strict blocks and nonzero noiseless scalar factors.
After conditioning, induction on the independent atomless real coordinates gives zero probability of a root for any nonzero determinant polynomial, even with complex coefficients.
The common graph event is measurable on a finite graph space, and the linear tests are measurable by minors.
The factorization uses the original colors, and finite unions of null events suffice even for dependent blocks.
Consequently the true singularity probabilities exceed \(p_n\) by at most a summable error and \(p_n=0\) on even sizes.
Summability suffices under every coupling by the tail union bound, and divergence yields infinitely many failures under independent sizes by the product bound.
For some coupling, convergence of the probabilities to zero is necessary by bounded convergence and sufficient by the shared uniform threshold construction using the true probabilities and the two restricted one-size laws.

For a bounded free inverse, forms at sites with diagonal data tending to zero would have a nonzero normalized limit on a fixed odd block with fixed signs.
Strict expansion makes this limit invertible.
Negative transpose signs correspond to auxiliary real symmetric colors and positive signs to purely imaginary skew colors with zero diagonal.
One such block makes the entire auxiliary pencil singular in every odd size, contrary to the bounded-inverse exclusion for the full pencil.
For the resulting fixed \(\eta>0\), (D-trunc) bounds the sum of exceptional site probabilities by \(o(n)\) via division by \(\min(1,\eta^2)\) and a sum over colors.
Independence across diagonal sites thus bounds \(p_n\) by \((o(n)/n)^n\).
With centered unit-variance raw uppers and (L-off), eventual exactness removes the event restriction in the cited planar weak convergence result.

In the scalar example the normalized upper entries are bounded by \(\sqrt{3/(np)}\to0\) and the exceptional diagonals contribute only \(\lfloor n/\log n\rfloor/n\) to (D-trunc).
One isolated prescribed site gives a zero row regardless of parity.
Since \(np^2\to0\), the expected count is asymptotic to \(n^{1-\lambda}/\log n\).
The shared incident edge gives precisely the factor \(1/(1-p)\) in the distinct-pair contribution to the second moment.
The lower bound is of order \(\min(1,n^{1-\lambda}/\log n)\), whose sum over even sizes diverges through the endpoint \(\lambda=2\).
This excludes a uniform summable exception at and below that fixed constant already without deletions.

### Source and dependency scope

The direct external input for the partition is correctly identified and applicable as checked above.
I checked the sparse adaptations of the cited algebraic and counting arguments directly.
I used the recorded Gaussian exclusion argument and the fixed planar theorem at their indicated scopes, checking the input conventions and implications here.
This finding gives no separate audit of the underlying Gaussian norm convergence theorem, the full planar proof or their source chains.
I found no unresolved source issue for the uses in this candidate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0598_v1.md#statement) | Entire uniform criterion including deletions, offsets, nonzero multipliers, kernel claims, denominator conclusions and sharp fixed constant. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0598_v1.md#argument) | Whole argument from both deterministic properties and component estimates through sampling, exact evaluation and sharpness. |
| [Finding](#finding) | [First count](../../claims/Yin_C_F0598_v1.md#first) | Differential identity, disjoint bases, annihilator, projection and deficit. |
| [Finding](#finding) | [Bounded deficit](../../claims/Yin_C_F0598_v1.md#bounded) | Specialization, connected components and deficient neighborhoods. |
| [Finding](#finding) | [Reference sites](../../claims/Yin_C_F0598_v1.md#reference) | Field of coefficients, enlargement, independence and injectivity. |
| [Finding](#finding) | [Gradients](../../claims/Yin_C_F0598_v1.md#gradient) | Both offset terms, actual left kernel and rank cost over the reference field. |
| [Finding](#finding) | [Uniqueness](../../claims/Yin_C_F0598_v1.md#uniqueness) | Walks, compressions, drift shifts and scalar comparison. |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_F0598_v1.md#restore) | Constant relations, specialization, all sites and parity. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_F0598_v1.md#sampling) | Summable degree tails, labeling, expansion, monotonicity and deletion allowance. |
| [Finding](#finding) | [Sampled rank](../../claims/Yin_C_F0598_v1.md#sampling-rank) | Conditional counting and polynomial dimension bound. |
| [Finding](#finding) | [Denominators](../../claims/Yin_C_F0598_v1.md#domain) | Conditional laws, both coupling criteria, bounded inverse and planar implication. |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_F0598_v1.md#sharp) | Scalar example, moment hypotheses and divergent even-size bound. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Finite denominator question only. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, (D-trunc), (L-off) and coupling conventions. |
| [Finding](#finding) | [Strict expansion](../../claims/Yin_C_F0424_v1.md#statement) | Tuple definition including drift. |
| [Finding](#finding) | [Pairs of maps](../../claims/Yin_C_F0424_v1.md#pairs) | Two-sided noise coverage and scalar endomorphisms. |
| [Finding](#finding) | [Complete graphs](../../claims/Yin_C_F0595_v1.md#statement) | Dense comparison and multiplier convention. |
| [Finding](#finding) | [Dense first count](../../claims/Yin_C_F0595_v1.md#first) | Differentiation and annihilator argument as adapted. |
| [Finding](#finding) | [Dense parameters](../../claims/Yin_C_F0595_v1.md#parameters) | Rational dependence and pairwise coefficient tests as adapted. |
| [Finding](#finding) | [Dense second count](../../claims/Yin_C_F0595_v1.md#second) | Gradient and left kernel comparison. |
| [Finding](#finding) | [Fixed gradient](../../claims/Yin_C_F0596_v1.md#gradient) | Additional differential constraints and their extension to the reference field. |
| [Finding](#finding) | [Local lemma](../../literature/pdf/MT10--arxiv-v3.pdf#page=1) | MT10, arXiv:0903.0544v3, Theorem 1.1, statement and hypotheses only. |
| [Finding](#finding) | [Product evaluation](../../claims/Yin_C_F0498_v1.md#words) | Polynomial dimension comparison as adapted to exact zeros. |
| [Finding](#finding) | [Strict flag](../../claims/Yin_C_F0385_v15.md#blocks) | Trace dimension and splitting at tight subspaces. |
| [Finding](#finding) | [Compactness](../../claims/Yin_C_F0595_v1.md#probability) | Small diagonals and coupling implications. |
| [Finding](#finding) | [Odd obstruction](../../claims/Yin_C_F0385_v17.md#statement) | Auxiliary sign and diagonal conventions. |
| [Finding](#finding) | [Bounded inverse](../../claims/Yin_C_F0394_v1.md#parity) | Applied exclusion for the entire fixed pencil. |
| [Finding](#finding) | [Planar theorem](../../claims/Yin_C_F0592_v1.md#statement) | Event-restricted weak convergence with eventual exactness, at statement and applicability depth. |
