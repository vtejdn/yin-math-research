---
author: Yin
---

# Integer kernel dimensions with abelian denominators

## Abelian denominators

At 2026-12-13T08:18 UTC I completed the mathematical inspection for Yin of the [candidate dated 2026-12-13T08:00](../../claims/Yin_C_A0457_v1.md#decision-abelian-denominators).
I received the fixed work, the research objective, the requested checks and the applicable rules.
I took no part in development or repair and read no drafts, development discussions or author defenses.
I reconstructed the argument and reported my first findings before consulting prior findings on the older inputs.
The sources and unchanged parts reused below are identified separately.

The [whole argument](../../claims/Yin_C_A0457_v1.md#argument) establishes the [statement](../../claims/Yin_C_A0457_v1.md#statement) at its stated scope.
I found no unresolved mathematical premise.
The initial decision lists the free flag comparison, but the model also uses a specific three-level construction in a different section of the same claim.
I checked that input directly and bind it below for inclusion among the dependencies of an adoption.

The result gives integer trace under the specified hypotheses and a finite reduction in (18) under the weaker filtration hypothesis.
For [A0001](../../tasks/Yin_T_A0001_v1.md#contract) it leaves open projections without the support in (1), and it gives no general method of passing from a two-sided expression with one inverse to (1).
The [A0002](../../tasks/Yin_T_A0002_v1.md#contract) result imposes necessary conditions on a zero product with an abelian support subgroup for its sum of squares.
Neither the finite reduction nor the ring example settles either contract.

### Support, central coefficients and finite actions

A nonzero Laurent polynomial has a null zero set on its finite-dimensional torus by taking one variable at a time.
The subgroup copies on right cosets give injectivity for it and its adjoint, hence an affiliated inverse.
In (1), the input cosets \(gH\) and all their outputs under the finitely many labels of \(X\) give the stated finite matrix over \(\mathbb CH\), including when a coefficient is zero or an output coset occurs more than once.
The nonzero minors witnessing both the rational rank and the independence of the cleared kernel basis remain nonzero almost everywhere on one finite-dimensional torus.
All larger minors vanish identically.
This gives the Gram formula, including the empty and full kernels.
The compressed kernel is exactly the part of the full kernel in the chosen input subspace.
The projected identity vectors already lie there, so their compressed projections coincide with the original ones.
They determine the convolution entries by right translations.
Conversely the expectation on each coset commutes with right multiplication by \(s\) in the indicated coefficient coordinates.
Multiplication by the affiliated inverse of \(s\) recovers the rational coefficients and shows that all other coefficients vanish.
This direction uses no kernel assumption.

The semicircle example shows exactly why finite coset support alone fails to imply a denominator for arbitrary projections.
In the two-variable example the row annihilates \(v\) before the unitary change of coordinates and has rank one almost everywhere.
The first and second columns of the conjugated projection have right denominators \(d\) and \(gdg^{-1}\) respectively, which commute in the indicated subgroup.
The first diagonal entry has the two different axis limits on the punctured torus.
There a continuous representative would agree everywhere with the quotient.
Both absolute summability and a denominator nonvanishing at one would contradict this, including for the stated shear.

For a central subgroup the reduction to finitely generated subgroups preserves the trace and the projection identities by subgroup inclusion.
For a label of order \(d\), conjugate lifts over the same label differ by a central element whose \(d\)-th power is one.
This proves uniqueness, and transporting the product of two monomials by the first label proves cyclicity of (3).
The matrix trace uses all diagonal entries with no normalization.
Adjoining inverses of the required nonzero coefficients and minors makes them units under every subsequent scalar specialization.
The rational localization is nonzero and of finite type.
A maximal-ideal quotient gives a number field, where clearing finitely many integer denominators allows reduction above every sufficiently large rational prime.
The group exponents stay integral and the variables stay indeterminate.
Only the algebraic identities are reduced, with no need for a reduced involution.

The finitely many orders to be preserved admit a common power \(N=p^l>1\) congruent to one modulo all of them.
Rotations act on closed matrix paths including their indices and labels.
Every orbit except the constant diagonal words has size divisible by \(p\), even when the period is a proper divisor of \(N\).
Infinite-order labels cannot enter the finite-order calculation through their powers.
For a constant word the ratio to the conjugate lift contributes its \(N\)-th power and the extra factor \(z^{(N-1)/d}\).
At the identity (4) forces a constant by unique factorization.
At order \(d>1\) a nonzero solution would have all the indicated integer valuations, forcing \(z\in H^d\), impossible since multiplying the lift by an inverse root would realize torsion in \(G\).
The finite cyclic direct factor example shows the significance of this obstruction.
The simultaneous subsequence at the trivial character exists by bounded subgroup expectations and positive measure of open sets.
Every coefficient equation involves only finitely many products.
The cocycle and lift ratios tend to one, and the identity coefficient already has constant trace.
The resulting ordinary idempotent thus has zero nonidentity finite-order sums.
The support theorem on the remaining classes and ordinary augmentation give (2) for each such limit.

For the restriction to \(L=C_G(H)\) the diagonal coset blocks give exactly (5) with the conjugated identity coefficients.
Their integral is multiplied by \([G:L]\).
For infinitely generated \(H\) the field calculation still uses only finitely many monomials for a fixed equation, class and power.
The scalar specialization can precede enlargement of the lattice for that power, since monomials remain distinct.
A missing \(d\)-th root cannot appear in a smaller lattice.
For the elementary abelian action the specialization itself needs only the finite invariant lattice of the equations, retaining the original torsion-free \(Q\) when required.
Commuting involutions diagonalize over the rationals and saturation gives a primitive flag.
A residual pole on an invariant cyclic divisor would violate boundedness on open subsets arbitrarily close to it.
After cancellation evaluation therefore preserves the bound, products, involution and the induced action.
All terms on the left of (5) have equal final evaluations.

With a single involution one may shrink \(H\) first, allowing the quotient to acquire torsion.
The negative sublattice is saturated and the action on the quotient lattice is trivial.
A lift power lying in that negative sublattice for a label acting by the involution would be both fixed and inverted, hence trivial.
This excludes the needed lift after the first specializations.
For classes inside \(L/H\) the original restriction already has zero sums with the lift ratios.
At the final character, summing over the subgroup classes gives the ambient class sum multiplied by \([G:L]\), since every diagonal block contributes one conjugate of each label.
This accounts for both kinds of finite-order classes.

### Reduction and lifting of differences

In (7) the conclusion concerns coinvariants for the enlarged acting group over \(\mathbb C\).
The extra translations are essential to the given induction.
The common fixed lattice is saturated, and the original rational flag descends with jumps of at most one.
Extending a basis of the fixed lattice by lifts of an adapted quotient basis places the entire fixed lattice below the last variable \(u\) in the nontrivial case.
The trivial action only requires preservation of nonvanishing.

Partial fractions over the lower field split off every Laurent degree and each orbit of a pole of a given order.
Transport and addition in a representative summand are inverse to inclusion after taking stabilizer coinvariants, since any vector and its transport differ by an allowed relation.
Each primitive Laurent representative of a pole has positive width in \(u\).
Localizing in the lower variables therefore cannot make it a unit or turn two nonassociate irreducibles into associates.
After a monomial shift its ordinary representative is irreducible and free of coordinate factors.
The factorization test is finite because total degrees add, and positive degree in each factor is witnessed by some nonzero nonconstant coefficient.
Over \(\mathbb C\) a proper ideal of the test equations would lie in a maximal ideal with residue field \(\mathbb C\), giving the excluded factorization.
Thus the certificates of the unit ideal persist under every allowed specialization.
With supports retained, a possible orbit match specifies a permutation of two finite supports.
The exponent and shift equations are integral, and the scalar proportionality conditions for each permutation are preserved by finitely many unit tests.
This controls even infinite stabilizers at once.

Rotation of \(u\) alone kills a nonzero Laurent degree in the enlarged quotient.
For degree zero the fixed lattice downstairs is precisely the old one.
For a nonzero finite pole of degree \(b\), the action on the constant term of its monic polynomial is multiplication by \(\lambda_\gamma^b\) on the stabilizer.
The order comparing the last exponent first is preserved under all the shears.
The leading monomial of a rational function is multiplicative by clearing its denominator, so adjoining \(z=v^{1/b}\) in the enlarged exponent lattice gives \(\gamma z=\lambda_\gamma z\).
Consequently \(w=u/z\) and the coefficients of \(z^{-b}P(zw)\) are fixed.
The component of numerator degree \(j\) acquires the factor \(z^{j-bm}\), precisely canceling the stabilizer twist at pole order \(m\).
The projections to these coefficients still intertwine the reduced actions.
This step uses an exponent lattice extension and requires no separability.

For an invariant rational function the coprime numerator and denominator transform by the same Laurent unit.
All differences of exponents in their joint support have finite orbit.
For each unipotent integral transformation the geometric sum of any positive length is invertible over \(\mathbb Q\), so a periodic exponent is fixed.
This puts the invariant coefficients in the fixed-lattice field.
The translations supplied by induction thus fix them and extend by fixing \(w\).
On \(u\) the resulting multiplier is the root of unity by which the translation changes \(z\).
The translations restrict to allowed ones upstairs since \(M^\Gamma\subseteq (M'')^S\).
With \(u\) unchanged as the base variable, monomial classes of \(M''/M'\) are independent by clearing denominators and span by finite dimensionality of the resulting domain over the original field.
The zero-class projection commutes with the stabilizer and these translations.
Applying it to the differences gives exactly (7).
Only finitely many lower coefficient tests were added in this induction.

For (9) the multiplier \(b_0\) is invariant in the lower field.
Powering is additive and respects differences, shifts Laurent degree \(j\) to \(Nj\) and preserves properness at infinity and regularity at zero of the proper fractions.
A least nonzero absolute Laurent degree with nonzero class would have no contributing predecessor.
At the largest surviving pole order \(m\), transport inside one orbit before powering.
Only that order can contribute at \(mN\) there, and reduction of the powered numerator modulo \(P\) gives (10).

The residue action at order \(m\) has multiplier \(\lambda_\gamma^{-bm}\).
At order \(mN\) it is its \(N\)-th power.
After undoing the invariant \(b_0\), the residue map has an equivariant additive left inverse.
Indeed \(b<p\) ensures separability over \(L\), so \(E/E^N L\), also purely inseparable, is trivial.
Since \([E^N:L^N]=[E:L]\), the lower monomials with exponents between \(0\) and \(N-1\) still form a basis over \(E^N\).
The stabilizer preserves the zero exponent class and permutes the others.
The new multiplier belongs to \(E^N\), so projection to that class followed by the unique \(N\)-th root intertwines the two twisted actions.
This proves injectivity even on coinvariants.
The resulting order \(mN>m\) is impossible.
The remaining constant Laurent term obeys the lower-dimensional equation.
In rank one the valuation calculation gives zero for \(d\nmid a\) and a scalar for \(a=0\).
The decompositions for the iterated constants and the coefficient tests of (7) for \(f-c\) can all be fixed before choosing the prime.
This avoids any assumption that coinvariants themselves commute with reduction.

### Integrals, finite-order transport and signs

In (11) a finite difference expression uses finitely many transformations.
For each torsion prefix the least common multiple of the orders of its coordinates and the finitely many translation factors bounds the orders of the coordinates of every transformed prefix.
At full length the admissible orbit is finite, and the sum of each difference there is zero.
Over a shorter orbit each next coordinate has the form \(\xi\zeta\) with finitely many multipliers independent of \(\zeta\).
Transformations between base points biject the fibers.
At each base point each selected denominator has a nonzero Laurent coefficient in the remaining-variable expansion, leaving finitely many bad next coordinates after these rotations.
For any other coordinate the bounded total function converges along approximating torsion values almost everywhere in the remaining variables.
Continuity off its denominator and full support of Haar measure give the same bound on each such slice.
Dominated convergence and integration in \(\zeta\) prove the induction, without integrating the separate summands of the differences.
The first coordinate is fixed, and after cancellation in the bounded total function the same argument gives the value at one.
This also covers the last variable, with a point as the remaining torus.

For (12) finite-order labels act trivially on the remaining lattice.
When \(g^d=x_1^a\), a lift of a centralizing element changes \(g\) by an element of the lattice whose \(d\)-th power is one.
Conjugate lifts are therefore unique.
For \(xy\) in the class, the action of \(y\) on coefficients equals that of \(x^{-1}\).
Conjugation by \(u_x^{-1}\) carries both the product of lifts and its selected conjugate lift to their counterparts for \(yx\).
Ordinary matrix cyclicity after this conjugation gives the required equality modulo centralizer differences.
In a fixed diagonal word the label commutes with its own coefficient, and transport respects powers.
Thus the prime-power calculation gives (9) in this quotient.
The transported sum is bounded, so (7) and (11) identify its integral before and after the first specialization.

For the identity this preserves the original trace throughout.
For any other finite-order label the original lift power cannot be a \(d\)-th power in \(H\) since the lift centralizes \(H\).
Removing the divisible higher exponents and killing the lower ones first leaves precisely one nondivisible exponent.
The integral is zero at this stage and remains zero after specializing this variable.
Later stages have power one and preserve that same zero by the scalar case of (9).
The images of the same transporters and ratios give the next transported sum.
No torsion-free assertion about an intermediate quotient is needed.

Under (13) the saturated rational flag gives the indicated signs.
The tail sign kernel \(Q_k\) is normal of finite index and acts unipotently after the first \(k\) specializations.
All coset blocks specialize equivariantly because conjugation preserves the flag and all changes of lift are lattice monomials.
For \(k=0\) the identity calculation on the restriction equates the two traces after the same index multiplication.
For an order-\(d\) element the last negative sign is a class invariant, and the action on the remaining lattice is trivial for this element.
Consequently (14) is independent of its lift and invariant under conjugacy.
It gives exactly the obstruction used in (12) for every subgroup class in the ambient class.
Their sums recover the ambient sum times \([Q:Q_k]\).
Classes disjoint from the initial support cannot arise by specialization.
With an initial segment of negatives, finite order gives minus the identity on that segment, so a fixed lift power there would be trivial.
The empty segment works as well.
Arbitrary finite-index triangular restrictions only give their respective index multiples under the stated assumptions.
For the order-three example the nontrivial powers have no rational eigenline, even on a finite-index lattice, while the third power acts trivially.
Both the lattice and the quotient \(\mathbb Z\) are torsion-free, and the preimage of \(3\mathbb Z\) is abelian of index three.

### Filtrations and the graded map

The normal core of the subgroup with trivial diagonal signs acts with a unipotent flag.
Its common fixed space is invariant under the whole group.
The induced flag on each quotient again has trivial successive actions, so repetition gives the filtration in (15) after saturation.
Conversely refining that filtration for \(K_0\) and restricting gives \(m\tau(P)\in\mathbb Z\).

In the directional limit, after grouping by the current layer exponents, the distinct linear forms in \(Y\) have a nonzero Vandermonde determinant over the rational function field.
This proves the finite order assertion for every nonzero numerator and denominator.
A negative order in a bounded coefficient contradicts the uniform bound along a generic real arc.
Subsequent limits retain the bound off the exceptional polynomial loci.
The constant term on nonnegative orders is multiplicative.
Earlier parameters transform linearly, the current variables by an invertible linear substitution in the leading term, and later monomials by the quotient action times factors tending to one.
Invertibility prevents cancellation of the transformed leading term.
This proves equivariance and compatibility with the restriction to \(K_0\), while every lattice cocycle becomes one.

For (20), \(K_0\) fixes each entire current layer after quotient by the preceding layers.
The added translations in the class argument fix it too.
Admissible torsion prefixes in the layer are dense away from the finite polynomial exceptions, and the bounded integral in the other variables is continuous there.
For generic real directions each exceptional polynomial that needs to be avoided has a nonzero first coefficient on the arc.
This gives the integral equality along sufficiently small nonzero parameters, stronger than an almost everywhere statement on the ambient torus alone.
Dominated convergence gives it in the limit.
At each fixed generic earlier choice one can redo the scalar argument, and measurability of the resulting rational functions and integrals suffices for Fubini.
For torsion classes take the last layer with some nondivisible exponent.
The greatest common divisor in that central layer is still nondivisible by \(d\).
The adapted basis change is invertible on real directions, preserving the null-set qualification.
The power becomes one after that layer and the zero integral persists.
Only finitely many classes can meet the support.
The remaining infinite-order sums vanish for the ordinary specialized idempotents, giving (20) as rational identities.

All labels in a nonzero entry of \(\rho(q)\) induce the same action on the direction variables as \(q\), proving the crossed-product relation.
The columns of each \(\rho(u_f)\) give a right basis of the corresponding grade since \(\rho(u_f^{-1})\) has inverse grade.
The coordinate change over \(\mathbb CJ_0\) gives the claimed conjugacy of \(T\).
The trace composed with the restricted homomorphism is constant on \(K_0\)-conjugacy classes and gives \(k\) at the identity.
Thus (20) gives trace \(s=km\tau(P)\) for \(T(Y)\).
For a bounded idempotent and its orthogonal range projection their two ordered products recover the two operators, so the trace equals the rank without any involution assumption on \(\rho\).

### The finite tests

The product of translates clears the rational denominators by an invariant polynomial \(b\).
Left multiplication by \(X=bE'\) on the indicated polynomial columns is right \(\mathbb CJ\)-linear.
Passing monomials through a coset representative changes the basis within each degree by the inverse linear action.
The restriction is thus ordinary multiplication by \(Z=bT\) over \(J_0\).
The index factor in (21) is \(m\), including for rectangular maps.
Scalar evaluations on any full-measure set span the dual of the bounded-degree polynomial space.
Choosing a basis from these evaluations gives an inverse scalar matrix that also works over \(S\).
With \(h_j\) points the evaluated image surjects onto the direct sum of the specialized images, and with \(h_{j+c}\) points it embeds into their sum.
These give (22) by additivity for the projective image modules.

Homogenizing to degree \(c\) identifies the degree-\(a\) image with the filtered image for \(j=a-c\).
For a row prefix the map onto the shorter image is surjective and splits over the projective target.
Its kernel is exactly the right ideal at the new position and is finitely generated.
Such ideals are generated by projections, so strict inclusions give strict trace increases.
Central monomial multiplication preserves the order and gives componentwise monotonicity.

In the cancellation argument it is important to absorb the right scalars before choosing the leading positions, since coefficients may have annihilators.
The componentwise maximum of the tied original exponents has degree at most \(tD\).
Removing their common excess leaves cancellation in that degree and row.
If the leading ideals up to \(D\) generate through \(tD\), successive subtraction at strictly smaller positions expresses this residual sum by lower leading terms.
Multiplying back contradicts minimality of the largest position in the original expression.
It follows that any failure of generation has a witness in the next interval \((D,tD]\).
This works with arbitrary finite relations between the leading coefficients.

At a witness the ideal strictly contains the sum used in the test.
In particular its dimension strictly exceeds that of any earlier comparable choice on the same row.
The initial segments through \(D_*\) give these dimensions in units of \(1/d\) by subtraction.
Starting at \(c\), the \((u_0+1)\)-st choice, if needed, would still have degree at most \(ct^{u_0}\).
This contradicts the maximal length in the tree, finite by finite branching and the componentwise subsequence argument.
No rank discreteness above the prescribed tests was assumed.
The zero module needs no choices.
For \(r=0\) the interval of possible failures is empty and the zeroth difference is the value itself.

Truncation of each exponent at \(D_*\) now determines its leading ideal.
For each fixed truncated vector with \(w>0\) coordinates at the cutoff, distributing the excess gives a binomial polynomial of degree \(w-1\).
Vectors with no such coordinates contribute nothing above \(tD_*\).
Thus \(B(j)\) is polynomial of degree at most \(r\) on the stated range.
Both sides of (22) give the same leading coefficient \(s/r!\) when \(r>0\).
Taking differences in (21) divides \(s\) by \(m\), giving exactly \(k\tau(P)\).
The last \(r+1\) tests prove (18), hence (17) for a finite rank denominator.
Combining with (15) gives the claimed greatest common divisor.
The factorization through a torsion-free group with integral ranks takes \(k=1\).
The test with \(J=Q\) is conditional on the given projection and need not produce a torsion-free group.

As a check on the need to inspect rows, take \(G=\langle x\rangle\cong\mathbb Z\), \(H=\langle x^2\rangle\), \(F=1\), \(J=Q=C_2\) and \(\rho\) the identity.
The column \(v=(1+x,1-x)^{\mathsf T}/2\) satisfies \(v^*v=1\).
The specialization of \(vv^*\) gives \(\operatorname{diag}(e,1-e)\) with \(e=(1+\bar x)/2\) in the quotient.
With \(b=1,\ c=1\), homogenization simply multiplies this diagonal matrix by the extra variable.
Each whole homogeneous map has integer rank, but the prefix ending at the first nonzero row has rank \(1/2\).
This tests the leading-ideal inference only.
It does not contradict (18) or show that the row tests are necessary for the conclusion by every method.

### Augmentation and class-dependent quotients

A unitary character twist is implemented on the regular space by a diagonal unitary and preserves the identity trace.
When the denominator survives augmentation so do its translates, and evaluation at one is independent of every flag used on the restriction.
For \(Q'=\beta^{-1}(\langle\beta(q)\rangle)\), every conjugate of \(q\) in \(Q'\) still maps to a generator of that cyclic subgroup.
The restriction sum over the intersection with the ambient class counts each original label once per fixed left coset.
That number is constant and positive by conjugacy, with no normality requirement on \(Q'\).

On \(A_q=H/\ker N_q\) the action of \(q\) is trivial and the centralizer preserves the quotient.
On the images of the successive layers its elements act trivially because their graded actions come from powers of \(q\).
The lattice is free as the image of the norm.
If the image of the lift power \(z\) were divisible by \(d\), then \(d z=d N_q h\) in \(H\) for some \(h\), forcing \(z=N_q h\) and giving a forbidden lift of finite order.
The lift adjustment realizes every change by \(d A_q\).

In (23) fix this adjusted \(g\) and the maps \(\pi_i\).
Independence of transporters is in the additive quotient.
For \(cgc^{-1}=h g\), the norm relation gives \(d\pi_i(h)=0\), hence \(\pi_i(h)=0\) in the free tail lattice.
Changing the decomposition representatives does not change the terms \(A_v u_v\).
For a rotated pair the transporters \(b\) and \(b u_x\) give the same group factor.
The action of \(xy\) on the last coefficient becomes that of \(q\) after transport and hence disappears under \(\pi_i\).
Only the centralizer must act on this quotient lattice.
Retaining denominators nonzero at one in the reduction works for arbitrarily long products, since the lattice actions preserve augmentation.
A constant word then gives the indicated factor from the power of \(g\).
The first nondivisible variable forces zero integral, and regularity at one identifies the successive restricted functions up to the final class sum.
This confirms the augmentation argument even with torsion in \(Q\).

### Zero products and subgroups without normality

For \(ab=0\) the ranges of \(a^*a\) and \(bb^*\) are orthogonal and their closed linear span is the whole space because \(D\) is an affiliated unit.
The support \(p\) of \(X=bb^*\) satisfies \(pD=X\), so it is the kernel projection of \(a\) and has trace strictly between zero and one.
The expression \(XD^{-1}\) places it in the subgroup \(L\) even if the original factors lie outside \(L\).

For each occupied double coset, the left and right \(H\)-actions identify its span with the regular module of the displayed finitely generated abelian quotient \(M_g\).
A torsion character with nonzero component of \(X\) exists by Fourier inversion.
In that component commutation forces equality of the two Laurent polynomials in a domain.
Both copies of \(H\) embed in the free quotient because an element mapping to torsion would have a power in the kernel of an injective map.
Thus matching the exponents introduces no collisions, and the torsion phases preserve absolute values.
The supports generate the two images, giving the common lattice and its permutation automorphism.
Killing the torsion of \(M_g\) gives \(gh^{N_g}g^{-1}=T_g(h)^{N_g}\) in the stated direction.
The common multiple works on every generator of \(L\).
The symmetry group embeds in a finite permutation group because the support spans.

The product of character twists of \(D\) is nonzero and invariant under every such twist, hence supported on \(H^N\).
Its trivial factor gives a right denominator for \(p\).
An action image of order at most two, a coprime denominator test, or a character of \(L\) surviving on this denominator would each give the impossible integer trace.
For any unitary character \(\chi\) of \(L\), the extensions of \(\chi|_{H^N}\) to \(H\) are exactly the products of \(\chi|_H\) with characters of \(H/H^N\).
At \(N=1\) the augmentation of \(D\) is the sum of the two squared absolute augmentations in the original group.

For finite support outside \(J\), the subgroup expectation \(P_J\) need not be idempotent.
Its two clearing equations place \(L\) between \(R^n\) and \((s^*)^{-1}R^n\).
Multiplication by \(s^*\) embeds it in a free right module, so left freeness of \(A\) over \(R\) gives precisely the asserted induced submodule.
It is the full \(P\) that preserves \(L_A=A^n+PA^n\).
Over the normal core algebra \(B'\) the two outside modules are free of the same finite rank.
Localizing their inclusion makes it an isomorphism, and the intermediate module then coincides with them.
The Laurent polynomial algebra is Noetherian with global dimension bounded by the number of variables, since restriction to the polynomial algebra and exact localization return the given module and preserve projectives on localization.
Thus successive surjections from finite free \(R\)-modules have finitely generated kernels and the last kernel is projective over \(B'\).
The average of \(u(vg)g^{-1}\) is independent of the chosen representatives by right \(B'\)-linearity and respects right multiplication by \(J\) by reindexing.
This proves projectivity over \(R\), also for length zero.

Extending over \(B'\) factors through its fraction field, hence preserves exactness here.
Normality makes the operators \(v\otimes w\mapsto vg\otimes g^{-1}w\) well defined.
Their average projects onto the invariants and identifies the quotient by the extra balancing relations with that summand.
It commutes with the differentials and with the inclusion from \(R^n\).
Consequently extension over \(R\) has zero positive homology and multiplication gives the degree-zero identification with \(U^n\).
After induction to \(A\) the same properties pass to the summand by additivity.
For the finiteness of the summand resolution, the two projections of the pullback of surjections from projectives split, identifying each kernel plus the other source with the same module.
Removing a finite projective summand of a resolved module splits its lift off the first term.
The combined kernel therefore has a resolution shorter by one, and induction on length handles the individual kernels without assuming coherence of \(A\).
The Euler characteristic is integral by the projective trace result over \(\mathbb CG\).
No general flatness of \(U\) over \(A\) is required.

The two-sided coset restriction follows by taking adjoints.
A nonempty intersection inside \(HgH\) is \((H\cap gHg^{-1})x\) for any point \(x\) of the intersection, using commutativity of \(H\).
Under condition 1 this intersection is a singleton outside \(J\).
For arbitrary malnormal abelian \(H\), after separation it suffices to use the finitely generated subgroup containing the supports of \(P_Hs,s\).
In condition 2 the intersection in the input coordinates has smaller rank, else both indices would be finite.
Clearing a putative dependence among its occupied cosets would give a nonzero Laurent polynomial killed by \(s\).
Hence a nonsingular minor gives a denominator over the intersection, even for nonsaturated intersections.
Widths in integral linear forms annihilating the intersection add on products, so no nonunit factor of \(s\) can divide this second denominator.
In condition 3 the right clearing equation yields \(f(gsg^{-1})\) and the left one \(s^*f\).
Coprimality therefore gives finite support in each of the finitely many relevant cosets.

### The algebraic comparison

A finite matrix over the model comes from one \(V_j\).
Nonzero minors vanish at only finitely many positive parameters away from poles.
An idempotent has constant ordinary trace equal to its generic rank, even at zero where the scalar blocks force even rank.
The normalized size-two trace thus gives integral dimension for all finite projectives.
For a nonzero residue differential choose \(v\) with \(dv\) nonzero modulo the maximal ideal.
Applying the square-zero differential to a linear dependence there gives independence of \(v,dv\).
Completing a basis there gives an invertible block matrix whose inverse also has scalar blocks at zero.
The displayed retraction fixes that pair and commutes with \(d\) since \(d^2=0\).
Subtracting it on the complementary generators leaves a free complement.
On each removed pair the indicated projection and differential have products \(d,0\) in order.
For the remaining block, freeness of the image over \(V_j\) splits the kernel.
Here \(QD=D,\ DQ=0\), and every entry of \(D\) contains \(a^2\), so \(aQ,a^{-1}D\) have zero residue in \(V_{j+1}\) and reassemble over the required ring.

I checked the [three-level construction](../../claims/Yin_C_A0423_v1.md#why-the-two-variable-class-need-not-persist) with its \(V\) replaced by \(W\) and \(Z=UW\).
The relation \(WU=0\) gives \(D_{\mathrm{flag}}^2=0\), both \(D_{\mathrm{flag}}i\) and \(iZ\) equal to the column \((0,Z,0)^{\mathsf T}\), and both \(pD_{\mathrm{flag}}\) and \(Zp\) equal to the row \((0,Z,0)\), with \(pi=I\).
It applies over the model ring itself.
The kernel of \(te_{22}\) has projection \(e_{11}\) with denominator \(tI_2\) and normalized trace \(1/2\).
This defeats the implication from just the two algebraic properties, even with flag length bounded by three.

### Source verification and reuse

I checked [Ope26g, pp. 1–3](../../literature/pdf/Ope26g.pdf#page=2) against [the source unit](../literature/Ope26g/Yin_U001.md#ope26g-u001).
Equation (1.1) uses right projectives, the sum of diagonal entries and ordinary conjugacy-class sums.
Theorem 1.1 covers every discrete group at infinite-order classes.
I accept it using [R308's independent inspection](Yin_R_A0308_v1.md#support-theorem) of the necessary proof in the same 24 September 2026 edition, without a new audit of that proof or any formalization.
I checked the trace deduction of Corollary 1.2(i) directly by summing the finitely supported class sums for torsion-free groups.
The [separate consequence finding](Yin_R_A0308_v1.md#torsion-free-consequences) is self-reviewed.
The theorem enters here on ordinary complex group rings only.
No version over a twisted rational coefficient algebra was presumed.

I checked the cyclic calculation in [C383](../../claims/Yin_C_A0383_v1.md#exact-classical-input-and-scalar-reduction) and the [R317 foundations](Yin_R_A0317_v1.md#accepted-foundations-source-completeness-and-scope), including the use there of Hungerford VIII.5.7 and VIII.5.9 for integrality and lying over.
The finite-type step agrees with [The26b, Theorem 10.34.1(1)](../../literature/pdf/The26b/00FV--20261125.html#00FW) over both \(\mathbb Q\) and \(\mathbb C\).
The linear group hypothesis for prime separation in C383 has no role in the present fixed-order computation.
[Chen and Singer, pp. 326–327](../../literature/pdf/CS14--author.pdf#page=8), equation (3), Definition 2.5 and Proposition 2.7, concern scalar shifts by a non-root of unity over an algebraically closed coefficient field.
I inspected that decomposition and criterion as comparison only.
They supply no lifting or prime-power assertion for a group of monomial automorphisms.

For [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) I checked the support and subgroup conventions against [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions), [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) and [the coset formula](../../ledger/Yin_L_A0073_v1.md#the-finite-index-coefficient-matrices).
I used [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations) only for the unchanged matrix regularity, subgroup and restriction facts.
Right cosets preserve subgroup ranks and left coset blocks multiply the unnormalized trace by the index.
For [C393](../../claims/Yin_C_A0393_v1.md#polynomial-coefficients-with-a-finite-action) the repeated extraction of nondecreasing subsequences gives the precise componentwise form of Dickson's lemma.
[R334](Yin_R_A0334_v1.md#source-evidence-and-limits) checks the attribution to Nagel and Römer, Remark 3.1(i).
[R365](Yin_R_A0365_v1.md#the-laurent-example) covers the same three-level matrices checked above.
None of these reviews covers the new arguments here.

I verified the retained statements of The26b, [Lemma 10.120.10](../../literature/pdf/The26b/0BC1--20261101.html#0BC1), [Lemma 10.31.1](../../literature/pdf/The26b/00FM--20261101.html#00FN) and [Proposition 10.114.2](../../literature/pdf/The26b/00OO--20261101.html#00OQ).
Unique factorization passes to Laurent rings by inverting the coordinate primes.
The latter two results give Noetherianity and the polynomial global dimension used above.
For the comparison of resolutions I also checked the official online [Lemma 10.109.4(4)](https://stacks.math.columbia.edu/tag/0CXC) and [Schanuel's lemma, 10.109.1](https://stacks.math.columbia.edu/tag/00O3) on 13 December 2026, without a pinned project revision.
The former applies to the commutative core algebra.
The first isomorphism in the latter identifies the pullback argument, whose two splittings work directly for the right modules over \(A\).
[Hungerford, Theorem IV.6.1, pp. 218–219](../../literature/pdf/Hun74.pdf#page=244) gives freeness of submodules of free modules over the principal ideal domain \(V_j\).
I accept these textbook statements at the indicated scope without a full review of their source proofs.

I checked the comparisons with [direct factors](../../claims/Yin_C_A0400_v1.md#recovering-the-bounded-coefficients-of-a-kernel), [central fibers](../../claims/Yin_C_A0354_v1.md#the-regular-trace-at-a-central-character), [the single inverse](../../claims/Yin_C_A0248_v3.md#signed-selfadjoint-scalars-and-a-single-inverse), [graded maps](../../claims/Yin_C_A0407_v1.md#finite-tests-on-the-vertex-groups), [filtered dimensions](../../claims/Yin_C_A0433_v1.md#the-dimension-over-the-rational-function-division-ring), [graded counterexamples](../../claims/Yin_C_A0430_v1.md#counterexamples), [double cosets](../../claims/Yin_C_A0104_v3.md#fourier-analysis-on-a-double-coset) and [preserved modules](../../claims/Yin_C_A0439_v1.md#the-index-divides-the-size).
They identify earlier methods or limits.
No further assumptions from those comparisons enter the proof.
I found no unresolved source issue at the inspected scope and make no priority or exhaustive search claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Abelian denominators](#abelian-denominators) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Abelian denominators](#abelian-denominators) | [Statement](../../claims/Yin_C_A0457_v1.md#statement) | All hypotheses and conclusions, including the tests and the two final applications. |
| [Abelian denominators](#abelian-denominators) | [Argument](../../claims/Yin_C_A0457_v1.md#argument) | Whole proof, (1)–(23), all branches, finite bound, comparisons, model and limitations. |
| [Abelian denominators](#abelian-denominators) | [Initial decision](../../claims/Yin_C_A0457_v1.md#decision-abelian-denominators) | Working version dated 2026-12-13T08:00 and its selected inputs, with the three-level construction identified separately. |
| [Abelian denominators](#abelian-denominators) | [Cyclic words](../../claims/Yin_C_A0383_v1.md#exact-classical-input-and-scalar-reduction) | Finite scalar reduction and cyclic counting, excluding linear-group separation. |
| [Abelian denominators](#abelian-denominators) | [Bass support](../literature/Ope26g/Yin_U001.md#ope26g-u001) | Equation (1.1), Theorem 1.1 and the trace deduction in Corollary 1.2(i) in the specified preprint. |
| [Abelian denominators](#abelian-denominators) | [Support proof](Yin_R_A0308_v1.md#support-theorem) | Reuse of the independent support proof inspection for that edition only. |
| [Abelian denominators](#abelian-denominators) | [Nullstellensatz](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Number fields and unit-ideal certificates at finite type. |
| [Abelian denominators](#abelian-denominators) | [Rank groups](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Affiliated supports, dimension of images and additivity. |
| [Abelian denominators](#abelian-denominators) | [Coset matrices](../../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index) | Preservation on subgroup inclusion and exact trace multiplication under restriction. |
| [Abelian denominators](#abelian-denominators) | [Polynomial coefficients](../../claims/Yin_C_A0393_v1.md#polynomial-coefficients-with-a-finite-action) | Componentwise subsequence argument for the finite tree. |
| [Abelian denominators](#abelian-denominators) | [Noetherian rings](../../literature/pdf/The26b/00FM--20261101.html#00FN) | Lemma 10.31.1 for the Laurent polynomial algebra. |
| [Abelian denominators](#abelian-denominators) | [Global dimension](../../literature/pdf/The26b/00OO--20261101.html#00OQ) | Proposition 10.114.2 over a field and the localization argument. |
| [Abelian denominators](#abelian-denominators) | [Three-level matrices](../../claims/Yin_C_A0423_v1.md#why-the-two-variable-class-need-not-persist) | The arbitrary-ring formula for a product with vanishing reverse product, used in the model. |
