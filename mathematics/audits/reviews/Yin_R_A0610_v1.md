---
author: Yin
---

# Independent review of the separation of unitary tests by alternating groups

## Finding

At 2026-12-15T17:28 UTC I found the full [statement of C659 v1](../../claims/Yin_C_A0659_v1.md#statement) established by its [argument](../../claims/Yin_C_A0659_v1.md#argument) at Git blob `c129299fe1f378a96c48186e06647c7ee57a0736`.
I reviewed for Yin in an isolated agent context and took no part in development or repair.
I received the fixed candidate and the assignment to check it against [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract), without development dialogue, author defenses or a proposed verdict.
I read the mathematics and necessary sources and reported my initial findings before consulting the earlier independent findings on the inputs.
This review covers the separation, both dyadic examples, the free product criterion in both metrics and the determinant equivalences.
The construction supplies no negative integral determinant and this finding does not assess Task completion.

### A word killed by all sofic images

If every nonidentity element can be detected separately, a finite product of the detecting maps preserves every nonidentity in any one finite word test.
In the product permutation action a relation fails on at most the sum of the failure fractions, while a nonrelation fixes at most the fixed fraction of a detecting coordinate.
This proves the required implication to soficity as in [C451](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) and [R393](Yin_R_A0393_v1.md#determinants-and-center).
For a prescribed \(w\) the directed set of finite subsets and accuracies has tails with the finite intersection property, the only feature needed from [C619](../../claims/Yin_C_A0619_v1.md#passing-from-finite-subgroups-to-the-whole-group) and [R569](Yin_R_A0569_v1.md#finding).
For each multiplication \(gh\), the tail containing \(g,h,gh,w\) makes extension by the identity harmless.
The lower bound \(1/2\) on the moved fraction keeps \(w\) nontrivial.

Once the group is finitely generated the relator set is countable.
Failure of the finite assertion would give the stated permutations by [Balci and Skandalis, Proposition 3.4 and Remark 3.6](../../literature/pdf/BS15.pdf#page=7), extending each finite marking by trivial generators and restricting the permutation actions back to it.
Each relation then vanishes along the ultrafilter and \(W\) has limiting moved fraction one, so the map descends to the whole group.
In a finite word test in a permutation ultraproduct a single Cartesian power makes every positive limiting moved fraction arbitrarily close to one, since fixed fractions are raised to that power.
The power is chosen before the coordinate, so relations still have arbitrarily small errors.
This proves soficity of the target for either index set and gives the required contradictions.

### The two kinds of tests

The finite relations force \(W\) to die in every sofic image of \(\Delta\).
The images of \(a_W,b_W\) are then inverse with orders dividing two and three, so both die.
Simplicity kills both tables and the common \(x\), then every table.
Each table image is perfect, so their generated group and all its quotients are perfect.

I checked the embeddings and spectral matching of [C647](../../claims/Yin_C_A0647_v1.md#argument) against [R598](Yin_R_A0598_v1.md#finding).
The amalgams identify the same \(C_2\times\langle v\rangle\) on both sides, even with repeated attachments.
In \(C_2*C_3\) every positive power of \(ab\) is reduced and nonempty.
For finite order \(d\ge2\) the unipotent matrix in C647 first becomes scalar at positive exponent \(d\).
Normal form embeds the vertices and kills the subgroup expectation of alternating products of centered group polynomials.
Centering \(L^2\) approximants one factor at a time extends this vanishing to bounded centered factors.
The vertex algebras have separable preduals and matching regular traces, and the finite or finitely generated abelian edge groups give hyperfinite algebras.
Thus [Brown, Dykema and Jung, Corollary 4.5](../../literature/pdf/BDJ08--arxiv.pdf#page=20) preserves the tracial ultrapower embedding at every step.
The resulting maps are \(P\hookrightarrow B\) and \(\Delta\twoheadrightarrow B\) because the products in the tables generate the original marking and satisfy \(R_0\).
This construction uses no determinant hypothesis.

For the unrestricted tests a common multiple of the model dimensions, the finite group orders and \(|A_7|\) suffices before tensoring with the regular \(C_2\).
At each fixed nonzero exponent the limiting power traces equal the divisibility indicator for finite order and zero for infinite order.
The latter follows by taking finite orders tending to infinity.
The power traces determine the common weak spectral limit by Laurent polynomial approximation on the circle.
For a finite partition into arcs of diameter at most \(\eta\) with endpoints of zero limiting mass, the unmatched fraction \(\alpha\) tends to zero and the squared matching cost is at most \(\eta^2+4\alpha\).
Independent conjugations work for the finitely many products simultaneously.
In final dimension \(N\) the restrictions on the two pairs have regular multiplicities \(N/4,N/6\), exactly those from \(N/|A_7|\) regular copies of \(A_7\).
The prescribed matrix for \(x\) is the same in each extension.
Substituting the marked products costs at most the word length times the largest substitution error.

I checked [C658 (1)](../../claims/Yin_C_A0658_v1.md#a-homomorphism-to-a-sofic-group) against [R609](Yin_R_A0609_v1.md#finding), reusing its independent verification of the uniform finite group estimates.
The permutation action kills global scalars, and representatives in its metric kernel approach block scalars in normalized Hilbert–Schmidt distance.
Two such representatives have commutator distance at most twice the sum of the approximation errors since the block scalars commute.
This gives an abelian kernel also for the projective distance.
For both \(B\) and \(\Delta\), composition into the sofic target is trivial, so perfectness makes the original map trivial.
Joint finiteness of the generated coordinate groups would therefore preclude vanishing errors, since \(x\) has trace zero and squared distance two from the identity.
Identical regular actions show that the restricted test family is nonempty.

### The dyadic kernels and the finite presentation

For [C467](../../claims/Yin_C_A0467_v1.md#statement) I checked the central quotient and character models against [R408](Yin_R_A0408_v1.md#finding), reusing its verification of the Kazhdan subgroup and the nonsoficity criterion.
The two reductions separate the quotient by the whole dyadic line, while the selected characters on the cover have limiting normalized trace equal to the indicator of the integral line.
The latter kills section defects in the metric limit and separates every nonidentity even projectively.
For \(K\), the definitions in Burton and Juschenko and in Thom agree on the independent middle blocks and the integral corner.
Given a nonzero entry difference outside the corner, reduction modulo an odd prime avoiding its numerator preserves that difference, and the full corner is central after reduction.
Thus the quotient by the dyadic line is residually finite here too.

In each case detecting \(j\) forces injectivity on the dyadic line since every nonzero subgroup contains \(j\).
Together with the quotient this would embed the group in a sofic product, contradicting nonsoficity.
The map doubling the line on the cover is invertible there, so its descended \(n\)-th power has precisely the kernel \(2^{-n}\mathbb Z/\mathbb Z\).
For the Laurent example this is the substitution in [C470](../../claims/Yin_C_A0470_v1.md#the-endomorphism-and-the-trace-identity) checked in [R412](Yin_R_A0412_v1.md#finding).
For \(K\) the diagonal conjugation is the specialization of [de Cornulier, Lemma 2.3 and the application before Proposition 2.7, pp. 3–4](../../literature/pdf/Cor07--corrected-2010.pdf#page=3).
Every map to a sofic target factors through the descended surjection because it kills \(j\), and the factor map has the same domain and target as the original.
Iteration kills the union of these kernels, and the residually finite quotient proves the reverse inclusion.

I checked the [weight calculation](../literature/Cor07/Yin_U001.md#checking-the-needed-weight-directly) against the corrected manuscript and the February 2010 erratum.
The block upper unitriangular matrices form the unipotent radical of a connected split group with semisimple Levi factor \(\operatorname{SL}_3\times\operatorname{SL}_3\).
Commutators give exactly the three nonadjacent blocks.
The adjacent weights are \(-u_i,u_i-v_j,v_j\), where each coordinate triple sums to zero.
The mixed weight has two nonzero components and no single coordinate is proportional to a root in its rank two factor.
In degree two the lone weight-zero matrix unit cannot wedge with itself and only opposite coordinate weights pair.
The six resulting paths have boundary \(-E_{18}\).
The three-step paths have boundaries \(X_i-Y_j\) in the notation of the source unit, spanning the five-dimensional kernel by connectedness of the complete bipartite graph.
The differentials preserve weights, so zero is absent in second homology.
I also verified \(d_3(E_{12}\wedge E_{13}\wedge E_{35})=E_{12}\wedge E_{15}\), outside the claimed span in Proposition 3.5.
That equality of spaces is unnecessary for either corrected criterion.
The sufficient condition and arithmetic reduction therefore give finite presentability, and the central integral subgroup is normally generated by \(z(1)\).

Clearing denominators in a column permits integer row reduction, and the original column generates the unit ideal by the determinant condition.
The displayed two-row identity gives the signed interchanges and determinant-one unit scalings.
Every noncorner transvection has a middle index and an unused index in that block for the two minus signs.
The resulting diagonal involution inverts it and both factors retain nontrivial diagonal signs modulo the corner.
The corner commutator supplies the remaining transvections.
Finite generation allows a finite subcollection together with \(j\).
The substitution of finite generating sets is the argument of [B. H. Neumann in Robinson, 2.2.3, p. 53](../../literature/pdf/Rob96.pdf#page=70).
With one pair for each marked involution, including \(j\), the square relations imply \(aba=b^{-1}\) and give the six-element middle group.
The commuting relations with \(x\) give the maps from \(K\times C_2\) and \(C_2\times\mathfrak S_3\) into the table presentation.
They agree with all table maps on the edge groups, giving the inverse on generators to the surjection onto \(B\).
The full finite presentation of \(K\) is essential for this identification.

### Free products and determinant tests

Every finite test in an arbitrary free product uses only finitely many letters in each factor.
By normal form the subgroups generated by these letters give their free product inside the ambient group.
The theorem of Elek and Szabó with trivial amalgam applies to those countable sofic factors.
Permutation approximations indexed by finite tests and increasing accuracy then embed the full free product, since every nonidentity has limiting moved fraction one.
Permutation matrices have nonnegative normalized trace, so taking the infimum over scalar phases leaves squared distance equal to twice the Hamming distance.
Conversely \(wtwt^{-1}w^{-1}tw^{-1}t^{-1}\) is reduced whenever \(w,t\) are nonidentity elements in the indicated distinct factors.
For \(w\in S(P)\) this is a nonidentity commutator inside \(S(P*T)\), contradicting injectivity by C658.
The second factor must be nontrivial for this argument.
In the order-two amalgam the embedded \(A_7\) is killed by every sofic image because it contains \(j\).
Both examples use countable hyperlinear factors and finite edge groups, so the same tracial amalgamation applies.

I checked [C466 (2)–(3)](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) and [C559](../../claims/Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) against [R410](Yin_R_A0410_v1.md#finding) and [R504](Yin_R_A0504_v1.md#finding).
Replacing sofic labels by permutations on \(m\) points leaves the operator norm bounded by the original coefficient sum and gives an integral matrix over the other factor.
Dividing the polynomial trace by \(m\) alone retains the sum on the original matrix diagonal.
For each fixed polynomial the permutation traces converge to the required identity bits, proving the product inequality.
The single map detecting the finite set inside \(S(P)\) and the product of the detecting maps outside it preserve all bits for that polynomial, with the trivial group available for an empty family.
The original spectral bound persists after merging coefficients.
The polynomials decrease to the logarithm with value zero at zero, so monotone convergence on their differences from the first gives twice the desired logarithm, including singular matrices.
The detecting map may vary with the test.
The identity proves necessity, and for either dyadic group one map preserving \(j\) detects the entire common kernel.
Every nontrivial image of the corresponding \(B\) preserves \(j\), and restriction to the embedded base is legitimate even when the partial presentation alone would not give such a restriction.

### Source scope

I recovered the candidate hashes in R598 and R609 by removing the later decisions and restoring the initial selectors in memory.
The indicated arguments of C467, C470, C466, C559 and C619 agree with the passages at the respective reviewed blobs.
For C451 I checked the finite product argument directly against the dated finding.
I used those findings only at the interfaces described above.

I accept the external statements below at their checked hypotheses.
For Burton and Juschenko I also checked the specialization on p. 3 and the transport of orders and valuation contradiction on pp. 5–6, taking the expander and component group inputs as given.
The correction to the weight argument is local to the specified blocks.
I accept de Cornulier's sufficient criterion and arithmetic reduction without a new audit of the underlying results of Abels or Kneser.
The doubling and generator substitutions have the additional attributions given above and are verified directly.
I found no unresolved source identification at these uses.
I did not re-audit all external proofs, check formalizations or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0659_v1.md#statement) | All three separation assertions, both metrics, both dyadic examples, free products, amalgamation and the determinant criteria. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0659_v1.md#argument) | Whole proof, quantifiers, dependencies, source attributions and limits at the inspected blob. |
| [Finding](#finding) | [A0007 v4](../../tasks/Yin_T_A0007_v4.md#upgraded-question) | Hyperlinearity and determinant conventions and comparison with the unrestricted question. |
| [Finding](#finding) | [C658](../../claims/Yin_C_A0658_v1.md#a-homomorphism-to-a-sofic-group) | Abelian kernel for both distances and soficity of the target for arbitrary index sets. |
| [Finding](#finding) | [C647](../../claims/Yin_C_A0647_v1.md#argument) | Amalgamated products, simultaneous attachments, exact regular models and scope of the negative certificates. |
| [Finding](#finding) | [C467](../../claims/Yin_C_A0467_v1.md#statement) | Hyperlinear nonsofic example, central line, residually finite quotient and finite monomial models. |
| [Finding](#finding) | [C470](../../claims/Yin_C_A0470_v1.md#the-endomorphism-and-the-trace-identity) | Surjective endomorphism and all kernels of powers on the Laurent example. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Finite products of sofic groups. |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Finite rational upper tests, including the zero endpoint. |
| [Finding](#finding) | [C559](../../claims/Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Product of a group satisfying the bound with a sofic group. |
| [Finding](#finding) | [C619](../../claims/Yin_C_A0619_v1.md#passing-from-finite-subgroups-to-the-whole-group) | Ultrafilter extending a family of tails. |
| [Finding](#finding) | [BS15](../literature/BS15/Yin_U001.md#bs15-u001) | ArXiv v1, Proposition 3.4 and Remark 3.6, pp. 7–8, finite permutation word tests. |
| [Finding](#finding) | [BJ26](../../literature/pdf/BJ26.pdf#page=2) | ArXiv v1, Theorems A and B, pp. 2–6, the two nonsoficity applications. |
| [Finding](#finding) | [Thom](../../literature/pdf/Tho10.pdf#page=9) | Published pp. 203–205, group definition and Proposition 3.3 at the prime two. |
| [Finding](#finding) | [de Cornulier, erratum](../../literature/pdf/Cor10--author.pdf#page=1) | February 2010, pp. 1–2, corrected Theorem 3.1 and the sufficient weight conditions. |
| [Finding](#finding) | [de Cornulier, corrected manuscript](../../literature/pdf/Cor07--corrected-2010.pdf#page=4) | May 2010, pp. 3–8, Lemma 2.3, Definition 2.4, arithmetic reduction, corrected criterion and degree-two computation. |
| [Finding](#finding) | [Direct weight check](../literature/Cor07/Yin_U001.md#checking-the-needed-weight-directly) | Zero-weight chains, boundaries and the failure of the full boundary description in Proposition 3.5. |
| [Finding](#finding) | [Elek and Szabó](../../literature/pdf/ES10--arxiv-v2.pdf#page=2) | ArXiv v2, Theorem 1 for countable sofic groups over the trivial subgroup. |
| [Finding](#finding) | [Robinson, second edition](../../literature/pdf/Rob96.pdf#page=68) | 2.2.1–3, pp. 51–53, presentation maps and the finite change of generators. |
| [Finding](#finding) | [Robinson, alternating groups](../../literature/pdf/Rob96.pdf#page=88) | 3.2.1, pp. 71–72, simplicity in degree seven. |
| [Finding](#finding) | [Robinson, normal form](../../literature/pdf/Rob96.pdf#page=203) | 6.4.1–2, pp. 186–188, embedded factors and reduced words. |
| [Finding](#finding) | [Brown, Dykema and Jung](../../literature/pdf/BDJ08--arxiv.pdf#page=20) | ArXiv v5, pp. 2 and 20, Corollary 4.5 on tracial amalgamation over a hyperfinite algebra. |
