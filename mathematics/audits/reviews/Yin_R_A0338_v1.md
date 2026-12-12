---
author: Yin
---

# Rank obstructions on supports and on immersed graphs

## Whole finding

At 2026-12-12T20:52 UTC a separate agent for Yin reviewed the entire [statement](../../claims/Yin_C_A0396_v1.md#statement) and [argument](../../claims/Yin_C_A0396_v1.md#argument) of the [initial decision](../../claims/Yin_C_A0396_v1.md#decision-initial) dated 2026-12-12T20:47 UTC.
The reviewer had no part in development and received the fixed object and the assignment without drafts, development dialogue or a prior verdict.
The reviewer reconstructed the deductions and checked the two input statements and arguments before reading their earlier independent findings.
The proof establishes the assertions at their stated scopes.
The source check below adds an attribution for the exact scaling step.

### Subspaces, ranks and endpoints

The positive series gives \(F_t\ge I\) in every block, with the index \(\bar t\) on the output of the sum excluding \(t\).
The columns of \(F_t^{-1/2}J_t\) have Gram matrix \(B_t^{-1}\), which verifies the projection formula and \(D_t\le F_t\).
Compressing \(Y+\epsilon I\) therefore gives an upper bound \(D_t+F_{\bar t}-I/2\) for the full interval \(0<\epsilon\le1/2\).
The projection onto \(\operatorname{ran}((Y+\epsilon I)^{1/2}U_t)\) gives the inverse compression inequality in the required direction.
Writing \(A_t=D_t+F_{\bar t}\), the difference \((A_t-I/2)^{-1}-A_t^{-1}\) is positive definite and independent of \(\epsilon\).
Its compression to any nonzero \(S_t\) still contributes a strictly positive trace against \(B_t\).
In the equation \(A_t z=J_t x\) the identity \(J_t=J_{\bar t}\) gives \((B_{\bar t}+B_t)J_t^*z=x\).
Thus the two traces for an inverse pair add to \(\dim S_t\) without commutation of the two matrices.
The finite positive spectrum of \(Y\) gives the rank limit even in infinite-dimensional \(H\), and its kernel is exactly the common orthogonal complement of the indicated ranges.
This proves (2) with the strict gap intact.

On the adjoint range of each \(K_t\) its restriction is a bijection onto the range.
The total dimension \(N\) is even by reversal and positive by hypothesis.
Both outside maps have rank at least \(N/2+1\), so at most \(N/2-1\) dimensions disappear in the last kernel.
This gives (3), including singular blocks and omitted zero blocks.
Combining inverse translations has the displayed minus sign, and the adjoint of the second right endpoint \(R_s^*Y_s\) is \(Y_s^*R_s\).
A rank-one sum cannot reduce to the zero tuple.
The resulting obstruction concerns each tuple at arbitrary finite total rank.

For the [fixed-marking implication](../../claims/Yin_C_A0157_v1.md#decision-rank-one-separation) I reused [the independent finding](Yin_R_A0172_v1.md#rank-one-separation) and checked the direction used here.
The [division-ring criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) concerns the actual complex regular representation with unnormalized matrix trace.
Failure gives a nonzero nonunit in the division closure, hence a nontrivial kernel projection in the regular closure.
The [tensor identity](../../claims/Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank) on any generating marking follows by telescoping, including inverses, from [epicness of the regular closure](../literature/JZ19/Yin_U001.md#epic-rank-linearization).
Clearing with the positive injective \(c\) commuting with the projection \(p\) and compressing by \(1-p,p\) gives \((1-p)cP_ecp\) with both directions nonzero.
The witness may depend on the marking.

For indicators, dividing each coordinate by the geometric mean of its class sizes changes the two Gram factors exactly to (10), since reversal preserves those sizes.
The weight normalization cancels both indicator denominators, and a common sign per inverse pair preserves both ranges.
The tree elimination adds the removed requirement to the parent because the reverse edge carries its negative.
With singleton classes a cyclically reduced circuit gives a closed sequence of unit transitions on the equal class pairs, precluding strictness.

### Rectangles and scaling

For fixed \(x,y\), the map \(t\mapsto(xt,yt)\) enumerates the whole fiber of \(xy^{-1}\) on the nonzero summands of the dot product.
This proves (4) with ordinary transpose, also for empty \(D\), and singleton tests recover all coefficients.
For \(X=A,Y=B\) removing the identity gives (5) under the zero-product hypothesis, and (5) conversely tests every occupied fiber.
All distinct pairs in one fiber are joined by their unique common nonidentity step.
Restriction to a single connected component on one side therefore keeps or discards entire fibers, proving connectedness for a minimal zero product.

Equation (5) forces nonempty \(T\), which is inverse closed and even by torsion-freeness.
Every column is nonzero on each side.
Row scaling and column normalization leave the individual ranks unchanged.
If each side admitted even one strict scaling, the sum of ranks would be at least \(|T|+2\), whereas (5) gives at most \(|T|+1\).
Thus one fixed side fails for all positive diagonal row scalings.
For the original columns the triangle inequality and the lower norm bounds give the factor \(\kappa^2\) before squaring.
The similarity using the unweighted incidence sizes then gives entrywise domination by \(\kappa^4 M\), proving (6) and the constant-modulus case.

In (7) the prescribed positive incidence array balances the margins on each connected component separately.
Subtracting the sum of row maxima weighted by \(s_x\) from the log terms leaves a uniform lower bound from the least nonzero squared modulus in each row.
The remaining sum of nonnegative weighted differences bounds both signs of every adjacent difference, hence all free coordinates after one pin per component.
This includes isolated columns.
Shift invariance restores the omitted derivative in each component, giving the desired margins after row normalization.
Weighted Cauchy–Schwarz uses unit total \(\theta\) separately on each overlap.
Summing over ordered pairs gives the stated Gram bound, with zero contribution from singleton rows.
The eigenvalue inequality and integrality give the ceiling for each rank separately.
For uniform sizes the number of rows is \(qr/d\) and \(\omega_x\le h(1-1/d)\), yielding the displayed specialization.

### Multiplicity and two-step paths

The antisymmetric flow sums to \(a_x b_y\) by the fiber equation.
With multiplicities determined by the two classes, the symmetric weights \(1/(m-1)\) give the all-ones matrix because every fiber has \(m\ge2\).
Thus the two tests cannot both be strict, in particular when all fibers are double.
In the [specified rectangle](../../claims/Yin_C_A0105_v3.md#decision-first-radius-sum), \(B=Q^{-1}\) turns \(xy^{-1}\) into the original product in \(PQ\).
I reused [the independent verification](Yin_R_A0142_v3.md#whole-finding) of the repeated fibers and exclusion over every field, including restricted supports, without rerunning the enumeration.

For (8), each dart of letter \(t\) has \(m-2\) other common outgoing choices at its start.
Reversal preserves \(m\), giving \(w_t=w_{\bar t}\).
Cauchy–Schwarz applied to the two strict vector inequalities gives \(\sum_u C_{tu}z_u<h_t z_{\bar t}\).
The set of letters with \(w_t>0\) is nonempty and closed under reversal.
On these rows concavity of \(\log\) with probabilities \(C_{tu}/w_t\) yields the stated strict logarithmic inequality.
The zero rows have zero columns by symmetry, so summation cancels all \(\log z\) terms exactly and \(w\log(w/h)\ge w-h\) gives a strictly negative sum.
Each larger fiber contributes \(m(m-1)(m-3)\) to the sum of \(w_t-h_t\) on these rows.
Among double fibers only those using a letter present in a larger fiber contribute there, each with value \(-2\).

A degree-one vertex would force a finite nonempty invariant set for its unique nonidentity step on the opposite side.
Degree zero gives a singleton fiber.
Thus \(d_x\ge2\), and (2) with all blocks gives the even upper bound in (9).
Starting with class probabilities proportional to size gives each eligible vertex-letter incidence mass \(1/\sum_x d_x\).
At a target incidence the \(d_x-1\) possible predecessors cancel the uniform continuation denominator, proving stationarity.
Weighting each transition by \(d_x-1\) recovers \(P\).
The second derivative of \(d\log(d-1)\) is \((d-2)/(d-1)^2\), so the stationary product estimate applies down to degree two.
For an initial class maximizing the row sum of \(P^k\), the two class paths in (10) vary independently once their letter word is fixed.
The corresponding row sum of the \(k\)-th power of (10) is therefore \(\sum_w b_w^2\ge\|P^k\|_\infty^2/(q-1)^k\).
Taking roots proves the spectral bound without irreducibility.

The support graph is simple, since a pair of distinct endpoints determines its step.
From any non-full vertex in a connected graph a shortest path to a nonneighbor supplies a distance-two prefix.
Reading that prefix on the opposite side would place its nonidentity product in \(T\), contradicting distance two.
Counting full degrees gives the stated number of starts.
Completeness contradicts (9) for \(n\ge5\).
For \(n=3,4\), \(n-1\) occurrences of one letter give a spanning path since torsion excludes cycles.
The first vertex and a maximal exponent in an occupied opposite coset would give a unique product.
Thus every class has at most \(n-2\) elements, and the equal-pair principal submatrix has row sums at least one by the integer overlap estimate.
This rules out completeness also in these orders.

### Covers and collection

The edge list realizes all five types, and the odd triangle connects the two signs in the double cover.
The two letters of size three have five continuations of frequency \(1/3\), and each other letter has four of frequency \(1/2\), two leading to the first pair.
Hence \(\|M^2\|_\infty\le7/9\) on every finite connected cover.
Distinct types share just one letter and remain distinct, giving cancelling edges.
Equal-type components cover the first side with constant sheet number.
Lifting an odd base walk based at each type bijects opposite signs over that type, so each such component also has zero sum.
One row per type gives \(\sum s_x^2\omega_x=2/9+128/27=134/27\) and \(R=36/(6+134/27)>3\).
Both ranks are at least four on six columns, excluding (5).

The edge-coordinate lift preserves bipartiteness and local bijectivity.
A cycle of length at most the old girth would project to a simple cycle of exactly that girth, since a shorter closed reduced subwalk would contain a shorter cycle.
Its signed coordinate sum is nonzero, so repeated finite lifts increase girth.
The order-two assignment gives nonzero multiples of \(1-z,1+z\).
A closed base walk permutes a finite fiber, and a closing power forces its label to be trivial in any torsion-free realization.
Values are constant over each type, annihilating the signed first factor.
For a spanning walk in a general immersed graph the left multiplier between readings permutes all values, hence is trivial by torsion-freeness.
The protected occurrence and unique reverse reading then determine the start.
The tree traversal works also for a single vertex, and the three-vertex path shows why retracing is allowed.

### Sources and limits

I checked the [scalar comparison](../literature/MD26/Yin_U001.md#proof-check) against the recorded inspection of Theorem 8.1 and Corollary 8.2, with uniform vertex mass and equal inverse incidence counts.
The earlier endpoint, three-by-three scaling, directed-edge and occurrence arguments cited in the claim serve as comparisons.
I checked [Dvir, Saraf and Wigderson, arXiv 1211.0330v1, p. 2](../../literature/pdf/DSW14--arxiv-v1.pdf#page=2) and [pp. 11–12](../../literature/pdf/DSW14--arxiv-v1.pdf#page=11).
Their parameters \((q,k,t)\) in Definition 1.1 and Theorem 1.3 correspond to \((d,k,h)\) in the citation, and Lemmas 3.4–3.5 give the overlap and Gram estimates being adapted.

The exact scaling assertion also follows from [Rothblum and Schneider, Theorem 2(b) to (a), p. 743](https://people.math.wisc.edu/hans/paper_archive/scanned_papers/hs097.pdf#page=7).
I checked the scaling convention on p. 740 and the same-support feasibility condition also in the proof on p. 751.
The nonnegative input is the entrywise squared modulus of \(W\), and \(\eta\) extended by zeros has precisely its support and the required positive margins.
Taking the square roots of the diagonal factors gives the desired scaling of \(W\).
This supplies attribution for the locally proved step, with no new logical premise.
The source checks cover the indicated statements and methods without a fresh audit of the full papers or a priority claim.

The result gives necessary conditions on counterexamples to [complex strong Atiyah](../../tasks/Yin_T_A0001_v1.md#contract) and to [the complex zero-divisor conjecture](../../tasks/Yin_T_A0002_v1.md#contract).
It supplies neither universal strictness for commutator witnesses nor a violating rectangle for every putative zero product.
The covering construction gives no torsion-free counterexample.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Statement](../../claims/Yin_C_A0396_v1.md#statement) | All matrix, support, multiplicity, walk, covering and realization assertions with their separate hypotheses. |
| [Whole finding](#whole-finding) | [Argument](../../claims/Yin_C_A0396_v1.md#argument) | Whole proof including (1)–(10), the applications and both collection regimes. |
| [Whole finding](#whole-finding) | [Fixed marking](../../claims/Yin_C_A0157_v1.md#decision-rank-one-separation) | Failure of complex strong Atiyah implies a rank-one finite-rank commutator sum for each finite marking. |
| [Whole finding](#whole-finding) | [Reviewed criterion](Yin_R_A0172_v1.md#rank-one-separation) | Unchanged independent coverage of the fixed-marking criterion. |
| [Whole finding](#whole-finding) | [Repeated products](../../claims/Yin_C_A0105_v3.md#decision-first-radius-sum) | The designated seventeen-by-twenty-eight rectangle and all-fields coefficient exclusion. |
| [Whole finding](#whole-finding) | [Reviewed rectangle](Yin_R_A0142_v3.md#whole-finding) | Unchanged independent coverage of the fibers and coefficient obstruction in that example. |
| [Whole finding](#whole-finding) | [Source comparisons](../../claims/Yin_C_A0396_v1.md#sources-and-scope) | The scalar and incidence estimates, the role of exact scaling and the limitations of occurrence arguments. |
