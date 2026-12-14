---
author: Yin
---

# Independent review of higher precision, finite subgroups and two-term residues

## Finding

At 2026-12-14T12:16 UTC I independently reviewed for Yin the entire [C604 v1 candidate](../../claims/Yin_C_A0604_v1.md#decision-initial) dated 2026-12-14T12:10 UTC.
Its unfiltered Git blob was `29c2c364da27863203d2c32dd03a156e1c06d343`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and scope without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the project arguments and the determinant source units before consulting supporting reviews and R508 as a format example.

The proof establishes (1)–(6), the determinant bounds on the three indicated rings, stable finiteness under local finiteness of \(S\), and injectivity under the additional residual finiteness assumption.
At \(p=2\) the obstruction in (4) applies to every representative satisfying the stated congruence.
The determinant hypothesis is \(D(G)\) alone.
The argument leaves open general injectivity under this hypothesis and the individual and uniform lower bounds of A0006 v2 for arbitrary groups.

### The two evaluations and the logarithm

The integral block formulas of C587 give sums and products at both evaluations, and taking adjoints interchanges the row and column and replaces the pivot by its adjoint.
A modular unit has full support by C469 part 3, hence is invertible in the affiliated algebra by polar decomposition and finiteness.
In C587 the fixed rows \(V=(A\ C)\), \(Y=(B\ 0)\) satisfy \(Y\equiv BS_aV\bmod p^a\) for a zero completed fraction.
C584 (1) then bounds \(a\log p\) times the dimension lost on \(\ker V\) by a fixed finite upper bound.
Thus \(Y\) kills \(\ker V\), including the affiliated column \((-A^{-1}C,1)^{\mathsf t}\) fixed by its kernel projection.
This justifies evaluation on completed values without assuming injectivity.

With \(A=I-pZ\), vanishing of the residue gives \(BC=pD_0\) and \(BA^{-1}C=p(D_0+BA^{-1}ZC)\).
The quotient is another allowed expression, and division in the completion is unique since its coefficients are in \(\mathbb Z_p\).
Iteration applies to \(h-t^{-1}x\), proving (1) by evaluation and restriction.
Conversely \(h/p=\theta(y)\) puts \(h-py\) in the kernel.
This proves \(J_G=I\), and changing the lift in \(J_U\) adds an integral element after division by \(p\).
Multiplication on either side by integral lifts gives the ideal property.

For (5) the lift of the inverse modulo \(q\) is itself a unit modulo \(p\), so right multiplication of the pivot and numerator by that lift preserves both fractions.
The Schur complement of the normalized pivot is \(BA^{-1}C\) with positive sign.
The two integral shears give blocks
\[
 \begin{pmatrix}
 A & (I-A)C\\
 B(A-I) & BC-B(A-I)C
 \end{pmatrix}.
\]
They preserve rank, and the reduction is \(\operatorname{diag}(I_a,M)\).
C598 (1) permits a single modulus \(p^k\), including \(k>1\), and a singular rectangular common lift.
The pivot size cancels from the rank difference and the identity contributes zero to the logarithm.
For \(M=qW\) and \(X=M-qY\) with \(\theta(Y)=W\), the completed congruence holds and the analytic rank of \(X\) is zero.
Rescaling the positive singular values deducts precisely \(\operatorname{rk}M\log q\), including zero cost for \(M=0\).
This gives (6).

### Restriction to \(S\)

Including the identity among the finitely many labels puts every unwanted label in the difference set used by C591 v2.
The finite product of separating maps kills \(S\).
For lamps of order \(l\ge2\) prime to \(p\), the average at the identity and the complementary projections at the \(r\) distinct unwanted images give trace \(l^{-1}(1-l^{-1})^r>0\).
Conjugation moves the identity average to the corresponding excluded site, so \(P\pi(s)P=0\) there.
When there are no exclusions one can take the trivial target and \(P=1\).
The finite permutation construction of C587 requires only finitely many products and distinctions of lamp sites in each test, allowing arbitrary cardinality.
For C559 the permutation substitution preserves the original norm bound, and dividing by the site count gives convergence of each fixed polynomial trace.
The C466 majorants vanish at zero and decrease to the logarithm elsewhere on the common Gram interval.
Thus \(D(G\times J)\) follows from \(D(G)\) before any use of (6) on that product.
The selection theorem of C591 v2 under a bound on a higher power is unnecessary here.

The graph inclusion preserves the group trace and affiliated inverses by right-coset decomposition, so it takes each expression into \(T'\).
The denominators of \(P\) are units modulo \(p\), placing \(P\) in \(T'\).
The surviving first-coordinate coefficients commute with \(P\), so products of compressed generators give \(PW\) and taking the Gram matrix and its powers gives \(P(W^*W)^m\).
Only one copy of \(P\) remains, so a fixed integer \(d\) clears its denominators for every \(m\).
All other denominators are powers of \(p\), giving membership in \(O'\) after this multiplication.
On the \(P\) summand a positive singular value \(t\) contributes \(\log d+2m\log t\) with trace weight \(\tau_J(P)\).
The complementary summand contributes zero.
Clearing a power of \(p\) and padding by zero blocks gives finiteness of the logarithm of \(W\) from \(D(G)\).
Division by \(2m\tau_J(P)\) and passage to the limit prove the bound on \(\mathcal A_S\).

### Finite subgroups and fields

Two distinct representatives sufficiently close in the finite coefficient cube would give a nonzero element of \(L\) of norm less than one.
Its rank is positive by faithfulness, contradicting nonnegativity of its logarithm.
Thus \(L/\mathbb ZF\) is finite and \(\alpha(L)\) contains \(\mathbb ZB\) with finite index.
The trace of multiplication by \(b^{-1}\alpha(z)\) is integral on this lattice and is \(|B|\alpha(z)_b\) in the group basis.
For \(m=1+v_p(|F|)\) the lifts \(h_i\) can be taken in \(\mathbb ZF\) by lift independence.
Applying the trace bound to \(p^{-m}h_1\cdots h_m\) leaves a factor of \(p\) in every coefficient of \(h_1\cdots h_m\).
This works also for \(p\nmid |F|\), when the intersection in (2) is zero.

At each precision local finiteness supplies a finite \(F\) for the restricted support.
The order of \(\alpha(F)\) divides the fixed \(|B|\), so the fibre sums multiplied by \(|B|\) vanish at every precision, even when \(F\) varies.
Only finitely many terms survive modulo each \(p^k\), and multiplication by \(|B|\) is injective in \(\mathbb Z_p\).
For residual finiteness one finite quotient separates the identity from the other labels remaining at that precision, which recovers \(x_t\) modulo \(p^k\).

On right module coordinates the coefficient from \(v\) to \(u\) is \((u^{-1}fv)|_S\), in \(J_S\) by (1) since \(I\) is two-sided.
Any nonzero column of an idempotent is fixed.
Restricting to its occupied positions on both sides preserves that equation, regardless of the other output rows.
One finite \(F\) contains the supports of all the resulting matrix entries.
Every product in the \(m\)-th power of the restricted matrix vanishes by (2) with \(m=1+v_p(|F|)\), a contradiction even for vectors with coefficients outside \(\mathbb F_p F\).
For \(XY=I_n\) the lifted right inverse \(Y_0(X_0Y_0)^{-1}\) of \(X_0\) is also a left inverse by equality of the two support traces.
The completed defect therefore reduces to an idempotent over \(I\), forcing \(YX=I_n\).
The specialization in C587 inverts a nonzero defect coefficient in a finitely generated commutative algebra over the prime field.
Reduction at a maximal ideal preserves that failure in a finite extension, whose multiplication matrices give a failure over the prime field in larger size.
Since the hypothesis on \(S\) is independent of \(p\), this proves the conclusion for all positive characteristics.

### Character projections and the obstruction

C598 gives a normal subgroup \(K\) of exponent dividing two, and \(g\in K\setminus S\) would give a forbidden singleton fibre for \(1-g\) in C587.
On the vector space \(K\), the finite-rank differences from the identity are preserved under composing and inverting the corresponding automorphisms.
Thus \(H\) is a subgroup containing \(K\).
Equation (1) puts \(P_g\) in \(O\), and division of a preimage minus its integral residue lift by two gives a value in \(T\) with only dyadic denominators.
This supplies the required \(b\).

The common fixed space \(V\) has finite codimension because \(D_1\) is finite.
Restricting \(\operatorname{Ad}s-I\) to \(V\cap s^{-1}Vs\) for \(s\in D_2\) removes at most a finite-dimensional image contribution.
Hence the \(n\) independent commutators can be chosen for each \(s\), with both endpoints in \(L_n\le V\).
Choosing one of the two complementary projections for each basis element and multiplying gives the mutually orthogonal \(Q_\chi\) in \(\mathcal A_S\), all of trace \(1/|L_n|\).
For each \(s\) precisely a fraction \(2^{-n}\) of characters kill its \(n\) commutators.
For a remaining character, evaluating \(Q_\chi s u Q_\chi\) at the two endpoints gives opposite signs times \(Q_\chi s Q_\chi\), forcing that compression to vanish.
Summing the individual compressions gives \(E_n(a_i|_H)\) since \(D_1\) centralizes \(L_n\).
This argument needs no vanishing of the mixed terms \(Q_\chi s Q_{\chi'}\).
For empty \(D_2\) the single projection is the identity.

On the input of \(W\) with \(b_0\) columns, the complementary diagonal projection has trace at most \(b_0|D_2|2^{-n}\) and reduces \(|W|\).
For the absolute logarithm \(f\) with value zero at zero, its contribution is bounded by
\[
 R b_0 |D_2|2^{-n}+\operatorname{Tr}\big((f(|W|)-R)_+\big).
\]
The second term tends to zero as \(R\) increases by integrability after clearing denominators.
Taking \(n\) to infinity first proves the asserted logarithm limit without requiring nested projections.
This gives the bound on \(\mathcal A_H\) and hence (2) there.

For \(g\ne1\) and any admissible \(b\), finiteness of the subgroup \(F\) in (4) gives \(P_g-b|_H\in2L\) by restriction.
The conjugates of \(g\) generate a nontrivial normal elementary abelian \(A\le F\).
The product of the averaging factors equals the average \(Q\) over \(A\) since the map from the product of the cyclic subgroups onto \(A\) has equal fibres.
Reduction in \(L/2L\) respects the chosen factor order even for noncommuting lifts.
Augmentation is integral on \(L\) by the trivial quotient in (2), so \(c\) has odd augmentation.

In the signed action on \(F/A\), the signs multiply in successive coset decompositions and the restriction to \(A\) on each line is a nontrivial conjugate character.
Thus the rational representation annihilates \(Q\), giving \(\rho(c)^m=2^m\rho(z^m)\) for \(c=Q+2z\).
By (2) each coefficient of \(z^m\) has dyadic denominator dividing \(2^{v_2(|F|)}\), so this matrix is even for \(m>v_2(|F|)\).
Modulo two every signed permutation fixes the nonzero all-ones vector, and odd augmentation makes \(c\) and all its powers fix it as well.
The contradiction proves (4).
If \(H\) is locally finite this excludes every \(g\ne1\) in \(K\), and translating a two-term residue would produce such a \(g\).
When every \(s\in S\setminus K\) has infinitely many commutators with \(K\), one has \(H=K\), which is locally finite.
The proof supplies no general exclusion of central involutions for \(S\) outside the stated cases.

### Sources and limits

I found no unresolved mathematical dependency or source attribution issue for these uses.
I checked the project interfaces and the recorded source scopes below without a new audit of the originals.
The bounded triangular determinant formulas enter the supporting arguments on their effective spaces with inherited traces.
The affiliated eliminations in C604 require preservation of rank only.
The reviewed decision of C587 records the weak Nullstellensatz attribution requested in R533 for the finite extension argument.
This review uses no computational premise and makes no Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0604_v1.md#decision-initial) | Open decision of 2026-12-14T12:10 UTC and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0604_v1.md#statement) | All three coefficient rings, (1)–(4), idempotents, stable finiteness, conditional injectivity and the involution obstruction. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0604_v1.md#argument) | Whole proof including (5)–(6), both restrictions, lattice and coset arguments, character estimates and the signed action. |
| [Finding](#finding) | [C598](../../claims/Yin_C_A0598_v1.md#decision-reviewed-singular-lifts) | Part (1) at one prime power and the two-term restriction as in [R546](Yin_R_A0546_v1.md#finding). |
| [Finding](#finding) | [C587](../../claims/Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Evaluation, division, finite cyclic permutation construction, singleton fibres and field specialization as in [R533](Yin_R_A0533_v1.md#finding). |
| [Finding](#finding) | [C591 v2 lamps](../../claims/Yin_C_A0591_v2.md#intersecting-with-the-sofic-radical) | Separating maps and projection only as checked in [R539 v2](Yin_R_A0539_v2.md#finding). |
| [Finding](#finding) | [C559](../../claims/Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Product of a single group satisfying the bound with a sofic factor as in [R504](Yin_R_A0504_v1.md#finding). |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Trace, supports and affiliated inverses under subgroup inclusion as in [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring). |
| [Finding](#finding) | [C591 v2 columns](../../claims/Yin_C_A0591_v2.md#injectivity-over-a-locally-p-indicable-subgroup) | Finite coset coordinates as in [R538 v2](Yin_R_A0538_v2.md#finding), with nilpotence here replacing the descent. |
| [Finding](#finding) | [C595](../../claims/Yin_C_A0595_v1.md#tests-at-finite-precision) | Comparison with the earlier finite quotient lattice test as in [R543](Yin_R_A0543_v1.md#finding). |
| [Finding](#finding) | [C602](../../claims/Yin_C_A0602_v1.md#statement) | Comparison with the hypothesis on all direct powers only. |
| [Finding](#finding) | [C469](../../claims/Yin_C_A0469_v1.md#decision-reviewed-kernel-arithmetic) | Analytic invertibility of modular units in C587 as in [R411](Yin_R_A0411_v1.md#kernel-determinants-and-arithmetic). |
| [Finding](#finding) | [C584](../../claims/Yin_C_A0584_v1.md#a-determinant-identity-and-the-rank-increase) | Fixed kernel inequality (1) in C587 as in [R530](Yin_R_A0530_v1.md#finding). |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Polynomial trace tests (2)–(3) in C559 as in [R410](Yin_R_A0410_v1.md#finding). |
| [Finding](#finding) | [Luc22](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Definition 14.14 in arXiv v2 with the corrected distribution and zero omitted. |
| [Finding](#finding) | [AP18](../literature/Miy26/Yin_U004.md#miy26-u004) | Theorem 7.2.8 of the inspected draft for affiliated operations in finite tracial algebras. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Journal §§3–4, support projections, matrix regularity and relative inverses. |
| [Finding](#finding) | [JZ19 ranks](../literature/JZ19/Yin_U001.md#epic-rank-linearization) | Rectangular product bound and block diagonal additivity in elimination, with adjoints preserving rank. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Proposition 2.24, author edition pp. 22–23, for bounded triangular maps in C584 and C598. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Published pp. 521–524 and 528–529, bounded products on the finite tracial corners. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Theorem 10.34.1(1), Tag 00FV, item 00FW, attribution for the finite type residue field argument in C587. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Sum trace, omitted-zero logarithm and distinction from the full lower-bound questions. |
