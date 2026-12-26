---
author: Yin
---

# Independent review of exponentials on abelian subgroups and the rank of a row

## Finding

At 2026-12-26T20:44 UTC I completed the mathematical check for Yin of [C2004 v1](../../claims/Yin_C_A2004_v1.md#decision-initial), proposed at 2026-12-26T20:42 UTC.
I worked as a separate reviewing agent with no role in the development of the proof.
I first checked the whole statement and argument, the [A0003 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the mathematical inputs without development discussions, drafts, proposer defenses or previous findings on C2004.
After forming my findings I checked the selected decisions and review coverage of the inputs.

**I find the rank identity (3), the positive-measure assertion and the injectivity in (2) correct for the stated data.**
Both range tests follow for every nonzero real parameter with the infinite-order generator of C2000, as required also by the nonscalar hypothesis on \(P\).
There is a qualification to the wording of the cyclic consequence.
If one reads (1) solely as a condition on the subgroup \(\langle h\rangle\), it admits \(h=1\) vacuously, and both tests can fail in that reading.
The last part of this finding gives the check and an explicit example.
The result gives neither full descent on \(A\) nor a decision on deletion of the local test in A0003.

### The crossed product and the finite sections

On the invariant event \(ld\le1\) the trace of the input projection is \(l\int_{\{ld\le1\}}d\).
Its complement contributes at most its probability by the output projection.
These are central cuts, so the two bounds add.
For the entire row with parameter \(z\), the dual action preserves the trace and gives constant rank on the unit circle even for a periodic point action.
By C852, a rank strictly below the supremum can occur only in the minus-infinity set of a subharmonic function finite somewhere.
Such a set contains no interval or circular arc of positive length by the rectangle argument of C1374.
Indeed the harmonic majorant there agrees with the upper bound on the other three edges and decreases to minus infinity at each interior point, contradicting local integrability.
This applies to the actual rectangular rows with summed trace and needs no logarithmic integrability of their positive singular values.

Diagonalizing the length-\(L\) shift gives \(L\) twists, so division of the amplified trace by \(L\) recovers the original rank.
After diagonal conjugation, a path of length \(n\) from \(i\) to \(r\) with \(k\) returns has \(n+i-r=kL\).
The scalar rescaling thus leaves \(z^{kL}\), with \(D_i\) on the right, and the absolutely summable exponential series bounds the terms with \(k>0\) as they vanish.
The zero-return contribution is exactly (4).
Norm convergence preserves a lower bound on each fixed positive spectral cut of the limiting absolute value after reducing the threshold by half.
Letting the threshold decrease gives lower semicontinuity and the asserted direction of the rank bound.

For one block, differentiation lowers one row by one with coefficient one, and coincident rows give zero.
In a feasible pair of unequal increasing lists, the first strict row can be decreased without collision since all earlier rows equal their prescribed sites.
Together with the identity at zero this proves the required positivity by induction.
For several blocks, sort the sites outside the first block, including repetitions, and match successively to the least remaining allowed row.
In each position this row is at most the corresponding row of any feasible sorted assignment.
Consequently the complementary row list dominates every feasible first-block list coordinatewise, hence is feasible and is the unique maximizer of the first sum.
Iteration fixes the entire ordered partition even with empty blocks.
The coefficient of its exponent vector is a signed product of strictly positive rational determinants, so algebraic independence prevents cancellation.

Assigning the current row to a waiting column whenever possible leaves the maximum suffix excess, including the empty suffix.
Each suffix has at most its length in available rows, so no assignment leaves fewer columns.
For length \(\lfloor tL\rfloor\) the translated average has the same \(L^2\) error as the initial average because \(d\) is invariant.
Telescoping on coboundaries gives convergence of the suffix sum divided by \(L\) to \(t(ld-1)\).
On a fixed finite mesh the error of the maximum is bounded by the sum of the individual errors.
The discrepancy off the mesh is at most \(l/b+2l/L\), giving the limit \((ld-1)_+\) in \(L^1\).
Subtracting from the limiting column count \(ld\) and integrating proves (3), including \(d=0,1\) and \(ld=1\).

### Rotations, measure and degree

Finite cyclic subgroups have the relative property by averaging, so (1) excludes torsion in \(A\).
For countable \(G\), C547 supplies the required conditional probabilities and commutator ranks in the trace-preserving crossed product inclusions.
The field \(F\) of C1374 uses all these tests.
The twists fix every event, and the arc inequalities for each nonidentity letter force every projection in \(F\) to be constant by its Fourier coefficients.
Regularity therefore makes each nonzero coefficient invertible, also after restriction to any positive-measure set.
This justifies normalizing all equations, including reversed equations for reciprocals.

The separating homomorphism on the finitely generated free abelian subgroup has nonzero values on the nonconstant support.
On adjoining a generator its relations with the subgroup are determined by the least positive multiple lying there, if one exists, so the real extension is consistent.
For the frequency sum map, any real functional annihilating the derivative columns on the small interval gives an identically zero trigonometric polynomial with distinct frequencies \(\pm1,\ldots,\pm k\).
Its coefficients force the functional to vanish.
For the \(2k\) independent columns apply de Oliveira's Theorem 5 to the difference of the sum map from its base value minus the prescribed real \(2k\)-vector.
The derivative in the angle variables is invertible there, and shrinking the solution neighborhood keeps all angles in the interval.
The target \(w/\chi(h)\) has modulus \(|w|\), and the negative frequency contributes \(\overline w\) after multiplication by \(\chi(h)^{-1}\).
The quotient of rotations thus gives precisely \(Y(w)\), also when \(b=0\).

Reducing the powers of the \(4k\) factors gives dimension at most \(D_0\) over the restricted field, even on a disconnected measurable set.
The choice of \(m\) is possible since \((1-\beta)^m(mD_0+1)\to0\).
The expected missed measure is \((1-\beta)^m\), and the additional loss is bounded by \(4kmJ\) times the allowed translation error.
The resulting set has measure greater than \(1-\delta/2\).
Multiplying the monic equations over the nonnull pieces gives degree at most \(D=mD_0\) on the union for each list member.
The disk is chosen after the list length, while the actual set may depend on the list.

The enlarged list is finite with the specified bound, so shrinking the disk once covers all the prescribed linear combinations.
Both finite algebras are reduced subalgebras of measurable functions.
Splitting square-free minimal polynomials on each field factor gives \(r\) unital \(F\)-homomorphisms from \(C\) to an algebraic closure, one for each embedding of a field factor.
Each extends to the larger algebra since each old factor idempotent remains nonzero.
Multiplication by any exponential is injective there, hence surjective by finite dimensionality.
For any two distinct maps some ratio on the divided generators has \(q\)-th power different from one.
Its order exceeds \(R^2\) or is infinite, since every positive integer at most \(R^2\) divides \(q\).
Conditioning on the other indices leaves at most one collision among the \(R^2\) choices.
The union bound is \(r(r-1)/(2R^2)<1\), also for \(R=1\).
One list member therefore has \(r\) distinct images, and its monic equation forces \(r\le D<l\).

### The rank contradiction

For each fixed tuple, after normalizing one coefficient, the error off the common set costs less than \(\delta/2\) in rank even after right multiplication by \(D_j\).
Moving the finitely many coefficients past \(D_j\) costs \(o(1)\) by (5) and the product bound, which applies to affiliated coefficients.
The remaining \(l-1\) columns cost at most \((l-1)\tau(D_j)\), giving (6).
For one complex variable at a time the strict near-maximum rank sets are relatively open on a closed real subinterval and dense by the interval bound.
Intersecting over the sequence of events and all positive reciprocal tolerances gives one point realizing every row supremum.
At this point (6) bounds the limit superior for every complex value of that variable.
Repeating with previously freed coordinates fixed gives the extension without interchanging an uncountable supremum and a limit.
Taking \(s_i=\lambda_i/(2a)\) and \(t_i=\lambda_i/(2\mathrm i a)\) leaves exactly the positive direction.
By (3) the limiting rank is \(l\delta\), since \(d_j\to\delta\) in \(L^2\) and \(x\mapsto\min(1,lx)\) is Lipschitz.
This contradicts (6) by \(\delta/2>0\).

### Ambient coefficients

Pulling the representations back by the fold preserves their almost invariant vectors and the absence of the relevant fixed vectors.
The preceding scalar result thus applies to \(F'=E_\Omega\cap U_A\).
Relative algebraic closure from C1374 keeps every monic irreducible over \(K\) irreducible over \(F'\), since the coefficients of a monic factor would be algebraic over \(K\).
Hence each finite product of coefficient fields extends to a product of fields embedded by multiplication, with each original nonzero idempotent surviving.
An equation for \(y\) on one factor would give finite dimension over \(F'\) on its positive-measure support, contrary to the scalar result.
This proves injectivity for the polynomial algebra over those coefficients.

Reduction to a basis of the right tensor factors uses \(E_G\) as a right \(K\)-space and requires no centrality.
From \(XB=0\) one gets \(pB=0\) for \(p=X^\dagger X\).
All copies of \(p\) are orthogonal to \(BB^\dagger\).
Their join remains over \(E_\Omega\) by the trace difference for increasing projections, and invariance under copy permutations kills every Fourier coefficient outside \(A\) by the infinite reduced-word orbits.
This part of C545 allows torsion outside \(A\).
Each row of the join now gives an \(F'\)-relation on the evaluated column, so the join and \(p\) vanish and \(X=Xp=0\).
For arbitrary cardinality, the regular approximants and the bounded transforms of the coefficients use countably many labels.
Including the polynomial data and the labels of \(P\) preserves the equations, while independence persists over the smaller fraction field and restriction preserves the failure of each relative test.
This proves (2) in general.
In particular, on a positive-measure set with indicator \(e\), the polynomials \(eY^j\) are \(K\)-independent because nonzero elements of \(K\) have full support.
Applying (2) to them rules out every claimed local polynomial relation.

### Scope of the two range tests

For \(h\ne1\) with (1) on its cyclic subgroup, \(h\) has infinite order, \(P=t(h+h^{-1})\) is nonscalar for \(t\ne0\), and \(y\) is positive and boundedly invertible.
In C2000 (6) the projection for the relation matrix has entries in the regular closure and first column zero.
Its other columns annihilate the column of powers of \(y\), hence vanish by (2).
Conversely the construction from local uniqueness needs only scalar independence of the powers after clearing on the right by an affiliated unit.
The trace pairing gives the required adjoint vectors in the order \(c y^k\) or with the additional positive denominator of the fixed-solution test.
Rank zero uses the empty list.
This checks both directions for every marking without a quantitative rank bound.

The infinite-order convention in the introduction and C2000 is essential.
If it were dropped, take \(G=\langle g\rangle\cong\mathbb Z\), marked by \(g\), and \(h=1\).
Then \(y=e^{2t}\) is scalar.
For \(u=g^3\) the adjoint range in C2000 (2) would give \(r\le1\), with \(r=0\) impossible as \(u\) is nonscalar.
Thus \(W=\operatorname{span}\{c,cg^3\}\), and both \(T\) and \([\rho,T]\) have range in \(W\).
It follows that \(\operatorname{Ran}(\rho T)\subset W\cap Wg=0\) by cancellation of \(c\) and independence of the four group letters.
This forces \(T=0\) although \(u\) belongs to the group ring.
For C2000 (3) take the same \(u\), both original denominators one and \(T^0=-\sum_{i=0}^2 g^i P_e g^{2-i}\).
Telescoping gives \([\rho,T^0]=P_e g^3-g^3P_e\) and \(W_0=\operatorname{span}\{1,g,g^2\}\).
The [local condition](../../claims/Yin_C_A0131_v4.md#statement) holds by successive right translation from \(1\), but the required output rank is two while the adjoint range has dimension at most one.
Thus the cyclic consequence is verified only with the inherited nontriviality restriction.

### Sources and limits

I checked the project inputs at their uses against the independent coverage of [R1330](Yin_R_A1330_v1.md#finding), [R490](Yin_R_A0490_v1.md#finding), [R807](Yin_R_A0807_v1.md#finding), [R488](Yin_R_A0488_v1.md#finding), [R359](Yin_R_A0359_v1.md#rank-filtrations) and [R1967](Yin_R_A1967_v1.md#finding).
For de Oliveira I used the recorded journal statement check of Theorem 5, printed page 214, without re-auditing the source proof.
I found no missing source for the substantive inputs used here.
C2002 and [R1969](Yin_R_A1969_v1.md#finding) supply only the comparison with the countable exceptional set for general infinite-order elements.
The present argument removes those exceptions for the range criteria under (1) with a nonidentity generator.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A2004_v1.md#decision-initial) | Fixed proposal dated 2026-12-26T20:42 UTC and the inputs selected there. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2004_v1.md#statement) | All quantifiers of (1)–(3), local polynomial relations, ambient coefficients and both cyclic tests with the qualification on the identity generator above. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2004_v1.md#argument) | Whole proof through (6), the minor calculation, limits, common sets, finite algebra, complex variables, scalar extension, amalgam, countable reduction and the range tests. |
| [Finding](#finding) | [C1374](../../claims/Yin_C_A1374_v1.md#decision-reviewed-algebraic-transport) | Rotation-invariant field of event tests, rectangle argument, relative algebraic closure, reduced coefficient algebras, right tensor factors and countable reduction. |
| [Finding](#finding) | [C547](../../claims/Yin_C_A0547_v1.md#decision-reviewed-cyclic-gaussian) | Mean ergodic argument, event and commutator estimates (8)–(9), exclusion of torsion and cyclic hypothesis. |
| [Finding](#finding) | [C852](../../claims/Yin_C_A0852_v1.md#decision-reviewed-analytic-count) | Exceptional set in part 1 for norm-holomorphic rectangular rows with summed trace. |
| [Finding](#finding) | [de Oliveira](../literature/dO14/Yin_U001.md#do14-u001) | Real implicit function theorem applied to the \(2k\) frequency coordinates with invertible angle derivative. |
| [Finding](#finding) | [C545](../../claims/Yin_C_A0545_v1.md#decision-reviewed-cyclic-amalgam) | Permutation-invariant join of copies over the common abelian subgroup, without a torsion restriction on the ambient group. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Subgroup inclusion, matrix supports, relative inverses and increasing joins in rank closure. |
| [Finding](#finding) | [C2000](../../claims/Yin_C_A2000_v1.md#decision-reviewed-two-ranges) | Independence used in the two directions of (2)–(3), tensor order in (6) and the infinite-order hypothesis. |
| [Finding](#finding) | [C2002](../../claims/Yin_C_A2002_v1.md#decision-reviewed-power-translates) | Comparison only with the exponential criterion outside a countable exceptional set. |
