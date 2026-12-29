---
author: Yin
---

# Prescribed products, the sharp norm bound and the comparison at infinity

## Finding

At 2026-12-29T04:33 UTC I independently reviewed the whole [initial proposal for C2245 v1](../../claims/Yin_C_A2245_v1.md#decision-initial) for Yin.
I had no role in its development.
I read the fixed statement and proof, then the relevant passages of the declared inputs, without development discussions, author defenses or prior review findings.

The proof establishes the two-product formula, the single-product criterion and estimate, sharpness for finite representations, the convolution and integral consequences and the six-site obstruction.
The comparison with Varchenko contains a false assertion about the weight at infinity when directions repeat.
This affects only the comparison.

### Product map and estimates

In the basis graph, each edge contributes with opposite signs at its ends.
The indicated changes of the variables multiply each contribution to first order by the difference of the endpoint parameters.
The reduced Jacobian thus uses the ordinary transpose, and the unweighted minors from C838 enter squared, without conjugation of the edge values.
The graph is simple, so distinct pairs of powers of two give distinct edge exponents.
The exchange on the cycle of the heaviest differing edge proves uniqueness of the maximizing tree, hence noncancellation of the leading term.
Fixing one nonzero variable leaves an invertible differential on the other variables, giving both fixed factors and a linear choice of the two variations.
The zero-sum output is determined by the retained coordinates.

The inverse function theorem gives algebraic independence of those coordinates.
The input and output fields have equal transcendence degree, and inverting the finitely many denominators makes the localized input ring finite and integral over the localized output ring.
Localization at an allowed output point keeps this extension nonzero by injectivity.
The maximal ideal argument therefore supplies a residue field finite over \(\mathbb C\), giving actual preimages on the claimed dense open set.

In the greedy basis every nonbasis vertex follows all its neighbors.
Across the cut at consecutive basis moduli \(a,b\), a crossing edge therefore has ratio at most \(a/b\).
Removing a leaf of a spanning tree of the component graph keeps the remaining components connected.
The chosen orientation of the resulting partition ensures that no column in \(S\) uses a basis column outside \(S\).
The two induced graphs consequently give the restriction and the contraction, including the case of a singleton.
Each nonbasis vertex \(j\) outside \(S\) contributes at most \(rK\lvert w_j\rvert a/b\) in modulus to the cut sum.
Multiplying the consecutive bounds and comparing the largest modulus to the smallest gives the exponent \(r-1\).
At rank one the graph is a star and the empty product suffices, including \(n=2\).
Duality exchanges the two minors on complementary sets and preserves the absolute tested sums, giving the smaller exponent.
The argument bounds every solution.
Only finitely many sums enter the minimum, so along a sufficiently close approximating sequence it stays bounded away from zero.
Reciprocal normalization then gives a convergent subsequence of both factors in the fixed finite spaces.

On the path, a cut with a large edge has a nonzero integer contribution from the large edges and a perturbation smaller than \(1/2\).
Otherwise its nonzero sum has modulus at least \(\epsilon\) by the distinct binary powers.
The tree incidence map is injective on the edge values, so every solution has the displayed \(r-1\) successive ratios \(2/\epsilon\) and the initial product of modulus one.
As the coordinate moduli stay bounded above and below, this rules out every smaller exponent for \(\min(r,n-r)=r\).

### Passage to sites and the obstruction

C2223 supplies a finite connected minor retaining all prescribed labels on the specified coset.
When deletion disconnects it, the deleted column has nonzero projection to each direct summand.
Contraction preserves each summand injectively and a minimal expansion of the deleted column becomes a circuit through them all.
Iteration thus retains connectivity down to exactly the chosen labels.
For the resulting contraction the finite restriction of the dense first space equals the full Hermitian complement of the supported relations.
Enforcing zero on the contracted coordinates and conjugating the second space gives precisely the bilinear pairing needed above.
The two linear sections force the products to vanish elsewhere and cost only fixed norm factors.
The all-subset minimum can only decrease the denominator in (4), and the ratio is at least one, justifying (2).
The operator application uses the range and kernel densities of C2223 with the same \(x\).
For integral \(x\) the finite relations and the translate restrictions admit rational bases and lifts, including preimages under \(x\).
A rational specialization off the determinant zeros and a rational right inverse leave finitely many denominators on the integral difference basis and the fixed factors.
Scaling both factors in each term by their common denominator gives the claimed square.

For the six labels the three dependent triples are \(124,235,136\).
Their complements are bases, all four-sets span, and in characteristic two the last three columns would sum to zero.
These checks give the stated connectivity and nonbinary property.
In particular \(235\) has sum zero and gives a connected restriction and a rank-one contraction with no loops.
The six product equations imply \(t(t+1)(t+2)=(1-t)(t+2)t\) with \(t(t+2)\ne0\), which is impossible.
This is an obstruction for the specified representation only.

### Source comparison and limits

The logarithmic differential on the row space vanishes exactly when the coordinate quotients \(w_i/u_i\) lie in its bilinear annihilator.
The radial derivative is zero by the total sum condition.
The [Var15 note](../literature/Var15/readme.md#yin) supports the distinction between the two counting statements, neither of which enters the proof.
However, the assertion that the infinity weight is exactly \(w_j\) fails for the connected columns \([e_1,e_1,e_2,e_1+e_2]\) with \(w=(1,2,3,-6)\) and \(j=1\).
The slice has coordinates \((1,1,t,1+t)\), so the affine hyperplanes carry weights \(3,-6\).
The total-zero convention in the note assigns weight \(3\) at infinity, whereas \(w_1=1\).

I checked the declared project inputs at their uses and the comparison against the recorded source note.
I did not recheck the full proofs of the input Claims, audit the original sources or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2245 statement](../../claims/Yin_C_A2245_v1.md#statement) | All product assertions, estimate, sharpness, scope of obstruction and the exception in the source comparison. |
| [Finding](#finding) | [C2245 argument](../../claims/Yin_C_A2245_v1.md#argument) | Whole proof from the differential through the six-site example, including limits, lifts and integrality. |
| [Finding](#finding) | [C2223](../../claims/Yin_C_A2223_v1.md#decision-reviewed-prescribed-products) | Connectivity, labelled finite minor, duality, lifting and operator hypotheses at the uses in C2245. |
| [Finding](#finding) | [C838](../../claims/Yin_C_A0838_v1.md#decision-reviewed-relation-metrics) | Unweighted incidence minors from (10) in the complex polynomial determinant. |
| [Finding](#finding) | [Var15](../literature/Var15/readme.md#yin) | Comparison with the recorded Section 2.10 conventions, including the infinity-weight discrepancy. |
