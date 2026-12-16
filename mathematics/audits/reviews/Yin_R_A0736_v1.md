---
author: Yin
---

# Independent review of the single probability measure for four rank questions

## Finding

At 2026-12-16T13:19 UTC I independently reviewed for Yin the entire [initial proposal of C784 v1](../../claims/Yin_C_A0784_v1.md#decision-initial) at Git blob `c93bda088cb4f30e316053a051f490ba6c7f308f`.
I worked in a separate agent context and took no part in developing or repairing the proof.
I formed my first findings from the fixed proposal, the four contracts, the necessary mathematical inputs and the applicable rules before consulting the earlier reviews of those inputs.
I received no development dialogue, author defense or previous verdict on this proposal.

**The argument establishes all four equivalences for the same measure, including the failure sequences (2) and (5).**
The first test requires generating pairs.
The other three allow arbitrary pairs and use the least common multiple of the ambient group.
The reductions leave the truth of all four assertions open.

### The scalar and the signed permutation equations

In (6) the character with one negative sign has \(k\) different cyclic translates, including the single translate when \(k=1\).
Their orthogonality gives the matrix unit relations and each diagonal unit has trace \(2^{-k}\).
Cyclicity kills the off-diagonal traces.
Normality of the finite sum carries the zero spectral projection of \(A^*A\) to the kernel projection inside this corner, and the complementary identity contributes nothing.
The factor \(2^k\) clears every denominator.

The twelve operations act on columns.
Reading a word in reverse order of its letters produces the required left multiplier, and undoing those multiplications restores \(X\) while keeping the change in \(Y\).
The position masks \(s_j\) encode the list even when some operations are absent or idle positions are added.
The eleven scalar equations in (7) have two inputs and use \(5+6+12=23\) letters independently of the length \(n\).

Conjugating \(\sigma\) by powers of \(\rho\) gives adjacent transpositions on the positions off zero.
These generate the symmetric group on those positions, and conjugating \(b_1\) gives all their sign changes, so the three elements generate \(K\).
For \(g\) sending \(i\) to \(j\) with sign \(\epsilon\), \(t^{-j}gt^i\) belongs to \(K\) or \(b_0K\) according to that sign.
Its action on \(f\) is multiplication by \(\epsilon\), so conjugation by \(g\) permutes the diagonal projections \(f_{ii}\).
Their sum is central.
On its complement the vector \((1-b_0)V\) is \(K\)-fixed and negative for \(b_0\), hence fixed by \(f\) and therefore zero.
If \(b_iV=V\), commuting \(b_i\) through the operation matrix and then through the shift in (7) gives \(b_{i+1}V=V\).
After a full cycle \(zV=V\), so the other sign equation kills this entire complement.
No invertibility of the operation matrix there is needed.

In the selected corner the masks are diagonal and select exactly the prescribed operations.
Only the initial \(Y\) is set to zero, since \(1-b_0\) is supported at position zero there.
The return condition is \(PX=0\) and the partial products give the bounded inverse to reading the initial \(X\).
The two supports of this coordinate map on the solution space have equal summed trace.
A single diagonal unit has trace \(1/(2|K|)=n/|B_n|\), giving (8) with no further multiplicity.

For the two fresh letters in (6) I read \(b_i=t^i b_0t^{-i}\) and the products in the displayed order.
Taking the Gram matrix keeps the kernel, and using \(k=2\) multiplies its trace by \(1/4\).
On the positive character of \(u\), the shift \(2(1+\|Q\|_{\ell^1})\) dominates the remaining norm even after word collisions.
On the negative character only \(Q\) remains, with trace weight \(1/2\).
This gives (10).
The nonnegative integral coefficients of \(Z\) give a symmetric rational probability after forming and normalizing \(Z^*Z\).
This square gives positivity in every unitary representation, and every word in (11) is a product of commutators.
These last two facts hold without any relations on the two final letters.

### The two realizations

In \(B*\langle y_0\rangle\), alternating nontrivial elements of \(B\) and of \(y_0F(y_1,\ldots,y_r)y_0^{-1}\) retain their separating \(y_0\)-letters.
Killing \(B\) in this subgroup sends \(u_i\) and \(v_i\) to the same free basis since \(p_{4r}<M\).
Both edge lists are free and both edge groups meet \(B\) trivially, even when some \(p_j\) coincide with indices from \(1\) to \(r\).
The first HNN relation gives \([y_M,u_i]R_i=g_i\).
Any pinch in a reduced word on \(y_1,\ldots,y_M\) would require a nonempty reduced word on the earlier letters to lie in one of those intersections.
Thus the second edge maps are injective as well.
The shift recovers every \(y_j\) from \(x,y_0\), hence all the original generators.
At each tree a finite orbit spans a finite subtree with invariant center, so absence of inversions gives a fixed vertex even at an edge center.
Iterating through the two extensions and the free products preserves all finite subgroup orders.

For \(j>k\) the factorization \(p_j-p_k=2^k(2^{j-k}-1)\) determines both indices uniquely.
All signed differences lie strictly between \(-d/2\) and \(d/2\).
Consequently translating by \(-p_j,-p_k\) isolates the indicated entries together only at zero.
Conjugation by \(y_0\) preserves the support of \(y_i\), and \(M-i\) lies outside the differences modulo \(d\).
The first commutator in \(w_i\) therefore disappears in this realization.
The remaining product recovers \(g_i\) in one copy of \(U\), simultaneously for all \(i\).

### The two rates of decay

Inclusions preserve nullity by decomposition over right cosets.
For (3) the copies \(wH^s\) instead give a matrix over the base with one diagonal test at each representative.
Right translation makes all \(L\) tests agree, so the summed base trace is \(L\) times the group trace.
The quotient map injects each finite subgroup into \(F\), and the split copy of \(F\) realizes its order.
Finite direct powers preserve all three base classes.
Thus each full assertion implies its bound \(1/L\), directly for A0005 and by restriction for the three rows.
For A0002 the [amenable equivalence](../../claims/Yin_C_A0001_v2.md#finite-column-descent) uses finite propagation on Følner sets to extract relations.
In a domain each nonzero pivot is then an affiliated unit and deletion preserves rank until the remaining matrix is injective.
Conversely a nonzero scalar with a nonzero annihilator has nullity strictly between zero and one.

For failure of A0005, [C779](../../claims/Yin_C_A0779_v1.md#three-equivalent-tests) supplies an integral violation.
In [C780](../../claims/Yin_C_A0780_v1.md#cyclic-permutation-of-finitely-many-copies) the extra \(C_2\) when \(\ell=1\) halves the nullity and doubles the denominator.
The comparison with free letters removes any integral part in units of \(1/l\), and its injective row and the recovery words of C561 can be fixed before choosing \(m\).
The cyclic action realizes \(ml^m\), including \(m=1\).
Taking the Gram matrix gives fixed integral words, so one list length \(n\) works for every \(m\).
The full cycle and \(\sigma\) give every adjacent transposition, and the cycle transports \(b_0\) to each position.
Thus the labels generate the entire product with \(F_0\).
Projecting finite subgroups to the two factors and taking products with \(F_0\) gives the exact multiplier \(|F_0|\) in \(L\).
The first realization preserves it and (6), (10) give \(Lv_W=n|F_0|\beta^m/(8|B_n|2^k)\).
Taking \(0<\varepsilon<-\log\beta/\log l\) makes \(L^{1+\varepsilon}v_W\) tend to zero.

For the three rows, use the support subgroup for the first two and keep the finitely presented input for the third.
The [single power in C779](../../claims/Yin_C_A0779_v1.md#a-single-direct-power) needs no factor hypothesis for \(L=1\).
Its contrapositive keeps the integral failure in the same class, including the amenable row.
In [C780's border argument](../../claims/Yin_C_A0780_v1.md#a-square-submatrix), unchanged rank for every border would leave each enlarged kernel unchanged by faithfulness and force the original rank to equal the size of the pivot.
A rank increase therefore gives nullity \(0<\alpha<1\) by maximality, with the first coordinate injective on the kernel, also for the empty pivot.

In [C561 (4)](../../claims/Yin_C_A0561_v1.md#the-two-lists) the marked element times \(h\) is conjugate to \(h'\).
Both that conjugate and \(h^{-1}\) are commutators.
Two applications give the required \(G,H\) in the first and third rows since both edge lists embed, finite subgroups conjugate back into the input and only finitely many generators and relations are added.
For the second row the map to the two tail values has kernel the union of the finite products on finite sets of sites.
The quotient is the product of two copies of the original group, so directed unions and extensions give amenability, including after adjoining the shift.
Any torsion element has zero shift, and then every coordinate is trivial.
For the forward shift the step function times its shifted inverse is supported at zero with value \(a\).
The shift and the step functions for finitely many generators therefore generate a subgroup containing the original group at zero.
Using distinct powers of two on the second infinite line again isolates each commutator at zero.
The subgroup generated by the function and its shift has the required properties, and one further tail construction supplies \(H\).

Over the base of the cyclic product the \(m\) first outputs agree.
Their common value determines every input and its possible values contain all elementary tensors of actual outputs, dense after taking linear spans in the tensor product of their closures.
Thus the summed trace is \(\alpha^m\) even for nonclosed output range, and the index gives \(\alpha^m/m\).
The first-site words and the shift keep \(k,n,F_0\) fixed.
Reflection inverts \(t_0\), so the proposed commutator gives \(t_0^{m+1}=t_0\) for odd \(m\).
Swapping the two copies gives the pair \((f,f^{-1})\) as a commutator, and conjugating on the second copy gives the faithful doubled action.
The second realization consequently puts all labels at a common site.
The ambient group has \(md\) base factors and finite complement of order \(d(2m(2|F_0|)!)^d\), with \(d\) fixed by \(r=26\).
By inclusion the only remaining trace factors are \(2^{-k}\) and \(n/(8|B_n|)\).
Hence \(L^B v_W\) tends to zero for every finite \(B>0\) along odd \(m\), as required.

### Sources and limits

I found adequate source support for the uses above.
I compared the inspected inputs with [R2 v2](Yin_R_A0002_v2.md#whole-argument-finding), [R420](Yin_R_A0420_v1.md#scalar-determinant-loss), [R506](Yin_R_A0506_v1.md#finding), [R697](Yin_R_A0697_v1.md#finding), [R731](Yin_R_A0731_v1.md#finding) and [R733](Yin_R_A0733_v1.md#finding) at their respective scopes.
The construction in [C478](../../claims/Yin_C_A0478_v1.md#a-scalar-with-a-polynomial-coefficient-bound) is a precedent for the matrix units.
Its determinant estimates play no role.
The [summed trace convention](../literature/Luc22/Yin_U001.md#luc22-von-neumann-dimension) agrees under inversion of basis indices, and [polar decomposition](../literature/MSY23/Yin_U004.md#ambient-algebra-domains-and-foundational-inputs) applies to finite matrix amplifications.

I accept the normal forms, vertex injections and tree actions for injective edge maps in Diekert and Weiß, arXiv v3, pp. 22–27, at the [scope checked in R697](Yin_R_A0697_v1.md#sources).
For amenability I used the [source inspection in R715](Yin_R_A0715_v1.md#sources-and-limits) of the 23 February 2007 draft of Bekka, de la Harpe and Valette, Theorem G.2.1, Proposition G.2.2(ii)–(iii), Corollaries G.2.3 and G.3.4.
The groups are discrete, so all the subgroups used are closed and every finite set in a directed union lies in one member.
I reused those inspections without a new audit of the original proofs.
This review covers the reductions and their interfaces only and makes no Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Proposal](../../claims/Yin_C_A0784_v1.md#decision-initial) | Whole candidate, logical inputs and limits at the stated blob. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0784_v1.md#statement) | All four equivalences, (1)–(5), generating versus arbitrary pairs, positivity, support and the finite-index trace. |
| [Finding](#finding) | [Scalar](../../claims/Yin_C_A0784_v1.md#putting-a-matrix-into-one-scalar) | Cyclic character orbit, integrality and the trace in (6), including size one. |
| [Finding](#finding) | [Operations](../../claims/Yin_C_A0784_v1.md#a-system-reading-a-finite-list-of-operations) | Order, signs, idle positions, masks and fixed equations (7). |
| [Finding](#finding) | [Kernels](../../claims/Yin_C_A0784_v1.md#excluding-extra-kernels) | Central summand, elimination on its complement, return condition and trace in (8). |
| [Finding](#finding) | [Probability](../../claims/Yin_C_A0784_v1.md#one-fixed-positive-element) | Fixed integral words, both character spaces, augmentation and (9)–(10). |
| [Finding](#finding) | [Two letters](../../claims/Yin_C_A0784_v1.md#two-substitutions-into-pairs) | Word indices, commutator support and one common positive measure. |
| [Finding](#finding) | [First realization](../../claims/Yin_C_A0784_v1.md#preserving-the-finite-subgroup-orders) | Edge injections, two HNN extensions, generation and finite subgroups. |
| [Finding](#finding) | [Second realization](../../claims/Yin_C_A0784_v1.md#realizing-products-of-commutators-in-a-finite-extension) | Difference uniqueness, cyclic supports and simultaneous recovery at zero. |
| [Finding](#finding) | [Bounded torsion](../../claims/Yin_C_A0784_v1.md#failure-with-bounded-torsion) | Fixed witnesses, generation, exact constants in (2) and contradiction to (1). |
| [Finding](#finding) | [Inputs](../../claims/Yin_C_A0784_v1.md#preparing-the-torsion-free-inputs) | Integral reduction, border, markings and finite presentations. |
| [Finding](#finding) | [Amenable groups](../../claims/Yin_C_A0784_v1.md#the-amenable-row) | Tail values, two generators, commutators and preservation of the group class. |
| [Finding](#finding) | [Final extension](../../claims/Yin_C_A0784_v1.md#a-finite-extension-of-polynomial-index) | Tensor trace, odd rotation, doubled action, group structure and (5) against every exponent. |
| [Finding](#finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | Torsion-free matrix assertion and support restriction. |
| [Finding](#finding) | [A0002](../../tasks/Yin_T_A0002_v2.md#contract) | Torsion-free amenable complex domain assertion. |
| [Finding](#finding) | [A0004](../../tasks/Yin_T_A0004_v1.md#contract) | Matrix assertion with finite presentability retained. |
| [Finding](#finding) | [A0005](../../tasks/Yin_T_A0005_v1.md#contract) | Exact bounded torsion lattice and quantifiers. |
| [Finding](#finding) | [C1 v2](../../claims/Yin_C_A0001_v2.md#finite-scalar-descent-and-a-complete-conditional-kernel-witness) | Both directions of the amenable domain equivalence. |
| [Finding](#finding) | [C478](../../claims/Yin_C_A0478_v1.md#a-scalar-with-a-polynomial-coefficient-bound) | Finite group matrix units and summed trace as precedent. |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#the-two-lists) | Vertex injection, torsion, presentations, recovery words and factoring the marked elements. |
| [Finding](#finding) | [C746](../../claims/Yin_C_A0746_v1.md#the-hnn-extension-and-its-kernel) | Applicable normal forms, tree action and fixed vertices. |
| [Finding](#finding) | [C779 tests](../../claims/Yin_C_A0779_v1.md#three-equivalent-tests) | Integral violation from failure of A0005. |
| [Finding](#finding) | [C779 power](../../claims/Yin_C_A0779_v1.md#a-single-direct-power) | Torsion-free transfer with no conjugacy hypothesis. |
| [Finding](#finding) | [C780 fixed matrix](../../claims/Yin_C_A0780_v1.md#one-fixed-matrix-on-two-generators) | Integral word matrix, exact least common multiple and rate for all positive indices. |
| [Finding](#finding) | [C780 cyclic action](../../claims/Yin_C_A0780_v1.md#cyclic-permutation-of-finitely-many-copies) | Denominator adjustment, fixed marking and cyclic index. |
| [Finding](#finding) | [C780 border](../../claims/Yin_C_A0780_v1.md#a-square-submatrix) | Trivial twist, fractional nullity and first input injectivity. |
| [Finding](#finding) | [C780 common input](../../claims/Yin_C_A0780_v1.md#identification-of-a-single-input) | Tensor intersection, dense image and polar supports. |
| [Finding](#finding) | [BHV08 extensions](../../literature/pdf/BHV08--draft-2007.pdf#page=456) | Abelian and finite groups, extensions and directed unions at the recorded draft scope. |
| [Finding](#finding) | [BHV08 subgroups](../../literature/pdf/BHV08--draft-2007.pdf#page=463) | Closed subgroups of discrete amenable groups. |
