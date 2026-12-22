---
author: Yin
---

# Uniform small singular values on graphs and the coefficient test for free products

## Finding

At 2026-12-22T14:34 UTC I independently reviewed for Yin the [initial decision of C1275 v1](../../claims/Yin_C_A1275_v1.md#decision-initial) dated 2026-12-22T14:29 UTC.
I worked in an isolated agent context and took no part in proof development.
I read the statement and argument, checked the named inputs at their uses and compared the scope with the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).
I consulted the findings on the supporting results after examining the corresponding arguments.
I received no prior finding on C1275, development discussion or author defense.

**Mathematical conclusion.**
The full argument supports (1), the local constancy conclusion, the single-graph assertion and the stated implications for each of the three properties.
I retain the conjugation-stability requirement on the common field in the single-graph assertion.
The estimates concern a fixed word matrix and, in the free product criterion, a fixed number of separately marked factors.
They leave open the unrestricted bounds in A0006.

### Spectral comparison and coefficients

For a left multiplier \(S\) one has
\[
  \|S^{-1}\|^{-2}X^*X\ \le X^*S^*SX\ \le \|S\|^2 X^*X .
\]
The three kernels agree, so the low spectral subspace comparison inside the common support applies also at an atom of the upper threshold.
Polar decomposition transports the nonzero singular measure to the adjoint, covering right multipliers and rectangular matrices.
An identity summand contributes only at one and has a fixed rank.

The [equations of C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) put \(y\) on the initial support of \(A\) and force \(Ay=AA^\dagger x\).
The image of \(A^*\) on affiliated columns is that entire initial summand, so every input admits witnesses and the output is unique.
Composition, adjoints and blocks thus give one formal system \(D\) across all evaluations.
In [C516, (4)](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) the compressed graph contraction and graph projection have identical supports in each coordinate block by equality of the vanishing quadratic forms.
Restricting the stack of \(D\) and the output selector to \(\ker D\) retains the full kernel of that stack.
Subtracting the common nullity gives the positive count at \(t/\sqrt{1+t^2}\le t\), even with nonunique witnesses.
Clearing rational denominators in \(D\) before appending the selector preserves this argument.

For a finite extension of degree \(d'\), simultaneous evaluation at its embeddings gives the \(d'\) conjugate rectangular blocks by fixed invertible changes of coordinates.
The original block alone is bounded by the full positive count after a fixed rescaling.
Rank division by \(d'\) uses the separate fact that each embedding extends to an automorphism of \(\mathbb C\) fixing \(K\), by a transcendence basis and algebraic closure.
[C1025, (1)](../../claims/Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group) applies since the vertex fields lie in \(K\), including at limit points.
Its graph formula gives the same containment at intermediate cuts.
Thus local rank constancy lifts to the algebraic closure \(k\), which is conjugation-stable.
No rank identity is needed for the spectral comparison alone.

### Cuts with varying embeddings

The normal subgroups of each finitely generated free group form a closed subset of the countable product of two-point spaces.
The edge multiplication table and inequalities between its distinct elements are finite clopen tests on the specified words.
They persist on the compact metrizable parameter closure.
At an amalgam or HNN cut the successive reductions of a given word use finitely many such comparisons with edge elements and equalities in the previous groups.
The decisions at the limiting tuple therefore persist on a neighborhood.
This also gives joint moment convergence with the abstract finite base, since its fixed group coordinates are evaluated by the same edge words and each word trace is a relator indicator.
No independent variation of the coordinates of a graph tuple is necessary.

The [splitting in C515](../../claims/Yin_C_A0515_v1.md#the-graph-cuts-and-coefficient-automorphisms) uses identity pivots and bounded shears with inverses given by opposite off-diagonal entries.
The original formal coefficients and lengths bound their norms independently of all cancellations.
At an amalgam alternating centered products have zero expectation by normal form.
In the [HNN model](../../claims/Yin_C_A0398_v1.md#the-two-hnn-corners), the off-diagonal letters are \(c_1t\) and \(t^{-1}c_1\).
Opposite successive stable letters require an intervening centered diagonal entry outside \(C_2\) for \(t,t^{-1}\) and outside \(C_1\) for \(t^{-1},t\).
Thus the same freeness holds over the two diagonal copies even if their images in the old group overlap.
Undoing \(U\) sends the second copy to the first by the prescribed identification and makes the whole second factor a fixed matrix algebra over a finite group algebra.
Every resulting fixed test there has a gap above zero or zero positive mass.
With the two-coordinate trace divided by two the doubled original has exactly the original rank and positive count.
Each expanded factor test is counted with half its summed trace, so using the full count as an upper bound is valid.

At a fixed tuple, [C515, (11)](../../claims/Yin_C_A0515_v1.md#choosing-projections-over-the-given-field) applies separately at each step of the limiting flag.
The rank sublevels for \(L_aP\) are closed for arbitrary real thresholds by [C128](../../claims/Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring).
These are linear pencils in the group coordinates of the idempotent, with no adjoints of the variables.
Rank invariance fixes the reduced bases of their equations over \(k\).
The trace is rational, also after the factor of one half, so the incidence, trace and idempotent conditions are defined there too.
The complex solution yields a \(k\)-solution by the [finite residue extension theorem](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras).
The range projection is over \(k\) by interpolation for \(PP^*\) in the finite regular representation.
It preserves the interval and trace and cannot lower the defect.
Consequently a global maximizer of least trace strictly above the current projection remains such a maximizer.
This use of (11) is independent of the logarithmic hypotheses elsewhere in C515.

### From the limiting flag to a uniform estimate

Each \(L_aW_j\) is now a fixed factor test after the coordinate identifications.
The induction gives eventual equality of these finitely many ranks along every sequence to the tuple, including the identity when appended.
Thus [C1274](../../claims/Yin_C_A1274_v1.md#statement) applies with its fixed faithful base trace, uniform row norms and the joint moment convergence above.
The nullity is eventually the same limiting maximum.
Undoing the identity shifts and the HNN trace convention gives local rank constancy by metrizability.

For positive split input dimension let \(a\) absorb the shear change of threshold.
In C1274 (3) take \(s=(at/c)^{1/(2l)}\) while \(at\le c\).
This gives a common exponent \(1/(2l)\) for the chosen flag even when its only increment is the appended one.
For larger thresholds the input dimension suffices, and empty input has zero mass.
The factor expressions and their multiplicities are fixed before choosing a sequence.
If there were no local constant, failures at distance less than \(1/i\) with constant \(i\) would contradict the eventual sequence bound, since the right side increases with the constant.
The same reasoning does not require continuous choices of maximizing projections.

For each projected row \(D_{aj}\), the preceding image projection is \(YY^\dagger\).
The fixed graph equations therefore give a word test in the old factor, with no assumption on convergence of the inverse norms.
The finite HNN factor contributes nothing at sufficiently small thresholds.
Composition multiplies exponents below a fixed cutoff and the dimension estimate covers its complement.
A finite subcover permits the smallest exponent, an enlarged common constant and concatenation of the lists, followed by scalar restriction to \(K\).
In an arbitrary single graph the finite connected subgraph can include the required tree paths.
Keeping every retained incidence image in the finitely generated vertex subgroups preserves reduced paths and hence injectivity.
Subgroup field monotonicity and the identical regular representations on right cosets give exactly the required comparison in the original groups.

### Three tail properties and both directions

Integrating each positive singular value gives \(((\log^- z)^p-u^p)_+\), with the atom at zero omitted.
The contribution of a single endpoint in the level variable is zero, and \(x^{p-1}\) is integrable near zero for all \(p>0\).
On \(\log^-z\ge 2u\) the displayed integrand dominates \((1-2^{-p})(\log^-z)^p\), and it is bounded above by the ordinary moment tail beyond \(u\).
At \(p=1\) the uniformly bounded positive part gives the asserted equivalence with a finite lower bound on \(\mathcal P\).
For \(u\) sufficiently large, (1) gives
\[
 M_{p,A}(u)\le C\int_u^\infty p x^{p-1}e^{-\gamma x}\,dx
       +(2/\gamma)^p\sum_j M_{p,B_j}(\gamma u/2).
\]
The bounded interval costs at most its upper endpoint to power \(p\) times the input dimension.
This proves transfer for both moment properties.
For power bounds the exponents on the right become \(\gamma\) and \(\gamma\alpha_j\) near zero.
Scalar restriction thus proves \(2\Rightarrow3\), with the reverse by inclusion.
If all fields in (2) are algebraic, each finite coefficient list lies in a number field and clearing scalar denominators after restriction to \(\mathbb Q\) only rescales thresholds.

Weak convergence follows from moments of the Grams and the uniform norm bound.
The moment integrand with value zero at zero is nonnegative lower semicontinuous, including there.
The uniform upper bounds at each \(u\) therefore pass to the limits.
For powers, use \((0,t')\) with \(t'>t\) and decrease \(t'\) to \(t<1\), taking the constant at least the input dimension from the outset for \(t=1\).
Each property forces uniformly vanishing positive mass near zero, since a bounded moment gives \(b_A(e^{-x})\le x^{-p}M_{p,A}(0)\) and uniform integrability implies boundedness.
Continuous cutoffs now recover the zero mass uniformly on the closure.
Under (3) the continuous ranks still have values in the original finite set, hence are locally constant.
A common denominator suffices by the dimension bound.
This proves \(2\Rightarrow1\) under (3) by the trivial-edge tree, including the stronger comparison over \(K\).
For one marked group (3) is automatic.

Conversely, independent choices and repetition in condition 1 permit simultaneous approximation of any finite partner list in the marked closure.
Only finitely many fields in (2) are needed for a fixed test.
Adding two copies of a nontrivial member makes [C1025, (3)](../../claims/Yin_C_A1025_v1.md#free-products-and-graph-fields) applicable to their product \(H\), including the two order-two factor case.
It gives actual finite rational regular expressions for the required scalars.
The [subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) preserves the relative inverses and scalar values on \(G*H\), and the other inclusion preserves the original spectral measure on \(G\).
One integral word matrix on this fixed number of marked factors therefore controls the count for all \(G\).
For an entirely trivial family the field is \(\mathbb Q\) and denominator clearing suffices.
This proves \(1\Rightarrow2\) for all three properties without (3).

### Source coverage

I found no missing substantive source input for these uses.
I reused [R1225](Yin_R_A1225_v1.md#finding) for the unchanged free-sum estimate, [R458](Yin_R_A0458_v1.md#graphs-matrices-and-coefficient-fields) for the normal forms, the amplified model and field descent, [R459](Yin_R_A0459_v1.md#the-two-spectral-comparisons) and [R791](Yin_R_A0791_v1.md#regular-expressions-and-sources) for the graph systems, and [R984](Yin_R_A0984_v1.md#finding) for the rank field and exact scalar realization.
The relevant source checks include [BBL21, (3.7)](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) and the [boundary trace identity](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint), [Ued08, Proposition 2.1](../literature/Ued08/Yin_U001.md#ued08-u001), [JZ19, Propositions 3.2 and 3.4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and [CK14, (1.5)–(1.7)](../literature/CK14/Yin_U001.md#ck14-u001).
I accepted the recorded external results within their checked hypotheses and did not re-audit the underlying source proofs.
C1026 supplies historical context only.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1275_v1.md#statement) | Comparison (1), local rank constancy, single arbitrary graph, fields of marked limits and all three properties with the stated use of (3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1275_v1.md#argument) | Whole argument including scalar and graph reductions, both kinds of moving cuts, choice of flag, sequence and compactness arguments, moment tails, closure and fixed partners. |
| [Finding](#finding) | [C1274](../../claims/Yin_C_A1274_v1.md#decision-reviewed-free-cuts) | Limiting flag, eventual rank hypothesis, nullity and estimate (3) with its sequence-dependent constants. |
| [Finding](#finding) | [C515](../../claims/Yin_C_A0515_v1.md#decision-reviewed-finite-edge-logarithms) | Normal forms, bounded splitting, free factors at each cut and the algebraic part of (11) without logarithmic assumptions. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Common-support comparison, graph estimate at zero, denominator clearing and separable coefficient changes. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Fixed systems for rectangular relative inverses and their adjoints on affiliated columns. |
| [Finding](#finding) | [C1025](../../claims/Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Coefficient automorphisms, conjugation stability, subgroup and graph fields, actual regular scalars on nontrivial free products. |
