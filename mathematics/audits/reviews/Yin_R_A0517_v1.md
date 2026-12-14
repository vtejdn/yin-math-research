---
author: Yin
---

# Independent review of the determinant bound when the subgroup acting trivially on a jump is cyclic modulo the upper subgroup

## Finding

At 2026-12-14T07:22 UTC I independently reviewed for Yin the entire [C572 v1 candidate](../../claims/Yin_C_A0572_v1.md#decision-initial) dated 2026-12-14T07:18 UTC.
Its unfiltered Git blob hash was `18084f66e99e9a6f2c9e0a8b60a8d816cac8bfaa`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and scope, including the uses of C568 and C571 and the comparison with C569, without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs before consulting supporting project reviews and a format example.

The argument proves (2) and (3) with the additional alternative (1), including mixtures of the three hypotheses, the stated equivariant approximations and the version using finitely generated subgroups.
The weaker condition (4) suffices on the countable groups where it is imposed directly.
The bound at rank zero and on finite extensions is the lower bound zero for the omitted-zero logarithm.
The dyadic example separates the hypotheses for the given extension and order.
The unrestricted lower-bound questions in A0006 remain open in this argument.

### The weight on a cyclic stage

The quotient order supplies the required disjoint supports over \(E\), even when conjugation on \(K\) preserves no order there.
I checked the use of C568 up to the construction of the finite lattice divisors.
Local indicability gives the actual division rings and finite logarithms by C567 and [C513](../../claims/Yin_C_A0513_v1.md#statement).
At a jump the intervals for \(N_0\) in \(H_0\) give the expansion by \(\Lambda\) with coefficients in \(D_N\), so least entire terms multiply.
For cyclic localizations the kernel of a primitive direction can instead be used by the cyclic fraction argument, independently of this order.
The lifted lattice basis gives the iterated skew Laurent rings of C550.
The cyclic comparison and the limit over finite sign conditions supply the nonnegative logarithmic weight before either action hypothesis in C568 is used.
The width is positive on every simple class.
Induction preserves the ratio on each factor, and transport preserves the logarithm while multiplying the width by \(r_j\).

For a surviving direction the extension to \(\mathbb Q\) is obtained by extending the rational linear functional on the span of \(L\).
The maps from \(S_{L'}\) first localize using the primitive character with image \(\varphi(L')\) identified with \(\mathbb Z\).
The next extension tensors the right coefficient spaces with \(D'\), using powers of the same generator lift.
It preserves finite dimension and exactness, so taking \(P^*\) is legitimate and negligible modules contribute nothing.

In (5) the orbit may be infinite but only finitely many of its classes occur in any one restriction.
For \(C\subseteq C'\) take lifts \(t\in H\) of the cosets of \(C\) in \(C'\).
The summand \(Y\otimes t\) on restriction of the induction has action \(y\cdot a=y(tat^{-1})\) for \(a\in T_C\), hence is transport by \(t^{-1}\).
Each summand gives the same multiplicity sum over \(H\cdot P^*\) on further restriction.
The factor \([C':C]\) cancels against the change from \([C:C_0]\) to \([C':C_0]\), without a bound on any individual multiplicity.
Any finite set of rational degrees together with \(1\) generates a cyclic stage.
The product sequence with injection by left multiplication gives additivity on nonzero polynomials, and common right multiples give the extension to \(F^\times\).
The units in \(D'\) and \(H\) have weight zero.
Column reduction preserves the cokernel and the determinant value, and projection in a triangular presentation gives the sum of the diagonal weights.
Compatibility on principal quotients thus gives \(v_{L'}\partial_{L'}=v\) and compatibility under induction by C550.
The chosen occurrence of \(P^*\) gives \(v_L(P)>0\).

### Detection and finite support

For (6), a simple \(T_C\)-factor of the image of \(Q\) contributes a translate \(hP^*\) for some \(h\in H\) upon restriction.
A simple submodule of its restriction exists by finite dimension, and the sum of its translates under the finite coset basis is a nonzero \(T_C\)-submodule.
It exhausts the factor and is semisimple since a maximal independent collection of these simple submodules already contains the others in its sum.
The selected translate therefore embeds, and multiplication extends the embedding to a surjection from its induction.
Exact induction and associativity of tensor products place this common factor in the image of some constituent of the induction of \(hP\).

The flags for the two occurrences, the isomorphism of their quotients and the inverse matrices involve finitely many rational expressions over \(M\).
Their extra degrees lie in \(\ker\varphi\), so the cyclic image stays \(C\).
The generator lift \(t\) normalizes the enlarged coefficient division ring because \(H/N\) is abelian.
The invariant blocks for both powers \(t^{\pm1}\) and the intertwining equations thus descend.
A common nonzero subquotient there suffices, since any of its simple factors identifies a common surviving class by C550.
The common factor criterion gives (6) by conjugacy in \(H\).

At \(L\) this leaves precisely \(H\cdot P\) by inner invariance.
Thus \(H\le J_v\), and every member of \(J_v\) preserves the support of \(v_L\) by principal generation, giving \(J_v\le J_{[P]}\).
The stabilizer of \(P\) permutes the finite list at \(C_0\), and fixing \(P^*\) preserves its entire \(H\)-orbit and every restriction in (5).
Multiplication by \(H\) then gives the finite index in (7).
At \(L'\) the detected classes can meet several \(H\)-orbits, all represented in the finite induction of \(P\).
If \(k\in\widehat J_0\) preserves one such orbit and \(U\) represents it in that induction, write \(kU=hU\).
Then \(h^{-1}kP\) and \(P\) have inductions with common factor \(U\), so \(k\in J_{[P]}\).
A source class of ratio \(a\) can contribute only for \(r_j=a/a(P)>0\).
At that dilation, induce to a common finite lattice and vary the transport by \(\widehat J_0\).
For any source class and detected orbit the successful transports there lie in a single set \(J_{[P]}k_0\) if nonempty.
Together with (7) this proves (8) even when \(J_v\) permutes the detected orbits.

### Reduction on ordered cosets

For \(aT_C\cap bT_C=arT_C\), the map \(x\mapsto ax+bT_C\) has kernel \(rT_C\).
Thus \(v(b)=0\) forces \(v(r)=0\), giving the right denominator condition.
If \(a\) is also a denominator then both multipliers have value zero.
This permits simultaneous clearing in each column.
Removing unit denominators gives principal generation of every finitely generated right ideal at one cyclic stage and then in \(S'\).
It also gives common nonzero right multiples, with fraction ring \(F\).
After triangularization a zero sum of nonnegative diagonal values forces every diagonal to be a unit of \(S'\), and the inverse gives the converse in (9).
These are the coefficient hypotheses of C571.
There is no need to minimize a positive value in an arbitrary ideal.

The ordered group \(J_v/H\) embeds in the cyclic group of (4), so is trivial or infinite cyclic.
In the latter case the powers of one lift give the series law with \(\alpha=\operatorname{Ad}_u\), preserving \(S'\) and \(v\).
On \(G/H=B/H_0\) the free right action is increasing in each argument, so the support calculation of C525 applies.
Changing representatives inserts units of \(H\), and a left coefficient from \(E\) acts at \(sH\) by its conjugate under \(s^{-1}\) in \(E\subseteq S'\).
Hence \(E*B\) preserves \(V\).
The embedding by convex intervals identifies the ordered path inverses on \(W\) with the formal inverses.
Together with C567 (1) applied also to inverses this gives the ambient right-linear action of \(D_G\).

The invertible constant of \(L_+\) remains invertible at every site after conjugation.
Outside the finitely many \(J/H\)-orbits selected by the letter jumps the whole diagonal inverse is over \(D_N\).
Within each such orbit representatives \(sj^{-1}\) give the determinant count transported by \(\beta_j\), so (8) and (9) leave finitely many exceptional \(\Gamma\)-orbits.
On their complement the diagonal inverses preserve both modules.
After diagonal inversion, an unmatched step in a longer path advances strictly and a matched step preserves strict inequalities.
The finite alphabet subsequence argument therefore excludes descending endpoints and infinitely many paths to one endpoint, also when paths leaving the complement are disallowed.
Since projections onto unions of orbits are right-linear, complementary elimination gives isomorphisms of pairs.
Each remaining orbit has a common basis element over \(R\) and over \(\mathcal E\).
Every correction through the complement advances strictly, leaving each site diagonal unchanged.

For the infinite cyclic action, bounding a site between two translates of another is symmetric by translating back and transitive by composing the bounds.
The classes are convex, so different classes give a triangular system.
For a site \(\rho\) in the class of \(\omega\), the integers \(i\) with \(\rho u^i\ge\omega\) form a nonempty set bounded below.
Its least member gives the unique representative in \([\omega,\omega u)\).
A negative power sends any such representative below \(\omega\).
Thus the class matrix has only nonnegative degrees and its constant is triangular with the original site blocks on the diagonal.
C571 (3) and triangular additivity now give (10).
The trivial action gives a finite triangular matrix directly and an empty exceptional set gives zero.

### The two systems and the obstruction

For \(x=g a L_+^{-1}b\) from C567 the constant of \(L_+\) is the identity.
The Schur complement of \(P_x\) in \(Q_x\) is \(x\) with positive sign.
Multiplication of the last row by \(g^{-1}\) preserves the pair in both directions and leaves a positive system with constant Schur complement \(ab\ne0\).
At \(sH\) the endpoints become \(s^{-1}a s\) and \(s^{-1}b s\).
A product of nonnegative degrees dominates each factor, so deletion of letters outside the conjugate convex subgroup keeps precisely the terms of the normalized restriction.
The difference in (10) is therefore (11).
For the shear the off-diagonal dependencies run from \(j\) to the auxiliary block and then to \(i\), giving the same size for both systems.
Permutations and identities have size zero.
Elimination with row and column additions and permutations leaves the pivots themselves on the diagonal, so reversing those operations gives an ordered product of the required factors.

I checked the direction of C571 (5) for this product.
All system blocks preserve their indicated modules, while only the product \(A\) among the Schur complements needs to preserve \(V\) in matrix size.
The full combined system is triangular with diagonal \(Q_i\), and the auxiliary one has diagonal \(P_i\) and negative identities.
For these combined systems write \(X=A\) and use the remaining block notation of C571 (4).
On every representative \((z,w)=(0,Xy)+Q(a,b)\) in the image of C571 (9), its formula (10) gives
\[
           C X^{-1}(w-BP^{-1}z)-z=C(y+b)-Pa-Cb=Cy-Pa .
\]
This represents \([Cy]\) in the auxiliary cokernel.
After insertion and projection in the two finite reductions this inverse on the image is given by a finite ambient matrix, hence has a fixed lower bound on degree shifts.
The surjection inequality of C571 then gives the required sign \(w(Q)\ge w(P)\).
With the representatives \(sj^{-1}\), each smaller orbit corresponds to \(J_v j\), and the omitted factors in C568 (7) are killed in \(D_N^\times\) under every transport.
This proves (12).

In the example of C569 take the identity rational direction at \(L=\mathbb Z\) and the simple quotient by \(1-2t_1\) there.
Its width is one and its logarithmic difference is \(\log 2\).
Formula (5) gives the polynomial weight one at this stage.
The resulting localization is among those covered by C569 (1), and the quotient by this polynomial has its ordinary series filtration by coefficientwise lifting.
The injection of two copies into one in C569 sends the order-zero vectors \((a_l,0)\) to series of order at least \(l^2+1\).
Its inverse on the image violates every fixed degree bound.
Thus assigning the positive size to this presentation is compatible with the failure of a finite positive additive length on the whole indicated category.
The new comparison requires common right multiples in \(S'\) alone, leaving room for the failure of the right Ore condition on the series ring.

### Summation, limits and example

Transport the terms of ratio \(a\) to \(a_*>0\) using \(j_a\) with \(r_{j_a}=a/a_*\), then induce to the common lattice in C551 (11).
This preserves their total logarithmic weight.
Choosing \(P\) there ensures detection of exactly \(H\cdot P\) on this lattice.
Only \(j=k j_a\) with \(k\in\widehat J_0\) contribute for ratio \(a\), and each member of \(\widehat J_0\cdot P\) is carried into \(H\cdot P\) by exactly one set \(J_{[P]}k_0\).
Its signed multiplicity thus occurs with factor \(v_L(P)[J_{[P]}:J_v]>0\) in (12).
The logarithmic weight is constant on the orbit, so summing gives \(d(X)\ge0\) for the product of C568 (7), also for empty support or only zero ratios.
This uses no uniform lower bound on positive weights.

The least \(N\)-coset of each normalized upper restriction is the lower restriction, since the nonzero constant survives.
Only jumps of the finitely many letters can change a restriction.
Adding the orbit inequalities, including those from C568 at the other jumps, telescopes from the logarithm on \(K\) to the pivot logarithms on \(G\).
The multiplication law of C567 (6) introduces a monomial and a conjugation, both removed by applying \(\ell_K\) to the first coefficient.
This gives (2) for the chosen pivots.

Power bounds describe the restricted jump by intersection.
Any element normalizing its upper subgroup normalizes the ambient upper subgroup by those bounds, and a dilation fixing the nonzero restricted jump quotient equals one.
The kernel of the map to \(J_0/H_0\) is the restricted upper subgroup, giving inheritance of (1).
The subgroup generated by the finitely many lifts and kernel data in the entries suffices and the subgroup traces agree.
This also proves the version assuming the hypotheses only on finitely generated subgroups.
No inheritance of (4) is needed.

In the equivariant quotients the finite list of denominators and leading numerators in Gaussian elimination survives eventually, including its translates by equivariance.
C568 (9) uses the uniform logarithmic tail from [C542 (4)](../../claims/Yin_C_A0542_v1.md#one-variable-in-a-determinant) for fixed support size and height on the kernel.
It applies separately to the numerator and denominator of the first coefficient.
For the group matrix, bounded Gram moments converge and regularization by \(\tfrac12\log(\epsilon+x)\) gives the upper semicontinuity required in (2).
Left clearing of crossed product coefficients adds the same logarithm times the matrix size on both sides.
For (3) the spectral subspace of the absolute value of the selected minor for \([x,\infty)\), \(x>0\), embeds in the input coordinates.
By the output norm comparison of [C509](../../claims/Yin_C_A0509_v1.md#stabilization-and-iteration) it meets the spectral subspace of the full absolute value for \([0,x)\) trivially.
Subtracting from the equal positive ranks and integrating gives the omitted-zero bound for every such minor.
C567 (5) gives the finite sum of prime losses.
Rank zero gives zero and passage to the larger matrix over a subgroup of finite index multiplies the summed spectral traces by that index.

Finally the two integer coordinates and the positively scaled translation subgroup give the stated bi-order and the three Archimedean factors.
Conjugation by the doubling generator gives all dyadic translations from \(t_1\), and the \(B\)-orbit of \(e_C\) generates the kernel.
The bottom quotient admits no nonzero integer character by repeated division by two.
Its dilation kernel modulo translations is the last copy of \(\mathbb Z\).
The first positive multiple of \(2^{-i}\) in \(\mathbb Z\) uses \(2^i\) copies, giving the stated periods.
For a common period multiple \(m=2^jd\) with \(d\) odd, the translation through \(d/2\) must fix the image of \(e_C\).
Removing the integer translation through \((d-1)/2\) forces the two specified basis vectors to agree in every such quotient.
This proves the exclusion even for approximation in the specified order.

### Source coverage and limits

I checked the indicated project arguments at their uses and compared them with the supporting reviews below.
The unfiltered C571 and C569 inputs agreed with the respective candidate hashes in R516 and R514 before adoption.
I checked the subsequent decisions and the clarification in the opening of C571 about finite strictly positive weight on \(R/PR\).
Their mathematical inputs here are unchanged.
C569 supplies the obstruction for comparison, while the determinant proof uses C571.
I used the recorded checks of the [ordered series foundation](../literature/DR97/Yin_U005.md#malcev-neumann-foundation-and-optional-free-field-identification), [Hughes-free uniqueness](../literature/JZLA20/Yin_U001.md#key-induction) with the [source corrections](../literature/JZLA20/Yin_U001.md#source-corrections), [affiliated logarithms](../literature/HS07/Yin_U001.md#affiliated-logarithms) and [Fourier conventions](../literature/Den09/Yin_U001.md#group-fourier-convention).
I found no unresolved mathematical dependency or missing attribution for the inspected uses.
I did not re-audit the original external proofs, assess novelty or review completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0572_v1.md#decision-initial) | The open decision of 2026-12-14T07:18 UTC and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0572_v1.md#statement) | Both determinant bounds, mixed jump conditions, approximations, subgroups, the countable stabilizer version and finite extensions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0572_v1.md#argument) | Whole proof including (4)–(12), rational weights, reduction, the Schur systems, summation and the dyadic example. |
| [Finding](#finding) | [C568](../../claims/Yin_C_A0568_v1.md#decision-reviewed-abelian-kernel) | Quotient order, division rings, finite lattices, other jumps, (7), telescoping, finite support subgroups, equivariant quotients and final inequalities as in [R513](Yin_R_A0513_v1.md#finding). |
| [Finding](#finding) | [C567](../../claims/Yin_C_A0567_v1.md#statement) | Positive presentations (1), regular and residue ranks, (5) and the product convention (6) as in [R512](Yin_R_A0512_v1.md#finding). |
| [Finding](#finding) | [C549](../../claims/Yin_C_A0549_v1.md#cyclic-stages-and-induction) | Coset basis, product sequence and [denominators](../../claims/Yin_C_A0549_v1.md#the-ring-where-zero-counts-are-inverted) through finitely generated ideals and the inverse test as in [R492](Yin_R_A0492_v1.md#finding), with (5) checked here. |
| [Finding](#finding) | [C550](../../claims/Yin_C_A0550_v1.md#statement) | Principal generation, surviving simples, logarithmic weights, widths, induction and common factors as in [R493](Yin_R_A0493_v1.md#finding) and the quotient setting of R513. |
| [Finding](#finding) | [C551](../../claims/Yin_C_A0551_v1.md#argument) | Rational direction, finite descent, dilation test and signed summation as in [R494](Yin_R_A0494_v1.md#finding), allowing several detected orbits after induction. |
| [Finding](#finding) | [C525](../../claims/Yin_C_A0525_v1.md#the-modules-on-ordered-cosets) | Ordered supports and [complementary path inverse](../../claims/Yin_C_A0525_v1.md#solving-away-the-other-cosets) as in [R468](Yin_R_A0468_v1.md#finding), with the coefficient domain of (9). |
| [Finding](#finding) | [C571](../../claims/Yin_C_A0571_v1.md#statement) | Hypotheses, reductions, triangular rule and (3)–(5) for the actual systems, including [the inverse on the image](../../claims/Yin_C_A0571_v1.md#a-comparison-without-a-length-on-the-whole-category) as in [R516](Yin_R_A0516_v1.md#finding). |
| [Finding](#finding) | [C569](../../claims/Yin_C_A0569_v1.md#statement) | Positivity restriction and the [failure of bounded degree loss](../../claims/Yin_C_A0569_v1.md#closed-images-and-the-inverse-bound) as in [R514](Yin_R_A0514_v1.md#finding). |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Summed matrix trace, zero omitted and scope of the group hypotheses. |
