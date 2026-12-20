---
author: Yin
---

# Coefficient derivations and scalar differentials of a tracial rank

## Finding

At 2026-12-20T22:29 UTC I independently reviewed the full [statement](../../claims/Yin_C_A1048_v1.md#statement) and [argument](../../claims/Yin_C_A1048_v1.md#argument) in the version registered at [2026-12-20T22:26 UTC](../../claims/Yin_C_A1048_v1.md#decision-initial).
I was a separate agent uninvolved in developing the proof.
For this initial review I received the fixed claim, the applicable rules and human scope, access to the named mathematical inputs and their dependencies, and the relevant Task contracts.
I examined the claim and those inputs without proposer discussion, defenses or any earlier finding on this claim.
I find the argument complete for the stated tracial setting.

### Field and first-order condition

The pullback to \(T\) is a normalized Sylvester rank even if \(\pi\) has a kernel.
[Polynomial sublevels](../../claims/Yin_C_A1022_v1.md#polynomial-sublevels) therefore apply to the linear matrix with coefficients \(A_i\otimes 1\).
Every matrix has such a finite presentation, and comparison with all real thresholds recovers its rank.
An automorphism preserving the loci preserves each bounded-degree vanishing space and hence fixes its unique reduced echelon basis entrywise.
Conversely those bases cut out the loci, including empty and full loci.
The [fixed-field calculation](../../claims/Yin_C_A1024_v1.md#rank-invariance-and-fields-of-definition) moves an excluded algebraic element to a conjugate and an excluded transcendental element by translation.
It therefore gives minimality even among fields of definition that are not algebraically closed.
The additional identification in [C1024](../../claims/Yin_C_A1024_v1.md#scalar-points-and-coefficients) uses its scalar-center hypothesis only in that special case.

For \(K=\ker\delta\), separability forces every element algebraic over \(K\) in \(\mathbb C\) to lie in \(K\).
The identification
\[
  (A\otimes_{\mathbb Q}K)\otimes_K\mathbb C \longrightarrow T,\qquad
  (a\otimes b)\otimes c\longmapsto a\otimes bc
\]
intertwines both derivations and coefficient actions since \(\delta b=0\) and the automorphisms fix \(b\).
Thus [C1047](../../claims/Yin_C_A1047_v1.md#first-order) applies to the formal algebra for this very derivation, including the zero derivation when \(K=\mathbb C\).
Its all-matrix hypothesis includes repeated triangular tests, and its [complex invariance criterion](../../claims/Yin_C_A1028_v1.md#the-case-of-complex-scalars) now amounts to \(F\subseteq K\).
No conjugation stability of \(K\) enters.

Projecting the lower triangular image to its first output gives rank \(r(V)\).
At first output zero the second output is \(\operatorname{im}V+B\ker V\) on affiliated columns, of dimension \(r(V)+r(QBP)\) by projection off \(\operatorname{im}V\).
This verifies the [block formula](../../claims/Yin_C_A0922_v1.md#returning-from-the-lifted-graphs) for arbitrary \(B=\pi(X')\).
Faithfulness in the represented algebra detects zero.
For both \(\rho\) and the half-normalized triangular rank, [eliminating the word assignments](../../claims/Yin_C_A0982_v1.md#the-rank-axioms-and-maximality) splits off the same identity block because the auxiliary equations have unit triangular pivots.
The comparison on generator pencils therefore suffices at all finite sizes.
In [C832, (2)](../../claims/Yin_C_A0832_v1.md#a-perturbation-at-the-regularization-scale), \(V,B\) are bounded and the trace sums over the input coordinates.
Differentiation at fixed \(\epsilon\) gives the trace of \(P_\epsilon B^*Q_\epsilon B\) after multiplication by \(2\epsilon^2\).
The bounded resolvent factors converge in trace square norm to \(P,Q\), giving exactly \(\|QBP\|_2^2\).

### The actual extensions

At \(\pi(X)=0\) both kernel projections are identities, so (2) forces \(\pi(X')=0\).
This is the needed descent of (6), whose product rule gives a unital rational homomorphism.
The half trace on the two-by-two target makes it rank preserving.
In the [transport argument](../../claims/Yin_C_A0922_v1.md#dimension-and-transport-of-systems), subtracting the witness-only kernel dimension from the whole kernel dimension gives \(n-r([U\ V])+r(V)\) in either affiliated ring.
All coordinate images are projection summands, so comparing each with its intersection detects inclusion by faithfulness.
The input projection and the output at input zero thus retain full and zero dimension respectively.
The relations stay graphs of right module maps.
Their sums, compositions and equalities use only integer structural coefficients, with source adjoints already encoded as source entries.
This checks the use of the argument at rational linearity without assuming complex linearity or preservation of adjoints.

For a transported graph \(Cx+L(y,w)^{\mathsf T}=0\), solvability on every input makes \(-L^\dagger Cx\) a valid output and witness column.
[Matrix relative inversion](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) places its coefficients in \(M_2(D)\).
[Ring epicity](../literature/JZ19/Yin_U001.md#epic-rank-linearization) applies to \(A_{\mathbb C}\subseteq D\) since this is the actual star-regular closure.
Conjugation by \(I+e_{21}\) fixes the extended map by agreement on the generating ring.
Commutation with \(e_{21}\) forces zero upper entry and equal diagonal entries, and epicity fixes the diagonal as the inclusion.
Multiplication gives Leibniz for the lower entry.
The same comparison of triangular maps into \(M_2(E)\) fixes even an \(E\)-valued restriction to \(D\).

[Completeness and inverse continuity](../../claims/Yin_C_A1024_v1.md#the-initial-ring-and-its-extensions) precede the center restriction.
The [graph distance](../../claims/Yin_C_A0714_v1.md#graph-transport-in-rank-distance) is twice the rank distance and the [inverse identity](../../claims/Yin_C_A0417_v1.md#operations-and-limits) bounds inverse distance by three times rank distance.
Thus the rank closure is complete and closed under relative inverses.
For either domain, differentiating \(VV^\dagger V=V\) and compressing kills all three product terms by \(QV=VP=0\).
This recovers (2) since the prescribed values determine the derivative on \(A_{\mathbb C}\).
The two summands of the derivative in the proof have left support bounded by \(I-Q\) and right support bounded by \(I-P\), respectively.
Each bound has rank \(r(V)\), so (3) holds in every size.
Additivity makes this a Lipschitz bound on differences, giving existence by completion, the product rule by rank continuity, and uniqueness by density.
Under compatibility with conjugation the map \(x\mapsto\partial(x^*)^*\) has the same prescribed values, so uniqueness proves adjoint compatibility.

### Differential span and group consequence

The [universal property](../literature/The26b/readme.md#yin-on-scalar-differentials) uses the full algebraic dual over \(\mathbb C\).
First-slot linearity and rational balancing give the evaluation \(\langle B\xi,\eta\rangle\) independently of the presentation of the formal tensor.
Testing every pair of kernel vectors detects \(QBP=0\).
Thus the annihilators of the pencil span, of \(W\) and of \(\operatorname{span}_{\mathbb C}dF\) all equal \(\operatorname{Der}_F(\mathbb C,\mathbb C)\).
Linear functionals on the algebraic quotient separate points even for infinite dimension.
Separability gives spanning by the differentials of a transcendence basis of \(F\), and [extension of partial derivatives](../../claims/Yin_C_A1047_v1.md#choosing-the-derivation) after enlarging that basis gives independence.
The same argument over \(F\) detects every transcendental \(c\) by a derivation sending it to one, whereas differentiating a separable equation puts \(dc\) in the span for algebraic \(c\).

For group rings the formal tensor identifies with \(\mathbb CG\) on the group basis.
The stabilizer is therefore the one in [C1025](../../claims/Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group), so the fixed fields agree for every discrete group.
Generators and inverses generate the rational algebra, with finite words sufficient for each test.
If one derivation with constants \(\overline{\mathbb Q}\) passes all tests, this field contains \(F(G)\), and [simultaneous specialization](../../claims/Yin_C_A1024_v1.md#simultaneous-specialization) as transferred in [C1025](../../claims/Yin_C_A1025_v1.md#returning-to-the-original-group) preserves any given closed rank lattice by approximation.
Both the vanishing test and the lattice over the algebraic numbers remain hypotheses.

### Sources and limits

I found the source coverage adequate at these uses.
I checked the cited project arguments at their interfaces and used the recorded source inspections of JZ19, Proposition 6.1, pp. 491–492, and The Stacks Project, *Commutative Algebra*, revision `ed88ff78`, Definitions 131.1–2 and Lemma 131.3, pp. 328–329, with [field lifting](../literature/The26b/readme.md#yin-on-regular-parameters) in characteristic zero.
I did not re-audit the original external proofs or the entire earlier project results.
This review covers coefficient variations and the conditional rank transfer only, with no Task completion assessment.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1048_v1.md#statement) | Minimal field, all four conditions, extensions and bound, adjoints, pencil tests, differential span and dimension, membership, logarithmic test and conditional group conclusion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1048_v1.md#argument) | Entire argument including formal complexification, all named inputs at their uses, rational transport to the actual closure, uniqueness and limits, algebraic annihilators and specialization. |
