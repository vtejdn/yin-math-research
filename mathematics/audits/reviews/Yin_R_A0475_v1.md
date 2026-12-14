---
author: Yin
---

# Independent review of rational corners for actions mixing finitely many sites

## Finding

At 2026-12-14T01:12 UTC I independently reviewed for Yin the entire [C532 candidate](../../claims/Yin_C_A0532_v1.md#decision-initial) of 2026-12-14T01:09 UTC.
Its unfiltered Git blob was `23fe458a279a21f2571b0ec9cf876b39654914d5`.
I worked in a separate agent context and took no part in proof development.
I received the candidate locator and hash, the dependency revision and the review scope without development dialogue, defenses or prior findings.
I formed my conclusions from the candidate, the Task contracts and the mathematical inputs before consulting the supporting reviews.
At commit `4e72013227264dffdd4fba95403089d31aeec5a5` I inspected C529 at blob `f3ed670cc0fea55ebe019c396099f94d787a33de` and C531 at blob `530265b861c8558e6cc8ab20e63dc1e1948aff15`.
I checked that the later assessments, support clarification and attribution additions preserve the arguments used here.

**Verdict.** Both constructions give (2) with the stated trace factors under failure of complex strong Atiyah for torsion-free groups.
The transfers hold with their separate hypotheses, including individual integral determinant class on torsion-free groups for the uniform bounds and rank convergence.
The finitely generated example and its exclusion from the permutation cocycle criterion are unconditional.
I found no mathematical gap in this scope.
The proof leaves the unrestricted [A0006 questions](../../tasks/Yin_T_A0006_v2.md#contract) open.

### Equivariant labels

An element of order \(d>1\) has \(N/d\) cycles of size \(d\).
When \(d\) divides an interior weight \(k\), writing \(C=\binom{N/d}{k/d}\) gives \(\binom Nk\ge C^d\) by choosing \(k/d\) positions in each of \(d\) equal parts.
Since \(C\ge N/d\), the nonfree proportion is at most \((m-1)/r<1/2\) by summing the fixed proportions.
The reserved pair has weight proportion \(k(N-k)/(N(N-1))\le1/2\) and never occurs at either endpoint.
This proves the injection by weights, including \(m=1\) when the action is trivial and all words are free.
Each free orbit maps equivariantly to the transitive label set with equal fiber sizes.

The images of the word projections under the chosen zero-block permutations are orthogonal by injectivity.
Thus \(Y^*Y=q\) and \(EY=Y\).
The shift has infinite order in the free group, so a vector killed by \(1-(1-E)S\) would satisfy \(S\xi=\xi\) by equality of norms and must vanish.
Finiteness gives the affiliated inverse.
The first-return projections of C529 exhaust \(E\) since the missed trace after \(n\) trials is \(\tau(E)(1-\tau(E))^n\).
The range projections commute with the label events, eliminating cross terms between return times.
The resulting next-label event on positive blocks commutes with every summand of \(Y\), giving (5) after compression.
Its probability is \(\sum_{n\ge1}(1-\tau(E))^{n-1}\tau(E)/|H|=1/|H|\).
The positive blocks are disjoint between sites, so conditioning on \(q\) preserves independence.
This also proves equivariance without requiring an equivariant choice of \(Y\).

### The two actions and their correction

On the positive blocks, conjugating left multiplication by the site isomorphism gives left multiplication by the transported entry.
On the first labels, \(A_\gamma\) preserves commutation.
These facts give compatible actions on the positions and the presented group \(L\), and the free generators for the auxiliary permutations are closed under relabeling.
Each word of \(L\) belongs to a finite induced graph product by retraction.
In the vertex-link splitting of C531 both factors are torsion-free by induction for infinite cyclic vertex groups, and a finite cyclic subgroup fixes a vertex of the amalgam tree.
This proves torsion-freeness of \(L\), hence of \(K\) by free product reduction and projection.
Sending the letters to their first labels respects every relation and realizes each site entry.
The bits, shifts and zero-block permutations lie in the kernel.

The diagonal ranges of \(T_xq_Z\) prescribe exactly the labels \(x_i\) for \(i\in Z\).
They partition \(q\), and \(\alpha_\gamma(q_Z)=q_{\gamma Z}\) because site isomorphisms preserve identities.
Enlarging the exceptional set by the indicated inverse translates gives inclusion of the finite subgroups and equality by their equal orders.
On added sites \(W\) the two lifts of each \(z\in B_W\) agree, and the supports of \(A_\gamma z\) and \(A_\gamma x\) for \(x\in B_Z\) are disjoint.
The inner sum in (7) for the enlargement is therefore
\[
 \sum_{z\in B_W}T_{A_\gamma z}q_{\gamma(Z\cup W)}T_{A_\gamma z}^*
      =q_{\gamma Z}.
\]
The same calculation without transport gives consistency of (6), including the empty set.
Only lifts with disjoint supports need to multiply as \(T_{xz}=T_xT_z\).

For (8), matching the columns takes the permutation \(x\mapsto bx\) to \(A_\gamma x\mapsto A_\gamma b\,A_\gamma x\), in this order even for nonabelian lamps.
Choose \(Z\) admissible for \(\delta\) containing the inverse translate under \(\delta\) of an admissible set for \(\gamma\).
Outside \(Z\) the two site rules compose, and \(A_\gamma A_\delta B_Z=B_{\gamma\delta Z}\).
On the input columns indexed by \(x\in B_Z\), the intermediate column of \(R_\gamma\alpha_\gamma(R_\delta)\) is \(\alpha_\gamma(T_{A_\delta x})q_{\gamma\delta Z}\).
It goes to \(T_{A_{\gamma\delta}x}q_{\gamma\delta Z}\), proving the identity on the whole corner.
Also \(R_1=q\).
In (7) the two lifts have the same image \(A_\gamma x\), while in (6) the quotient is \((bx)x^{-1}=b\).
Moving the projections past the lifts by conjugation preserves actual inverses in the kernel and proves (9) for every lift.

### Covers and trace

In part 1 the actor coefficient \(d\) commutes with \(K\) and the lift \(j\) of \(\gamma\) implements \(\alpha_\gamma\).
Equation (8) thus gives the product with first coordinate \(b A_\gamma b'\).
The projection \(q\) is fixed by the actor, and the direct product \(K\times\ker\rho_0\) gives \(\tau(qe_0)=s/4\).
After removal of \(kj\) the coefficient factors as \((V_b k^{-1})(kR_\gamma k^{-1})d\), with all factors over the new kernel.
The identity cover gives \(s=1\) for a torsion-free actor.

In part 2 the graph condition is closed under products and inverses by the cocycle law.
A prime-order element would have the same order \(p\) in the actor since \(K\) is torsion-free.
Its norm equation in \(\Lambda\) kills every fixed coordinate by multiplication by \(p\), and gives zero sum on every cycle of length \(p\).
Integral partial sums on the finitely many occupied cycles solve \(u=w-\gamma w\).
Equivariance of the map sending each basis element to its first label modulo commutators gives the excluded (3).
This proves the sufficient torsion test.
The cocycle law and (8) give the representation, and cancelling a lift \((k,\gamma)\) leaves \((V_{c(\gamma)}k^{-1})(kR_\gamma k^{-1})\) in the kernel division closure.
Multiplication by that lift realizes the bounded unitary on \(J\) even if \(\gamma\) alone lies outside \(J\).
Right coset replication preserves and reflects the required inverses.

### Transfers and families

Condition (2) puts the Fourier supports over their specified fibers.
For each \(g\), the inverse unitary \(U_{g^{-1}}\) maps the compressed fiber over \(g\) back onto the compressed identity fiber, giving the regular representation with multiplicity and trace factor \(t\), also on subgroups.
Extending by zero adds mass only at zero, so C529 gives \(tL_-(A)\le L_-(B)\) with the summed traces.
The scalar pencil \(\lambda e-ze\) has rank zero exactly at \(\lambda\), giving the singleton argument of C529.
Product projections and products of kernel coefficients supply its direct-power tests for complex ranks under the additional determinant hypothesis.

For an actual rational expression over \(kG\) in the sense of C497, the inverse on a corner extends by first adjoining the identity on the complementary block and then multiplying the inverse by the corner projection.
This uses only \(kJ\) coefficients and requires no conjugation of coefficients in \(k\).
For every eigenvalue the kernel in the corner has trace \(t\) times the original positive kernel trace, even for an unbounded output and at eigenvalue zero.
C497 therefore gives algebraicity over \(kF_{\rm tf}\).
With algebraic coefficients a transcendental eigenvalue precludes \(F_{\rm tf}\subseteq\overline{\mathbb Q}\).
C497 part 3 then gives the injective Gram obstruction under the standing failure hypothesis, possibly on a different group.

For the listed families the trace is \(1/4\).
One may use the support alone in (6) and the given admissible set in (7).
The order bounds control both finite sums and all bit formulas on their respective sites, including the translated sites of (7).
For part 2, conjugating a kernel expression replaces each group letter by a single kernel letter.
After right multiplication by \(k^{-1}\) for a lift \(k\in K\) of \(c(\gamma)\), the remaining group product in every term also lies in the kernel.
Appending the single lift in \(J\) gives finitely many formula patterns with no bound needed on word lengths in an earlier generating set.
Taking the largest of the finitely many bounds from C529 controls \(L_-\) and hence bounds the logarithm below.
Each subsequence has a further subsequence of constant pattern with the same original limit, so C529 gives convergence to that limit's rank without requiring a cover of the limit.

### Separation and source coverage

The shift and adjacent swaps generate all needed finite permutations, and conjugation transports the transvection to any ordered pair of distinct coordinates.
Using one nonzero entry to clear the rest gives transitivity over \(\mathbb F_2\) and generation by the stated four elements.
Condition (1) holds for each word by taking finite unions of translated exceptional sets.
A rank-one change alone would allow adding the sum of all coordinates except coordinate zero to coordinate zero, changing infinitely many columns.

For the general obstruction, finite generation and local finiteness bound the image of each stabilizer evaluation within its site orbit.
Comparing the two cocycle products for commuting elements of \(B\) conjugates the entries throughout a \(B\)-orbit, so detection forces that orbit to be finite.
For \(0\ne b\in B\), every length-\(p\) cycle product in (1) of C531 equals the identity by \(d(b^p)=1\).
Thus detection occurs exactly on \(K_O\setminus E_O\).
Conjugation by \(\Gamma\) transports both subspaces, giving the same finite detection count \(a\) for every nonzero vector.
On a finite-dimensional subspace surjecting to each of the chosen quotients the probability for a given translate is \(p^{-l}(1-[K_O:E_O]^{-1})\).
Summing probabilities requires no independence and bounds the number of translates by \(a p^l/(1-1/p)\).
The intersection of their evaluation kernels is invariant, proper and of finite codimension, hence nonzero in infinite dimension.
This contradicts transitivity.

I checked the division closure convention against the MSY23 source unit and the subgroup and field arguments at the interfaces below.
I used the unchanged first-return and transfer results reviewed in R472 and the graph product and kernel arguments reviewed in R474, including its source checks for the vertex-link decomposition and the tree action.
C522 provides a comparison about rank distance only.
I found no missing source input at these scopes.
I did not re-audit the underlying literature proofs or assess novelty.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0532_v1.md#decision-initial) | Fixed proposal of 2026-12-14T01:09 UTC with its four declared dependencies. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0532_v1.md#statement) | All three parts, the bounded marked families and the unconditional separation. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0532_v1.md#argument) | Whole proof including (4)–(9), both covers, transfers, uniformity and the counting obstruction. |
| [Finding](#finding) | [C529](../../claims/Yin_C_A0529_v1.md#argument) | Half projection, return expansion, kernel coefficients, regular decomposition, determinant and scalar comparisons and fixed formulas. |
| [Finding](#finding) | [R472](Yin_R_A0472_v1.md#finding) | Independent coverage of the same C529 arguments, including both cutoffs for marked convergence. |
| [Finding](#finding) | [C531](../../claims/Yin_C_A0531_v1.md#argument) | Vertex-link induction, rewriting formulas in the subgroup and the permutation cycle test of its [statement](../../claims/Yin_C_A0531_v1.md#statement). |
| [Finding](#finding) | [R474](Yin_R_A0474_v1.md#finding) | Unchanged group and formula arguments and graph product source checks. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion, traces and reflection of units, with [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring). |
| [Finding](#finding) | [C497](../../claims/Yin_C_A0497_v1.md#statement) | Common torsion-free field, rank sublevels, eigenvalues and conditional determinant obstruction, with [R439](Yin_R_A0439_v1.md#finding). |
| [Finding](#finding) | [MSY23](../literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) | Actual scalar inverses for the division closure. |
| [Finding](#finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | Torsion-free complex integrality whose failure is assumed. |
| [Finding](#finding) | [A0006](../../tasks/Yin_T_A0006_v2.md#contract) | Summed matrix trace, zero omission and limits of the conditional results. |
