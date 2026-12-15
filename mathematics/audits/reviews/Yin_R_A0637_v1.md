---
author: Yin
---

# Independent review of character selection and lifting through a locally finite kernel

## Finding

At 2026-12-15T21:01 UTC I independently reviewed for Yin the entire [C686 v1 candidate](../../claims/Yin_C_A0686_v1.md#decision-initial) at Git blob `4889e4892b652e8e9a5ebfd8fd00d289785d3679`.
I worked in a separate agent context and took no part in development.
I formed my initial findings from the fixed text, the [A0008 v2 contract](../../tasks/Yin_T_A0008_v2.md#contract) for scope, applicable rules, mathematical inputs and original sources before consulting earlier independent findings and completing the attribution checks below.
No proposer dialogue, development drafts, strategy discussions or author defenses entered this review.

**Both assertions hold.**
The common quotient hypotheses are local to each finitely generated subgroup of \(U/R\), for \(U=G\) or \(U=S\).
In part 1 the abelian kernel and torsion-free quotient give evaluation faithfulness at all primes.
In part 2 the series for \(O_p(R)\) suffices for stable finiteness over all fields of that characteristic.
If the series condition holds at every prime, part 2 gives \(\mathrm{SF}_+(G)\).
The two parts give sufficient conditions for the single-group implications in A0008 v2.
I made no Task completion assessment.

### Coefficients and the obstruction at one precision

All restrictions and coset sums commute with reduction since each finite quotient of the coefficient ring sees finite support.
The kernel of reduction at height \(j\) in the completion is \(p^j\mathcal B_O(V)\), by dividing the coefficients and using the finite supports at heights \(j+n\).
Neither restriction nor summation enlarges the support count at any fixed height.
Addition replaces two exponential bounds with bases \(C_1,C_2\) by the bound with base \(C_1+C_2\), and translations preserve both bounds and ranks.

The monic unramified presentation gives a finite free complete module whose reduction is the chosen finite field.
A lift of a residue inverse is corrected by a geometric series, so a nonzero element is \(p^a\) times a unit by separatedness.
The roots of order prime to \(p\) lift uniquely and multiply compatibly since their reductions are simple roots of a common \(X^m-1\) with \(p\nmid m\).
The shifted cyclotomic polynomial reduces to a unit times \(X^e\) by taking the quotient of successive \(p\)-power differences, and its constant coefficient is \(p\).
The resulting relation makes \(\varpi^e/p\) a unit since the remaining factor is a unit modulo \(\varpi\).
Freeness makes \(p\) a non-zero-divisor, so \(\varpi\) is regular and the separated filtration gives the asserted valuation and domain, including \(p=2,s=1\).
At \(s=0\) the filtration uses \(p\) itself.
Units stay units under the indicated enlargements, giving the same valuation with \(v(p)=1\).

On the regular coefficient module of rank \(e[k_1:k]\), multiplication modulo \(p\) preserves the \(\varpi\)-filtration and acts on each layer through the residue on \(k_1\).
The triangular lower bound therefore reaches the full expanded size, with a further residue extension repeating the old action in a basis over the smaller field.
One integral lift at each requested height realizes all lower reductions.
The increasing increments give full rank at every height and the product lower and upper bounds then give equality of ranks under multiplication by the full square matrix.
The same applies to \(s+p r\) in (3).

For the equivalence in (3) take \(\alpha=bW-p^d s-p^{d+1}r\).
Left multiplication by \(Y\) preserves each \(Dg\), so omitting the cosets invisible modulo \(p^{d+1}\) gives a finite \(\alpha\) with the exact same annihilation and only changes \(r\).
At \(V=U\) the expansion of \(x\) is a scalar diagonal of zero rank at every height by (2).
The shift from \(d+1\) to \(1\) gives \(f_1(Y)=0\), including \(d=0\).
At height \(n+d+1\) the same shift and C673 (1) with factors \(Y,xW\) give
\[
 f_{n+1}(Y)=f_{n+d+1}(YxW)\le f_n(Y)+f_{d+1}(xW)=f_n(Y).
\]
The regular coefficient representation is faithful by evaluation at the unit.
Restrict to a nonzero entry and divide out its largest common \(p^a\), shifting each required height up by \(a\).
The resulting polynomial is nonzero modulo \(p\) on a fixed support of size \(m\), contradicting C680 (4) at any integer height greater than \(m\log_p m\).
Vanishing at the first height alone would not justify the argument, as \(f_1(p)=0\) and \(f_2(p)=1\).

### Pullbacks of (3)

In the subgroup step \(H=C_V^{\rm f}(A)\) is a subgroup by intersection of finite-index centralizers.
Both \(A_0\) and \(A_1\) have finite index in \(A\).
Each unwanted commutator homomorphism has infinite image even on \(A_1\), since finite index of its kernel there would imply finite index in \(A\).
Finitely many witnesses for each unwanted label generate a common finite \(T\), and adjoining their indicated conjugates keeps \(F\) inside \(A_0\).
In the empty case \(T=1\) suffices.

Summing the character sums on \(F\cap D\) yields \(|F\cap D|\) times the identity, so some choice gives a nonzero product with \(Y\) in characteristic zero.
Its extensions to \(F\) retain nonvanishing because the different representatives have disjoint \(D\)-cosets.
For each unwanted label the commutator image in \(F/(F\cap D)\) has size greater than \(1+|B|\), losing at most a factor \(|D|\).
Restriction of the quotient dual to that image is surjective, so the forbidden extensions have proportion less than \(1/(1+|B|)\).
The union bound proves (4) without any independence of these conditions.

An integral exponential envelope satisfies C601 (1) by comparison with the harmonic series.
Thus \(c=D(d+1)\) can be fixed before \(B\), and C601 (5) permits repeated values of the map to the \(p\)-primary dual.
The indicator on the complementary dual has unit denominator.
Evaluation identifies \(T\) with its double dual by cyclic decomposition, so the combined coefficients still have valuation at least \(-c\).
On each visible label \(XgZ=p^c L(u(g))Xg\), with \(u(g)=1\) on \(B\cap H\).
The omitted terms of \(bZ\) and \(p^c b|_H\) are divisible by \(p^{c+d+1}\) before left multiplication by \(X\).
This proves (5) with the error on the right of \(X\).
Since \(F\) centralizes \(D\), the nonzero \(YX=XY\) is supported on the finite subgroup \(DF\).
Multiplying (5) by \(Y\) and \(W\) gives the new error inside \(YX(s+p(r+r_0W))\), as required at \(d+c\).
An arbitrary error after left multiplication would not give this factorization.

In the quotient step choose representatives over \(D\) for the support of \(Y'\).
The finite truncation of the discrepancy has each coset sum in \(p^{d+1}O\), so subtracting that sum at one representative per occupied coset gives the indicated \(z\).
Each finite polynomial \(Y'\alpha'\) and \(Y'z\) is a finite sum of scalar multiples of \((n-1)g\) with \(n\in N\).
The finitely many \(n\)'s generate a finite \(F\), whose left norm kills both polynomials.
The image of \(X_FY'\) is \(|F|Y\ne0\) even if \(p\mid |F|\).
Its support generates a finite group because a finitely generated subgroup of the preimage of \(D\) meets \(N\) in a finitely generated subgroup of finite index.
The lift \(s'\) was arbitrary, and no division by \(|F|\) occurred.

### The series and the fixed column

Conjugation by \(U\) preserves each successive centralizer condition, and \(A_\alpha\) embeds in the indicated abelian layer of (1).
Its inclusion in its own finitary centralizer gives \(N_{\alpha+1}=L_\alpha\cap P_{\alpha+1}\).
Thus \(L_\alpha\) decreases, \(N_\alpha\) increases and every earlier \(N_\alpha\) survives in every later \(L\).
At a limit \(\gamma\), membership in \(P_\gamma\) occurs already at some earlier stage, giving \(N_\gamma=\bigcup_{\eta<\gamma}N_\eta\).
The successive restrictions are taken on entire \(N_\alpha\)-cosets.
The projected image of \(s_0\) before the quotient is an allowed prescribed lift, and its original full rank on \(U\) survives every coefficient enlargement.
Consequently the two pullbacks apply at each successor without requiring ranks on an intermediate group.

At a limit the group table, \(Y\alpha=0\) and the congruence in (3) require only finitely many products after truncating \(\alpha\) and reducing \(x\) modulo \(p^{d+1}\).
Every equality of represented labels holds at some earlier stage by the union formula, and distinct labels at the limit cannot coincide earlier.
Each visible label absent from \(L_\gamma\) has already disappeared at some earlier stage.
A common upper bound for these finitely many stages remains below \(\gamma\).
This retains \(Y\ne0\), its finite supporting group and exact annihilation, while the congruence supplies a new \(r\) there.
This proves the induction also for limits of uncountable cofinality and allows the trivial series when \(P=1\).

Restriction is a bimodule map for subgroup labels and projection is surjective, giving the asserted ideals over the prime field.
If \(\bar b_\lambda=e\pi(s)\), the lift \(E\) satisfies \(E^2=E\ne0\), hence \(E b_\lambda=E(\pi(s_0)+p r)\).
This is excluded at \(d=0\) and proves C684 (2) for the specified \(\Sigma\).
Normality of \(L_\lambda\) puts \(M\) normally in \(R/P\), and a normal \(p\)-subgroup of \(R/P\) lifts to a normal \(p\)-subgroup of \(R\).
Thus \(O_p(M)=1\) since it is characteristic in \(M\) and therefore normal in \(R/P\).
The three restrictions in C684 use only this fact, local finiteness and \(M\triangleleft V\), with \(\Sigma\) unchanged.
For the finite orbit conclusion take \(m_i=1,q_i=h_i\) in that argument.
In each of the three subgroups a common normal subgroup of finite index is fixed pointwise by the generators, by taking the core of the intersection of their centralizers there.
After passing to the kernel on the finite quotient, the differences on a transversal are homomorphisms with finite image by finite generation and local finiteness.
Intersecting the kernels of the three actions gives a finite-index subgroup centralizing \(FE\) and \(W=C_M(FE)\), so for each \(m\in M\) the differences on \(m\) likewise form a finite image in \(W\).
This part of C684 needs no subgroup mapping onto \(V/M\).

The chosen \(B^+\) acts with finite image on each \(A_\alpha\) by the same finite-index argument.
For a coset stabilizer in the extension step, write \(\delta(g)=u^{-1}g(u)\).
The identity \(\delta(gh)=\delta(g)g(\delta(h))\) puts all differences in the finite subgroup generated by the orbits of the generator differences.
The stabilizer has finite index and is finitely generated, giving a finite orbit under all of \(B^+\).
At limits each element belongs to an earlier layer.
The final application has kernel \(N_\lambda\) and quotient \(M\), so each element of \(R\cap L_\lambda\) has finite orbit.

The image of \(B^+\) in \(U/R\) is finitely generated and therefore finitely presented by hypothesis.
The finitely many relators on these generators normally generate \(B^+\cap R\) on evaluation, and their finite conjugacy orbits generate a finite group by local finiteness.
Both \(B^+\) and \(B\) consequently have finite kernel over this image, giving elementary amenability and a bound on finite subgroup orders separately for each \(B\).
The kernel of \(B^+\to B\) lies in \(P\), hence is a finite \(p\)-group.
C591 v2 applies to a lift of a regular element and to its adjoint, giving regularity on both sides.
C683 then puts every regular element of \(kB\) in \(\Sigma\) via that lift.
The fixed column criterion of C684 applies with \(B_0=B\).

For any \(n\)-square matrix \(Z\) over the restricted ideal on \(L_\lambda\), \(I_n-\pi(Z)\) is injective.
Every nontrivial finitely generated subgroup of \(N_\lambda\) is a finite \(p\)-group and maps onto \(C_p\) by successive central quotients.
C591 v2 therefore gives injectivity of \(I_n-Z\), even if projecting a putative fixed column annihilates it.
Compression to occupied positions on the right module basis of left coset representatives gives entries \((u^{-1}zv)|_{L_\lambda}\) in that restricted ideal for \(z\in I_0\).
This single compression proves the exclusion on \(U\).
For solvable \(P\) the terms of its reversed derived series are characteristic in \(P\) and hence normal in \(U\), including when solvability follows from that of \(R\).

### Character components and recovery

Every finitely generated \(H\le C\) acts with finite image on \(R\), and the same finite-presentation argument makes \(H\cap R\) finite under the stated assumptions.
For an injective left multiplier over \(k_1H\) the expanded matrix is injective over \(kH\).
A common right denominator would take a nonzero kernel column over the classical quotient ring to a nonzero kernel column over \(kH\).
The descending chain of images on the Artinian free module stabilizes, so injectivity implies surjectivity there.
Invertibility gives full expanded rank by the extension in C683.

Under the interim rank hypothesis alone, the finite action on \(T\) and finite images of the commutator maps allow all the requested representatives and preimages in one finite invariant \(F\).
For \(h\notin H'\) the product \(Yhe'h^{-1}\) averages a nontrivial ratio of characters on \(F'\) and vanishes.
For \(h\in H'\) the ratio is trivial.
As \(Yf=\chi(f)Y\), grouping by the distinct \(T\)-cosets gives the stated \(\lambda_q\), including \(\lambda_1=0\) if the identity degree is absent.
Failure of (6) makes at least one normalized coefficient a unit and \(p^{j-1}/\mu\) integral even at equality \(v(\mu)=j-1\).
Thus \(YaW=p^{j-1}Ys\) and the replacement by \(b|_C\) has error \(p^jY r\).

In \(H'/T_p\), \(T'\) embeds and \(e_0\) is a central idempotent.
For \(h\in H'\) each commutator on \(T'\) occurs on \(F'\) by taking the prime-to-\(p\) component of a chosen preimage.
Invariance of \(\chi'\) makes that commutator act trivially on \(e_0\).
This proves centrality of the entire coefficient algebra \(e_0 k_1 T'\).
The cosets of \(T\) give independent degrees there with invertible twisting factors.
A nonzero kernel coefficient survives in some field component of the finite subgroup algebra containing its support and \(F'\), since the cyclic factors have order prime to \(p\).
That component sends \(e_0\) to one, and its character extends to all of \(T'\).
Specializing the central coefficient algebra thus preserves the cocycle identities and every twisting unit.
It preserves both the chosen nonzero coefficient and the nonzero multiplier since its normalized scalar coefficients occupy distinct degrees.
The quotient \(H'/T\) embeds in \(U/R\) and is finitely generated because \(H'\) has finite index in \(H\).
Hence the twisted domain result below excludes this product being zero.
The complementary component is the identity.
Expanding over \(k\) and applying C591 v2 for \(T_p\) gives injectivity before the quotient.
The full rank hypothesis for \(H'\) now contradicts (3) by the subgroup pullback, proving (6).

The averaging on \(F'\) costs zero valuation and the replacement of \(a\) by \(b\) costs only an error in \(p^j O\).
At \(j\ge l+D(l)+1\) each resulting sum on \(F_p\) has valuation at least \(l+D(l)\).
The support envelope also bounds the finite subfamily on \(F_p\), so the linear combination from C601 (5) has valuation at least \(l\) and each weighted nonidentity term has valuation at least \(l\).
The identity weight is exactly one, proving \(v(b_1)\ge l\) independently of the changing finite group.
Trivial primary factors use the single trivial character.

### Rational evaluations and the scope of the lifting condition

C604 supplies the adjoint-closed ring \(\mathcal A_U\) with the required logarithmic bound for either \(U\), using left convolution, summed regular trace and omission of zero singular values.
Choose the family in C680 factoring at the prescribed prime through every \(\mathcal A_U/p^n\mathcal A_U\).
An integral lift of the restricted translate extends to a lift of the full translate by choosing the other coefficients separately.
C604 (1) then gives vanishing at every height, and C597 (7) gives the exponential envelope since \(D^{j+1}\le(D^2)^j\) for \(D\ge1\).
Thus in part 1 every \(x\in\ker\theta\) has \(x_t=b_1=0\) for every \(t\), and C587 supplies pivot invertibility and the implication from completed zero to affiliated zero.

For integral lifts \(X,Y\) with \(XY\equiv I\bmod p\), the pivot \(XY\) is invertible in the affiliated algebra and \(Y(XY)^{-1}\) is also a left inverse of \(X\) there by finiteness.
The completed defect \(I-Y(XY)^{-1}X\) therefore has entries in the kernel of evaluation, as do all two-sided group translates of those entries.
The modular defect is idempotent, so a nonzero column of it is fixed.
Compression to the occupied \(U\)-cosets gives entries in \(I_0\), impossible by part 2.
In part 1 injectivity itself kills the completed defect.
C587 preserves a nonzero coefficient under specialization to a finite extension and expands that extension over the prime field, giving the stated field quantifiers.

For a boundary check on the introductory observation take \(A=\mathbb F_p[x^{\pm1},y^{\pm1}]\) additively and let \(\mathbb Z^2\) act by multiplication by the two variables.
In the semidirect product put \(G=U=\langle(1,x),(0,y)\rangle\).
With \([a,b]=aba^{-1}b^{-1}\), the commutator of the two generators is \(1-y\), whose conjugates generate \((1-y)A\).
Modulo this ideal the generators commute and project onto a basis of \(\mathbb Z^2\), so the kernel \(R\) is precisely \((1-y)A\).
It is locally finite abelian and the quotient is free abelian of rank two.
The finite quotients obtained by taking both coordinates modulo \(m\) and imposing \(x^m=y^m=1\) on \(A\) separate each finite set for large \(m\), since finitely many distinct exponent pairs remain distinct.
Finite groups satisfy \(D\) by the positive integral product of nonzero eigenvalues of each integral Gram matrix in the regular representation, with empty product one.
Each polynomial trace in [C466 (3)](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) is therefore nonnegative on \(G\) by eventual equality, giving \(D(G)\).
The general pair of lifts \((1+(1-y)f,x),((1-y)g,y)\) has commutator
\[
 (1-y)\big(1+(1-y)f+(x-1)g\big),\qquad f,g\in A.
\]
The second factor evaluates to one at \((1,1)\), so this is nonzero and its translates by powers of \(x\) are linearly independent in the Laurent domain.
The pair generates a subgroup containing finite subgroups of unbounded order.
This example checks only the scope of the introductory restriction and supplies no premise of either implication.

### Reused findings and source checks

Restoring each original selector and omitting the subsequent assessment in memory reproduced the candidate blobs of the independent reviews below.
I checked their actual bindings and used the unchanged arguments within the scopes in the table.
I used [R614](Yin_R_A0614_v1.md#finding), [R624](Yin_R_A0624_v1.md#finding) and [R631](Yin_R_A0631_v1.md#finding) for ranks, products and finite support, and [R545](Yin_R_A0545_v1.md#finding) and [R549](Yin_R_A0549_v1.md#finding) for valuations, growth and the finite character estimate.
The latter estimate is independent of the higher direct power assumptions in the group application of C601.
I used [R634](Yin_R_A0634_v1.md#finding) and [R635](Yin_R_A0635_v1.md#finding) for the Artinian rank, the restrictions, the finite-orbit and fixed column arguments and their source checks, including the recorded limits on Passman's results.
I used [R538 v2](Yin_R_A0538_v2.md#finding) and [R539 v2](Yin_R_A0539_v2.md#finding) for the column descent, [R553](Yin_R_A0553_v1.md#finding) for restricted lifts, [R533](Yin_R_A0533_v1.md#finding) for evaluation and specialization, and [R410](Yin_R_A0410_v1.md#finding) solely for the polynomial test in the boundary check.

I checked and accept [Kropholler, Linnell and Moody, Lemma 4.1(i)–(ii), pp. 679–680](../../literature/pdf/KLM88.pdf#page=5) in the publisher original with the conventions on pp. 675–677 and the index-one application on p. 683.
The scalar twisted algebra has a homogeneous unit in every degree.
Take both groups in the lemma equal to \(H'/T\), the auxiliary positive integer equal to one and the coefficient ring equal to the algebraic closure of \(k_1\).
All finite subgroups are trivial, so the finite normal subgroup condition holds and the induction map onto \(G_0\) of the simple Artinian quotient has only the field summand.
Its generator induces the regular right module, of multiplicity \(m\) over a matrix ring of size \(m\).
Surjectivity onto the infinite cyclic group of multiplicities forces \(m=1\), and the right quotient convention gives an embedding.
Theorem 1.4 alone states the ordinary group ring case.
This checks the [source unit](../literature/KLM88/Yin_U001.md#crossed-products-and-the-finite-orbits-of-simple-factors) and applicability without a new proof audit of the induction or its \(K\)-theory inputs.

I checked [Hungerford, IV.3.9, pp. 195–196](../../literature/pdf/Hun74.pdf#page=221) against the [source unit](../literature/Hun74/Yin_U003.md#proof-audit).
Both the roots of unity in characteristic zero and the multiplicative group of the algebraically closed residue extension are divisible.
The extension theorem thus applies to \(F\cap D\le F\) and to the finite subgroup inside the possibly infinite \(T'\) in the interim argument.
For the finite field construction I checked [Hungerford, V.5.3–7, pp. 279–280](../../literature/pdf/Hun74.pdf#page=305) and used the finite abelian decomposition and polynomial quotient references verified in R631.
The residue generator is a simple root of its minimal polynomial since it satisfies \(X^{|k_1|}-X=0\).
For the simple root lifting proved locally I checked the retained Stacks Project algebra chapter, [Definition 153.1 and Lemma 153.2, p. 411](../../literature/pdf/The26b--algebra-20261002.pdf#page=411) and [Lemma 153.9, p. 416](../../literature/pdf/The26b--algebra-20261002.pdf#page=416), tags 04GF, 06RR and 04GM.
The unramified ring is complete local with maximal ideal \(pO\) at that stage.

For the presentation argument I checked Robinson's second edition, [2.2.3, p. 53](../../literature/pdf/Rob96.pdf#page=70), credited to B. H. Neumann, and [14.1.3, p. 418](../../literature/pdf/Rob96.pdf#page=435), credited to P. Hall.
The first allows a finite sublist of the generating set, with one defining relation for each extra generator if retained.
The second gives finite normal generation of the kernel for a finitely generated source and finitely presented quotient, as used for \(B^+\) and \(H\).
These identifications give attribution for the local arguments.
I found no unresolved mathematical dependency or source identification issue at the uses checked and made no priority assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C686 v1 statement](../../claims/Yin_C_A0686_v1.md#statement) | Both implications, choices of subgroup, all group and field quantifiers, series, solvable cases and scope of the lifting condition. |
| [Finding](#finding) | [C686 v1 argument](../../claims/Yin_C_A0686_v1.md#argument) | Whole argument including (1)–(6), coefficient extensions, both pullbacks, limit stages, finite presentations, fixed columns, character components, specialization and rational evaluations. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract) | Original determinant, trace and evaluation conventions, single-group implications and scope only. |
| [Finding](#finding) | [C663 v1](../../claims/Yin_C_A0663_v1.md#statement) | Compatibility and increasing increments in (1)–(2) at the chosen prime. |
| [Finding](#finding) | [C597 v1](../../claims/Yin_C_A0597_v1.md#support-of-a-rational-expression-and-the-normal-subgroup) | Support estimate (7) and its restrictions. |
| [Finding](#finding) | [C597 v1 valuations](../../claims/Yin_C_A0597_v1.md#valuations-and-distributed-zeros) | Compatible cyclotomic valuations and finite precision sums. |
| [Finding](#finding) | [C601 v1](../../claims/Yin_C_A0601_v1.md#a-cost-independent-of-the-finite-group) | Uniform denominator cost (5) for arbitrary maps, repeated values and varying finite groups. |
| [Finding](#finding) | [C680 v1](../../claims/Yin_C_A0680_v1.md#ranks-on-the-larger-ring) | Existence on the larger ring, full rank propagation and fixed support bound (3)–(4). |
| [Finding](#finding) | [C680 v1 finite fields](../../claims/Yin_C_A0680_v1.md#a-single-left-character-sum) | Cyclic decomposition and distinct irreducible factors for orders prime to the characteristic. |
| [Finding](#finding) | [C673 v1](../../claims/Yin_C_A0673_v1.md#statement) | Two-height product bound (1) via simultaneous integral lifts. |
| [Finding](#finding) | [C684 v1](../../claims/Yin_C_A0684_v1.md#an-exclusion-preserved-by-coefficient-restriction) | Exclusion (2) and the two restriction criteria with the original multiplier set. |
| [Finding](#finding) | [C684 v1 quotient](../../claims/Yin_C_A0684_v1.md#finite-idempotents-after-a-quotient) | Local finiteness of preimages, finite norm and idempotent lifts. |
| [Finding](#finding) | [C684 v1 restrictions](../../claims/Yin_C_A0684_v1.md#three-normal-subgroups-of-a-locally-finite-group) | Three normal subgroups for a locally finite kernel with trivial normal p-core. |
| [Finding](#finding) | [C684 v1 orbits](../../claims/Yin_C_A0684_v1.md#finite-orbits-after-the-restrictions) | Finite image on each of the three subgroups and finite orbits on the kernel. |
| [Finding](#finding) | [C684 v1 columns](../../claims/Yin_C_A0684_v1.md#passing-from-the-exclusion-to-fixed-columns) | Regular elements with the subgroup of index one and the occupied coset argument. |
| [Finding](#finding) | [C683 v1](../../claims/Yin_C_A0683_v1.md#statement) | Full first rank of regular elements and extension to classical Artinian fractions. |
| [Finding](#finding) | [C683 v1 defect](../../claims/Yin_C_A0683_v1.md#the-fixed-column-over-the-sofic-radical) | Compression of a nonzero idempotent defect using both translates. |
| [Finding](#finding) | [C591 v2](../../claims/Yin_C_A0591_v2.md#injectivity-over-a-locally-p-indicable-subgroup) | Injectivity before quotienting by a locally finite normal p-group, including adjoints and field expansion. |
| [Finding](#finding) | [C604 v1](../../claims/Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups) | Adjoint-closed larger ring and (1) for every precision on both choices of subgroup. |
| [Finding](#finding) | [C587 v1](../../claims/Yin_C_A0587_v1.md#two-evaluations-of-an-inverse) | Invertibility of the pivot, homomorphism and forward zero implication. |
| [Finding](#finding) | [C587 v1 specialization](../../claims/Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness) | Analytic defect, finite extensions and arbitrary fields of the prescribed characteristic. |
| [Finding](#finding) | [KLM88](../literature/KLM88/Yin_U001.md#crossed-products-and-the-finite-orbits-of-simple-factors) | Lemma 4.1(i)–(ii), the crossed product and right quotient conventions and the index-one field specialization. |
| [Finding](#finding) | [Hungerford IV.3.9](../literature/Hun74/Yin_U003.md#proof-audit) | Extension into each divisible coefficient group, including an infinite ambient abelian group. |
| [Finding](#finding) | [Hungerford V.5.3–7](../../literature/pdf/Hun74.pdf#page=305) | Cyclicity of finite multiplicative subgroups, generators and finite splitting fields. |
| [Finding](#finding) | [Stacks Project, p. 411](../../literature/pdf/The26b--algebra-20261002.pdf#page=411) | Tags 04GF and 06RR on the simple root condition and uniqueness. |
| [Finding](#finding) | [Stacks Project, p. 416](../../literature/pdf/The26b--algebra-20261002.pdf#page=416) | Tag 04GM on a complete local ring and successive root lifting. |
| [Finding](#finding) | [Robinson 2.2.3](../../literature/pdf/Rob96.pdf#page=70) | B. H. Neumann's change of generators for a finitely presented group. |
| [Finding](#finding) | [Robinson 14.1.3](../../literature/pdf/Rob96.pdf#page=435) | P. Hall's finite normal generation lemma for the kernels in both proofs. |
| [Finding](#finding) | [C466 v1](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Polynomial trace test (3) only for the introductory boundary check. |
