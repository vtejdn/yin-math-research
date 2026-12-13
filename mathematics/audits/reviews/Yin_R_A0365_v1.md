---
author: Yin
---

# Free flags for square-zero matrices and the length of sparse complexes

## Free flags

At 2026-12-13T02:29 UTC a separate agent for Yin reviewed the complete [statement](../../claims/Yin_C_A0423_v1.md#statement) and [argument](../../claims/Yin_C_A0423_v1.md#argument) in the working revision identified by the [decision of 2026-12-13T02:21](../../claims/Yin_C_A0423_v1.md#decision-free-flags).
The reviewer had no part in proof development and received the fixed work, its source references, the assignment and the applicable constraints.
The reviewer formed initial findings from the argument and its mathematical inputs before reading earlier review findings, without consulting drafts, development discussions or an author's defense.

The proof establishes the retraction with both uniform bounds and all the stated consequences and restrictions.
The [zero-divisor question](../../tasks/Yin_T_A0002_v1.md#contract) supplies only a zero product, which puts the corresponding image inside the kernel and gives no reverse inclusion.
The length estimate uses exactness at every internal position.
This finding supports the Claim and leaves Task completion open.

### Equivariant truncation

The finitely many labels generate a countable subgroup even for an uncountable ambient group.
Subgroup inclusion preserves the coefficient identities and extending the split maps preserves the retraction.
For the trivial subgroup the kernel and a complementary complex subspace give two levels, allowing also a zero differential or a zero module.
For an infinite subgroup the graph of left steps has degree at most twice the number of nonidentity labels and the source's left action may be taken by inverse right translations.

In the layered graph a vertex in the original layers has at most \(q\) neighbors from the matrix and at most two along its layer path.
An auxiliary vertex has at most two neighbors along its layer path and two from its label.
Moving along paths permits every generator step.
Removing repetitions and loops preserves connectedness.
Both graphs have finitely many vertex orbits and every connected set of \(n+1\) vertices lies in the radius-\(n\) ball about each of its vertices.
This gives finitely many top orbits and hence finitely many face orbits.
Every smaller nonempty connected set extends to a top set in the infinite graph.

I checked Theorem 2.1, (3.6), Proposition 5.1 and the construction of (6.1)–(6.4) in the 24 September 2026 edition of Ope26g.
The degree bound \(D\ge2\) determines the choice of \(n\) before the approximation parameter varies.
Lemma 6.1 places all labels for each original simplex in one finite set independent of the parameter and of \(\epsilon\).
Subdivision and replacement by vectors of coefficient sum one commute with the augmented differential.
Measure invariance gives equivariance of the integrated map.
Expanding a wedge of probability vectors has total absolute coefficient sum at most one even after collecting signs and discarding repetitions.
Thus Lemma 6.2 and (5.1) give
\[
        \|F_n^\epsilon(\sigma)\|_1
           \le 2^n\int \#(Z_0(x)\cap\sigma)\,d\mu(x)
           \le 2^n C_\sigma\epsilon .
\]
This estimate precedes passage to coinvariants and uses no assertion that a coordinate functional is an invariant cocycle.

The spaces of representative images are finite dimensional.
The boundary equations use finitely many translates, and signed equivariance under each finite setwise stabilizer imposes linear constraints.
The integrated maps witness consistency with the prescribed augmentation.
The projection of this affine solution set onto all top coordinates is affine and closed.
The estimate places zero in that projection, so there is a simultaneous lift with \(F_n=0\) even if no bounded sequence of lower coordinates has been chosen.

### The differential and the finite retract

After deleting the first vertex, all later positions are the positions of the shortened path right translated by \(g_1\), including the output in \(P\).
The diagonal action therefore gives \(s_{j-1}d\).
Deleting the last vertex applies the final matrix step to the output with sign \((-1)^j\).
After an inner deletion the retained positions depend on the missing steps only through \(g_{k+1}g_k\), also when a position carries a layer index.
The missing index is precisely the summation index of \(d^2\).
Expanding every deletion before canceling repeated-vertex terms therefore proves (4) even for paths with repetitions.

The summands of \(D\) anticommute since the boundary lowers the degree and the other sign changes there.
In degree \(j\) the endpoint contribution from \(t_{j+1}\) has sign \((-1)^{j+1}\), which cancels the internal term and leaves \(t_jd\).
At \(j=n-1\) this uses exactly \(t_n=0\).
The degree-zero augmentation kills boundaries from degree one and recovers \(e_b\) on \(t_0(e_b)\).
These checks give \(D^2=0,\ D\circ i=i\circ d,\ pD=dp,\ pi=1_P\).

The stabilizer of a nonempty simplex embeds into its finite permutation group and is trivial in the torsion-free case.
For torsion, normalized antisymmetrization commutes with the boundary since the \(j+1\) insertion positions contribute equally with sign after deletion, changing \(1/(j+1)!\) to \(1/j!\).
Ordered tuples have free action by the first vertex, and the degree-zero augmentation is unchanged.
For either free orbit basis, removing the translate \(g\) from the first tensor factor by \(w\mapsto wg^{-1}\) identifies that orbit summand with \(P_{\mathbb C}\otimes_{\mathbb C} A\).
Right linearity of \(d\) makes the internal map the underlying complex linear operator on the first factor.
A kernel basis followed by a complementary basis gives at most two levels per degree.
All expansions are algebraic, so the finite initial supports close under the strictly descending differential in at most \(2n\) levels with finite branching.
The restricted maps still split.

For a finite nontrivial support subgroup \(H\), adjoining \(\mathbb Z\) makes the graph infinite.
In the first graph the two extra neighbors allow the common degree bound \(2t+2\) for \(t\) distinct labels.
In the layered graph the extra layer still fits \(q+4\).
Projecting \(H\times\mathbb Z\) back to \(H\) preserves the matrix identities and the free levels.
Neither bound requires the number of vertex orbits to be uniform in the matrix size.

### Base change and scalar tests

Extension along any unital ring map preserves the split identities and the triangular basis without flatness.
In the acyclic case \(d(pf-kDf)=kD^2f=0\) by the earlier levels, so one can solve \(dk(f)=pf-kDf\) at each new generator.
The solution extends freely and composition with \(i\) gives (1).
For a nonzero square-zero scalar with \(\ker x=xA\) this gives \(xhx=x\), hence a nonzero idempotent \(xh\) annihilated on the left by \(x\).

Tensoring a coefficient sequence with a free right module is exact.
Changing a lift of a cycle changes its differential by a boundary in the kernel, and a boundary correction to the cycle lifts as a differential.
This construction is natural in both the coefficient and differential module maps.
In the flag the lift can use the same levels as its input and the injection from the kernel is coordinatewise.
Each connecting map thus lowers the available levels by one.
The split maps transport the resulting vanishing for every sequence of \(r\) successive connecting homomorphisms, with no freeness assumption on the coefficient modules.

For the scalar case a cycle \(v\) defines \(B/Bx\to V\) by \(\bar a\mapsto av\).
At each subsequent stage a map lifts from the chosen free cover to the prescribed middle term and induces the next map on kernels.
This proves the universal test for arbitrary starting cycles and every fixed choice of free covers.
The distinguished sequence itself gives necessity.
A lift of \(v_j\) killed by \(x\) exists precisely when the next cycle differs from zero by a boundary in the kernel.
Finite coordinates in the free cover identify this with \(v_j\in R V_j\).
The first two kernels are \(Bx\) and \(L\), each with representative \(x\), so their boundary tests are \(x\in xBx\) and \(x\in xL\).
The next lift test is \(x\in RL\), with finite sums allowed.
These tests also agree for \(x=0\).

At regular representation rank \(1/2\), the range closure of a square-zero scalar is contained in the kernel and both projections have trace \(1/2\) by polar decomposition.
Faithfulness gives equality.
Then \(cx=0\) makes the bounded operator \(c\) vanish on that kernel and \(x(c-1)=0\) gives \(c(c-1)=0\).
The equations exclude both trivial idempotents when \(x\ne0\).
The scalar in the nonempty alternative of [C248 v3](../../claims/Yin_C_A0248_v3.md#statement) can be selfadjoint of nullity \(1/2\) with a finite annihilator.
A nonzero selfadjoint operator cannot itself be square-zero.

### Exactness of rows

Each direct-sum index meets at most one incoming row and one outgoing column, so \(q=2s\) works independently of the length and labels.
One may take \(r=2n\) with \(n\ge n_0(2s+4)\), padding a shorter flag by empty levels.
The products vanish over the original group algebra, whereas exactness of rows is used only over the chosen ring \(B\).
The quotient map on \(L_r\) has kernel \(\operatorname{im}u_r\), and at the following \(r-1\) steps the successive kernels are precisely \(\operatorname{im}u_{r-1},\ldots,\operatorname{im}u_1\) by internal exactness.
The top diagonal tensor is a cycle because the rows of \(X_r\) die in the quotient.
At each step the standard rows lift the preceding coordinates and applying the differential gives the rows of the next matrix in descending order.
The last class vanishes, so its degree-zero coordinate \(X_1\) is the image under \(X_1\) of a column of \(m_1\) elements of \(\operatorname{im}u_1\).
That column stacks as \(H X_1\) with \(H\) of size \(m_1\) by \(m_0\).
This proves \(X_1=X_1H X_1\) without either endpoint exactness assumption.
For the scalar list the annihilator equalities imply both the zero products and internal exactness.
The idempotent \(h x_1\) is nonzero and kills \(x_2\ne0\), which is available since \(r\ge2\).
Adjoints preserve support size and exchange the two annihilator conditions in the same index order.

### The Laurent example

For a positive matrix size, the maps in the proof built from \(e_{i1}\) and \(e_{1i}\) are inverse by the matrix unit identities.
They intertwine the action of \(X\) with left multiplication on columns.
Taking the first corner preserves surjections by taking the corner of each lift, and taking columns preserves exactness coordinatewise.
This verifies the transfer of both vanishing and nonvanishing in (5).

For the central differences \(a=z-1,\ b=w-1\) the ideal is proper and the generators are coprime.
I rechecked the invocation of [C401, (7)](../../claims/Yin_C_A0401_v1.md#testing-a-pure-tensor).
Indeed \(PS\otimes_S SQ\) identifies with \(SQ/(K\, SQ)\) for \(K=\{c\in S:Pc=0\}\).
If \(Pc=0,\ cQ=Q\), comparing coefficients of \(a,b\) modulo \((a,b)^2\) gives \(xc_0=0\) and \(c_0 yx=yx\) for \(c_0=c(1,1)\).
This contradicts \(xyx\ne0\), implied by \(xyxyx\ne0\).
The equations \(XC=X,\ CX=0\) would give just such a \(c=1-C_{22}\).
Thus some length-two composite is nonzero under the stated extra hypothesis.

For (6), specialization at \((2,1)\) is legitimate for Laurent variables over a complex algebra and makes both off-diagonal entries \(x\).
Annihilation becomes entrywise and the upper right entry gives \(x\in R_x L_x\).
Conversely the finite row-column factorization of \(x\) yields \(U'V'=X\).
The nontrivial products in the annihilator checks reduce to \(a^2 xU\) and \(a^2 Vx\), and the other products vanish by the same \(xU=0,\ Vx=0\).
Padding each column and corresponding row in matching positions gives a sum of products in the matrix ring.
The stronger hypothesis \(VU=0\) kills both off-diagonal blocks of \(V'U'\), namely \(a^2VU\) and \(VU\).
For \(Z=UV\) this hypothesis gives \(ZU=VZ=0\).
In the three-level matrices \(D^2=0\) and \(pi=I\).
Both \(Di\) and \(iZ\) are block columns with \(Z\) in the middle and zeros elsewhere, and \(pD=Zp\) is the corresponding block row.
In the signed construction \(U=sv,\ V=r\) satisfy \(VU=rsv=0\).
The identical cancellation applies to any reversed insertion, and the three-level argument survives changing the two central powers.
No implication from \(x\in R_xL_x\) alone to \(VU=0\) is used.

### Source verification and limits

The [independent support review](Yin_R_A0308_v1.md#support-theorem) covers the unchanged geometric proof and Theorem 1.1 in the same 33-page Ope26g edition.
I reused it for those arguments and verified the source interfaces above.
Proposition 5.1 is stated on p. 14 and used in §6 on pp. 18–20.
The [separate corollary finding](Yin_R_A0308_v1.md#torsion-free-consequences) is classified as self-reviewed.
The earlier decision's description of independent coverage must be restricted accordingly.
I checked the required complex case of Corollary 1.2(ii) directly against pp. 3 and 30–31.
By Theorem 1.1 the identity is the only possible surviving class for torsion-free \(G\), so for a scalar idempotent \(e\) its trace equals its augmentation in \(\{0,1\}\).
The element \(a=e^*e+(1-e)^*(1-e)\) satisfies \(a\ge 1/2\) by the norm inequality for \(e\xi+(1-e)\xi\), and \(ae=e^*a=e^*e\).
Thus \(a^{1/2}ea^{-1/2}\) is a projection of the same trace.
The group trace is faithful since a positive square root vanishing at \(\delta_1\) vanishes on all its right translates.
This forces \(e\) to be zero or the unit, which gives each scalar contradiction above.
The exclusion here concerns nontrivial scalar idempotents over the original complex group algebra of a torsion-free group.

Avramov, Buchweitz and Iyengar, arXiv:math/0602344v3, §1.2 and §§2.1–2.2 with Theorem 2.3, give the homology triangle, flag terminology and projective-flag contraction statement.
The differential modules here are right modules, so the opposite ring gives the source convention, and the coefficient homology triangle can be taken over the integers.
The first-corner calculation is the left-module form of the matrix equivalence in Weibel, Chapter 9, Definition 9.5.1 and Proposition 9.5.2, pp. 326–327.
These attributions were checked at statement level and the local calculations were verified directly.
The [C401 review](Yin_R_A0343_v1.md#whole-finding) applies to the unchanged pure tensor and signed example.
The [C248 review](Yin_R_A0201_v3.md#scalar-dichotomy) and [C400 review](Yin_R_A0342_v1.md#controlled-trace) were consulted only for the stated comparisons.
The latter calculation uses a twisted closed path and a trace, whereas (4) retains the two endpoints.
Bondarenko and Juschenko, arXiv:2402.08625v1, treat pairings over \(\mathbb F_2\), with the square-zero automaton on p. 5 and Theorem 4 on p. 6 restricted to invertible \(3\times 2n\) pairings with distinct generators.
The comparison supplies no general signed-pair implication.
I found no missing mathematical premise or unresolved source identification at this scope.
This review does not certify the completeness of a literature search, priority, associated formal code or a new full audit of the cited works.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Free flags](#free-flags) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Free flags](#free-flags) | [Statement](../../claims/Yin_C_A0423_v1.md#statement) | Both bounds for all discrete groups, arbitrary base changes, connecting maps, scalar restrictions, sparse complexes and Laurent limitation. |
| [Free flags](#free-flags) | [Argument](../../claims/Yin_C_A0423_v1.md#argument) | Whole proof including (1)–(6), all group cases, truncation before coinvariants, paths, flags, exactness and source interfaces. |
| [Free flags](#free-flags) | [Initial decision](../../claims/Yin_C_A0423_v1.md#decision-free-flags) | Statement, proof and inputs of the working version dated 2026-12-13T02:21 with the source-scope clarification above. |
| [Free flags](#free-flags) | [Ope26g geometry](../../literature/pdf/Ope26g.pdf#page=18) | Theorem 2.1, pp. 6–7, (3.6), p. 10, Proposition 5.1, p. 14, and §6 through (6.4), pp. 18–20. |
| [Free flags](#free-flags) | [Ope26g scalar result](../../literature/pdf/Ope26g.pdf#page=30) | Theorem 1.1 and Corollary 1.2, p. 3, and the complex scalar deduction in §10, pp. 30–31. |
| [Free flags](#free-flags) | [Source unit](../literature/Ope26g/Yin_U001.md#the-complete-support-proof-mechanism) | Inspected edition, geometric hypotheses and estimate, with the separate scalar scope in the following section. |
| [Free flags](#free-flags) | [Support theorem](Yin_R_A0308_v1.md#support-theorem) | Reused independent verification of the unchanged source geometry and Theorem 1.1 only. |
| [Free flags](#free-flags) | [Torsion-free consequences](Yin_R_A0308_v1.md#torsion-free-consequences) | Prior self-review distinguished from the direct check of the complex scalar consequence here. |
| [Free flags](#free-flags) | [Laurent ideals](../../claims/Yin_C_A0401_v1.md#decision-reviewed-laurent-ideals) | Test (7), nonzero pure tensor with the two central differences, and the signed free-product example. |
| [Free flags](#free-flags) | [Differential flags](../../literature/pdf/ABI07--arxiv-v3.pdf#page=9) | §1.2 on p. 5, §§2.1–2.2 and Theorem 2.3 on pp. 9–10 for attribution and conventions. |
| [Free flags](#free-flags) | [Matrix equivalence](../../literature/pdf/Wei94--chapter-9.pdf#page=27) | Definition 9.5.1 and Proposition 9.5.2, pp. 326–327 of the book, for the explicit matrix corner calculation. |
| [Free flags](#free-flags) | [Scalar dichotomy](../../claims/Yin_C_A0248_v3.md#decision-reviewed-scalar-dichotomy) | Conditional signed selfadjoint witness of nullity one half with a finite annihilator. |
| [Free flags](#free-flags) | [Controlled trace](../../claims/Yin_C_A0400_v1.md#decision-reviewed-controlled-trace) | Twisted rotation and trace comparison only. |
| [Free flags](#free-flags) | [Pairings](../../literature/pdf/BJ24--arxiv-v1.pdf#page=1) | Comparison on pp. 1–6 including the scope of Theorem 4. |
