---
author: Yin
---
# Twisted rank denominators and algebraic exceptional sets for virtually compact special groups

## Finding

At 2026-12-21T23:01 UTC I independently checked the entire statement and argument of C1177 v1 for Yin at Git blob `ca59a6ea72308376a857e0918acd93f6c41e58e9`.
I worked in a separate Codex context and had no role in proof development or repair.
I received the fixed candidate and inspection scope without development dialogue, author defenses or prior verdicts.
I formed my initial findings from the mathematics and necessary inputs before consulting the assessments and earlier reviews.
I then compared the selected dependencies with their actual proof and review scopes.

The argument proves all three assertions and both central extension consequences under the stated hypotheses.
In particular, the extension argument only requires \(A\) to be normal in \(H\).
This finding concerns the fixed claim alone.

### Multipliers and finite subgroups

A finite cover preserves the local isometry into the Artin cube complex, so a normal core gives the first case with \(A=1\).
The free kernel decomposition in C1174 gives torsion-freeness by induction on the Artin graph.
Thus \(S\) and then \(H\) are torsion-free, and every finite subgroup of \(G\) embeds in \(G/H\).
In particular its order divides one fixed index.

The finite presentation of \(H\) and the finite coset relations suffice because every relation reduces to one in \(H\).
With the original generator lifts, each lifted relator and each change between the original section and a word representative uses products and inverses of multiplier values.
Centrality reduces every new cocycle value to a product of powers of the finitely many lifted relators.
Splitting this finitely generated abelian subgroup gives the integral coordinates in (4).
Goodness applies to its finite torsion subgroup with trivial action.
Compactness gives one finite quotient for the continuous cocycle, and the correcting cochain can take values in the same torsion subgroup.
All these changes preserve the asserted field of constants.
A normalized change of section acts by unitary rescaling on the group basis and preserves the identity trace.
On a finite group, averaging the real cocycle in its second slot gives a primitive by the cocycle identity.
Applying this to real linear combinations of the integral components shows that only \(\kappa\) affects the projective dimensions, independently of \(z\).

For each \(J\) in (5), taking cores gives cofinal quotients of its preimage with kernel contained in \(H_0\).
A section at a common refinement gives compatible sections at every level of any prescribed finite subsystem.
Compactness of the product of the finite sets of sections then gives a section into the completion.
The kernel \(H_0\) is finitely generated, good and has a finite classifying space by finite index.
The splitting theorem therefore applies separately to every finite \(p\)-group \(J\).
A quotient excluding a lift still excludes it at every refinement, so a single intersection works for all failures in the finite group \(Q\).

### Descent and rank convergence

I checked the descent and window arguments against [R1124](Yin_R_A1124_v1.md#finding) and [R1126](Yin_R_A1126_v1.md#finding).
Conjugation fixes \(B_0\) pointwise.
An outer class in the kernel of the action on \(A\) has a representative acting identically on \(A\) after an inner correction from \(N\).
Such representatives act by homomorphisms \(A\to B_0\), so their image in the outer group is abelian.
The prescribed map has finite image.
Thus C1174 applies over \(S\), and \(H/L_1\) is torsion-free elementary amenable by extension with kernel \(A\).

Conjugation preserves this quotient property since \(H\) is normal in \(G\).
On \(J=\bigcap_iL_i\) the ratios of the lifted homomorphisms are central and multiplicative.
Their common kernel consists exactly of elements having a common lift.
Hence \(J/K\) embeds in a finite power of \(B_0\), while \(H/J\) embeds in the product of the \(H/L_i\).
Only \(L_1\cap A=1\) is needed for injectivity of \(K\to S\).
The resulting \(D\) meets \(B_0\) trivially, so the pullback comparison uses a single integral change of section for both cocycles.
Its evaluations are constant phases times Laurent monomials.

For \(K'\) as specified, \(H_0/K'\) is torsion-free.
Each finite \(p\)-subgroup of \(P'\) thus maps isomorphically to its image in \(Q\), with a lift through \(G/U\) since \(K'\subseteq U\).
By (5) there is a copy in \(G\) over that same image.
The two restrictions of \(\kappa\) coincide under this identification.
The Sylow restriction formula of C1175 controls each prime separately since the Sylow index is coprime to \(p\).
Consequently \(d_{\sigma_{P'}}(P')\) divides \(d_0\) for the inflated multiplier \(\sigma_{P'}\), and C1175 applies because \(P'\) is elementary amenable.

In the Artin decomposition the map \((q,qr)\) separates an element outside the retract from every point of the retract.
Using pairwise coset differences therefore keeps the chosen free word reduced.
Completing partial translations on a finite ball preserves all the required word paths, as in [R1123](Yin_R_A1123_v1.md#exceptional-parameters-and-central-quotients).
The core of the separating kernel has finite index in the resulting finite extension.
This proves residual finiteness of \(S\) and \(K\).
The second descent over \(S\) applies to \(H\) with the original outer action and a finite target.
Taking finite intersections of conjugates and including \(K\) preserves the required quotient property by product embeddings.
Countability and separation of every nonidentity element give the decreasing sequence, including the trivial kernel case.

For each fixed finite tuple in \(K\), the relations of any bounded length stabilize in the marked subgroups generated by its images.
The image subgroups in \(K/K_i\) are amenable.
For integral matrices the compressed Gram determinant with zero eigenvalues omitted has positive integral value, including the empty product.
After dividing by the size of the Følner set, each fixed moment converges because the proportion of starting points losing any required partial product tends to zero.
The common norm bound and upper semicontinuity of the omitted-zero logarithm give determinant constant zero as in [R1118](Yin_R_A1118_v1.md#determinants-ranks-and-the-examples).
Thus [C476 with R418](Yin_R_A0418_v1.md#marked-convergence-and-the-atiyah-implications) gives convergence for each fixed complex matrix.
Subgroup inclusion preserves the trace by the right coset decomposition.
The multiplier on \(P\) is fixed for this application of C1175, whose ordinary windows commute with projection to \(K/K_i\).
This passes the closed lattice to the limit pointwise.
The reverse inclusion follows from finite block projections of trace \(\dim\rho/|F|\), whose fractions together with \(1\) generate the reciprocal lattice.
The trivial representation gives the full ordinary denominator.

### One window and its consequences

The projected support and the column count allow one choice of \(F\) before varying \(a,z\).
The original bounded matrix gives ordinary window entries linear in the coefficients, with only Laurent phase factors.
Writing \(R=\operatorname{rk}_K Y\), the two comparisons give
\[
  0\le d_0 R/l-d_0r\le d_0nb/l<1 .
\]
Since \(d_0 r\) is integral by (1), taking the floor proves (2) even for zero input width.
Applying (1) already established for \(S\) makes \(R\) integral by inclusion, also at complex nonzero parameter values.
Thus the strict rank threshold from the floor is equivalent to a closed sublevel with an integer threshold.
Clearing Laurent powers permits [the interpolation result](Yin_R_A0164_v1.md#rank-strata-at-fixed-support) in the fixed finite von Neumann algebra of \(K\).

After substitution there are finitely many possible ranks, so the locus below maximum is a proper algebraic subset relative to the torus.
Its Haar measure vanishes by the one-variable polynomial test and Fubini, with constant ranks automatic in zero variables.
The [graph equations](Yin_R_A0791_v1.md#regular-expressions-and-sources) impose the initial support and the correct projected image for a relative inverse.
Each expression needs only finitely many original ranks, since projecting the solution space takes a difference of ranks.
Adjoints preserve the Laurent form on the torus after conjugating constants and inverting phases.
A finite union of the resulting exceptional loci gives generic constancy for the expression.

In one variable \(R_*\ge l r_*\), and each positive loss \(\Delta=r_*-r(z)\) satisfies \(1\le d_0\Delta\).
Hence \(R_*-R(z)\ge l\Delta-bn\ge(l-d_0nb)\Delta\) at each such point.
At all other points nonnegativity suffices.
[The total defect bound](Yin_R_A0038_v2.md#one-variable-total-defect) applies to this bounded Laurent matrix with summed trace and gives (3), including width zero.
The positive coefficient on the left and the rank lattice force finitely many drops.
Residual finiteness gives the determinant bound on \(K\) by finite models.
Two evaluations transcendental over the finitely generated field of window constants embed the same rational function field.
[C476, part 2](Yin_R_A0418_v1.md#finite-extensions-and-inverses) equates the ordinary ranks at any such pair.
Since the field is countable, one evaluation can be chosen on the circle outside all the drops.
The field containment checked above and (2) give the asserted algebraicity.

Central Fourier evaluation gives the phase \(z^{c(g,h)}\) and sends each finite coefficient sum to a Laurent polynomial.
Haar averaging and normalized root averaging recover the corresponding identity traces on products.
The common coefficient norm bound allows increasing polynomial approximation of the support trace in all fibers, as in [R1123](Yin_R_A1123_v1.md#exceptional-parameters-and-central-quotients).
The continuous average equals the maximum.
In one variable each exceptional root of unity contributes its loss precisely at multiples of its order, giving periodicity of the scaled difference for all \(q\ge1\).

### Source coverage

I checked Schreve's arXiv v2, Lemmas 2.1 and 2.3 on p. 3, Theorem 4.2 on p. 7 and Theorem 6.2 and Corollary 6.3 on p. 12.
They supply exactness, goodness under finite index, splitting for the stated kernel and finite \(p\)-group quotient, and the virtual retract and classifying space properties.
I also checked [Haglund and Wise, Definitions 2.3–2.4](../../literature/pdf/HW12.pdf#page=6) for the local isometry convention in C1167.
I accept these sources at their stated applications without a full review of their proofs.

For attribution, [Berlai and Ferov, arXiv v2, pp. 1–2](../../literature/pdf/BF16--arxiv-v2.pdf#page=1) identify right-angled Artin groups as graph products of infinite cyclic groups and attribute preservation of residual finiteness under graph products to Green.
Their [Lemma 3.2](../../literature/pdf/BF16--arxiv-v2.pdf#page=5) uses the same separation of a retract by a pair of finite maps.
[Löh, Exercise 4.E.26(3)](../../literature/pdf/Loh17--author.pdf#page=122) records the finite-rank free case.
The local argument supplies these steps directly.
I found no unresolved source dependency in the inspected proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1177_v1.md#statement) | Both group hypotheses, all normalized multipliers, the common matrix, algebraic loci, loss, field and central conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1177_v1.md#argument) | Whole proof from the finite multiplier and splitting tests through simultaneous descent, convergence, rounding and Fourier averaging. |
| [Finding](#finding) | [Sch14b](../../literature/pdf/Sch14b--arxiv-v2.pdf#page=7) | Lemmas 2.1 and 2.3, Theorem 4.2, Theorem 6.2 and Corollary 6.3 of arXiv v2 with the relevant subgroup hypotheses. |
| [Finding](#finding) | [C1167](../../claims/Yin_C_A1167_v1.md#decision-reviewed-square-actions) | Local isometry criterion and the bounded moment and omitted-zero determinant arguments. |
| [Finding](#finding) | [C1174](../../claims/Yin_C_A1174_v1.md#decision-reviewed-extension-descent) | Descent for both kernels, the Artin free kernel decomposition and the integral pullback comparison. |
| [Finding](#finding) | [C1175](../../claims/Yin_C_A1175_v1.md#decision-reviewed-twisted-transfer) | Finite block traces, prime tests, elementary amenable ranks, ordinary windows and pointwise transfer. |
| [Finding](#finding) | [C1172](../../claims/Yin_C_A1172_v1.md#decision-reviewed-interval-twists) | Free group separation, transcendental evaluation and the central trace and root averages. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Parts 2 and 3 for determinant constant zero and fixed complex word matrices. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Complex polynomial rank sublevels for bounded fixed coefficients after clearing Laurent powers. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Finite graph systems and projected ranks for the affiliated expressions. |
| [Finding](#finding) | [C12 v2](../../claims/Yin_C_A0012_v2.md#decision-reviewed-generic-rank) | Inequality (6) at the exponent width and maximal ordinary rank of the window. |
