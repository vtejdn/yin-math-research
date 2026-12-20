---
author: Yin
---

# Uniform affine slopes and identification of commuting normal matrices

## Finding

At 2026-12-20T14:20 UTC I completed the initial independent review for Yin of the [open C961 v1](../../claims/Yin_C_A0961_v1.md#decision-initial) registered at 2026-12-20T14:17 UTC.
I was the isolated reviewing agent and took no part in proof development.
I read the statement and argument, the applicable rules, the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope and the named mathematical inputs.
I received no proposer discussion, defense or earlier review of C961.
After forming my findings I compared the unchanged inputs with [R916](Yin_R_A0916_v1.md#finding), [R917](Yin_R_A0917_v1.md#finding) and [R918](Yin_R_A0918_v1.md#finding), and checked the supporting comparisons at the scope of [R913](Yin_R_A0913_v1.md#finding), [R914](Yin_R_A0914_v1.md#finding) and [R915](Yin_R_A0915_v1.md#finding).

**Mathematical finding.**
The argument establishes the equivalences on each specified alphabet and the two directions of transport for exactly commuting perturbations, including the norm and commutator conditions on the transported tuples.
The distinction between the perturbations and the prescribed normal models matters in the reference to C955 below.
This review concerns a finite commutative comparison within A0009 and makes no assessment of Task completion.

### Uniform tests and exact zeros

Commuting normal complex matrices admit joint orthonormal eigenbases, obtained by successively splitting into orthogonal eigenspaces preserved by the other matrices.
The normalized site trace and summed coefficient trace in C958 give exactly \(n^{-1}\operatorname{Tr}\) on \(sn\) coordinates.
For size \(s\) the rank of the pencil defect is bounded by \(s\) times the sum of the coordinate defect ranks, independently of the coefficient norms.
The graphs in C958 therefore intersect in codimension \(o(n)\) in both, making their projection difference of rank \(o(n)\).
Replacing the transported graph by its unitary image changes the projection in norm by at most \(\|S-U\|(1+\|S^{-1}\|)\), with \(\|S^{-1}\|\le(1-\|S-U\|)^{-1}\) eventually.
Compressing to the input block costs at most a factor \(s\) in the normalized trace estimate for this norm error.
This proves necessity even for unbounded sequences.

For the converse use of C958, the polynomial system \(v-(p,q)^{\mathsf T}w=0\) has bounded affine enlargement at fixed degree by [C837](../../claims/Yin_C_A0837_v1.md#limits).
Its image projection splits by site, with zero projection at a common zero.
The first diagonal entry thus gives (2) exactly.
The two projection comparisons have the required uniformity because the metric scaling and the elimination of auxiliary coordinates in C958 take limits at each index under the same coefficient supremum.
The trace power series has differences of tails bounded after division at order \(a\) by \(2ms/(1-s)\) for \(0<s<1\) and fixed input width \(m\), with \(s\) here the expansion parameter.
The [matrix cycles](../../claims/Yin_C_A0832_v1.md#constant-directions-and-the-graph-of-the-generators) recover arbitrary fixed joint words after extending these coefficients from positive directions.
The graph input projection gives the reverse comparison.

In C959 the scaled Gaussian average converges uniformly on \([0,1]\) since \(r|\log r|\) is bounded, with the value at zero fixed.
Tensor columns multiply projection entries also at zero.
Their fixed total degree is available from (2).
The net counts include denominator zeros and equality signs.
The sample size there forces any separated family of size \(M\) to satisfy \(M\le C(1+\log M)^{2D'}\) for fixed lifted dimension \(D'\).
The resulting bounded net size allows joint moment comparison for the varying net on a fixed compact space.
Matching common counts in continuity cells leaves vanishing mass.
The two marginal approximation errors sum to at most twice the net radius, and the increasing degree thresholds give one sequence of permutations.
Thus (4) has the supremum outside the mean, sufficient for all the following tests.
The first entry of each matched projection also implies (2).

### Moving subspaces and sampling

For each linear equation \(\ell=0\), the map \(v\mapsto(\ell(v),0)\) detects failure of agreement on membership with cost exactly one.
Taking a union over independent defining equations gives \(D\eta_j n\) as a bound for the count even for a subspace chosen from the data.
A single differing site gives \(\eta_j n\ge1\) using a coordinate minus its value there, since \(L\ge1\) and the constant monomial is available.
All remaining indices therefore have \(n\to\infty\).

At each step let \(M\) be the number removed and \(N\) the number retained in that part.
Comparison with the whole space gives \(M\ge\epsilon\delta^D n\), so there are at most \(1/(\epsilon\delta^D)\) steps.
For \(H\subsetneq W\), the maximizing inequality bounds the original count in \(H\) by \(\delta^{\dim W-\dim H}M\le\delta M\).
Writing \(e=D\eta_j n\), we have \(N\ge M-e\).
Both retained marginal proportions in \(H\) are at most \((\delta M+e)/(M-e)=\delta+o(1)\).
This is uniform in \(H,W\) since \(e/M=o(1)\) at fixed parameters.
Nonnegativity and extension of every linear map on \(W\) give the restricted test bound \(n\eta_j/N=o(1)\).

The choice of \(L\) is possible because \(D\) grows polynomially at fixed \(d\).
The constant coordinate is nonzero as a functional on \(W\), and multiplying the dimension ratios gives \(b_L/b_0\le D<(1+\epsilon)^L\).
The independent restricted basis forms give a surjection to the space of rows of length \(m=b_a\), so the preimage of a proper row subspace is proper in \(W\).
Composition of any two-coordinate test with the surjection retains the same bound, irrespective of the basis norms.
This verifies both hypotheses used from C960, including \(m=1\).

C960 bounds the singular mixed choices by a union over \(2^m\) prescriptions.
Its two-row estimate conditions on the other rows and one pair before testing the untouched pair, without conditioning that pair on invertibility.
The principal minors of the normalized error are \(O_m(t)\), so a cycle of geometric mean at least \(\epsilon/(2m)\) contradicts the compact lower bound for some minor when \(t=a_m\epsilon^m\) with \(a_m\) sufficiently small.
The resulting two diagonal factors therefore require no bound on the inverse evaluation matrices.
Here \(m\le D\), so the total failure bound for independent draws is at most \(\epsilon/2+o(1)\) uniformly over parts.
Conditioning on distinct indices increases this bound by at most the factor \((1-\binom m2/N)^{-1}=1+o(1)\) eventually.
Every full group has this distribution even with repeated site values.
Linearity of expectation suffices for the stated permutation choice.

### The two weights and total rank

A common coefficient vector expresses both evaluations of each polynomial of degree at most \(a\), because the equality of restricted forms holds on all of \(W\).
For degree at most \(a-1\) and each coordinate \(l\), the two evaluations of the product with that coordinate consequently give
\[
 X_l S D_2^{-1}p(y)=D_1(x_l p)(x)
                    =S D_2^{-1}(x_l p)(y)=S Y_l D_2^{-1}p(y).
\]
Here \(D_1\) commutes with \(X_l\) and \(D_2^{-1}\) commutes with \(Y_l\).
Invertibility of \(V_y\) and \(D_2\) preserves the dimension \(b_{a-1}\) of the common test space.
The cost is at most \(m-b_{a-1}\le\epsilon m\) in every coordinate.

The unselected fraction is at most \(\epsilon\), the discarded fraction is \(o(1)\), the failing groups cost at most \(\epsilon/2+o(1)\) after weighting by the part sizes, and the bounded number of unused indices costs \(o(1)\).
Adding the good groups gives at most \(5\epsilon/2+o(1)\) in relative rank.
The norm error is the largest block error.
Changing back by the two unitaries preserves the norm distance and all defect ranks.
Increasing thresholds for decreasing \(\epsilon\) give one sequence with both required limits.
Replacing \(d\) by \(2d\) works on the lifted sites \((x,\bar x)\) since all restrictions and dimension bounds allow algebraic dependencies.
In this version (3) includes the adjoint defects for the same \(S_j\).
Neither substitution of \(U_j\) in the rank bound nor exact preservation of adjoints by similarity is used.

### Transport and its scope

Multiplying \(C_l-Y_l\) on the left by \(S\) gives \((B_l-X_l)S+(X_lS-SY_l)\).
The sum of the ranks is \(o(n)\), and similarity transports a common triangularizing basis, preserving each diagonal list with its joint multiplicities as in [C954](../../claims/Yin_C_A0954_v1.md#passing-to-joint-brown-probability).
Simultaneous conjugation preserves all commutators, and the reverse direction follows by symmetry of (1).
For uniformly bounded perturbations, \(\|S^{-1}-U^*\|\le\|S^{-1}\|\|S-U\|\) gives norm error \(o(1)\) from unitary conjugation.
Telescoping each fixed star word gives the same error at fixed matrix sizes, including rectangular norm tests and adjoint commutators.
For square coefficient size \(k\) the summed normalized trace error is bounded by \(k\) times the operator norm error.

I read the final reference to C955 as comparing the same target conditions on the commuting perturbations.
If common norm limits are also required of the prescribed normal models themselves, both models must already satisfy those requirements.
For instance \(X_j=0\) and \(Y_j=\operatorname{diag}(1,0,\ldots,0)\) of size \(j\) satisfy (3) with \(S_j=U_j=I\) and rank fraction \(1/j\), yet their norms are zero and one.
The stronger reading that the comparison transfers the prescribed models' own norm limits is false.
The conclusion for perturbations requires exact commutation and makes no assertion that the transported tuple is normal.

### Source assessment

I found no missing substantive source input for the conclusions above.
The [graph formulas](../../claims/Yin_C_A0837_v1.md#graph-coordinates) and support inverse identities reduce to ordinary matrix operations here.
The [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) inspections cover the conventions and continuity used in the broader C958 argument.
The [BV19 inspection](../literature/BV19/readme.md#yin) and its [Stanley reference](../literature/Sta07/readme.md#unaudited-discovery-overview) supply the strict region bound and recurrence left for attribution in R917.
C959 proves its count and uses [Hsu20](../literature/Hsu20/readme.md#yin) for the sampling idea and [C950](../../claims/Yin_C_A0950_v1.md#necessity-and-a-matching-observation) for matching.
The [Ser13 criterion](../literature/Ser13/readme.md#yin) concerns the absolute edge weights in C960, where the path argument proves the needed scaling.
I used these source checks at their recorded depth without re-auditing the original publications.
C956 supplies the degree argument only, C957 supplies the contrasting circle examples, and C955 specifies the target tests.
The present proof needs neither a common weak limit nor the realization theorem of C955.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C961 statement](../../claims/Yin_C_A0961_v1.md#statement) | All equivalences on each alphabet, common matching and exact transport with the norm conditions on perturbations specified above. |
| [Finding](#finding) | [C961 argument](../../claims/Yin_C_A0961_v1.md#argument) | Whole proof including exact zeros, moving subspaces, sampled rows, weights, total rank, thresholds and transport in both directions. |
| [Finding](#finding) | [C958](../../claims/Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Finite normalized trace, graph necessity and projection comparisons for the indicated letters and the polynomial column image. |
| [Finding](#finding) | [C959](../../claims/Yin_C_A0959_v1.md#decision-reviewed-uniform-matching) | One permutation sequence for all fixed degrees and moving tests, including zeros and the lifted sites. |
| [Finding](#finding) | [C960](../../claims/Yin_C_A0960_v1.md#decision-reviewed-interpolation-estimate) | Both probability estimates for each retained law and the two invertible diagonal factors. |
| [Finding](#finding) | [C956](../../claims/Yin_C_A0956_v1.md#interpolation-on-the-assigned-pieces) | Degree filtration and use of randomly permuted groups as a precedent. |
| [Finding](#finding) | [C957](../../claims/Yin_C_A0957_v1.md#decision-reviewed-coalescing-labels) | Distinct attainable sets in the two partitions of the circle with the same limiting normal law. |
| [Finding](#finding) | [C955](../../claims/Yin_C_A0955_v1.md#preserving-the-holomorphic-norms) | Scope of norm conditions on perturbations and distinction from conditions on the prescribed normal partners. |
