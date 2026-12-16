---
author: Yin
---

# Independent review of detection by transcendental eigenvalues

## Finding

At 2026-12-16T16:51 UTC I completed an independent mathematical check for Yin of the [C808 candidate](../../claims/Yin_C_A0808_v1.md#decision-initial) at Git blob `5357c2075fe787c8dcad4af8589af6269c7e7bc1`.
I worked in an isolated agent context and took no part in developing the proof.
I formed and reported my initial findings from the statement, proof, relevant contracts, mathematical inputs and sources before consulting assessment conclusions and the reviews of the dependencies.
I find all four assertions proved at their stated scope.
The unrestricted conclusion for infinite rank gives a field and containment in the three-copy regular closure.
The rationality and filtration conclusions for that rank retain the additional class hypotheses.

### Units and bounded dimension

In the finite normal extension, all conjugates of each ring generator satisfy the same monic equation over the indicated localization.
For an extended valuation the tie for the minimum in a minimal polynomial makes a positive multiple of the value integral in the base normalization.
The multiplier is a difference of exponents between 1 and the extension degree, so the factorial denominator works simultaneously.
The valuations on conjugates define a homomorphism because the conjugates are indexed by field automorphisms.
Constants have value zero.
If the list vanishes, the symmetric coefficients of the minimal polynomial have nonnegative value at the chosen places.
At every other polynomial prime this follows from the integral equations.
Unique factorization removes the denominators, and the negative total degree valuation then forces constant coefficients.
Algebraic closedness leaves only scalar units, also when the transcendence degree is zero.

Every eigenspace for the tested element is invariant under the commuting subgroup, so a joint eigenvector can realize the specified eigenvalue.
After conjugation and padding, evaluation at the first vector gives that value in the common parameter space.
The algebra of functions is of finite type even if the group has infinitely many relations.
If an ideal maximal among those containing no finite product of primes existed, it would be proper and nonprime.
Adjoining either of two elements outside it whose product lies in it gives a larger ideal containing such a product.
Multiplying the two products gives a contradiction.
Every evaluation kernel therefore contains one of the resulting primes.
Triviality modulo scalars in every domain quotient forces only algebraic values at every evaluation, proving injectivity in (4).
The finitely many lattices consequently bound the rank and give freeness.

### Joint eigenvalues and freeness

The tuple consists of real coordinates, including real and imaginary parts of any selected character values.
Its finite separable field extension has a primitive element in that same real field.
On a sufficiently small box the isolating circle has no root on its boundary and encloses a single simple root, real by conjugation.
The integral for the root is analytic since near each parameter the denominator stays away from zero on the whole circle, even for nearby complex parameters.
Division by the monic polynomial uses only powers of the fixed denominators.
The remainder of any identity vanishes coefficientwise by the power basis at the original point and by algebraic independence of the parameters.
Thus even infinitely many word relations and joint line conditions hold on a common box.
Algebraic parameter points give algebraic tuple entries.

Suppose the maximal transcendence degree is \(q<r\).
The first \(q\) independent coordinates identify their polynomial ring with a domain of coefficients for the last variable.
The primitive minimal relation is prime there by Gauss's lemma and unique factorization.
It cannot divide a nonzero coefficient denominator, so it divides every cleared relation and remains prime after localization at the variables.
It has at least two terms because all coordinates are nonzero.
The exponent difference gives a nonidentity group element by independence, and the second representation makes its character value transcendental.
Tensor products realize the products of the full tuples, so the first \(q+1\) entries of each product are dependent.

Countability of \(\overline{\mathbb Q}\) and the nested compact balls argument give a single relation on a nonempty open set, hence on the connected box by real analyticity.
At algebraic parameter points the coordinate rescaling is a Laurent ring automorphism over \(\overline{\mathbb Q}\).
Consequently \(P(X/y(t))\) divides the same nonzero \(Q(X)\) at every such point.
Associates with identical finite support differ only by scalars, as a nonzero monomial shift cannot preserve this support.
The ratio of the two selected coefficients therefore confines \(y(t)^{u-v}\) to a fixed finite subset of the algebraic numbers.
Density and continuity preserve this finite set at the original point, a contradiction.
This covers \(q=0\) as well.

For a rational spanning list, every nonidentity element has a positive power equal to a nontrivial monomial because (1) excludes torsion.
The independent values make this monomial transcendental.
Thus the character embeds the subgroup in the unit group of a single finite type domain modulo scalars.
Changing to a basis preserves the full transcendence degree since the list values are monomials in the basis values.
Conversely one representation with such values suffices uniformly.
The empty list works for the trivial group.
For arbitrary rank, finite generation of the ambient group supplies countability.
The rational span preimages are pure in the subgroup, so the successive finitely generated quotients are torsion-free and hence free.
Splitting them successively gives one basis of the union.

### Arcs, projections and transfers

Each selected circle value satisfies \(Z^2-2\operatorname{Re}(\lambda)Z+1=0\).
Thus independent values have independent real parts and avoid the real endpoints.
Holding the other real parts fixed keeps the other basis values of this character fixed by continuity.
Substituting \((z+z^{-1})/2\) for the moving parameter complexifies the simple-root branch near a short arc.
Both the generator entries and the adjoint entries are combinations of the continued real coordinates and are algebraic over \(\mathbb C(z)\).
Left multiplication on the trace Hilbert space of the matrix algebra has a joint subspace of matrices with range in the chosen line, of normalized trace \(1/d\) in dimension \(d\).
This suffices for [C807](../../claims/Yin_C_A0807_v1.md#statement), including its finite-index extension, as checked with [R759](Yin_R_A0759_v1.md#finding).
Restriction to a finite-rank subgroup preserves (1) and the receiving homomorphism.

For arbitrary rank the same construction for one element gives a continuous character family in the product topology.
The fixed line projection reduces all subgroup matrices, so [C807 (5)](../../claims/Yin_C_A0807_v1.md#the-field-on-the-subgroup) holds on that projection even when the full eigenspace varies.
Each rank approximant uses only finitely many labels with analytic entries, and twisting preserves the rank error before compression.
The countable exceptional sets in the proof of (6) can therefore be combined along a sequence.
Dividing by \(1/d\) gives generic constancy of the rank distance of the two translated projections.
It equals their squared \(L^2\) distance, continuous by finite Fourier approximation on the product torus and zero at the base parameter.
The coefficient at the tested element must then vanish because the multiplier varies as \(z/z_0\).
Testing each nonidentity element leaves only constant projections.
Relative inversion in the intersection now inverts each nonzero element.

Folding the countable amalgam fixes the subgroup, so the same argument gives a field there.
Over that field every matrix projection is similar to a diagonal zero-one matrix, so its ordinary matrix trace is a constant integer and equals its unnormalized tracial dimension.
This supplies exactly the gap one for [C699 (3)](../../claims/Yin_C_A0699_v1.md#statement) with \(K=\mathbb C\), as checked with [R650](Yin_R_A0650_v1.md#finding).
Under the additional class hypotheses, [C705 (4)](../../claims/Yin_C_A0705_v1.md#a-uniform-support-bound) with \(B=A\) and one rank approximation of error below \(1/2\) gives affiliation with a finitely generated subgroup, as checked with [R656](Yin_R_A0656_v1.md#finding).
The finite-rank conclusion applies there.
Every fraction uses finitely many generators and nonzero Laurent polynomials vanish only on a Haar null set, giving the reverse inclusion and rank distance one between distinct fractions.
The countable amalgam remains in the chosen class since a finite-order element fixes a vertex in the tree action without inversions.
Its intersection thus equals \(E_A\), exactly the hypothesis of [C417 (2)](../../claims/Yin_C_A0417_v1.md#conclusions) checked with [R359](Yin_R_A0359_v1.md#rank-filtrations).

For the graph assertion the representations pull back separately at each incidence.
C807 gives rank closedness for the edge regular rings and the incidence filtrations required for C417 (5).
Rank and nullity add to the number of columns and both additive groups contain one.
This gives the integer transfer and the stated equivalence at denominator \(\ell(J)\), since each vertex embeds and its finite subgroup orders divide \(\ell(J)\).
For the unrestricted equation the same two affiliated units cancel on the outer tensor factors, giving the equalizer of [C131 v1](../../claims/Yin_C_A0131_v1.md#statement).
Its selected [self-review](Yin_R_A0165_v1.md#group-algebra-criterion) is supplemented by the [independent check in R172 v2](Yin_R_A0172_v2.md#free-factors-sources-and-limits).
Once \(R_J=D_J\), the constant lift of the graph symmetry has contraction probability one by [C174](../../claims/Yin_C_A0174_v1.md#the-angular-probability-bound) and [R176](Yin_R_A0176_v1.md#angular-contractivity).
These transfers do not settle the universal Task contracts.

### Source verification

I found no unresolved source premise.
I checked the following originals for statement and applicability, without repeating full external proof audits.
For unchanged project inputs I used the cited findings at their indicated scopes.

* In the Stacks Project, *Commutative Algebra*, revision `ed88ff78`, [00IA, p. 117](../../literature/pdf/The26b--algebra-20261002.pdf#page=117) applies to the local valuation subring inside the finite normal extension.
  Domination gives the original restriction by the inverse test in the [valuation source unit](../literature/The26b/Yin_U001.md#finite-extension-valuation).
  [00FO, p. 64](../../literature/pdf/The26b--algebra-20261002.pdf#page=64) needs only a finite type algebra over a field.
* In the retained Springer printing of Hungerford, *Algebra*, [V.6.15(i), pp. 287–288](../../literature/pdf/Hun74.pdf#page=313) applies in characteristic zero.
  For the named Gauss lemma step I checked [III.6.11–14, pp. 162–164](../../literature/pdf/Hun74.pdf#page=188), including the content argument for primitive products and the irreducibility criterion over a unique factorization domain.
* [Chen, Vemulapalli and Zhang, arXiv v1, p. 3](../../literature/pdf/CVZ21--arxiv-v1.pdf#page=3) state Theorem 2.3 for finite type domains over an algebraically closed field and attribute it to Samuel.
  The [boundary degree issue](../literature/CVZ21/Yin_U001.md#cvz21-u001) concerns the divisor argument in this preprint.
  C808 proves the unit assertion by valuations independently of that argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0808_v1.md#decision-initial) | Fixed input at the stated blob and all declared dependencies and support. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0808_v1.md#statement) | All four assertions, including arbitrary receiving groups, the three equivalences, graph conclusions and conditional infinite-rank extension. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0808_v1.md#argument) | Complete proof from valuations through finite type domains, simultaneous deformations, Laurent relations, splitting and all subgroup and graph applications. |
| [Finding](#finding) | [Valuation extension](../literature/The26b/Yin_U001.md#finite-extension-valuation) | Domination and restriction in the finite normal extension. |
| [Finding](#finding) | [Noetherian algebras](../../literature/pdf/The26b--algebra-20261002.pdf#page=64) | Tag 00FO for the fixed dimension parameter algebra. |
| [Finding](#finding) | [Primitive element](../../literature/pdf/Hun74.pdf#page=313) | V.6.15(i) for the real parameter field. |
| [Finding](#finding) | [Polynomial factorization](../../literature/pdf/Hun74.pdf#page=188) | III.6.11–14 for primitive relations and unique factorization. |
| [Finding](#finding) | [Unit theorem](../literature/CVZ21/Yin_U001.md#cvz21-u001) | Preprint attribution and limitation of the boundary calculation. |
| [Finding](#finding) | [C807](../../claims/Yin_C_A0807_v1.md#decision-reviewed-character-arc) | Matrix arcs, finite-index groups, incidence transfer and projection argument (5)–(7) with a fixed line. |
| [Finding](#finding) | [C699](../../claims/Yin_C_A0699_v1.md#decision-reviewed-three-copies) | First inclusion of (3) from the countable-copy matrix trace gap one. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Relative inversion, countable-copy test (2) and graph transfer (5). |
| [Finding](#finding) | [C705](../../claims/Yin_C_A0705_v1.md#decision-reviewed-short-words) | Equation (4) with the whole subgroup in both indicated classes. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | From existential witnesses for the same affiliated input to regular-closure membership. |
| [Finding](#finding) | [C174](../../claims/Yin_C_A0174_v1.md#decision-angular-contractivity) | Division-closure membership gives a lift satisfying the strict angular probability test. |
