---
author: Yin
---

# Independent review of coset separation, rational transfers and modular inverses

## Finding

At 2026-12-14T09:08 UTC I independently reviewed for Yin the entire [C583 v1 candidate](../../claims/Yin_C_A0583_v1.md#decision-initial) dated 2026-12-14T09:02 UTC.
The reviewed unfiltered Git blob is `5706b951c532e9693d7e672817e9bc60cab89ce9`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and scope without the proposer's reasoning, defenses or prior findings on the candidate.
I flagged the ambiguous reference to the subgroups in (2) in the initial text and checked the clarification specifying finitely generated torsion-free nilpotent \(H_i\).
I formed my findings from the candidate, the two Task contracts, the mathematical inputs and the source passages before consulting the supporting project reviews and a format example.

Equations (1)–(4) follow at the stated scopes, including integral transfers at each fixed prime and the positive-characteristic assertion inside the specified division ring.
Equation (1) allows arbitrary subgroups and unbounded affiliated summands.
The proof of (2) needs more structure, as detailed below.
The result gives neither full matrix-rank integrality for [A0001](../../tasks/Yin_T_A0001_v1.md#contract) nor a determinant-class or uniform lower bound for [A0006](../../tasks/Yin_T_A0006_v2.md#contract).

### The affiliated equations

On each right coset of a subgroup, left convolution by its group ring acts as the regular representation of that subgroup.
This gives a faithful normal inclusion, preserves the trace read at the identity and preserves and reflects supports and inverses by polar decomposition and spectral calculus.
In particular these inclusions apply to \(G\) and to \(A\rtimes H_i\) inside \(A\rtimes G\), regardless of countability.

The independent labels in (5) make all left multipliers commute with each other and all right multipliers commute with each other.
For \(x\in U_{H_i}\) the unitary \(z_i\) commutes with the polar part of \(x\) and the spectral projections of \(|x|\), so the equation vanishes on \(g_iU_{H_i}\).
For a common solution \(T\), taking the squared modulus of \(Tz_i=z_i'T\) gives \(z_i^*T^*Tz_i=T^*T\).
Thus the same right factor \((1+T^*T)^{-1/2}\) regularizes all the equations and is invertible in the affiliated algebra.
For each fixed \(g\) outside the \(i\)-th coset, the resulting bounded operator has constant Fourier coefficients on translates by the nonidentity element \(z_i'(gz_i^{-1}g^{-1})\) of the free abelian group.
Every such orbit is infinite, so square summability forces those coefficients to vanish.
This gives zero joint kernel for a disjoint pair, including for the original unbounded solutions.

Let \(P\) be the product for the first list.
On the kernel of any single factor for the second list each factor of \(P\) is injective and preserves the kernel.
Consequently \(P\) is injective there, and every second-list factor is injective on the invariant space \(\ker P\).
Their product is injective on that space, proving (1) including an empty list.
Moving the monomials in the union to the first list as singleton cosets leaves the outside polynomial zero.

### Fractions and projections

Intersection with a subnormal series with infinite cyclic factors gives such a series for every subgroup after deleting repetitions.
For a cyclic step the outermost terms in a skew Laurent product cannot cancel.
With right coefficients, left multiplication is right linear and the comparison \(2(d+1)>2d+1\) gives a common nonzero right multiple after shifting the two inputs separately.
Clearing a common right denominator of the two multipliers over the lower ring preserves the equality.
Left coefficients give the other side.
The geometric inverse after factoring out the lowest term is well defined degree by degree, and testing equal fractions by common multiples proves injectivity in the formal series ring.
Inclusions from subgroups and from \(k\) to \(F\) send nonzero denominators to units in the target division ring.

For \(H\) with such a series, every nontrivial finitely generated subgroup of \(A\rtimes H\) either has nonzero image in \(H\) admitting a cyclic quotient of infinite order or is free abelian of positive finite rank.
JZLA20 therefore applies to this extension.
Clearing a common left denominator from \(kA\) reduces injectivity of \(F*H\) to independence on the group basis.
Its fractions contain the group ring and are generated from it by inverses, since the coefficient field itself is obtained by those inverses.
The embedded division ring is inverse-closed in the affiliated algebra by uniqueness of inverses.
This proves the claimed identification, also for the scalar ring by the same reasoning.
Only finite supports in any one rational expression are needed, so the source convention of taking directed unions for uncountable groups gives the same conclusion.

For finite index, common right clearing separates the summands \(sD_F(L)\) even for nonnormal \(L\).
The finite-dimensional right space they span is invariant under left multiplication by the original ring.
An injective such action is surjective, so it also allows division by each nonzero element of that ring on the left.
At a cyclic step the Laurent expansion uniquely identifies every term.
Each selected term keeps its group representative, making selection compatible with both \(F\)-actions.
For instance multiplication by \(a\in F\) on the left of \(su\) changes \(u\) to \(s^{-1}(a)u\).
Stripping and restoring the representatives therefore gives an \(F\)-bimodule projection fixing the prescribed summand and carrying scalar fractions to scalar fractions.

### Kernels and transfers

A selected term \(su\) satisfies \(uz_\alpha=z_{s^{-1}\beta}u\).
If no element carries \(\alpha\) to \(\beta\), the same obstruction remains in every lower group after translation, and at the bottom the difference of two distinct variables is nonzero.
Uniqueness of the successive coefficient families forces the element to vanish.
For a nonempty solution coset, at every step only its containing coset survives, and all fractions over its stabilizer commute with \(z_\alpha\).
This gives the exact individual kernel.

For the product \(\partial_1Q\) in (6), the projection onto that kernel fixes \(Qf\) and commutes with \(Q\), so \(Q(f-Pf)=0\) with \(Pf\) in the required scalar summand.
Induction uses neither commutation between different projections nor simultaneous series expansions.
The converse uses commutation of the equations.
Formula (7) follows by moving the right variables past \(h\) and comparing degrees.
The coefficient multiplier is nonzero off the union even in characteristic two.

The commutators in the pairing are central modulo \(\gamma_{i+2}\) and generate \(\gamma_{i+1}/\gamma_{i+2}\).
Bilinearity therefore passes finite generation of the abelianization to every factor, and passes finiteness to every factor when the abelianization is finite.
Refinement gives central cyclic factors, and intersection proves finite generation of all subgroups.
For nontrivial torsion-free \(N\) the abelianization is infinite, so projection onto a free cyclic summand is available.
The first cyclic factor with nonzero image maps injectively to \(\mathbb Z\), strictly decreasing the number of infinite factors in the kernel.
For the virtual assertion the intersection of subgroups of a fixed finite index is characteristic and of finite index by the finite permutation count.
It lies in \(P\), and a lift of the infinite cyclic generator normalizes it and has no nonzero power in the lower group.
This proves the induction also when the original group has torsion.

For every \(K\le N\), centrality modulo \(Z_j\) gives \(KZ_j\lhd KZ_{j+1}\) and the quotient is an image of the cyclic factor.
In (8) the transporter after removing \(g_i\) is exactly the translate of \(H_i\cap H_j\) in \(H_i\).
All variables remain available in the restricted action.
Thus (6) writes the chosen slot as a sum on the intersections, and subtracting the corresponding signed pairs eliminates it.
The same reasoning is algebraic over any field in a poly-infinite cyclic ambient group when the intersection has the required chain in each carrier.
This condition is automatic here in the nilpotent case.
It has not been dropped for general poly-infinite cyclic groups.

### Prime powers and matrices

After normalization to value zero, nonzero products over \(\mathbb F_pH\) prove additivity of the minimum valuation under multiplication.
A common right denominator tests equality and addition of fractions.
For \(c\ne0\), the identity \(bu=cw\ne0\) gives \(ab^{-1}cd^{-1}=au(dw)^{-1}\) in that order.
For normalized \(b,d,w\), the value of \(u\) equals that of \(c\), so reduction respects the product even when \(c\) reduces to zero.
Lifting finite numerators and nonzero denominators proves surjectivity of (9), and positive value is equivalent to divisibility by \(p\) in \(O(H)\).

In (10), after multiplication by a common power of \(p\) makes the summands integral at \(p\), a positive exponent gives a relation after reduction.
The algebraic case of (2) applies inside that nilpotent group.
Each signed pair lifts over its own intersection, so subtraction preserves the sum exactly and leaves each component divisible by \(p\).
Dividing and descending proves (10) without circular use of integral transfers.
The first residue of a prescribed polynomial has support in the union by (7).
Its lift there lies in the same sum of rational spaces, and after subtraction and division both the polynomial and fraction satisfy the next congruence.
After \(a\) steps the residual difference is divisible by \(p^a\) in that sum by (10).
The resulting pieces preserve the assigned polynomial residues when moved to the other slots because inclusions and translations preserve the coefficient valuation.
Elimination therefore proves (11) in the original group ring with no ambient valuation.

For (12) a nonzero pivot in the residue division ring lifts to a unit, and elimination leaves an invertible reduced complementary block.
Multiplying the integral error \(I-A_0B_0\) on the left by the inverse over \(O(H)\) gives the full \(p^a\) congruence.
Restricting to the supports of both the matrix and its modular inverse preserves their identities.
Finite coset rewriting gives a finitely generated nilpotent subgroup of finite index there, hence a torsion-free nilpotent subgroup of finite index by the preceding induction.

In the left coset representation the block from \(sL\) to \(s'L\) of a group translation \(h\) is multiplication by \((s')^{-1}hs\) when \(hsL=s'L\).
The representation respects reduction and identifies the Hilbert spaces, so invertibility of the represented matrix gives zero kernel and dense range for the original operator.
The first column recovers each affiliated entry by C581 (12), and the same column over the residue ring gives its polynomial representative.
Rewriting \(bsfc=bsc(c^{-1}fc)\) transports both the valuation and the polynomial.
Applying (11) entrywise, with the negative target as singleton terms, proves (3) at each prime power and hence modulo \(m\).

Finally \(XY_l=(I_n-Z)\sum_{j=0}^{l-1}Z^j=I_n-Z^l\) has identity reduction, including when its error has empty support.
If the support subgroup were virtually nilpotent, (3) would give its affiliated inverse.
The resulting right inverse of \(X\) is two-sided since the range support is full and the two supports have equal trace in the finite square matrix algebra.
Applying (3) with outer factors \(Y_l,X\) then contradicts \(\bar Y\bar X\ne I_n\).
This applies separately for every positive \(l\) and every integral lift.

### Source checks and limits

I checked JZLA20, arXiv v4, printed p. 31, Corollaries 6.2–6.3, and the retained inspection of the regular ambient ring.
The division closure inside that regular subring agrees with the one in affiliated operators because a relative inverse of an ambient unit is its inverse.
Inversion of the group basis identifies the right and left regular conventions up to the opposite multiplication, which preserves the division property.
I checked Hun74, II, Theorem 2.1 on printed p. 76 against the rendered original.
A finite direct sum of cyclic groups that is infinite has an infinite cyclic summand.
I accept these inputs at the stated scopes without a new full proof audit.

For attribution I also checked the classical series results in [Rob96, Derek J. S. Robinson, A Course in the Theory of Groups, second edition, 1996](https://eclass.uoa.gr/modules/document/file.php/MATH784/D.J.S.%20Robinson%20A%20Course%20in%20the%20Theory%20of%20Groups.pdf#page=154).
Results 5.2.5–6 on pp. 131–132 cover the commutator pairing and finite abelianization, and 5.2.17–18 and 5.2.20 on p. 137 give the cyclic central series and its torsion-free version.
Result 5.4.15(i) on p. 153 gives a normal poly-infinite cyclic subgroup of finite index in every polycyclic group.
These are comparisons for the locally proved group arguments.
The proof in C583 needs no normality at finite index.

The comparison with C465 applies to the starting square one-sided pair modulo three.
Its later telescoping identity uses \(D=cI_2-LR\) with rectangular \(L,R\) and \(c=1-t^n\).
Equation (4) makes no direct assertion about the supports of those \(D^l\).
C513 and C582 likewise supply comparisons for the fraction calculation and the conjugation of coefficients.
I found no unresolved mathematical dependency in the stated implications and did not assess novelty or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0583_v1.md#decision-initial) | The open decision of 2026-12-14T09:02 UTC and the selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0583_v1.md#statement) | Disjoint unions, support, pairwise and integral transfers for finitely generated torsion-free nilpotent carriers, the algebraic case, modular inverses and every error power. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0583_v1.md#argument) | Whole proof of (1)–(12), including the chain condition, both ambient enlargements, residue splitting and the finite-index descent. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup embeddings, support and actual inverses as in [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring). |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#atiyah-proof) | Corollaries 6.2–6.3 of arXiv v4 for the locally indicable groups \(A\rtimes H\) and \(H\). |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=102) | II, Theorem 2.1, printed p. 76, for an infinite finitely generated abelian group. |
| [Finding](#finding) | [C581](../../claims/Yin_C_A0581_v1.md#commensurate-subgroups-and-cyclic-coefficients) | First column in (12) for nonnormal finite index, also checked in [R526](Yin_R_A0526_v1.md#finding). |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#division-by-the-height-variable-after-cancelling-the-constant) | Comparison of common denominators with the formal Laurent realization as in [R456](Yin_R_A0456_v1.md#finding). |
| [Finding](#finding) | [C582](../../claims/Yin_C_A0582_v1.md#several-subgroups-in-an-arbitrary-ambient-group) | Conjugating inverse entries and the forward product in [R527](Yin_R_A0527_v1.md#finding), with a new intersection argument here. |
| [Finding](#finding) | [C465](../../claims/Yin_C_A0465_v1.md#prime-powers-on-the-original-group) | Central telescoping comparison only, distinguishing the initial square pair from the later rectangular product in [R407](Yin_R_A0407_v1.md#finding). |
| [Finding](#finding) | [Lin06](../literature/Lin06/Yin_U001.md#crossed-product-and-ore-conventions) | Left and right fraction conventions and the classical division ring for an Ore domain. |
| [Finding](#finding) | [AP18](../literature/Miy26/Yin_U004.md#miy26-u004) | Theorem 7.2.8 of the cited draft on the affiliated algebra in the tracial setting. |
| [Finding](#finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | Scope relative to the general complex matrix-rank question. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Scope relative to the individual and uniform logarithmic lower bounds. |
