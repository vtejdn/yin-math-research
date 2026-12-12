---
author: Yin
---

# Independent review of the free group tree test and the rank-one obstruction

## One tree defect

At 2026-12-12T23:22 UTC a separate agent for Yin completed an independent review of the [working-tree version of the claim](../../claims/Yin_C_A0404_v1.md#decision-one-tree-defect) dated 2026-12-12T23:15.
I had no role in developing the argument.
I received the fixed target, the review scope, source locations and the research objective.
I formed my first findings from the claim, the relevant task contract and the original papers before consulting the earlier reviews of the inputs.
I saw no development dialogue or drafts.

I find the statement and the complete argument valid, including the two failures under the unrestricted reading of Linnell's English statements.
The rank identity itself holds for every basis.
The extra hypotheses distinguish the division closure from the class detected by either defect on an infinite basis.

### The two graphs

The [bounded fractions](../literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) exist by regularization on the respective sides.
For an arbitrary pair, the natural product \(s^{-1}a\) is closed because \(a\) is bounded and \(s^{-1}\) is closed.
Its graph is exactly the kernel of \([-a,s]\).
The space \(tH\) need only be a core for the closed product \(bt^{-1}\).
Consequently \((t,b)^{\mathsf T}\) has dense image in the graph, which suffices for rank comparison.
On the edge space, finite sums of graph vectors are dense in the [Hilbert sum of the graphs](../literature/Lin00/Yin_U003.md#statement-and-precise-domain-convention), including for uncountably many orbits.
The kernel description there imposes square summability of the second coordinates as well as the first.
The scalar coordinates of the lifted column and row are \((1,1)^{\mathsf T}\) and \([-1,1]\).

Composing the column for the first graph with the row for the transported second graph gives \(A\).
Reversing the roles gives \(B\), up to unitary identifications.
A bounded row has the same output dimension on the dense column image as on the graph when either dimension is finite, since a finite-dimensional image is closed.
Otherwise the two dimensions for that row are infinite in the stated convention.
This identifies the ranks of \(A\) and \(B\) by restricting each row to the orthogonal complement of its kernel in the corresponding graph.
Their values are respectively the dimensions of \(L\ominus(L\cap L')\) and \(L'\ominus(L\cap L')\).

The injective column has initial support equal to the identity and final support \(Q\).
Thus the unnormalized matrix trace over \(M\) of \(Q\) is one.
Right translations make this the sum of the two diagonal coefficients at each vertex.
The corresponding sum for \(Q'\) is one on each edge orbit and at the scalar graph.
For the common projection \(R\), the two diagonal sums for \(Q-R\) and \(Q'-R\) therefore agree pointwise.
Summing nonnegative terms compares their usual traces even when infinite, without subtracting infinite traces.
The two complementary spaces have zero intersection, and the orthogonal complement of their sum is exactly \(\ker(Q-Q')\).
Their dimensions add in the finite case, and an infinite one forces infinite rank.
This verifies (2) and independence of both numerical ranks from the fractions.
Replacing the scalar graph block changes the difference by a finite-rank term and preserves the entrywise test.
The numerical identity uses the actual scalar graph block.

### How the extra hypotheses bound the alphabet

I rederived (6) by following the farther endpoint under translation.
Only complete cancellation of \(w^{-1}\) changes the endpoint, from \(g\) to \(gj\) when the translating word is \(gw\) in reduced form.
The root column is \(\delta_e-T\).
In (7), every incomplete cancellation leaves a word ending in \(j^{-1}\), while complete cancellation gives a prefix without this ending.
The resulting columns are precisely the residuals spanning \(K_j\).
Right multiplication by \(j-1\) has zero kernel on \(\ell^2(G)\), since a fixed vector for right translation by \(j\) is constant on infinite orbits.
Thus \(\dim K_j\leq r\), making the span closed.
Deleting one more \(j\) prepends \(j\) to the removed suffix.
Counting nonempty suffixes gives (8) by nonnegative summation, and finite alphabet support leaves only finitely many finite-rank compressions.

For (9)–(10) the basis of the range can be chosen from actual columns, since their span is dense and finite dimensional.
For each fixed prefix \(g\) and chosen suffix \(w\), avoiding their letters and inverses ensures that the translated residual term ending in \(j\) contributes nothing at \(gs^n\) for \(n\ne0\).
The remaining coefficients there are \(-T_{gs^nw}\), also for the root column with empty \(w\).
Compression to the cyclic subgroup retains the Fourier coefficients on that subgroup and is norm contractive.
On \(C\), polynomial approximation thus gives continuous circle functions, with the nonconstant part bounded by twice the approximation error once \(s\) avoids the polynomial's letters.
The Abel means converge to evaluation at \(1\), giving the asserted limit with the actual constant coefficient restored.

Under the energy assumption, suffix deletion and one right translation preserve finite energy of each column.
For a fixed \(g\), the positive half of the slice has Hankel columns obtained by restricting \(K_s\) to \(gs^a\), \(a\geq0\).
Its squared Hilbert–Schmidt norm counts coefficient \(n\) with multiplicity \(n\).
As \(s\) varies outside the excluded finite set and \(n>0\) varies, the words \(gs^n\) are distinct and have length \(|g|+n\), so this norm tends to zero as \(s\) leaves finite sets.
The rank is at most \(r\).
The diagonal and the next upper diagonal give respectively all odd and all positive even indices.
Each absolute sum is bounded by the trace norm by testing against finite partial shifts with suitable phases.
This gives the bound \(2\sqrt r\,\|H\|_{\rm HS}\) and applies separately with \(s^{-1}\).

A nonsingular coordinate minor of the range basis stays nonsingular for the Abel functionals by (10).
For \(b(s-1)\) the symmetric partial sums telescope to \(b_{gs^{-N-1}}-b_{gs^N}\), which tends to zero.
Their Abel means have the same limit.
Hence \(K_s(s-1)\) is zero outside a finite set and injectivity gives \(K_s=0\) there.
Every letter of a supported word starts a nonzero residual.
Rank zero already gives \(T=1\) by the root column.

### Reduction and the bounded input

I checked [Duchamp and Reutenauer](../../literature/pdf/DR97.pdf#page=5), pp. 617–621, against the reconstructed [edge identity](../literature/DR97/Yin_U002.md#the-decisive-coefficient-identity), [inverse closures](../literature/DR97/Yin_U003.md#dr97-u003) and [realization](../literature/DR97/Yin_U004.md#dr97-u004).
Their zero scalar action changes the defect by a rank-one term, so it preserves finiteness.
Proposition 5 explicitly uses finite \(X\) on p. 618 to combine the bounds for separate letters.
Theorem 7 is formulated inside the reduced algebra.
For a bounded element of the von Neumann algebra the same conclusion follows from Propositions 5 and 9 applied to its coefficient vector, since equality at \(\delta_e\) determines a bounded left convolution operator.
In particular one need not assume reduced algebra membership in that step.

I reused the independent checks of the finite-alphabet argument in [DR97, U003–U004](../literature/DR97/Yin_U003.md#verification-facts-and-revisions-for-u003-u004) and of the repaired fraction argument in [Lin00, U004](../literature/Lin00/Yin_U004.md#independent-cross-review-performed) at their unchanged scopes.
The [minimal representation](../literature/DR97/Yin_U001.md#dr97-u001) has entries given by finite combinations of shifts, so all nonreduced words have zero matrix coefficient.
Square-summable recognizable coefficients have exponentially decaying squared homogeneous masses by the rational generating function argument.
The [homogeneous Haagerup estimate](../literature/DR97/Yin_U005.md#haagerup-inequality-accepted-for-the-analytic-chain) then gives summable operator norms.
This justifies the decaying matrix powers used in scalar elimination.
In the other direction the quotient by finite-rank operators removes the scalar defect of the unit.
For [Linnell's finite-basis result](../literature/Lin00/Yin_U002.md#lin00-u002) the lifted action preserves multiplication, and the rank-one corrections to addition and scaling preserve finiteness.
The compatible middle fractions cancel by addition of the defects.
These steps give the inverse-closed algebra containing \(D\) used in the bounded intersection.
None of these applications assumes the infinite-basis converse.

A scalar expression for an element of \(D\) uses only finitely many basis letters.
On right cosets the subgroup operator is repeated with identical spectral supports, so every required affiliated inverse exists in the subgroup and amplifies to the given inverse.
Boundedness also restricts, and compression to the subgroup recovers a bounded operator supported there.
Equation (6) makes the extra columns outside this free factor zero.
Thus the two finite-alphabet reductions work in opposite directions, and the empty basis reduces to scalars.

I checked the [Gram argument](../../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) directly for the matrices used here.
If \(L\) is invertible over \(C\), every leading principal block of \(L^*L\) is bounded below by \(\|L^{-1}\|^{-2}\).
Successive scalar Schur complements are units by block elimination and have inverses in \(D\) whenever the entries started in \(D\cap M\), which is adjoint closed.
Multiplying the inverse Gram matrix on the right by \(L^*\) gives \(L^{-1}\).
This works at every finite stage of matrix closure without a finite-generation assumption on \(G\).
For Linnell's formulation using a single group-ring matrix, the finite block realizations in the same argument keep all inverses over \(C\) for scalar expressions defined there.
This verifies all equalities in (3).

In (11) the range of \(b_0^{1/2}\) is the domain of \(u\) by spectral calculus, with the column giving an isometry for the graph norm.
The lower right entry follows by polar decomposition, including on the kernel of \(u^*\).
The upper left entry has an affiliated inverse, so extracting \(u\) from the first column and applying (2) proves both graph tests.
For \(u\in D\), the regularizers \(s=(1+uu^*)^{-1}\), \(t=(1+u^*u)^{-1}\) and \(su=ut\) all lie in \(D\cap M=S\).
This also verifies both surviving fraction assertions for arbitrary bases.

### Classification and the length threshold

With the identity scalar action the defect of a scalar unitary has exactly one nonzero column unless the unitary equals \(1\).
Faithfulness gives this scalar case whenever \(|\tau V|=1\).
Otherwise the root column \(f\) is nonzero.
The letter columns are \(r_j(f)-P_jf\), giving precisely (12) with \(p_j=-f_j/c\).
For \(p_j=0\) the coefficients on tails ending in \(j\) repeat indefinitely and must vanish.
For \(p_j\ne0\) evaluation on words ending in \(j^{-1}\) excludes that inverse.
Iteration along a reduced word gives (4), and square summability permits at most countably many nonzero single letters.
The coefficient of \(f^*f\) at \(j\in J\) is \(q_j-p_jT=-cp_j\), giving \(q_j=\bar c p_j\) with the conjugation on the stated side.

Conversely, the increasing partial masses from (13) are bounded by \(q_j\).
Their limits solve the same equations by nonnegative summation.
The total deficit is \(q/T\) times itself and is finite, with \(q<T\) since \(c\ne0\).
Thus the exact masses hold even for countably infinite \(J\).
I used the established tracial [affiliated and square-integrable operator identifications](../literature/Miy26/Yin_U004.md#miy26-u004) and [normal functional identification](../literature/AP18/Yin_U003.md#l1-predual-interface).
Products of the coefficient approximants converge in \(L^1\) by Cauchy–Schwarz.
For distinct initial letters \(i,j\), removing the longest common prefix accounts for every pair giving \(v^{-1}w\) exactly once.
The two distinct ending indicators on that prefix have product zero.
The other terms sum to \(\bar p_i p_j(T-c-\bar c)=0\).
For nonempty words on \(J\) the sum is \((q_j-p_jT)L(w)=f_w\), with conjugate values on inverses and \(T\) at the root.
Normality and ultraweak density now give \(f^*f=f+f^*\).
The affiliated isometry \(1-f\) is bounded by polar decomposition, and finiteness makes it unitary.

For a supported suffix \(w\) the residual is \(L(w)r_j(f)\), giving the multiplier \(-p_jL(w)=f_w/c\) in (14).
All other nonroot columns vanish.
There is no cancellation between supported words, so the constant coefficient of each power is \(\lambda^n\).
For \(\lambda=0\) the negative moments also vanish by taking adjoints.
Finite \(J\) gives membership in \(D\) by the finite-basis criterion.
Infinite \(J\) precludes it by the single-letter coefficients.
The separate norm estimate is valid since \(2\operatorname{Re}p_j/|p_j|^2=T/q_j>1\), making the cyclic series continuous with value \(1\) at \(1\).
The trace and that evaluation give the asserted lower bound against every group polynomial.

For \(p_i=2^{-i}\) the total single-run weight is at most \(2/3\).
For \(0\leq\gamma<1\), the bound \((1-p)^{2(k-1)}\leq e^{-2p(k-1)}\) gives the weighted bound \(O_\gamma(p^{1-\gamma})\) after summing and multiplying by \(p^2\).
Summing over the choice of a marked run gives the convergent majorant in (5), including \(\gamma=0\).
At \(\gamma=1\) the single runs alone contribute \(\sum_i(2-p_i)^{-2}=\infty\).
Inversion preserves length, so the same example works for the unitary graph projection.

### Source comparison and scope

I compared the English introduction in [arXiv v1](../../literature/pdf/Lin00--arxiv-v1.pdf#page=2), pp. 2–4, with the indexed publisher PDF text of [J. Funct. Anal. 171 (2000)](https://doi.org/10.1006/jfan.1999.3526), pp. 117–119.
Both introduce a free group and a basis set \(X\) without an explicit finiteness qualification in those passages.
Both allow arbitrary amplification multiplicity and specify the identity on the scalar.
The definitions before Theorem 1.1 require both defects to have finite rank for every fraction pair for membership in \(R\), and for at least one pair for membership in \(R'\).
I used the English inverse defect, since the preprint's French synopsis reverses the order of the second term.
The subsequent question concerns sufficiency of the first defect.
Proposition 1.2 requires equality of restriction domains.
The application of Propositions 5 and 9 in the proof of Theorem 1.1 is visible on preprint p. 6 and in the journal text on p. 122.
The links back to the claim in [the journal comparison](../literature/Lin00/Yin_U004.md#journal-comparison-and-the-basis-size) provide no premise for its proof.

I inspected rendered pages 2–4 and 6 of the preprint and pages 617–619 and 621 of Duchamp and Reutenauer.
Journal page images were unavailable, so I draw no conclusion from the indexed text's apparent equality between \(tH\) and the domain on p. 117.
The preprint gives inclusion and the graph argument only needs that inclusion and graph density.
The bounded counterexample has full domains.
The rooted edge bijection satisfies almost equivariance by the finite cancellation path for each group element.
Thus (14) and (2) put the example in both test classes, and the kernel of its bounded defect is a closed subspace of codimension one on which the restrictions agree.
This contradicts both converses on the unrestricted reading even for countable \(X\).
The equivalence of the two defects survives independently of rationality.

I found no unresolved source dependency at the stated scope.
I accepted the recorded tracial foundations and Haagerup estimate without reauditing their original proofs.
The targeted title and correction search yielded no correction used in this review.
I make no claim of priority, of complete agreement between editions or of the author's intended rank convention.
The [free factor application](../../claims/Yin_C_A0169_v1.md#finite-index-and-free-factors) uses the criterion only at finite rank.
The counterexample lies outside the [current finitely generated contract](../../tasks/Yin_T_A0003_v3.md#contract) and settles neither that contract nor the strong Atiyah or domain conjectures.

## Review relationships

| Review | Relationship |
| --- | --- |
| [One tree defect](#one-tree-defect) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [One tree defect](#one-tree-defect) | [Statement](../../claims/Yin_C_A0404_v1.md#statement) | All basis cardinalities, both ranks and criteria, unitary classification, threshold and two unrestricted converses. |
| [One tree defect](#one-tree-defect) | [Argument](../../claims/Yin_C_A0404_v1.md#argument) | Whole proof (1)–(14), domains, cyclic estimates, finite reduction, construction and source boundary. |
| [One tree defect](#one-tree-defect) | [Bounded fractions](../literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) | Existence, sides and regularity of the denominators. |
| [One tree defect](#one-tree-defect) | [Graph domain](../literature/Lin00/Yin_U003.md#statement-and-precise-domain-convention) | Direct sum domains, scalar identity and equality of restrictions. |
| [One tree defect](#one-tree-defect) | [Edge columns](../literature/DR97/Yin_U002.md#the-decisive-coefficient-identity) | Orientation and suffix cancellation with the changed scalar action. |
| [One tree defect](#one-tree-defect) | [Bounded criterion](../literature/DR97/Yin_U003.md#dr97-u003) | Finite-basis closures and the use of Propositions 5 and 9 for bounded group operators. |
| [One tree defect](#one-tree-defect) | [Finite basis](../literature/Lin00/Yin_U002.md#lin00-u002) | Bounded intersection in finite rank with the corrected algebraic argument. |
| [One tree defect](#one-tree-defect) | [Gram elimination](../../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Scalar Schur pivots for the actual matrices and finite inverse realizations. |
| [One tree defect](#one-tree-defect) | [Fraction tests](../literature/Lin00/Yin_U001.md#lin00-fraction-tests) | English definitions, Theorem 1.1, the one-test question and Proposition 1.2. |
| [One tree defect](#one-tree-defect) | [Journal comparison](../literature/Lin00/Yin_U004.md#journal-comparison-and-the-basis-size) | Journal pp. 117–119 and preprint pp. 2–4, without presuming an intended restriction. |
