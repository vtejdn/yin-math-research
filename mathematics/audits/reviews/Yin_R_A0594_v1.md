---
author: Yin
---

# Independent review of factorizations through groups satisfying the determinant bound

## Finding

At 2026-12-15T14:55 UTC I found the full [statement of C643 v1](../../claims/Yin_C_A0643_v1.md#statement) established by its [argument](../../claims/Yin_C_A0643_v1.md#argument) in Git blob `80a93ac02a4789b339d462b4d3db7353334e4e58`.
I reviewed for Yin in a separate agent context and took no part in developing the proof.
I received the fixed candidates, the assigned scopes and access to their mathematical inputs without development dialogue, author defenses or earlier verdicts.
I formed my findings on C643 before reading its downstream candidates and consulted the reviews of unchanged inputs only after forming initial findings.
The finite-kernel permanence assertion has a prior source identified below.

### The determinant and abelian lifting

With the [summed regular trace](../../tasks/Yin_T_A0008_v2.md#original-question), passage to a subgroup reads the same spectral measure on the identity coset.
The finite-index representation has trace multiplier equal to the index since the identity coefficient of a diagonal entry of a group element vanishes unless that element is the identity.
This also gives the multiplier for the whole spectral measure by compact support.
For a finite normal kernel of order \(a\), the coset average gives the corner representation with trace multiplier \(1/a\).
Centrality makes the compression of an arbitrary lift \(L\) of \(A^*A\) equal there to the positive square, and compression commutes with powers.
Thus \(a e_T L^j\) is integral and has logarithm \((\operatorname{rk} A\log a+2j\mathcal P(A))/a\) because its complementary block contributes zero.
This excludes a negative value, including \(-\infty\), and works for zero or singular \(A\).

For a directed union, finitely many membership tests settle each moment of the positive square at one stage and all later stages.
In the infinite cyclic extension, a product of length \(k\) moves coset indices at most \(k\) times the largest absolute displacement of the support.
Only that bounded boundary layer can change the diagonal traces, and division by \(2n+1\) leaves the matrix trace unnormalized.
The norm bound for the compressions comes from compressing the original bounded operator.
In both cases apply [C451](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) with [R393](Yin_R_A0393_v1.md#determinants-and-center) only for the continuous majorants of the logarithm with value zero at zero.
Each majorant passes to the limit before decreasing to the logarithm, so weak convergence suffices even for a directed system.
The alternative [C466 polynomials](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) checked in [R410](Yin_R_A0410_v1.md#finding) apply on the squared norm interval and give twice the logarithm in the limit.
Finite supports in abelian quotients reduce to a finite tower of cyclic extensions, and the preimages of successive lower central terms give the required tower for a nilpotent quotient.

In the semidirect product the two copies of \(A\) have identical conjugation actions and \(A\) acts trivially on the vector space.
The subgroup of pairs \((-a,a)\) is normal and meets each factor trivially.
In the quotient, multiplication of the proposed lifts gives vector component \(-b(g)-\psi(g)b(h)+c(g,h)=-b(gh)\) over \(s(gh)\).
The torsion assumption supplies \(D(E_0)\), and a finite invariant subgroup modulo \(A\) gives finitely many left cosets of \(E_0\) after adjoining its lifts.
Centrality gives this finiteness for each finite list, as does the stated orbit condition.
In finite rational rank \(r\), primitive integral dependence gives \(\dim_{\mathbb F_u} A/uA\le r\) for each prime \(u\).
Multiplication by any positive integer \(k\) identifies \(A/uA\) with \(kA/kuA\) by torsion-freeness, yielding \(|A/dA|\le d^r\) without finite generation.

For a trivial action, scalar coboundaries annihilate every finite relation between the vectors \([g]+[h]-[gh]\).
Separation by rational functionals and extension from their span give a single vector-valued solution even in infinite dimension.
The sign also agrees with the central class calculation in [C261](../../claims/Yin_C_A0261_v1.md#the-rational-class-on-finite-index-subgroups), which is only a comparison.
For a finite object, averaging gives a splitting with first coordinate \(-b_K\), unique because every homomorphism to the rational additive group vanishes.
Precomposition along any arrow therefore preserves the chosen lifts, and the colimit supplies a section.
This applies to the [presentation in JZ26, p. 8](../../literature/pdf/JZ26.pdf#page=8) without injectivity of the maps into the colimit or an assumption on the incidence cycles.

### Relative commutators and descent

In degree one the extension by \(R/[F,R]\) gives the homomorphism \(z s(g)\mapsto z\otimes1+b(g)\) with the plus sign forced by (6).
Factoring through the abelianization of \(F\) gives a rational left inverse even when the relation quotient has torsion.
For (8) the conjugations by \(xy\) and \(yx\) agree on the entire indicated quotient of \(R_i\) since \(v\) is central there and \(y\) fixes \(u\) there by induction.
Their quotient acts trivially, giving the induction on \(j\) simultaneously for every \(i\).
The two product rules now give bilinearity in \(F/[F,F]\) and \(R_i/R_{i+1}\) modulo \(R_{i+2}\).
Thus (9) spans the required rational factor.

Only the finitely many words representing the chosen vector need lie in \(F_0\).
The saturated lattice in its abelianization admits an integral basis extension, and elementary changes lift to a free basis.
Clearing denominators in the image of \(\partial_1\) provides the \(r_j\) in \(R\), possibly outside \(F_0\).
By (8), the factor in \(R\) changing the first commutator entry commutes modulo \(R_{j+1}\) with the second entry in \(G_j\) and with the resulting commutator.
Changing the second entry by \(R_j\) has central error there.
This proves the assertion about \(\delta\) on successive levels, including its vanishing on \(G_{i+1}^0\) modulo \(R_{i+1}\).
The product error is additive in the central layer, and ordinary brackets scale by \(a^i\), giving both identities in (10).
Injectivity in degree one expresses every inner letter rationally in the \(r_j\) modulo \(R_2\), while the outer letters need only their classes in the abelianization of \(F\).
The substituted brackets are images of brackets killed by \(P\), so the chosen vector lies in the image of \(\Delta_i\) even if some lifts use additional generators.
If \(b=0\) all the inner classes already vanish.
In general the free retraction makes \(\iota_i\) injective, so a kernel vector \(\Delta_i v\) has \(v=P_i v\) and vanishes.

For each fixed element of \(R\cap G_{c+1}\), this injectivity moves successive positive powers through \(R_i\) to \(R_{c+1}\).
No uniform exponent is required.
Centrality follows from (8), and in a finite presentation each factor in the induced filtration of \(J_c\) is a torsion subgroup of a finitely generated abelian group, hence finite.
For the lifted map, \(T_0\) is central torsion in \(H_0\) and normal in \(\phi(F)\).
The map on \(G_{c+1}R/R\) is consequently well defined and its kernel is normal in \(\Lambda\) and contained in \(\ker\psi\).
In (7) the resulting group \(B\) has normal subgroup \(H_0/T_0\) and nilpotent quotient \(\Lambda/\gamma_{c+1}\Lambda\).
At transfinite heights restriction to \(\phi(F)\) preserves inclusion in each upper central term.
Finite generation bounds the heights of the generator commutators at each successor step by a common finite integer, and a limit step is a union.
Finite presentation then bounds the finitely many relator heights simultaneously.
The argument needs no injectivity of \(\psi\), and an injective \(\psi\) forces \(\Lambda\twoheadrightarrow B\) to be an isomorphism.

### Attribution and limits

I checked [Sch01, Theorem 1.21](../../literature/pdf/Sch01--arxiv-v2.pdf#page=6) with the [erratum](../../literature/pdf/Sch01--arxiv-v2.pdf#page=27) restricting the extension assertion to normal amenable extensions.
The cyclic step has a normal kernel.
The candidate gives its own proof.
[Luc22, Remark 4.2(1), (2), (4), (5), p. 5](../../literature/pdf/Luc22.pdf#page=5) already reports the corresponding permanence results, in particular passage to a quotient by a finite normal subgroup.
This last attribution is missing from the inspected blob and should accompany the power calculation.
Inversion of the group coordinates and transposition convert the right action to the left action, and padding a rectangular matrix by zeros preserves the logarithm off zero.
The source provides attribution only.
[DG21, Theorem 4.1(i), pp. 8–9](../../literature/pdf/DG21--arxiv-v2.pdf#page=8) has the same relative lower central denominator, with the two commutator subgroups unchanged by reversing the inputs.
Corollary 4.3 and Theorem 4.4 concern finite groups and perfect groups with trivial Schur multiplier respectively and do not supply the general rational implication.
I checked these source statements and interfaces without auditing the external proofs.
There is no unresolved mathematical premise in this scope and no conclusion about arbitrary central quotients or either full Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0643_v1.md#statement) | All quantifiers, finite-group colimits, abelian lift and alternatives, upper central and hypercentral cases, torsion and finiteness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0643_v1.md#argument) | Whole proof including (6)–(11), permanence, infinite presentations, finite-height reduction, source roles and limits. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Continuous majorants on the common compact interval with zero mass omitted. |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Alternative decreasing polynomial tests for the positive square. |
| [Finding](#finding) | [Luc22](../../literature/pdf/Luc22.pdf#page=5) | Remark 4.2 including finite-kernel quotient permanence as attribution. |
| [Finding](#finding) | [Sch01](../literature/Sch01/Yin_U001.md#sch01-u001) | Normal cyclic extension and corrected scope of Theorem 1.21. |
| [Finding](#finding) | [DG21](../../literature/pdf/DG21--arxiv-v2.pdf#page=8) | Identification of the multiplier and the two restricted comparisons. |
| [Finding](#finding) | [JZ26](../literature/JZ26/Yin_U001.md#the-group-before-the-stable-letters) | Colimit of the finite groups without extra relators. |
