---
author: Yin
---

# Independent review of scalar extension from a finite rank denominator

## Finding

At 2026-12-16T13:04 UTC I completed an independent mathematical review for Yin of the [initial C783 v1 candidate](../../claims/Yin_C_A0783_v1.md#decision-initial), Git blob 4c3f39f7d6fde9e161065256985007d85fd60fae.
I worked in a separate agent context without participation in proof development or repair.
I received the fixed input and review scope without development discussion or author defenses.
I formed my findings from the statement, arguments and necessary mathematical inputs before consulting earlier project reviews.
I then checked the dependency decisions and the prior findings used below.
The inspected C778 v1 had blob 2d566de19afdd15cca0d6c60c65d06e88a3aa423.
The other declared dependencies and the JZ19 unit matched commit 695d1157b6fde220f97222a11c14bb88fc1c6513.

**The proof establishes all four equivalent conditions, the simultaneous rank assertion, (6), both center tests and the alternatives when (2) fails.**
I found no unresolved mathematical input.
The result gives a conditional transfer on a fixed group and leaves the general boundedness and scalar hypotheses open.

### The smaller closure and the two obstructions

The equations for a relative inverse in [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) force its output into the initial support and the residual into the kernel of the adjoint.
They work over any conjugation-stable coefficient field.
Projecting a solution onto distinguished coordinates subtracts exactly the nullity on the discarded columns, also after a central cut.
Hence the rank group is unchanged by regular closure.
Strict inclusion of principal right ideals increases the supporting trace by at least \(1/d_k\), so the right regular module of \(R_k\) has finite length.
Each central block idempotent commutes with its range projection and therefore equals it.
Conjugation by group unitaries fixes the polar part and modulus projections of each element of \(Z(R_k)\), putting it in the affiliated center.

In the system for \(u_i w\), the kernel above \(w=0\) has fixed dimension \(h\) since every \(v_i\) must vanish there.
With \(N\) input coordinates the resulting equation matrix has rank
\[
             N-h-1+\operatorname{rk}\Big(\sum_i a_i u_i\Big).
\]
Here the \(u_i\) vanish off \(f\).
Failure of (2) makes the last term strictly smaller than \(\tau(f)\), since a square affiliated operator of full rank on a finite cut is a unit there.
Keeping one nonzero coordinate of \(a\) nonzero under specialization gives a point of \(V_a\) with last term \(\tau(f)\).
This contradicts (3).
Applying (3) to the entries of arbitrary complex group-ring matrices gives \(d_{\mathbb C}=d_k\) and thus a bound on scalar nilpotence by the largest complex block size.

For \(H=G\) the support in [C409](../../claims/Yin_C_A0409_v1.md#a-nilpotent-with-a-prescribed-length) is the ordinary central support.
On a common nonzero central cut, weak density of the group algebra allows a translate between each successive projection and the preceding nonzero product, retaining a nonzero product on that cut.
Orthogonality makes the sum of these \(r-1\) links nilpotent of index \(r\) for \(r\ge2\).
Every finite initial segment in (4) would give such an element of \(R_{\mathbb C}\).

### Fractions and translates

Specialization can preserve finitely many nonzero coefficients by adjoining their inverses before taking a residue field.
The local argument works because clearing the finitely many monic equations makes the residue field integral over a localized polynomial ring, which cannot be a field in positive transcendence degree.
The inclusion of the finitely generated coefficient algebra into \(\mathbb C\) stays injective after tensoring with \(L_f\) over \(k\).
Thus a zero product of two nonzero tensors would survive the specialization that preserves a nonzero basis coefficient in each factor.
For the Ore argument the dimensions of the spaces of monomials are positive and polynomially bounded, so they cannot double at every step.
Right multiplication is left linear and left multiplication is right linear, giving both necessary common multiples.

Condition (2) sends every nonzero element of \(F_f\otimes_k\mathbb C\) to a unit on every nonzero central cut \(z\le f\).
Over its fraction field the minimal tensor argument of [C778](../../claims/Yin_C_A0778_v1.md#central-variables-and-common-denominators) applies without a degree bound.
Commuting a shortest nonzero tensor in an ideal with \(L_f\) after normalizing its first coefficient to one forces all its coefficients into the center.
This proves simplicity, hence faithfulness of the unital cut map.
An \(F_f\)-basis of \(S_f\) gives the required inclusion before localization.

For \(P=vI_n\) with \(v\ne0\), suppose the kernel projection \(p\) on \(f\) is nonzero.
It and every finite join \(q_A\) lie in the same \(R_E\), since only the coefficients of \(v\) and their conjugates need be adjoined.
If \(q_A\) covered any nonzero central projection \(c\le z(p)\), a common **left** denominator of the entries of \((fg)P^{-1}\) would give
\[
                   (wI_n)(fg)=C_gP
\]
in the tensor ring for every \(g\in A\).
In the actual representation \(wI_n\) would then kill each \(gp\), hence the join and \(c\), contradicting faithfulness on \(c\).
This calculation uses the inverse of \(P\) only in the abstract fraction ring.
It yields \(z(z(p)-q_A)=z(p)\) for each finite \(A\).
For fixed \(A\), the differences \(q_{A'}-q_A\) over finite supersets increase to \(z(p)-q_A\).
Central support preserves their supremum by its least-majorant property.
Normality of the trace works for this directed family even for uncountable \(G\).
The selected successive differences are orthogonal, and the total trace missed by their central supports inside \(z(p)\) is at most \(\tau(z(p))/2\).
This gives exactly the forbidden sequence.

All nonzero diagonal denominators are consequently units on \(f\), with inverses in \(fR_{\mathbb C}\).
They commute with the matrix units, so fraction arithmetic extends the embedding.
The adjoint of each denominator is in the tensor image and remains an affiliated unit, hence is nonsingular in the fraction matrix ring by faithfulness.
This proves closure under adjoints.
Diagonal reduction over the division ring splits the kernel and preserves this splitting on extension to \(fU\).
For the resulting idempotent \(b\), the operator \(T\) in the candidate has zero kernel by positive definiteness.
The identity \(Tb=b^*b\) implies that \(bT^{-1}b^*\) fixes the image of \(b\), and it is selfadjoint with image there.
This recovers the actual kernel projection, then the relative inverse.
Minimality on taking the finite product now gives (5).

### Block ranks and the two closures

The diagonal primitive idempotents give isomorphic right summands whose direct sum is the block module.
Their normalized ranks are \(1/n_f\) by additivity, whether or not the matrix units respect adjoints.
If a square submatrix invertible at \(b\) were singular at \(a\), clearing a common **right** denominator would give a nonzero kernel column over \(B\).
The \(k\)-span of its coefficient vectors and the span of their images under the polynomial coefficients give a map between fixed finite-dimensional spaces.
All full column minors of that map vanish at \(a\), hence at \(b\in V_a\), contradicting injectivity.
Conversely clearing each chosen inverse on the right gives \(YZ=vI\).
One specialization of the joint coefficient algebra keeps every selected \(v\) nonzero and sends \(a\) into \(V_a\).
The square submatrices remain invertible over their division rings, while zero ranks already satisfy the upper bound.
This proves simultaneous attainment for the original rectangular size.

For [C412 (6)](../../claims/Yin_C_A0412_v1.md#block-ranks-and-polynomial-multipliers), \(k\) contains \(\overline{\mathbb Q}\), so group polynomials over \(k\) approximate the bounded polar partial isometry in trace \(L^2\).
On the intersection of its initial space with the new kernel the approximation error after compression is isometric.
The squared error thus bounds the rank loss in trace, eventually smaller than every \(\tau(f)/n_f\).
The exact multipliers therefore exist over either field.
When there are several blocks, integral amplification followed by truncation at one above a strict minimum makes the corresponding coordinate one smaller than all others.
Summing over the other minima reverses this difference, and subtracting the common rank by a full row Gram projection isolates the desired coordinate.
The [positive pivots](../../claims/Yin_C_A0132_v1.md#argument) work over either division closure, giving the block identities and then relative inverses by the same support calculation, including the single-block case.
Conversely the [Schur realization](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) of each complementary block projection shifts every rank by the same pivot size.
Thus the common rank vectors give the same strict-minimum test and establish (6).

### Center tests and limits

For torsion-free \(G\), any finitely generated subgroup of \(\Delta\) has center of finite index \(h\).
The coset determinant kills commutators and takes a central element to its \(h\)-th power, so each derived element has trivial \(h^2\)-th power.
Thus \(\Delta\) is abelian.
After clearing the common denominator in \(k\Delta\), a nonzero coefficient minor preserves independence over \(\mathbb C\).
A nonzero Laurent polynomial on the resulting finite-rank free abelian subgroup has Haar-null zero set by successive one-variable slicing.
This gives units on every cut, and localization of the tensor domain for an algebraic \(F_f/F_0\) gives a field.
In a factor the center consists of scalars, and \(1,t\) violate (2) for each scalar \(t\) of \(R_k\) outside \(k\).

A proper block or the kernel of a nonzero central nonunit already gives the stated projection.
For a minimal dependence of length \(j+1\), the \(j\) independent terms remain independent after common bounded left clearing as in [C96](../../claims/Yin_C_A0096_v1.md#alternation-in-actual-affiliated-rings).
Their alternating tensor on the trace vector has squared norm \(j!\) times the positive Gram determinant of the cleared vectors.
Only nonvanishing is needed, with no integrality assumption on \(G^j\).
The coordinate copies are central and belong to \(R_k(G^j)\) by preservation of relative inverses.
The determinant either has a nonzero proper kernel or can be inverted there.
In the latter case column replacement recovers all coefficients, at least one of which is outside \(k\) and hence transcendental.

For a proper nonzero central projection in the torsion-free case, some Fourier coefficient off the identity is nonzero, and its group element has infinite order and commutes with the projection.
The projection lies in the complex rank closure even when obtained over \(k\) on a power.
This meets [C694 (1)](../../claims/Yin_C_A0694_v1.md#statement) exactly.
I checked its argument through the injective Gram conclusion and reused the [independent coverage in R645](Yin_R_A0645_v1.md#finding) for its supporting results.
Restoring the initial selector and omitting the later decision recovers the reviewed C694 blob 25f6225d5ea6a131b383feea6be43dcaced23ddb.
The resulting finitely generated torsion-free group may change.
The transcendental scalar alternative alone carries no such conclusion.

Equality of rank vectors transfers the respective nullity lattices on groups within the contracts of [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0004](../../tasks/Yin_T_A0004_v1.md#contract) and [A0005](../../tasks/Yin_T_A0005_v1.md#contract).
For [A0003](../../tasks/Yin_T_A0003_v3.md#contract), the [existential equation](../../claims/Yin_C_A0131_v1.md#statement) detects the complex regular closure on a finitely generated group, so its equivalence to division closure membership is the complex equality in (6).
This review makes no Task completion finding.

### Sources

I found the source coverage adequate for these uses.
The [retained Stacks Project theorem, Tag 00FV, part (1)](../../literature/pdf/The26b/00FV--20261125.html#00FW) confirms the finite residue extension for finite type algebras, hence residue field \(k\) here.
I checked the candidate's local proof separately.
I used the recorded [Ore localization conventions](../literature/Lin06/Yin_U001.md#crossed-product-and-ore-conventions) and [JZ19, Propositions 3.2 and 3.4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for the fraction and regular closure operations.
I accepted the standard affiliated-ring foundations at that scope without a new audit of their original proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0783_v1.md#decision-initial) | Complete fixed candidate at the stated blob, including all declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0783_v1.md#statement) | Four equivalent conditions, rank vectors, (6), both center tests and failure alternatives under the stated hypotheses. |
| [Finding](#finding) | [Specializations](../../claims/Yin_C_A0783_v1.md#traces-and-scalar-specializations) | Trace group, algebraically closed field, tensor domains and both Ore conditions. |
| [Finding](#finding) | [Obstructions](../../claims/Yin_C_A0783_v1.md#from-maximal-ranks-to-the-two-obstructions) | Graph rank shift, nonzero coordinate, scalar nilpotence and finite common overlap. |
| [Finding](#finding) | [Translates](../../claims/Yin_C_A0783_v1.md#translates-on-a-central-part) | Faithfulness on arbitrary cuts, left denominators, directed joins, fixed coefficient field, common support and regular closure. |
| [Finding](#finding) | [Full minor](../../claims/Yin_C_A0783_v1.md#specializing-a-full-minor) | Rank comparison, simultaneous specialization, both denominators and both directions of the closure criterion. |
| [Finding](#finding) | [Central failures](../../claims/Yin_C_A0783_v1.md#central-failures) | Invariant fractions, algebraicity, factor case, alternation on powers, scalar recovery and the logarithmic consequence. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Affiliated column modules, graph equations, cut dimensions and semisimplicity over the smaller field. |
| [Finding](#finding) | [C778](../../claims/Yin_C_A0778_v1.md#decision-reviewed-central-comparison) | Centrality, minimal tensor length, primitive ranks and the invariant field independently of a finite complex denominator. |
| [Finding](#finding) | [C96](../../claims/Yin_C_A0096_v1.md#decision-alternating-coefficients) | Fraction arithmetic and spatial tensor nonvanishing for independent affiliated elements. |
| [Finding](#finding) | [C409](../../claims/Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) | Common central cut gives the required scalar nilpotence index with the full group as subgroup. |
| [Finding](#finding) | [C412](../../claims/Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Compression, strict minima and recovery of both closures over the indicated dense fields. |
| [Finding](#finding) | [C694](../../claims/Yin_C_A0694_v1.md#statement) | Infinite-order Fourier pairing and the resulting injective integral Gram matrix on a possibly different torsion-free group. |
| [Finding](#finding) | [Regular closures](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Positive definite involution, relative inverses, supports and actual regular closures. |
