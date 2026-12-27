---
author: Yin
---

# Descent of a kernel projection from generic central characters

A formal lift in a twisted group algebra can use arbitrary complex numbers depending on the central character.
If it is the full kernel projection and is linear in the indicated abelian fractions, the numerical coefficients can be descended to the field of rational functions in the character.
No prior algebraic dependence on the character, measurable choice of lifts or common bound on their supports is required.

I obtained the argument for Yin on 27 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions).
[Passman, Theorem 5(i)](../audits/literature/Pas01/Yin_U001.md#pas01-u001) gives rationality on the algebraic twisted fibers, so a change of scalar field by an automorphism preserves the dimension of a lifted projective class.
[The central specialization of C2048](Yin_C_A2048_v1.md#the-trace-of-the-lifted-class) gives integrality after descent.

## Statement

Let \(G\) be countable and torsion-free with a finitely generated central subgroup \(Z\) and quotient \(Q=G/Z\).
Use the hypotheses and choices of [C2049 (1)](Yin_C_A2049_v1.md#statement).
Thus \(J_i\) form a finite list of finitely generated virtually abelian groups in \(G\) containing \(Z\), with
\[
           [J_i\cap gJ_jg^{-1}:Z]<\infty
                    \quad\text{unless both }i=j\text{ and }g\in J_i. \tag{1}
\]
Choose \(H_i=Z\times Y_i\) normal of finite index in \(J_i\) as in [C2049](Yin_C_A2049_v1.md#choosing-the-lattices-inside-the-larger-groups), with the free abelian \(Y_i\) preserved by \(J_i\).
Allow an empty list.
Let \(A\in M_{l,n}(\mathbb CG)\).
Use the trace at the identity summed over the matrix diagonal throughout.

Fix a basis of \(Z\) and identify its unitary dual with the torus of dimension \(r=\operatorname{rank}Z\).
At \(w\) on this torus use the algebra \(T_w\) obtained by imposing \(z=w(z)\) for \(z\in Z\) in \(\mathbb CG\).
Choose representatives \(v_q\) over \(q\in Q\) with \(v_1=e\).
The basis \(u_q\) of their images has multiplication and left regular action
\[
          u_a u_b=w(c(a,b))u_{ab},\qquad
          u_a\delta_b=w(c(a,b))\delta_{ab},\qquad
                     c(a,b)=v_a v_b v_{ab}^{-1}\in Z .
\]
This follows by the coset basis over \(\mathbb CZ\).
The basis consists of unitaries.
Write \(U_w\) for the affiliated algebra of the resulting finite von Neumann algebra on \(\ell^2(Q)\).
Indeed the coefficient at the identity is tracial by the cocycle identity, and the commuting unitary right translations of the same algebra make the identity vector separating.
Use \(A_w\) for the image of \(A\).

Let \(S_w\) be the formal universal localization of \(T_w\) inverting every nonzero element of each \(\mathbb CY_i\), embedded using the lifts \(Y_i\subseteq G\).
These subgroup rings are untwisted since the lifts form groups disjoint from \(Z\).
Their actions are sums of copies of their regular actions, by taking the translates of a basis vector on each orbit as the basis there.
Thus Fourier transformation makes every one of these denominators an affiliated unit.
There is an evaluation \(S_w\to U_w\) respecting involutions.
Put
\[
            V_w=T_w+\sum_i (\operatorname{Frac}\mathbb CY_i)T_w
                         \quad\text{inside }S_w .                   \tag{2}
\]
This is a linear space, with no assertion that it is a subring.

A character is generic here if its coordinates are algebraically independent over a fixed countable algebraically closed, conjugation-stable subfield \(k\subset\mathbb C\) containing all coefficients of \(A\).
For \(r=0\) the only character is generic.
Suppose that on a set of full Haar measure among the characters there is a matrix
\[
     P_w=P_w^*=P_w^2\ \text{over } S_w,\qquad
     (P_w)_{ab}\in V_w,\qquad
     P_w\ \text{evaluates to }\pi_{\ker A_w}.                         \tag{3}
\]
Then \(\dim_G\ker A\) is an integer and the actual kernel projection has entries in
\[
                 K\mathbb CG+\sum_i K_i\mathbb CG,\qquad
               K=\operatorname{Frac}\mathbb CZ,\quad
               K_i=\operatorname{Frac}\mathbb CH_i .
\]
It is the evaluation of a selfadjoint idempotent of this same linear form over the universal localization of \(\mathbb CG\) at the nonzero elements of \(\mathbb CZ\) and of the \(\mathbb CH_i\).
One can use coefficients in \(k\) in all the fractions and group polynomials.
Moreover, the nullity at every generic character satisfying (3) equals that integer.

There is also a result at **one** generic character \(w\) satisfying (3).
The same construction produces a projection in the original group with image contained in \(\ker A\) and integer trace equal to the full nullity at \(w\).
At every other generic character the nullity is at least this large.
We do not infer equality at characters where the lift is unknown.

## Argument

### Projective classes on the twisted fibers

Allow any coefficient subfield \(L\subseteq\mathbb C\) containing the values of \(w\).
Write \(T_{w,L}\) and \(S_{w,L}\) for the corresponding rings with \(L\) in place of the complex coefficients, inverting all the nonzero elements over \(L\) on each \(Y_i\).
No involution is needed for this part.
One has
\[
                     K_0(T_{w,L})\longrightarrow K_0(S_{w,L})
                               \quad\text{surjective}.              \tag{4}
\]
Here is the verification of the adaptation of [C2049 (5)–(6)](Yin_C_A2049_v1.md#projective-descent).
The image \(D_i\) of the subgroup algebra on \(J_i\) is free of finite rank on both sides over \(R_i=L Y_i\), with bases given by cosets of \(H_i\).
The elements of \(J_i\) still act by conjugation on \(Y_i\) with finite image.
Thus every nonzero Laurent denominator divides a nonzero central orbit product in \(D_i\).
As in C2049 the ring \(D_i\) is left Noetherian and has finite left global dimension by finite freeness and the averaged section of multiplication.
Indeed the section for a left module \(M\) sends \(m\) to the average of \(g\otimes g^{-1}m\) over \(gH_i\in J_i/H_i\), using the images of the actual group elements.
Central scalar factors from changing lifts cancel in the tensor, so the averaging and all balancing equations are unchanged.

For each finite stage combine the orbit products per active index into a nonzero \(p_i\).
As in the cited proof, induce the categories of perfect complexes over \(D_i\) with cohomology annihilated by powers of \(p_i\).
The central power cones, finite resolution bound and truncations give the bounded source and generation by the induced cones in the target thick subcategory.
The matching identity double coset in induction adjunction gives the ordinary maps over \(D_i\).
For an extra double coset, on restriction to \(R_i\) the orbits of \(Y_i\) on the cosets of \(J_j/Z\) are free.
Indeed \(H_i\cap gJ_jg^{-1}=Z\) by (1) and torsion-freeness of \(H_i/Z\), at every representative in the double coset.
The summand for such an orbit in the induction of a \(D_j\)-module \(N\) is \(R_i\otimes_L N\) by the map \(a\otimes n\mapsto ag\otimes n\).
The vectors from the distinct cosets give the inverse coordinate decomposition even with the scalar factors in the twisted multiplication.
Thus this is free over \(R_i\), and \(p_i\) acts injectively.
All maps from \(p_i\)-power torsion into these summands vanish.
This proves full faithfulness on the source heart, since the mapping spaces on modules are discrete.
The same [Burklund and Levy theorem](../literature/pdf/BL23--arxiv-v1.pdf#page=2) with the [generation convention](../literature/pdf/BL23--arxiv-v1.pdf#page=8) applies to these essentially small idempotent complete stable categories.
All shifts of the generating cones lie in the image.
The first negative group of the target vanishes.
Apply [C424 (2)](Yin_C_A0424_v1.md#a-localization-observation) at that stage and pass to the filtered colimit as in C2049.
This proves (4).

For an idempotent over \(S_w\), its evaluated dimension is the trace of the supporting projection of its image in the affiliated algebra.
This is additive on projective classes by polar decomposition as in [C2041](Yin_C_A2041_v1.md#the-integer-trace), using the adjoint identification for the left module convention.
By (4) the class is a difference of classes of idempotents over \(T_w\).
The evaluations of the latter idempotents are bounded, hence have the same summed trace as their range projections by cyclicity.
Their traces are rational by [Passman, Theorem 5(i) and the matrix reduction](../audits/literature/Pas01/Yin_U001.md#matrix-convention-over-the-complex-numbers).
In detail the shift and diagonal clock matrices of size \(d\) give a twisted group basis over \((\mathbb Z/d)^2\) by their commutation and trace orthogonality.
Tensoring with the twisted group basis of \(Q\) gives the scalar trace equal to the summed matrix trace divided by \(d\).
The result thus applies without requiring a rational cocycle or a torsion-free \(Q\).

Suppose \(\sigma\) is a field automorphism of \(\mathbb C\) fixing \(k\) and carrying the coordinates of \(w\) to those of another unitary character \(w'\).
It transports \(T_w,S_w\) isomorphically to \(T_{w'},S_{w'}\), without necessarily preserving the involution.
On coefficients of group elements this uses only integral powers of the central coordinates.
On the classes from \(T_w\) the summed identity trace is fixed because it is rational.
Therefore
\[
      \dim_{U_{w'}}\sigma(E)=\dim_{U_w} E
                          \quad\text{for every idempotent over } S_w . \tag{5}
\]
No automorphism of a von Neumann algebra is asserted.

### Linear expressions and conjugation

Evaluation on \(V_w\) is injective.
Moreover, after collecting the terms of a zero expression by right coset of each \(Y_i\) in \(Q\), every individual rational coefficient is a Laurent polynomial.
Here and below we identify \(Y_i\) with its image in \(Q\).
In fact the indicated subgroups have pairwise trivial intersection.
Apply the proof of [C581 (7)–(11)](Yin_C_A0581_v1.md#traces-of-intersections-of-large-spectral-subspaces) after taking adjoints, with intersection bound one.
We explain why this applies in the twisted algebra.
Within one family the column polar decomposition over the subgroup has the same trace and norm bounds.
The left translates of its entries on distinct cosets have disjoint Fourier supports, since each basis translation introduces only phases of modulus one.
For spectral projections \(P_i,P_j\) on different subgroups one has
\(\tau(P_i P_j)=\tau(P_i)\tau(P_j)\) by orthogonality away from the identity.
These are precisely (7) and (8) there.
The estimates through (11) then use only the finite trace and polar decomposition.
Explicitly, if the sum of the families is the bounded group polynomial \(B\), the sum \(T(t)\) of the tails of the column absolute values satisfies
\[
           T(a t)\le C T(t)^2 \quad(t>\|B\|)
\]
for fixed \(a>1,C<\infty\).
Since \(T(t)\to0\), iteration from \(C T(t)<1\) gives square integrability of each entry.
The equality can now be read on Fourier coefficients.
Only finitely many labels of a given coset can lie in another family's cosets or in the support of \(B\).
Thus the collected coefficients are Laurent polynomials by faithfulness on the individual fields.
The remaining group polynomial equality holds in \(T_w\), giving the claimed injectivity.

For a character satisfying (3) we therefore have \(P_w A_w^*=0\) in \(S_w\) by right multiplication in (2), and \(A_w P_w=0\) by adjunction.
Under \(\sigma\) as in (5), both equations persist because \(k\) contains the original coefficients and their conjugates and the central inverse coordinates are transported to the inverse coordinates.
The evaluated idempotent \(\sigma(P_w)\) has image in \(\ker A_{w'}\) and kills its orthogonal complement, in affiliated module notation.
Indeed \(A_{w'}^*\) has image module that complement by polar decomposition.
This proves the nullity inequality by (5).
For two generic characters one can choose such a \(\sigma\) in both directions.
Extend the two lists of independent coordinates to transcendence bases over \(k\), match their complements and extend the induced isomorphism to algebraic closures.
The complements have the same cardinality since \(k\) is countable and the lists are finite.
The extension to algebraic closures follows by extending partial embeddings one algebraic element at a time by a root of its minimal polynomial and taking a maximal extension.
An algebraically closed image over which the target is algebraic is the whole target.

In particular for \(w'=w\) the image of the conjugate idempotent has exactly the dimension of \(\ker A_w\), hence is the entire kernel module by faithfulness of the trace.
It acts as the identity there by idempotence.
Together with the equation killing the complement, this identifies the evaluation with the original projection.
By injectivity on (2), for \(L=k(w_1,\ldots,w_r)\) we have
\[
                     \sigma(P_w)=P_w\quad
                    (\sigma\in\operatorname{Aut}(\mathbb C/L))       \tag{6}
\]
in the formal ring itself.
The fixed field is \(L\).
Indeed an algebraic element outside \(L\) can be sent to a different root in characteristic zero and a transcendental one to a translate by one, extending by bases and algebraic closure as above.

Take one entry of \(P_w\).
Use one fixed representative in \(G\) per occupied right coset at each index, and a finite polynomial remainder.
These representatives are fixed under the automorphisms in (6).
For each rational coefficient \(f\) in a coset term, (6) and the linear assertion above imply that \(\sigma(f)-f\) is Laurent polynomial.
We use a normalization modulo Laurent polynomials that is independent of the automorphism.

Write \(f=a/b\) in reduced Laurent form, normalizing the least monomial of \(b\) to the identity with coefficient one.
If \(f\) is a polynomial place it in the remainder.
Otherwise adding a Laurent polynomial does not change the normalized denominator, by unique factorization, so (6) forces \(b\) to be over \(L\).
Order the countable set of monomials by any enumeration and select successively a basis for \(L[Y_i]/(b)\) by retaining a monomial when its class is independent of its predecessors.
The same basis works over \(\mathbb C\) by scalar extension.
Write \(a\) modulo \(b\) in this basis.
Its coordinates are fixed by (6) since \(\sigma(a)-a\in(b)\), hence are in \(L\).
This replaces \(f\) by an \(L\)-fraction up to a polynomial.
Collect all the polynomial terms.
The remaining finite polynomial is fixed by (6), so its coefficients also belong to \(L\).
We obtain a matrix over \(S_{w,L}\) of the indicated linear form mapping to \(P_w\).

### Descending finite identities

The natural homomorphism
\[
                            S_{w,L}\longrightarrow S_w              \tag{7}
\]
is injective.
To see this use a presentation of universal localization adjoining two-sided inverses of all the indicated nonzero Laurent polynomials.
Any equality over \(S_w\) between two expressions over \(S_{w,L}\) uses a finite sum of multiples of the defining relations.
It thus uses only finitely many complex coefficients in addition to \(L\).
This assertion can be seen by presenting the base twisted group algebra on symbols \(u_q\) with the multiplication table and the identity relation, and using free noncommutative polynomials for the entire presentation.
Scalars commute with the adjoined inverses by uniqueness of the inverse.
For each extra inverted polynomial include in the coefficient ring the inverse of one of its nonzero coefficients.
Pass from the resulting finitely generated \(L\)-subalgebra of \(\mathbb C\) to a residue field \(L'\) finite over \(L\) by [the weak Nullstellensatz](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras).
All these extra denominators remain nonzero.
They are invertible in \(L'\otimes_L S_{w,L}\).
Indeed a nonzero Laurent polynomial \(b\in L'[Y_i]\) acts by multiplication on the finite free \(L[Y_i]\)-module \(L'[Y_i]\).
Its determinant is nonzero by injectivity and passage to the fraction field, and the adjugate applied to the identity supplies a multiple of \(b\) equal to that determinant.
This inverts \(b\) inside the image of the corresponding commutative localization.
Consequently the finite proof of equality specializes to \(L'\otimes_L S_{w,L}\).
The map from \(S_{w,L}\) into that scalar extension is injective by vector space bases.
This proves (7).
In particular the descended expression satisfies the idempotent and adjoint identities and both annihilating equations already over \(S_{w,L}\).
Here \(L\) is conjugation-stable by unitarity of \(w\).

### From a generic point to the original group

Let \(w\) be generic and satisfy (3).
The map \(k[Z]\to L\) given by \(w\) identifies its fraction field with \(L\), respecting adjoints.
Under this identification \(T_{w,L}\) is the central localization of \(kG\) over that fraction field, by the basis \(v_q\) and its multiplication table.
The Laurent fields on the \(Y_i\) become the fraction fields on \(H_i\) with coefficients in \(k\).
Indeed each polynomial with rational central coefficients admits one common central denominator.
Map the descended idempotent to the corresponding formal ring over \(\mathbb CG\) and call its evaluation \(P\).
The inclusion over the central field and this map are used only in the forward direction.
We have \(AP=0\) and \(P=P^*=P^2\).

We verify that the trace of \(P\) equals the nullity at \(w\).
Use (4) over \(L\) on the descended class.
For every idempotent over \(T_{w,L}\) the summed identity coefficient over \(L\) equals its dimension after evaluation at \(w\), and is rational by Passman's result.
Under the field identification this value is the same rational constant in \(\operatorname{Frac}k[Z]\).
Its dimension in the original group is precisely that constant, by [the central cuts of C2047](Yin_C_A2047_v1.md#the-central-trace-for-unbounded-idempotents).
Explicitly, cut by the central projections on which a clearing denominator has modulus at least \(1/j\).
The resulting bounded idempotents have traces equal to the constant times the trace of the cut since all other quotient labels are off the identity.
Their range projections are the cuts of the original range projection, and these increase to it.
Thus dimensions agree on these classes and hence on the descended class by additivity.

The [specialization of the formal projection in C2049](Yin_C_A2049_v1.md#specializing-the-formal-projection) proves that the trace of \(P\) is integral.
That step uses only the linear form of the entries and the formal selfadjoint idempotent identities, after the choice of lattices made here.
In particular its proof of the absence of central torsion in the smaller localization and its reduction of the linear combination by [C581](Yin_C_A0581_v1.md#affiliated-sums) use neither a solving row nor a support assumption on \(A^\dagger\).
For \(Z\) trivial one uses directly the descent in C2049 (6) and ordinary group-ring idempotent traces there.
This proves the assertion at one point.

The generic set has full Haar measure by countability of \(k\) and the Haar-null zero sets of nonzero Laurent polynomials.
When (3) holds almost everywhere, (5) and the two comparisons of nullities give one common integer almost everywhere.
The nullity of \(A\) is its Haar average.
Indeed the trace of a polynomial in \(A^*A\) is the average of the corresponding trace at \(A_w^*A_w\) by integrating the finite central terms.
For \(M>\|A\|_{\ell^1}^2\), use the polynomials \((1-x/M)^j\).
Their traces are bounded by \(n\) and converge to the nullities in question by spectral calculus, so bounded convergence gives the assertion.
No bound on the central cocycle is needed.
The subprojection \(P\le\pi_{\ker A}\) already has this whole trace, so equals the kernel projection.
This does not give (3) from membership of the evaluated projection alone in a division closure.

## Current assessment

[Selected decision](#decision-reviewed-character-descent)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T08:24 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Characterwise hypothesis (3), descent over the coefficient field, integer equality almost everywhere and the one-character lower bound. |
| argument | [Argument](#argument) | Projective descent in the twisted rings, trace invariance, the linear evaluation and field descent in (5)–(7), the trace comparison and averaging. |
| dependency | [C2049](Yin_C_A2049_v1.md#decision-reviewed-virtually-abelian-entries) | Normal lattices, induction over larger groups, and the proof of specialization for any formal selfadjoint idempotent of the indicated linear form. |
| dependency | [C2048](Yin_C_A2048_v1.md#decision-reviewed-central-specialization) | Trace computation after specializing at the central character, as used for projective classes by C2049. |
| dependency | [C424](Yin_C_A0424_v1.md#decision-reviewed-formal-vertex-localization) | Cokernel injection (2) at finite stages. |
| dependency | [C2041](Yin_C_A2041_v1.md#decision-reviewed-abelian-denominators) | Dimension by the supporting projection and the convention for left modules. |
| dependency | [C581](Yin_C_A0581_v1.md#decision-reviewed-coset-sums) | Estimates (7)–(11) for subgroup sums, with the phase and subgroup checks for a twisted representation here. |
| dependency | [C2047](Yin_C_A2047_v1.md#decision-reviewed-central-field) | Central cutoffs at a common denominator for the image of a projective class. |
| dependency | [Pas01 U001](../audits/literature/Pas01/Yin_U001.md#pas01-u001) | Theorem 5(i) in characteristic zero and its matrix application for the summed identity trace of an algebraic twisted idempotent. |
| dependency | [BL23 Theorem 1.3](../literature/pdf/BL23--arxiv-v1.pdf#page=2) | Vanishing of the first negative group for the induced categories under the checked conditions. |
| dependency | [The26b U002](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Finite degree of the residue field in (7). |
| support | [BL23 p. 8](../literature/pdf/BL23--arxiv-v1.pdf#page=8) | Generation by finite colimits and retracts. |

### Decision reviewed-character-descent

| Field | Value |
| --- | --- |
| date | 2026-12-27T08:29 |
| status | proved |
| reason | I accept the proof after independent review. Rational trace on the twisted algebra preserves the evaluated dimension under scalar transport. The two annihilation equations then force descent of the full kernel lift. A single generic lift gives a subprojection, and the full-measure hypothesis gives equality with the original kernel. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Characterwise hypothesis (3), descent over the coefficient field, integer equality almost everywhere and the one-character lower bound. |
| argument | [Argument](#argument) | Projective descent in the twisted rings, trace invariance, the linear evaluation and field descent in (5)–(7), the trace comparison and averaging. |
| dependency | [C2049](Yin_C_A2049_v1.md#decision-reviewed-virtually-abelian-entries) | Normal lattices, induction over larger groups, and the proof of specialization for any formal selfadjoint idempotent of the indicated linear form. |
| dependency | [C2048](Yin_C_A2048_v1.md#decision-reviewed-central-specialization) | Trace computation after specializing at the central character, as used for projective classes by C2049. |
| dependency | [C424](Yin_C_A0424_v1.md#decision-reviewed-formal-vertex-localization) | Cokernel injection (2) at finite stages. |
| dependency | [C2041](Yin_C_A2041_v1.md#decision-reviewed-abelian-denominators) | Dimension by the supporting projection and the convention for left modules. |
| dependency | [C581](Yin_C_A0581_v1.md#decision-reviewed-coset-sums) | Estimates (7)–(11) for subgroup sums, with the phase and subgroup checks for a twisted representation here. |
| dependency | [C2047](Yin_C_A2047_v1.md#decision-reviewed-central-field) | Central cutoffs at a common denominator for the image of a projective class. |
| dependency | [Pas01 U001](../audits/literature/Pas01/Yin_U001.md#pas01-u001) | Theorem 5(i) in characteristic zero and its matrix application for the summed identity trace of an algebraic twisted idempotent. |
| dependency | [BL23 Theorem 1.3](../literature/pdf/BL23--arxiv-v1.pdf#page=2) | Vanishing of the first negative group for the induced categories under the checked conditions. |
| dependency | [The26b U002](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Finite degree of the residue field in (7). |
| support | [BL23 p. 8](../literature/pdf/BL23--arxiv-v1.pdf#page=8) | Generation by finite colimits and retracts. |
| review | [R2017](../audits/reviews/Yin_R_A2017_v1.md#finding) | Independent verification of formal descent, twisted linear evaluation, field transport and both quantifiers, with Passman's scalar statement and its matrix application checked. |
