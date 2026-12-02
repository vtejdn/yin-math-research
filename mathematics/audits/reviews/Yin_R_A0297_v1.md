---
author: Yin
---

# Independent inspection of two-run approximation and enlarged lamp coefficients

Review time: 2026-12-02T05:49 UTC.
Human record author: Yin.
The reviewer was outside the substantive development of L85 and read no D35, strategy-development discussion or proposing-author explanation.
The fixed comparison was read in full and the two new calculations were checked independently.
Necessary fixed inputs were inspected at their actual mathematical interfaces.
Prior independent work on L84 was retained only at its earlier scope.

## Inputs and scope

The target is the complete fixed [L85 v1](../../ledger/Yin_L_A0085_v1.md).
The inspection covers both mathematical failure comparisons, their actual tracial models, all equations (1)--(12), the finite-amplification quantifiers and all stated research limits.
The accepted C173 and C177 inputs supply the intrinsic binary nonrationality and cell spectral calculation.
C138 supplies the stated height convention and matrix-unit interface.
The other cited results were checked as comparisons with their original hypotheses, not as theorems about the enlarged ambient coefficient ring.

## Two failure comparisons at their exact scope

Both calculations and the complete stated comparison are mathematically supported.
No unresolved gap was found.
The first refutes the proposed inference from an unconditioned averaged rank limit to preservation of all long two-run tests without adequate uniformity.
The second excludes extensions of the specified original word-fiber evaluations to the indicated fixed extra coefficients.
Neither calculation decides rationality of the target projection in the enlarged ambient division closure or gives an actual torsion-free counterexample.

### Actual binary model and matrix-unit projections

The Bernoulli parameter is explicitly restricted to \(0<\beta<1\).
The canonical binary lamplighter group trace is the case \(\beta=1/2\); the other parameters describe the stated intrinsic crossed-product model.
The cell decomposition is almost surely exhaustive because marked vertices occur unboundedly in both directions.
No exceptional infinite run contributes positive trace.

The event \(e_n\) specifies \(n+1\) ones and \(n+1\) zeros at distinct sites.
Thus its probability is
\[
 \beta^{n+1}(1-\beta)^{n+1}
       =\theta^{n+1}.
\]
It is a finite polynomial in the actual lamp projections, and at the canonical group trace is an element of \(\mathbb C\Gamma\).

A configuration in \(e_n\) has consecutive marks at heights \(0\) and \(2n\), with no intervening mark.
Two starts of this specified cell cannot differ by an integer of absolute value strictly between \(0\) and \(2n\).
Therefore \(e_nt^re_n=0\) in that range.
With the fixed height convention,
\[
 (t^ie_nt^{-j})(t^ke_nt^{-l})
     =\delta_{jk}t^ie_nt^{-l},
 \qquad
 (t^ie_nt^{-j})^*=t^je_nt^{-i}.
\]
This verifies the actual matrix units and their multiplication order.

The coefficient matrix in (3) is \(vv^*/(2n)\), where the \(2n\) entries of \(v\) are the stated real signs.
It is an orthogonal rank-one projection.
The cell eigenvector in C177 is
\((m{\bf1}_n,-n{\bf1}_m)\).
At \(m=n\) it spans exactly the line of \(v\), so \(q_n\) is the spectral line of \(H\) at \(1/2\) on cells of type \((n,n)\).
On other cell types it vanishes.

The supports of these cell-type corners are disjoint for different \(n\).
Their orthogonality and the exhaustive finite-cell decomposition give the strong sum \(p=\sum_{n\ge1}q_n\).
Consequently \(p_N\) is an actual group-ring orthogonal projection with \(p_N\le p\), not merely an approximate idempotent or a formal matrix model.

### Exact trace error and selected two-run arrays

The diagonal matrix units have trace \(\tau_\beta(e_n)\).
The off-diagonal ones have zero trace, either by their nonzero crossed-product height or by matrix-unit orthogonality.
Thus
\[
 \tau_\beta(q_n)
   =\frac{1}{2n}\sum_{i=0}^{2n-1}v_i^2\tau_\beta(e_n)
   =\theta^{n+1}.
\]
The difference \(p-p_N\) is itself a projection, so its rank equals its trace.
Normality of the trace gives the exact series
\[
 \operatorname{rk}_\beta(p-p_N)
       =\sum_{n>N}\theta^{n+1}
       =\frac{\theta^{N+2}}{1-\theta}.
\]
For \(\theta=1/4\), the total mass is \(1/12\) and the tail is \(4^{-N}/12\).
These verify (5)--(6), including their normalization.

On a periodic word \(1^a0^b\), the exceptional cell line has eigenvalue \(b/(a+b)\).
It belongs to the spectral projection at \(1/2\) exactly when \(a=b\).
In that case its first-edge diagonal entry is \(1/(2a)\).
This proves (7) for the explicitly defined cell projection, without evaluating the globally nonrational \(p\) through a supposed homomorphism.

The polynomial \(p_N\) can be evaluated directly.
The cylinder \(e_n\) occurs on that periodic word precisely when its consecutive marks enclose \(n\) ones followed by \(n\) zeros, that is, when \(a=b=n\).
The matrix-unit formula then gives the same diagonal entry.
This proves (8) and the exact array rank \(N\).
Every tail beyond \(N\) is zero for this array, whereas every tail of the target array contains nonsingular diagonal submatrices of arbitrarily large finite size.

The C173 mechanism bounds the array rank of the determinant numerator of a fixed rational realization.
It does not bound the raw entry array of every rational observable.
A legal candidate denominator evaluates to a matrix of nonzero determinant in the intrinsic binary periodic model.
Multiplication by these nonzero determinants preserves the zero off-diagonal and nonzero diagonal pattern needed for the contradiction.
C177 applies that mechanism to this edge projection, with its border at height zero.
The target comparison preserves those distinctions.

The exhibited approximants therefore erase precisely the chosen rare tests while their global rank errors decrease exponentially.
This invalidates the stated inference from an averaged error without appropriate additional control.
It does not refute an argument for one fixed proposed expression or a family with uniform support and realization complexity.
The coefficient supports and cylinder radii here grow with \(N\); calling each \(p_N\) a scalar polynomial does not bound those supports.
The formal-jet assumptions of C149 and C151 are not consequences of this rank convergence and are not contradicted by it.
No interchange of a fixed-expression limit and a growing-pattern limit is justified by (5)--(8).

### The full matrix-lamp model is an actual tracial algebra

The local tensor products with identity embeddings and normalized traces form the stated algebra \(\mathcal A_0\).
Their faithful product-trace representation gives its von Neumann closure \(\mathcal R\).
The site shift preserves that trace, and the crossed product with \(\mathbb Z\) has the specified faithful canonical trace.
The algebraic crossed product embeds in this representation.
Thus the local projections, flip units and their relations are actual operators, not a prescribed but unrealized collection of moments.

At each site,
\[
 x_j^*=x_j,\quad x_j^2=1,\quad x_jb_jx_j=1-b_j.
\]
Distinct tensor sites commute.
The diagonal site subalgebra has the independent fair-bit law, and with the shift has exactly the intrinsic binary crossed-product representation.
Its rational operator \(H\) and spectral projection \(p\) therefore retain their trace and cell interpretation in the larger algebra.

This inclusion supplies the existence of the operators and preservation of their spectral meaning.
It does not transport nonmembership in the smaller intrinsic division closure to nonmembership in
\(\mathcal D=\operatorname{Div}_{U(\mathcal M)}(\mathcal A)\).
The target expressly leaves the latter question open.
The local full-matrix lamp algebra is not asserted to be the group algebra of a torsion-free lamp group.

### Local flip, one fixed unit and all stated amplifications

On the original \(q=n+m\) word fiber, \(B_{n,m}\) has rank \(n\), while \(I-B_{n,m}\) has rank \(m\).
Any proposed extension to the local flip must send it to an involution \(X\) satisfying
\(XB_{n,m}X=I-B_{n,m}\).
Similarity over \(\mathbb C(z)\) forces \(n=m\).
For a positive finite amplification of size \(r\), the same ranks are \(rn\) and \(rm\).
No preservation of the involution or positivity on the target is needed for this rank argument; the ring relations and invertibility suffice.

For the stronger calculation, \(x_0,x_3,x_5\) commute and are self-adjoint involutions.
Thus their product \(v\) has the same properties.
Conjugation flips exactly the three stated sites in \(c_0\), giving
\[
 vc_0v=b_0(1-b_1)(1-b_2)b_3(1-b_4)b_5=c_w.
\]
Both cylinder projections have product trace \(2^{-6}\).
The sites, the unit and the relation are fixed independently of \(n,m\).

The six-bit word \(100101\) includes two complete zero-runs, bounded by ones, of lengths two and one.
In the bi-infinite periodic sequence \(1^n0^m\), every complete zero-run has length \(m\).
The two requirements cannot both hold, even when a six-bit window crosses a period boundary.
Therefore \(c_w'=0\) for every \(n,m\ge1\).

For \(m\ge6\), six consecutive zeros can start at exactly \(m-5\) positions in the unique zero-run of the period.
Since \(n\ge1\), no further starting position can cross a run boundary.
Hence \(c_0'\) is a diagonal projection of rank \(m-5>0\).

Any extension preserving those diagonal observations and the fixed unit relation would satisfy
\(V^2=I\) and \(Vc_0'V=0\).
Multiplication by \(V\) on both sides contradicts \(c_0'\ne0\).
This excludes every stated fiber with \(n\ge1,m\ge6\), in particular the tail with both lengths at least six.

Every positive finite amplification preserving the same word observations still has \(c_w'=0\) and nonzero \(c_0'\).
The contradiction survives even if the image of \(v\) is an arbitrary matrix mixing the amplified coordinates.
It does not exclude a representation containing other spin configurations whose diagonal observations differ from those fixed fibers.

The obstruction occurs before the determinant-array argument has a legal evaluated input.
It does not construct an unbounded determinant array for a rational expression in another valid representation.
Neither a larger model dimension nor growing coefficient support is used in this second obstruction.

### Prior interfaces and the remaining ambient gap

The L84 interface retains the original two-sided tensor and its actual left-translation residuals; it supplies no new invariance here.
The L77 interface identifies the principal-ideal obstruction with the stated scalar Tor quotient, and distinguishes rank density from an exact finite span.
The present examples do not change either accepted interface.

The use of C175 is correctly restricted.
Its fixed-expression result uses the commutative lamp field, the Ore-domain property and generic independent variables at growing periods.
It supplies no extension preserving the binary observations in this full-matrix lamp algebra.
C176 instead supplies a legal actual unit gate whose commutative decorated one-marker specializations are singular.
The new fixed-relation obstruction is a different failure at the coefficient-evaluation step, not an extension of that theorem.

The comparison with C5 v2 is also properly scoped.
Its Boolean argument requires a trace lower bound for all nonzero finite intersections, not merely for individual projections.
That premise holds for the stated actual finite matrices over torsion-free abelian group rings.
The target does not infer a general nonabelian exclusion or apply that result to the newly defined full-matrix tensor algebra.

The conditional torsion-free transfer preserves both missing premises: an actual nontrivial rational scalar seed in a torsion-free lamp group, and nonmembership of the constructed projection in the full ambient division closure.
A chosen finite rational seed expression uses only finitely many group elements; subgroup reflection of actual unit inverses gives the indicated finitely generated lamp subgroup.
A nontrivial rational projection is incompatible with a division ring.

The additional conditional chain concerning A0001 is valid but remains conditional on the missing ambient theorem.
If a torsion-free division closure were regular but not a division ring, its actual scalar kernel-projection criterion would provide a nontrivial rational projection.
Conversely, if every such closure were a division ring, row and column elimination over it would give integer ranks for all finite group-ring matrices, yielding the A0001 integrality assertion; finite supports reduce that assertion to finitely generated subgroups.
The usual rational realization and bordered-matrix rank formula also show directly why a nontrivial rational scalar projection conflicts with the torsion-free strong Atiyah assertion.
None of these observations constructs the seed or proves the missing ambient implication.

Thus both failure comparisons are valid at their different exact scopes.
No unconditional recovery theorem, new torsion-free counterexample, full-ambient rationality verdict or complete A0003 result follows.
The possible fixed-expression and pattern-conditioned continuation remains unproved and is not refuted by these calculations.
No numerical experiment, formal proof verification or new whole-proof audit of the earlier accepted claims is claimed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | [L85 complete comparison](../../ledger/Yin_L_A0085_v1.md) | Entire fixed text, both new calculations, all equations (1)--(12), actual representations, quantifiers, input comparisons and exact limits. |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | [Ambient-transfer scope](../../ledger/Yin_L_A0085_v1.md#scope-and-the-proposed-ambient-transfer) | Original tensor and Tor interfaces, intrinsic versus full ambient nonmembership, seed limitation and conditional regularity-to-Atiyah chain. |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | [Exact torsion calibration](../../ledger/Yin_L_A0085_v1.md#the-exact-torsion-calibration) | Cylinder probabilities, actual matrix units, orthogonal group-ring projections, strong spectral sum and exact trace error. |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | [Two-run arrays](../../ledger/Yin_L_A0085_v1.md#what-the-two-run-arrays-see) | Exact selected entries and ranks, determinant-numerator distinction, erased tails and essential nonuniform support/complexity boundary. |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | [Full matrix-lamp model](../../ledger/Yin_L_A0085_v1.md#full-matrix-lamps-and-a-fixed-obstruction-to-two-run-specialization) | Actual faithful tracial tensor and crossed-product model, intrinsic binary inclusion and unresolved rationality in the enlarged division closure. |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | [Single local flip](../../ledger/Yin_L_A0085_v1.md#a-single-local-flip-already-restricts-the-allowed-periods) | Similarity rank obstruction n=m and every positive finite amplification of the same word fiber. |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | [Fixed six-site unit](../../ledger/Yin_L_A0085_v1.md#one-fixed-unit-rules-out-the-entire-long-two-run-tail) | Actual involution and conjugacy, forbidden word, exact m-5 rank, n>=1 and m>=6 exclusion, and arbitrary matrix images at all stated finite amplifications. |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | [What remains open](../../ledger/Yin_L_A0085_v1.md#what-fails-and-what-remains-open) | Failure at evaluation rather than an established enlarged determinant-rank theorem; different representations and full ambient membership remain undecided. |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | [Continued-investigation limits](../../ledger/Yin_L_A0085_v1.md#consequences-for-continued-investigation) | Abelian matrix-lamp comparison, genuine fixed-expression alternatives, seed and ambient gaps, and absence of unconditional conclusions. |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | [Accepted C177 spectral input](../../claims/Yin_C_A0177_v1.md#decision-spectral-atoms) | Accepted rational H, intrinsic nonrationality of the interior atom and unrestricted finite-rank equation only at the canonical group trace. |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | [C177 cell diagonalization](../../claims/Yin_C_A0177_v1.md#the-edge-projection-on-one-cell) | Finite-cell exhaustion, exceptional eigenvector and eigenvalue, including equal runs of length one. |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | [C177 trace and atoms](../../claims/Yin_C_A0177_v1.md#the-atomic-law) | Cell-start probability and canonical trace normalization used in the exact approximation calculation. |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | [C177 rationality interface](../../claims/Yin_C_A0177_v1.md#rational-and-nonrational-atoms) | First-edge periodic diagonal and application of the fixed determinant-array bound to interior spectral projections. |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | [C138 matrix units](../../claims/Yin_C_A0138_v1.md#encoding-the-input-columns) | Height-shift convention, actual tower matrix units and their ordinary periodic evaluation. |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | [C173 periodic evaluation](../../claims/Yin_C_A0173_v1.md#periodic-specialization-of-a-proposed-rational-projection) | Legal rational realization and actual unit denominators over the Bloch field in the intrinsic binary model. |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | [C173 determinant-array bound](../../claims/Yin_C_A0173_v1.md#a-finite-sum-of-products-for-every-rational-numerator) | Uniform finite array rank of determinant numerators for one fixed realization and sufficiently large two-run words, not of all raw rational arrays. |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | [C173 torsion-free comparison](../../claims/Yin_C_A0173_v1.md#regularity-and-the-torsion-free-lamp-construction) | Conditional seed construction, independent binary observations, intrinsic obstruction and explicitly unresolved full ambient membership. |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | [L77 scalar obstruction](../../ledger/Yin_L_A0077_v1.md#the-obstruction-for-one-principal-right-ideal) | Scalar Tor quotient, exact finite-span and regularity/kernel-projection interfaces used only at their original scope. |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | [L77 rank density](../../ledger/Yin_L_A0077_v1.md#rank-density-in-the-amenable-case) | Difference between rank density and exact equality of the relevant right ideals. |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | [L84 original tensor boundary](../../ledger/Yin_L_A0084_v3.md#assembly-from-the-original-tensor-and-the-first-missing-step) | Original two-sided tensor and endpoint relations retain the unproved left-translation residuals; no new invariance is supplied. |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | [C149 fixed complexity](../../claims/Yin_C_A0149_v1.md#statement) | Comparison only with its fixed support, size and degree and formal-jet hypotheses. |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | [C151 sublinear degree](../../claims/Yin_C_A0151_v1.md#statement) | Comparison only with fixed support/size and its formal-jet degree condition; no inference from the present rank convergence. |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | [C175 fixed-expression periods](../../claims/Yin_C_A0175_v1.md#exact-normalized-ranks-for-each-fixed-expression) | Commutative lamp field, Ore localization, generic independent variables and eventual correctness for each fixed expression; no full-matrix word-fiber extension. |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | [C176 decorated-period obstruction](../../claims/Yin_C_A0176_v1.md#statement) | Comparison with its actual unit gate and commutative observations with Haar labels, separately from the new local coefficient-relation obstruction. |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | [C5 Boolean trace boundary](../../claims/Yin_C_A0005_v2.md#a-trace-lower-bound-forces-a-finite-boolean-orbit) | Trace lower bounds for every finite Boolean intersection and the actual torsion-free abelian group-ring matrix application; no general nonabelian exclusion. |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | [Rational realization interface](../../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Finite supported realizations and actual unit pivots used in the seed/Atiyah scope comparison. |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | [A0001 contract comparison](../../tasks/Yin_T_A0001_v1.md#contract) | Integer matrix-kernel dimensions and finite-generation reduction in the stated conditional chain; no completion claim. |
| [Two failure comparisons at their exact scope](#two-failure-comparisons-at-their-exact-scope) | [A0003 contract comparison](../../tasks/Yin_T_A0003_v3.md#contract) | Universal torsion-free and arbitrary finite-rank scope, distinguished from both bounded failure comparisons. |
