---
author: Yin
---

# Independent review of the two cyclic coordinates for linear circuits

## Finding

At 2026-12-14T11:23 UTC I independently reviewed for Yin the entire [C599 v1 candidate](../../claims/Yin_C_A0599_v1.md#decision-initial) of 2026-12-14T11:18 UTC.
Its unfiltered Git blob hash was `e328cfcaba5acf127c886bdee6187c04ee17da80`.
I worked in a separate agent context and took no part in developing or repairing the proof.
I received the candidate locator, hash and review assignment without development dialogue, author defenses or prior findings on the candidate.
I formed and reported my initial findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the supporting arguments and the relevant source passages before consulting the project reviews and a format example.

The proof gives one integral word matrix for both size conventions and every representation in (2), with the asserted comparisons at every positive threshold and both trace bounds.
The determinant-class equivalences and the implication from unbounded ratios hold across all discrete groups with torsion allowed.
The argument leaves open the existence of the bounds, their optimal order and the torsion-free questions of A0006.

### Reduction and data coordinates

For the circuit computing \(A\), the \(s\) defining rows and at most \(2s+k\) copy rows give total size at most \(2k+3s\).
Inserting copies immediately after their source makes the auxiliary block triangular with unit pivots.
Each copy has at most its defining occurrence, one use and one successor, including repeated outputs.
On the graph of the resulting calculation the input norm dominates the original norm and the sole surviving output is \(Ax\).
The graph over the original kernel exhausts the enlarged kernel.
The dimension comparison on \([0,u]\) therefore survives subtraction at zero, even at an atom at \(u\).
Identity padding adds only nonnegative counts.
Each signed edge conflicts with at most four others, and completing a matching with zero weights preserves its matrix.
The two alternating colors on each cycle of paired inputs and outputs route one member of each pair into each half, including for parallel edges.
The two simultaneous smaller permutations and the two outside layers give \(2d-1\) layers from the one-bit base case.
Putting each input weight on its selected branch in the first layer gives (2).

The \(X_h\) flip exactly the indicated signs on \(p\), so \(X(v)p_0 X(w)^{-1}\) multiply as matrix units and each diagonal unit has identity coefficient \(1/(2D)\).
The independent \(G\) factor thus gives the summed matrix trace divided by \(2D\).
Projection to the free group on \(a_0,a_1,x\) sends both lists \(c_v,g_vc_v\) to a free basis of their image, since distinct consecutive indices leave nontrivial separators between runs of \(x\).
The labels \(g_v\) centralize \(K_d\), so adjoining \(K_d\) to either subgroup gives a direct product and the list isomorphism fixes it.
Each subsequent HNN extension still contains the original \(K_d\) and free letters.
Simultaneously rotating the signs and flips preserves their commutation relations and fixes \(z\).
The factors \(R^i U R^{-i}\) in (3) act on \(p_v\) by \(a_{v_i}\) in increasing order from left to right.
Thus \(W\) is unitary on \(p\), and \(hCh^{-1}C^*\) gives the specified diagonal there.
The two labels \(1,z\) cancel on \(p\), as required for a zero entry.

### Selection and multiplication

The powers of two satisfy \(J\mid M\), and the two shift actions have orders \(M,J\) because \(\zeta^{M/J}\) has order \(J\).
On \(q\) the exponent of the eigenvalue of \(\zeta\) is odd, so its powers enumerate all \(M\)-th roots without repetition.
The \(J\) powers with indices \(b_0j\) likewise enumerate all \(J\)-th roots.
The conjugation relations give \(U_1 S_1=S_1\zeta U_1\) and \(U_2 S_2=S_2\zeta^{b_0}U_2\), so the shifts advance the two indices independently.
The \(MJ\) joint projections partition \(q\) and have equal trace \(1/(2MJ)\).
Equality of the two eigenvalues selects exactly \(i=b_0j\), proving (4).
For \(J=1\) this gives \(F_0=q\) and \(P_*=E_0\).

For \(0\le m<h\), starting at \(P_0\) gives
\[
 B_0^m P_0=S^m P_0 V_{m-1}\cdots V_0
\]
with the empty product for \(m=0\).
Every starting position reaches the cut within \(h\) steps.
Hence \(q-B_0\) has the stated finite geometric inverse on \(q\), extended by zero off \(q\).
The last \(V\) acts at position \(m\), and after the return shift only \(m=a-1\) survives.
This proves (5) in the given order, including \(a=h\) and \(h=1\).
Taking \(a=d\le M\) computes \(E_0(UR)^d\) at every outer position.

At \(F_j\), writing \(i=b_0j\), the exceptional inner step is \(sv\) between \(i\) earlier factors \(s\) and \(M-1-i\) later ones.
Left multiplication by \(s^{-M}\) therefore gives \(s^{-i}v s^i\), with no commutation of \(s\) past \(v\).
For either modified or unmodified basis the projection to the new free factor is an isomorphism on the subgroup generated by that list.
Each list centralizes \(z\) and intersects its cyclic subgroup trivially.
The cyclic permutation extends by fixing \(z\) and admits its own HNN letter even when the two lists overlap.
Both embeddings persist and \(z\) remains central.
The second output times the adjoint of the first gives \(u_j f_i f_i^{-1}=u_j\) on \(E_0 F_j\).
This cancellation requires no commutation with data coordinates.

There are just four lists of stable letters and one translation list per color.
The varying return shifts, powers and initial list elements are individual marked labels.
The number of letters and operations is therefore fixed even though the ambient groups vary.
After inner evaluation the coefficients on \(F_j\) are supported on \(p E_0\) and use only data operators and \(E_0\), which commute with \(S_2\).
The outer use of (5) takes exactly the first \(t\) factors in chronological order, ignoring the padding and allowing coincident or zero translations and overlapping diagonals.
Summing the five outputs gives \(E_0 F_0\Phi(B)\).
The finite group carrying the two cyclic coordinates is a separate direct factor from the enlarged data group.
Multiplying the two trace factors gives (7) for positive counts, with the complementary zero summand excluded.

### Fixed graph and logarithmic consequences

In the affiliated ring the two relative inverse equations impose \(y\) in the initial support of the operand and prescribe its image as the final support applied to the input.
An auxiliary witness exists throughout that initial support.
The recursion for adjoints reverses products and takes the relative inverse of the adjoint.
It yields a fixed graph system for \(Z\), whose rational denominators can be cleared before adjoining the output row.
If \(P\) projects onto the equation kernel and \(J_y\) selects the output, \(J_y P J_y^*\) is bounded above by \(Z(I+Z^*Z)^{-1}Z^*\) with the same support, since the joint coordinate image on affiliated columns is the full graph.
The spectral comparison inside that support and polar decomposition give the threshold \(u/\sqrt{1+u^2}\).
The restriction of the stacked matrix to \(P\) retains its entire kernel, so subtraction of the zero masses passes this estimate to \(B_y\).
No denominator rescales the output row.
Zero padding preserves positive counts, and right-coset decomposition preserves the spectral laws under the inclusions and the final restriction to the finitely generated marking.
This also permits working with the countable subgroup generated by the expression labels for the affiliated identities when the initial group is uncountable.

Nonnegative integration gives the comparison of \(L\) even at infinity.
The inequalities \(D\le2n\), \(M\le4d\), \(J\le2t\) give \(4DMJ\le64ndt\le128nd^2\), including \(n=1\).
For bounded \(t\) this costs \(O(n\log(2+n))\).
The old factor \(2^m M\) in C482 has order \(d^2\log d\) as \(d\) grows, consistent with the stated improvement.

For unrestricted groups C461 supplies the order-two averaging projection in C448.
The projected free lists and cyclic retractions in the prescribed-distance construction work with torsion.
On an interval of \(j\) open edges the two boundary equations fix the initial second column and test the final output, with no free boundary variables even at \(j=0\).
Summing the possible origin positions counts the whole block trace once with weight \(2^{-j-2}\).
Thus markings with \(L(Y)\ge4^j\) force an infinite logarithmic loss in one matrix by C448 (7), since the fixed scale \(c\) costs at most \((l/2)\log c\).
The positive logarithmic part of every evaluation is at most \(l\log\max(1,\|Y\|_{\ell^1})\) using the formal coefficient sum.
Consequently individual finiteness forces uniform boundedness of \(L(Y)\), giving both estimates for \(A\).
Conversely every integral matrix has a finite circuit by expanding the signed coefficients, so the sparse bound alone implies individual finiteness.

Unbounded ratios in either estimate force unbounded \(L(Y)\) by the same comparisons.
For the resulting divergent matrix with \(N\) inputs and nullity \(\alpha\), C461 uses a supplement of nullity \(N-\alpha\).
The sum of \(b\) independent copies of the averaging projection for the group of order two has kernel probability \(\delta=2^{-b}\).
The intervals \([4\delta,5\delta]\) from C248 v2 and their integer multiples cover each positive target for sufficiently large \(b\).
Zero nullity is immediate from the identity.
Over the trivial edge each fresh cyclic row has rank one on a nonzero scalar support, since a nonzero column gives a nonzero Laurent polynomial.
The two-row formula thus removes one dimension at each of \(N\) steps.
Intersecting the original spectral space through \(v\) plus the supplement kernel with the row kernels costs at most \(N\) dimensions, leaving at least the original mass on \((0,v]\).
The injective Gram matrix retains this bound for \(0<v\le1\) since \(v^2\le v\).
The support subgroup is finitely generated and the construction needs neither a jump nor injectivity of any evaluation of \(Y\).

### Source coverage

I found no unresolved source or attribution issue for these uses.
I checked [Diekert and Weiß, arXiv v3, pp. 23–25](../../literature/pdf/DW13--arxiv-v3.pdf#page=23), especially Corollary 3.9 and Example 3.12 for the successive base injections, and [JZ19, journal pp. 476–479](../literature/JZ19/Yin_U001.md#regular-closure-definitions), especially Propositions 3.2 and 3.4 for the relative inverses and their finite iteration.
I also checked [BBL21, arXiv v2, pp. 6–8](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint) for the trace and meet identities used through C7 v13.
For the trivial edge the full expected support after adding the complementary projection gives an invertible expectation in a finite matrix algebra.
Theorem 3.5(vii) applies with the normalized trace at zero, and taking traces in Theorem 3.2(iv)–(v) gives the same trace identity independently of the misprint in Remark 3.3.
I accept these sources at the indicated statements and applications without a full audit of their proofs.
I checked the omitted-zero convention in [Luc22, arXiv v2, Definition 14.14](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) using nonnegative thresholds.
For attribution I checked [Leiserson, Lecture 17, §3, Theorem 4](https://ocw.mit.edu/courses/6-895-theory-of-parallel-systems-sma-5509-fall-2003/283e951cf53450e9879bc1fd2cf01366_lecture17.pdf#page=3), [Lück, Definition 2.1 and Lemmas 2.2–2.3](../../literature/pdf/Luc02--book-manuscript.pdf#page=86) and [Kakeya, p. 251](../../literature/pdf/Kak14.pdf#page=2).
The project arguments supply the exact layer count, the dimension comparison for nonnegative thresholds and the geometric subsum sufficiency directly.
I used the supporting reviews below only for the unchanged inputs at the stated scopes.
This finding concerns the proof of C599 and does not assess novelty or completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0599_v1.md#decision-initial) | Open decision of 2026-12-14T11:18 UTC and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0599_v1.md#statement) | Both size conventions, unrestricted layers in (2), one fixed template, both comparisons and costs, equivalences and injective Gram consequence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0599_v1.md#argument) | Whole proof of (1)–(7), including every embedding, ordered product, trace, graph system, uniformity implication and converse. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit elimination, matching, routing, matrix units, free lists and logarithmic implication as in [R424](Yin_R_A0424_v1.md#fixed-word-matrix-finding). |
| [Finding](#finding) | [C377 v5](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | DW13 vertex injection for each list and the rotation, within the normal-form scope of [R304 v5](Yin_R_A0304_v5.md#general-prime-finding). |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite equations, rational clearing, common output support and positive spectral counts in (1) there as in [R459](Yin_R_A0459_v1.md#finding). |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) | Integration in (7) there with the fixed scale from the interval construction in [R390](Yin_R_A0390_v1.md#injective-determinants), using C461 for torsion. |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) | Order-two projection, unrestricted embeddings and exact-nullity supplement for the injective Gram conclusion as in [R403](Yin_R_A0403_v1.md#uniform-nullities). |
| [Finding](#finding) | [C447](../../claims/Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances) | Ordered pairs of generators and the retractions used for arbitrary markings. |
| [Finding](#finding) | [C248 v2](../../claims/Yin_C_A0248_v2.md#argument) | Interval weights and integer multiples in (5)–(7), and fresh free rows in (8) as in [R201 v2](Yin_R_A0201_v2.md#all-real-nullities). |
| [Finding](#finding) | [C7 v13](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | The trivial-edge case of (4) for arbitrary vertex groups as in [R20 v13](Yin_R_A0020_v13.md#whole-finding). |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Summed matrix trace, omitted zero and the limits of the unrestricted equivalence. |
