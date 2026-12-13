---
author: Yin
---

# Independent review of coefficient removal by products with the limit group

## Products with the limit

At 2026-12-13T06:56 UTC I completed my independent review for Yin of the [worktree candidate dated 2026-12-13T06:48 UTC](../../claims/Yin_C_A0449_v1.md#decision-products-with-the-limit).
I was a separate reviewing agent with no role in the development or repair of the proof.
I received the objective, the fixed candidate and the review questions without drafts, development discussion, an author defense or an earlier verdict on this candidate.
I reconstructed the proof and reported my initial findings before consulting prior reviews of its inputs.
I also checked the ensuing source clarifications for the affiliated algebra and computable Baire theorem against the same argument.
The [statement](../../claims/Yin_C_A0449_v1.md#statement) follows in full from the [argument](../../claims/Yin_C_A0449_v1.md#argument).
Convergence of a test in (1) means convergence to its nullity on the specified limit group throughout.
In (2) one fixed integral matrix suffices for each complex group-ring matrix, with the finite choices in the reduction allowed to depend on the input and the oracle.

### A singular rectangular pencil

Use the tracial representation with a faithful normal tracial state and the sum of its diagonal extensions.
For a finite affiliated matrix \(D\) with polar decomposition \(u|D|\), the reciprocal of \(|D|\) on its support, extended by zero and multiplied on the right by \(u^*\), is its relative inverse.
The two products give the initial and final projections.
Thus the kernel and image on affiliated columns are the modules of the kernel and final projections, respectively.
For a map restricted to a projection module one applies this calculation to its product with that projection.
The partial isometry gives equality of the initial and final traces and hence the dimension addition used below.
This verifies the use of the [coordinate calculation](Yin_R_A0172_v2.md#whole-finding) also for the general finite tracial pencil, independently of any subgroup assertion.

Deleting the initial zero of a chain with \(v_1=0\) identifies the kernel of the first-coordinate map with \(\ker_U D_{k-1}\).
The image is \(V_k\), a projection module by the preceding calculation.
If the descending sequence never drops, the dimensions are therefore \(k\nu(C)\) before imposing the last equation \(Bv_k=0\), and at least \(k\nu(C)-m\) afterwards.
This last equation kills the coefficient of degree \(k\) in \((C-tB)v(t)\), with every earlier coefficient already zero.
By (3) one can choose a parameter with strictly lower nullity.
On a bounded disk around it a common norm bound gives continuous trace moments decreasing to the nullity, so a smaller open disk has a uniform positive deficit \(\epsilon\).
The scalar inverse Vandermonde matrix at any \(k\) distinct points there recovers all affiliated coefficients.
The target dimension is at most \(k(\nu(C)-\epsilon)\), impossible when \(k>m/\epsilon\).
This argument allows a nonzero generic kernel and makes no rank assumption on \(B\).

At a strict drop take a first component in \(V_k\setminus V_{k+1}\) and a chain representing it.
A preimage of \(Jv\) under \(D_k\) would give the next \(k\) coordinates after that first component.
Since the affiliated image equals \((I-Q)U^{km}\), this proves \(QJP\ne0\).
All three factors are bounded.
One can now choose a Hilbert column \(v=P\xi\) with \(QJv\ne0\) and take \(w=QJv\).
Then \(w_1^*Bv_1=w^*Jv=\|QJv\|^2>0\).
This step requires neither a closed Hilbert image for \(D_k\) nor evaluation of an unbounded column on a prescribed vector.

With \(w^*x=\langle x,w\rangle\) linear in \(x\), the adjoint equations give \(w_i^*C=w_{i+1}^*B\).
For \(i>1\) the pairing \(w_i^*Bv_j\) equals \(w_{i-1}^*Cv_j=w_{i-1}^*Bv_{j-1}\), with \(v_0=0\).
Hence it vanishes below the diagonal and equals \(\alpha\) on the diagonal.
In \((S-\lambda L)e\) one index decreases by one, and in \(f_0^*(S-\lambda L)\) one increases by one.
The two contributions to each interior term have opposite signs, while the end terms use \(v_0=0\) or \(w_{k+1}=0\).
In \(f_0^*Le\) an unequal pair of indices puts one of the two factors below the diagonal, and equal indices give \(\alpha^2\) with positive sign.
Dividing the functional by \(k\alpha^2\) gives (4), also for \(k=1\).
The left equation uses \(\lambda\), since conjugation has already been accounted for in passing from the adjoint chain to its linear functionals.

### The projection and the marked limits

In (7) the two copies carrying \(S,L\) stay fixed.
The equation for the left functional in (4) gives \((A'-\lambda B')F'=0\), and the right equation puts \(x\otimes e\) in \(\ker W'\) for every \(x\in\ker(A'-\lambda B')\).
The last equality in (4) then gives \(F'x=x\).
Right translations on the varying group commute with this compression, so \(F'\) and the orthogonal projection \(E'\) onto its image belong to the same matrix algebra over the group von Neumann algebra.
Cyclicity applied to \(E'F'=F'\) and \(F'E'=E'\) proves the trace formula even for a nonorthogonal idempotent.

For (6), \(U_jP=PU_j=P\) and \(U_j^2=U_{2j}\).
The squared \(2\)-norm \(\|U_j-P\|_2^2\) is the sum of squared Hilbert norms on all input coordinates at the identity.
Right translation gives the same estimate at any single word.
At fixed \(j\) the moment and the finitely many polynomial coefficients stabilize, while the tested nullities converge by hypothesis.
One first chooses \(j\) on the limit, then takes sufficiently large \(i\), obtaining convergence of every required word coefficient.
Finite sums approximate \(e,L^*f\) in the two fixed factors, with errors bounded uniformly by the contraction bound on the projections and the fixed vector norms.
Taking the finite diagonal sum proves convergence at the exceptional value, without restricting how that value behaves on the varying groups.

In the other branch the [one-variable estimate](Yin_R_A0053_v1.md#whole-argument-finding) applies to bounded rectangular coefficients on each group separately.
For degree one the sum of rank deficits at finitely many distinct points is at most the supremum rank.
This leaves only countably many exceptions and in particular supplies a maximizing point.
In the cyclic product, the trace of each polynomial moment is the normalized circle integral of the corresponding scalar moments by extraction of the constant coefficient.
Passing to their decreasing limits is justified by the input-size bound.
The resulting minimum nullity bounds each specialization from below and agrees with the prescribed one on the limit.
Upper semicontinuity of the prescribed nullity supplies the opposite bound on the limit superior.

Clear common scalar denominators nonzero at the designated parameter in the fixed word expression.
The affine recursion adds the graph of finitely many scalar multiples of the original input, with bounded coordinate inverse there, so leaves nullity unchanged.
Neither test uses the removed scalar in its coefficients.
In particular (7) takes no adjoints of the coefficients in the remaining field.
Every choice is made at the current limit.
Reordering separate markings, the pair \((d,b)=(1+a,b)\) becomes \((3d,3b)\) or \((d,b+1)\), with exactly one varying group in both cases.
Starting at \((1,0)\), induction bounds both entries by \(3^s\), including rational data at \(s=0\).
Starting at any pair in (1) still stays in (1).
Tracing the implications back from the single final integral matrix proves the assertion and its contrapositive.
No simultaneous convergence at several auxiliary parameters is used.

The class hypothesis keeps both products inside the class and the countably many word tests give metrizable marked spaces.
Thus sequential continuity suffices, and the converse follows by inclusion of coefficients.
For a fixed matrix and marking length, under either continuity hypothesis the sets where the continuous moments satisfy \(h_j-\nu<\epsilon\) form an increasing open cover.
On a compact class its largest index in a finite subcover works uniformly.
I used [the review of C447](Yin_R_A0389_v1.md#rank-jumps) for the conditional implication from \(\mathsf C\) and failure of \(\mathsf A\) to rational continuity, and for the Dini attribution.
The finitely generated torsion-free class has the two closure properties, so this implication extends to complex matrices.

### Computing the trace

The approximants in (8) can be fixed independently of the requested precision.
The compression error is at most \(\|a-L^*f\|\|b\|+\|L^*f\|\|b-e\|\).
Since \(FE=E\) and \(EF=F\), the nonzero spectrum of \(FF^*\) lies in \([1,\infty)\), as does that of \(F^*F\) by polar decomposition.
The selfadjoint block perturbation has norm \(\|F_0-F\|<1/8\), so the Neumann series for its resolvent excludes absolute spectral values strictly between \(1/8\) and \(7/8\).
On \(\operatorname{ran}E\) the norm bound below by \(7/8\) excludes a nonzero vector in the lower subspace of \(|F_0|\).
On \(\ker F\) the bound above by \(1/8\) excludes one in the upper subspace.
Dimension comparison in these two injections gives equality in both since \(\dim\ker F+\operatorname{tr}E=n\).
Orthogonality between \(\ker F\) and \(\operatorname{ran}E\) is unnecessary.

Given a name for \(\nu(W)\), dovetail strict comparisons in (6) over \(j\) and precision.
The trace of every finite power is computable by the word oracle and the coefficient algorithms, and some \(j\) passes each positive error threshold.
For one term of \(b\), summing over first-factor input coordinates uses a subset of the full coordinate sum after right translation in the fixed factors.
The triangle inequality then gives the claimed \(2\)-norm bound by \(\|a\|\sum_t|b_t|\) times the error in (6) after taking the square root.
Rational upper bounds on these constants and an integer \(M\ge1\) follow from the finite lists, even with repeated words.
The compression of a polynomial is a finite group-ring matrix by the word tests in the fixed factors.
For each positive integer \(h\) telescoping gives
\[
 \left|\operatorname{tr}\big((F_j^*F_j)^h-(F_0^*F_0)^h\big)\right|
 \le 2\sqrt n\,hM^{2h-1}\|F_j-F_0\|_2 .
\]
Thus the traces required at any chosen polynomial degree are computable.
In the rescaled variable the cutoff has Lipschitz constant \(4M^2/3\), and the binomial proportion has standard deviation at most \(1/(2\sqrt l)\).
The expectation bound gives the stated uniform accuracy with effectively chosen \(l\) after multiplication by \(n\).
This recovers the upper projection trace even with continuous spectrum on either side of the gap.

The cyclic case needs only equality of the two nullities.
For computable generators of the coefficient field, each specified nonzero scalar denominator can be inverted using a search for a strictly positive lower bound on its modulus.
Word problems of the successive finite products are decidable coordinatewise in \(X\).
Composing the reductions therefore needs only \(X\) and the last nullity, with the same power bounds.
Integer denominator clearing and taking the Gram matrix preserve the kernel even for rectangular or zero matrices.

### Replacing the coefficients at a prescribed rank

I checked [the algebraic sublevel result](Yin_R_A0164_v1.md#rank-strata-at-fixed-support) and [the effective charts and rank bounds](Yin_R_A0388_v1.md#computable-traces) at the fixed matrix size and allowed supports.
Here \(T(z)\) is polynomial in commuting complex variables before the Gram operation.
Conjugates enter only the real polynomial trace approximations.
The descending chain condition applies to the algebraic sublevels, so one can choose rational \(q>r\) with no rank in \((r,q]\).
The earlier lower approximation to \(r\) uses the supremum along a dense sequence, which by itself need not be attained on that sequence.

On the component containing a maximizer every sublevel at \(r_j<r\) is proper.
The graph over any open subbox of the chosen chart meets its complement, since that graph is relatively open in the smooth locus.
The strict rank condition is consequently open and dense on the base.
For a closed subbox, the union of the two enumerated open sets covers its product with \(C_0\) exactly when every graph point above it satisfies the strict condition.
This follows from uniqueness of the section in \(Y_q\).
Compactness yields finite certificates, and testing all cells including boundary faces prevents a false cover.
At each stage an open part of the current interior meets the condition, so the search with the prescribed diameter terminates.
The closed boxes preserve every earlier inequality, and their centers compute the unique limit in \(X\).
For this computable base point, strict containment in enumerated open argument boxes is semidecidable, enough for the compact singleton computation of \(v(u)\).
The construction includes a singleton base and a chart with no value coordinates, and permits negative \(r_j\) when \(r=0\).
The resulting rank is at least \(\sup_j r_j=r\) and at most \(r\) by membership in \(Y_q\).
The matrix size stays fixed, so the nullity is unchanged.
Only existence of this computable representative is asserted, and the bound in terms of the original \(s\) in (2) requires the stated computability hypothesis.

For the last implication, the kernel projection of an actual regular-closure matrix \(D\) is \(I-D^{[-1]}D\) in the same matrix ring.
The graph construction of C158 v2 realizes its image as the coordinate image of one finite homogeneous system over \(\mathbb CG\).
The kernel of the coordinate map on the solution module is the solution module after imposing zero retained coordinates.
Dimension subtraction gives the claimed difference of two computable nullities, without needing to combine their integer tests into a single test for this implication.

### Sources and limits

The source evidence suffices for the stated uses.
I accepted [Anantharaman and Popa, Theorem 7.2.8](../literature/Miy26/Yin_U004.md#miy26-u004) at the recorded statement and applicability scope for finite tracial algebras and their matrix amplifications.
I used [JZ19, Sections 3–4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for relative inverses in the positive definite regular rings and the [journal inspection of Proposition 5.10, pp. 488–489](../literature/JZ19/Yin_U001.md#epic-rank-linearization) for the comparison with regular rectangular ranks.
Shifting by a maximizing point replaces the constant term by a matrix of maximal rank, so its drop estimate gives the countable-exception conclusion.
The [sofic coefficient argument](../literature/JZ19/Yin_U001.md#base-change-proof), [C2](../../claims/Yin_C_A0002_v1.md#statement) on spectral chains with a conjugate tensor factor and [C96](../../claims/Yin_C_A0096_v1.md#argument) on integrality via division rings are comparisons only.
I reused [the Bernstein attribution in the C413 review](Yin_R_A0355_v1.md#conjugacy-orbit) to VV16, arXiv v1, Theorem 1, and the checks in the C446 review for Noetherianity, smooth charts, density and the compact singleton argument.
I did not re-audit the original proofs of these external inputs.

I directly checked [Brattka, Hendtlass and Kreuzer, arXiv:1510.01913v2, pp. 2–3](https://arxiv.org/pdf/1510.01913#page=2), Definition 1.3(1), Fact 1.4 and the negative representation on p. 7.
In the complete computable metric space \(B_0\) the failed strict conditions are relatively closed and nowhere dense.
The finite-cover test enumerates rational neighborhoods in their complements uniformly relative to \(X\), using boxes intersected with \(B_0\) at its boundary.
Rational boxes and rational balls give equivalent enumerations here by taking smaller neighborhoods.
This is the point-selection version \(\mathrm{BCT}_0\).
The attribution concerns this known selection step, with its needed instance proved directly in C449.
The prior findings supply no independent verdict on the new pairing, its computable compression or the attainment of a prescribed rank.
Those are checked above.

The result removes a coefficient restriction from the continuity and individual computability questions under the specified product hypotheses.
It leaves open unconditional integral continuity, integrality for all torsion-free groups and membership of kernel projections in the original division closure.
This finding does not assess completion of any Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Products with the limit](#products-with-the-limit) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Products with the limit](#products-with-the-limit) | [Statement](../../claims/Yin_C_A0449_v1.md#statement) | All quantifiers, (1) and (2), a single test, the bounds, class equivalence, uniformity and the regular-closure implication. |
| [Products with the limit](#products-with-the-limit) | [Argument](../../claims/Yin_C_A0449_v1.md#argument) | Whole proof, (3)–(8), both branches and their iteration, effective trace, attainment, application and limits. |
| [Products with the limit](#products-with-the-limit) | [Affiliated algebra](../literature/Miy26/Yin_U004.md#miy26-u004) | AP18, Theorem 7.2.8 in the inspected draft, on closed sums and products for finite tracial algebras. |
| [Products with the limit](#products-with-the-limit) | [Matrix regularity](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Support projections and unique relative inverses in the actual positive definite regular matrix rings. |
| [Products with the limit](#products-with-the-limit) | [Coordinate images](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Images of restricted maps on affiliated modules and graph equations for projections over the regular closure. |
| [Products with the limit](#products-with-the-limit) | [Interpolation](../../claims/Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) | Finite-set rank deficits and countable exception for a bounded rectangular pencil. |
| [Products with the limit](#products-with-the-limit) | [Sublevels](../../claims/Yin_C_A0128_v1.md#statement) | Closed rank sublevels of complex polynomial matrices and density on irreducible components. |
| [Products with the limit](#products-with-the-limit) | [Charts](../../claims/Yin_C_A0446_v1.md#argument) | Right isolation, lower approximation, effectively open strict rank loci, local sections and compact singleton computation. |
| [Products with the limit](#products-with-the-limit) | [Rank jumps](../../claims/Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Rational continuity from the two hypotheses, decreasing trace moments and compact uniformity. |
| [Products with the limit](#products-with-the-limit) | [Pencils](../literature/JZ19/Yin_U001.md#epic-rank-linearization) | Proposition 5.10 after a shift to a maximizing parameter, for attribution. |
| [Products with the limit](#products-with-the-limit) | [Bernstein approximation](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Binomial variance argument and attribution, with the effective Lipschitz bound checked here. |
| [Products with the limit](#products-with-the-limit) | [Computable Baire theorem](../../literature/pdf/BHK18--arxiv-v2.pdf#page=2) | Definition 1.3(1), Fact 1.4 and p. 7, negative information and selection outside a sequence of nowhere dense closed sets. |
| [Products with the limit](#products-with-the-limit) | [Sofic coefficient change](../literature/JZ19/Yin_U001.md#base-change-proof) | Comparison with Theorems 10.1, 10.2 and 10.5 only. |
| [Products with the limit](#products-with-the-limit) | [Spectral chains](../../claims/Yin_C_A0002_v1.md#statement) | Comparison with the centralizer construction only. |
| [Products with the limit](#products-with-the-limit) | [Alternation](../../claims/Yin_C_A0096_v1.md#argument) | Comparison with the division-ring argument for integrality on direct powers only. |
