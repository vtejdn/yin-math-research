---
author: Yin
---

# Independent review of the two scalar tests by central conditional expectation

## Cyclic tests

At 2026-12-12T23:16 UTC I completed an independent mathematical review for Yin of the whole [worktree candidate dated 2026-12-12T23:12 UTC](../../claims/Yin_C_A0403_v1.md#decision-cyclic-tests).
I was a separate review agent with no role in developing the proof.
I received the fixed claim, the assignment and the research objective without drafts, development dialogue, defenses or prior verdicts on this argument.
I reconstructed the proof and reported initial findings before consulting the earlier reviews of its inputs.
The [statement](../../claims/Yin_C_A0403_v1.md#statement) follows from the [argument](../../claims/Yin_C_A0403_v1.md#argument) in all the stated cases.
The source qualification below concerns a probability estimate unused in the proof.

### Height blocks and the two necessary conditions

The right cosets for a subgroup inclusion carry copies of its left regular operators, preserving the trace at the identity, spectral supports and inverses between supports.
The shear in the extra coordinate has inverse given by subtracting the height.
Consequently it takes the generators of \(\mathcal S_J\) to central Laurent polynomials over \(M_J\), and preserves the operations generating the regular closure.
By trace \(L^2\) continuity its \(n\)-th coefficient on the bounded input \(T\) is \(y^n f_n\).
Acting on height \(-i\) gives (6) on a dense set of bounded input vectors and then on the entire summand by boundedness.
The central block has entries \(y^{i+j}f_{i+j}\), so the two diagonal unitaries give \(y^i f_{i+j}y^{-i}\) in the indicated order.
The resulting rank agrees with the subgroup rank, including for the inclusion \(B\subset B\times\langle x\rangle\).

I checked the required parts of the [Laurent proof](../../claims/Yin_C_A0402_v1.md#necessity-from-a-system-with-auxiliary-variables) directly and compared the [independent review](Yin_R_A0344_v1.md#tree-tests).
The equations \(v=b^*t,\ b^*(bv-u)=0\) impose \(v=b^{[-1]}u\) on affiliated columns, since \(v\) is in the initial support and \(bv\) is the final support applied to \(u\).
Thus the auxiliary system for the graph uses finitely many Laurent coefficients even when intermediate entries are unbounded.
Projection of its Hilbert kernel onto the inputs has dense range by surjectivity on affiliated columns, and the bounded output relation holds on that kernel.
Subtracting the dimension of the kernel with input zero therefore leaves \(d\).
For \(L=N+1\) consecutive heights, the restricted image lies in \(L+w\) heights if the system has width \(w\).
Compressing the global range projection of trace \(\rho\) bounds this image dimension by \((L+w)\rho\), since each diagonal block has trace \(\rho\).
The same compression bounds the zero-input kernel dimension by \(L\) times its global dimension.
Subtraction leaves a closed input space of dimension at least \(Ld-w\rho\) whose outputs remain in the interval, by continuity on taking the closure.
Translation to \([-N,0]\) and allowance of \(d\) for the overlapping height zero prove (7) with bound \(w\rho+d\), without orthogonality.

With orthogonal final ranges, each contribution to an exterior output vanishes separately on this space.
Orthogonal initial ranges then give excluded dimension \(\sum_n\min(L,|n|)\operatorname{rk}_J(y^nf_n)\), at most \(w\rho\).
Monotone convergence gives (8) on the full algebra.
No sufficiency assertion for general coefficients is used.

### The first return

Each factor \(1-p+x^{\pm1}p\) is unitary by the two complementary projections.
Moving the second \(y\) left replaces the first \(p\) by \(p_1\).
Each later pair shifts the preceding indices by two, giving (9) with independent increments from disjoint pairs of lamps.
Their probabilities at \(1,-1\) are both \(q=\theta(1-\theta)\).
The term indexed by \(k\) in the return decomposition uses \(P_k\) first and \(Q_{n-k}\) on the next pairs, giving \(X=1+XF\).
Both series converge in norm and \(\|F\|\le1/7\), hence \(F=1-X^{-1}\).
The initial events are disjoint by first return.
After shifting by \(y^{2n}\) the final event ends at index \(-1\), and a shorter returning suffix would leave a proper returning prefix.
This proves disjointness of the final events as well.

The trace factors at every split.
Summing the resulting convolution for \(0\le t<1\) gives (10) since \(h-2qt=1-t>0\) and \(h^2-4q^2t^2=(1-t)(1-(1-4q)t)\).
Letting \(t\) increase to one gives total mass one.
For \(q>0\), \(1-(1-4q)t\ge4q\) since \(q\le1/4\), giving (11) also at \(N=1\).
The quantities \(\min(N,n)/\sqrt N\) converge pointwise to zero and are bounded by \(\sqrt n\).
The lower bound \(2\sqrt q\) after normalization therefore rules out a finite half moment.
Multiplication by \(r^n\) leaves each rank unchanged, and the heights are \(2n\).
Consequently (8) excludes \(F\), and inverse closure excludes \(X\).
At either endpoint of the trace interval faithfulness makes \(p\) trivial and \(c_p=y^2\).

### Two positive inputs and the comparison matrix

Taking adjoints gives \(ba=0\), so the joint spectral values at a site have at most one nonzero entry.
The product trace gives independence between sites for these spectral variables, even when \(H\) is nonabelian.
In (6) conjugation shifts the \(i+j\) sites to \([-i,j-1]\), giving (12) with separable nonzero scalar factors.
The entries lie in an abelian von Neumann algebra, so the matrix range projection is computed pointwise without a uniform bound on the inverses of nonzero spectral values.
On either side a nonconstant new factor extends exactly one end of the degree interval by one with nonzero extreme coefficient.
The other terms belong to the previous span, and a constant factor leaves it unchanged.
Thus each list spans its full interval, and pairing opposite degrees gives one for degree zero and the two stated minima.
Only the two counts within each minimum need independence, which follows from the disjoint left and right intervals.
Adding the two expected minima to one gives (3), including \(N=0\).
The binomial variances give \(L^1\) convergence after division by \(N\) and hence the claimed slope.
It is positive exactly when both inputs are nonzero.
Otherwise the constant term of every product is one, giving \((1-ry)^{-1}\).

In (5) the bound on \(s\) gives norm convergence.
In a term of degree zero the two nonconstant monomials occur equally often, proving (13) also at \(\lambda=0\).
For \(\lambda>0\) the Gram form is positive definite since a polynomial vanishing almost everywhere on the cosine parametrization vanishes on an interval by continuity.
For \(\lambda=0\) its rank is one.
The spectral measure under the unnormalized trace has total mass \(d\) and mass \(\operatorname{rk}_H A\) on \((0,\infty)\), giving \(d+N\operatorname{rk}_H A\), including \(A=0\).
The scalar example over the trivial group violates (7) for the direct product.
Its two opposite coefficients are both nonzero at the same site, outside the hypothesis of (2).

### Coefficients and quantifiers

The exceptional outputs are inverses of rational group-ring elements in \(W\).
Every listed target maps into \(\mathcal S_G\) by preservation of ordinary or relative inverses.
This proves every replacement in (1) and (2).
Before expectation \(\|rc\|\le3/8\), and the algebraic formulas over the corresponding lamps require only the inverse of an actual unit.
The shift and a finite generating set at the origin generate \(W\).
The restricted base is a directed union of finite products, and the two cyclic extensions preserve torsion-freeness and amenability whenever present.

I checked [Lück and Linnell, arXiv v3, pp. 9–10](../../literature/pdf/LL18--arxiv-v3.pdf#page=9), Definition 2.2 and Theorem 2.3(3), with \(F=\mathbb C\) and torsion-free \(H\).
The displayed inclusions and the theorem use \(D\) for the division closure.
Group inversion intertwines the left and right regular representations with inverse group labels, and taking adjoints of rows converts the right matrix equation to a left column equation for the adjoint matrix.
The kernel module has the trace of the corresponding Hilbert kernel projection as dimension, since the bounded columns in the kernel are exactly its image on bounded columns.
Thus the theorem gives the stated criterion for all rectangular matrices with the unnormalized trace.
I accept this established theorem without a new proof audit.
If the division closure is a division ring, its adjoint stability makes it already regular with only trivial projections.
Otherwise a nonzero nonunit there has nonzero kernel by inverse closure and finite-trace polar decomposition.
Its range is nonzero too, so \(1-d^{[-1]}d\) has trace strictly between zero and one and lies in the regular closure.
This verifies both fixed-group tests, including the complementary pair.

I checked the following unchanged inputs against their exact independent findings.

* A matrix or zero product uses a finitely generated subgroup, preserving nullity by right-coset replication and preserving algebraic products by inclusion.
  For a universal failure of integrality, [the range theorem](../../claims/Yin_C_A0248_v2.md#statement) and [its review](Yin_R_A0201_v2.md#all-real-nullities) apply to the singleton \(\{1/2\}\).
  Its exact projection lies in the rational division closure of a possibly different finitely generated torsion-free group.
  This implication uses the unrestricted class, since the free factors in the projection construction give no amenability guarantee.
* In (4) the two \(\ell^1\)-norms are at most one for every allowed \(m\), and \(u^*(uv)v^*=0\).
  Faithfulness detects the vanishing of the original factors, and the geometric series converges even in \(\ell^1\) since \(3r<1\).
  Coefficient restriction is contractive there.
  The [alternation argument](../../claims/Yin_C_A0096_v1.md#an-integral-annihilator-on-a-direct-power) and [its review](Yin_R_A0132_v1.md#whole-finding) give both signed factors on a finite direct power by disjoint multiplicity classes.
  That power preserves the group hypotheses.
  The [amenable equivalence](../../claims/Yin_C_A0001_v2.md#finite-scalar-descent-and-a-complete-conditional-kernel-witness) and [its review](Yin_R_A0002_v2.md#whole-argument-finding) apply already on each amenable \(H\).
  Restricting to signed pairs uses the quantifier over the whole class.
* The [unrestricted criterion](../../claims/Yin_C_A0131_v1.md#statement) has [independent coverage](Yin_R_A0172_v2.md#whole-finding) beyond its original self-review.
  For any finite generating set of either group, a solution passes through the two \(L^2\) tensor factors to the tensor product balanced over the group algebra.
  Cancelling the exterior units gives \(1\otimes X=X\otimes1\) there for the same \(X\), hence regular-closure membership by the dominion argument.
  Thus the excluded outputs cannot witness failure of deletion in [A0003](../../tasks/Yin_T_A0003_v3.md#contract).

For \(C_2\) the two complementary projections have \(\ell^1\)-norm one each, giving the bound four for the product.
For \(\mathbb Z\) the semicircle gives the same parameter, but the Laurent fraction field is already regular and contains no such indicator.
Neither example resolves [A0001](../../tasks/Yin_T_A0001_v1.md#contract) or [A0002](../../tasks/Yin_T_A0002_v1.md#contract).

### Sources and limits

I checked [Grünbaum and Velázquez, arXiv v2](../../literature/pdf/GV17--arxiv-v2.pdf#page=16), Definition 2.2 and Theorem 2.5 on pp. 16 and 18.
Compression to \(x\)-height zero on the regular Hilbert space gives the expectation acting on \(\ell^2(W)\).
With \(T=c_p\) both resolvents in the source exist by the norm bounds, and its equation (26) gives \(F=r f_P(r)\), consistent with the direct decomposition.
I checked [Pete, arXiv v5](../../literature/pdf/Pet08--arxiv-v5.pdf#page=6), Theorem 1.1, the walks preceding (1.1), Section 2 and the first biased model on reprint p. 30.
Two consecutive signs after alternation, summed and divided by two, give a difference of independent Bernoulli variables, as required in (9).
The uniform positive lower bound for \(\mathbb P(\mathcal A_N)\) asserted for all \(N\ge2\) on [reprint p. 9](../../literature/pdf/Pet08--arxiv-v5.pdf#page=9) fails at \(N=2\).
Indeed \(X_2>\sqrt2\) forces \(X_2=2\), so \(X_4\ge0\) contradicts \(X_4<-2\sqrt2\).
Neither that estimate nor a contour theorem enters this proof.
I make no finding on the contour theorem itself.
I accepted the recorded MSY23 and JZ19 foundations at the scopes below without re-auditing the original papers.
No unresolved input affects the stated equivalences.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Cyclic tests](#cyclic-tests) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Cyclic tests](#cyclic-tests) | [Statement](../../claims/Yin_C_A0403_v1.md#statement) | Both scalar tests, the return law, all rings, the exact ranks and limits, the group and coefficient quantifiers and the finite-rank consequence. |
| [Cyclic tests](#cyclic-tests) | [Argument](../../claims/Yin_C_A0403_v1.md#argument) | Whole proof (6)–(13), all implications, comparisons, examples and source interfaces. |
| [Cyclic tests](#cyclic-tests) | [First moment](../../claims/Yin_C_A0402_v1.md#first-moment-test) | Necessity at the identity projection for a bounded series with both orthogonality conditions. |
| [Cyclic tests](#cyclic-tests) | [Auxiliary system](../../claims/Yin_C_A0402_v1.md#necessity-from-a-system-with-auxiliary-variables) | Equations (4)–(6) on a translated interval before any orthogonality assumption and the subsequent excluded dimensions. |
| [Cyclic tests](#cyclic-tests) | [Division closure](../literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) | Closure under inverses of actual affiliated units. |
| [Cyclic tests](#cyclic-tests) | [Affiliated rank](../literature/MSY23/Yin_U004.md#msy23-u004) | Polar supports, invertibility and unnormalized trace ranks. |
| [Cyclic tests](#cyclic-tests) | [Relative inverses](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Generation of the regular closure by inverses between supports. |
| [Cyclic tests](#cyclic-tests) | [Subgroup representation](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace, supports and inverses under inclusion. |
| [Cyclic tests](#cyclic-tests) | [Independent lamps](../../claims/Yin_C_A0164_v1.md#independent-projections-at-the-lamps) | Product traces for finite families of spectral projections in distinct factors. |
| [Cyclic tests](#cyclic-tests) | [Division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18 Theorem 2.3(3) over the complex numbers on the given torsion-free group. |
| [Cyclic tests](#cyclic-tests) | [Projection range](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Part 2 for a singleton of trace one half in the unrestricted class. |
| [Cyclic tests](#cyclic-tests) | [Signed witnesses](../../claims/Yin_C_A0096_v1.md#decision-alternating-coefficients) | Part 1 for both signed factors in a finite direct power. |
| [Cyclic tests](#cyclic-tests) | [Amenable equivalence](../../claims/Yin_C_A0001_v2.md#decision-reviewed-complete-localization) | Complex domain property and matrix integrality on each amenable group. |
| [Cyclic tests](#cyclic-tests) | [Finite-rank criterion](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence for the same affiliated input with existential bounded fractions and finite-rank witnesses. |
| [Cyclic tests](#cyclic-tests) | [Renewal convention](../../ledger/Yin_L_A0017_v1.md#first-return-functions) | Compression and the factor of the parameter in the bounded specialization. |
