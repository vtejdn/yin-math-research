---
author: Yin
---
# Independent review of coordinate kernels in finite-index subgroups of Nielsen groups

## Finding

At 2026-12-13T20:07 UTC I independently reviewed the whole [open candidate C487](../../claims/Yin_C_A0487_v1.md#decision-initial) dated 2026-12-13T20:01 UTC for Yin.
The unfiltered Git blob was `5e8d347c8f6d9c4493a27ebd1bcab19f7398330d`.
I was a separate Codex reviewer with no part in developing the proof.
I received the fixed input and review assignment without the development discussion, author defenses or prior findings.
I formed my initial conclusions from the candidate and the cited arguments in C483 and C121 before reading [R425](Yin_R_A0425_v1.md#finding) and [R158](Yin_R_A0158_v1.md#whole-finding) for their coverage and an unrelated review for formatting.
The two dependency files and their reviews were at commit `3833687947ef9c502d7ec4d46f2e643af0dc528e`.

**Conclusion.**
The whole argument establishes the statement for every \(m\ge2\), every finite-index subgroup and every homomorphism on that subgroup, including the formulation for quotients.
The subgroup \(I\) may depend on the homomorphism and the chosen coefficient subgroup \(M\).
The labels share both \([J_c,M]\) and the kernel after dividing each image by its own center.
The proof gives no equality of the individual \(J_c\) in general.

### Transfer between labels

For \(J\trianglelefteq M\), simultaneous conjugation preserves the generators of \(I_J=[J,M]\), and \(I_J\le J\).
Modulo \([I_J,M]\) the values of \([j,\cdot]\) are central for every \(j\in J\).
The commutator identity in C487 makes this map a homomorphism, so perfectness forces \(I_J\le[I_J,M]\).
Normality gives the reverse inclusion.
If \([g,M]\subseteq J\), the same homomorphism argument now works modulo \(I_J\) because \(J/I_J\) is central there.
This second application allows \(g\) outside \(J\).

The restriction of the finite coset action to each \(c(M)\) has trivial image.
The kernel of the full action is contained in \(\Gamma\) and contains every conjugate of every coordinate copy of \(M\).
Thus all the \(U_r\) take values in the domain of \(f\), without a normality assumption on \(\Gamma\).

In C483 the group acts on tuples by precomposition with the inverse automorphism, so \(R_i(g)\) sends \(x_i\) to \(x_i g^{-1}\), hence \(x_i^{-1}\) to \(g x_i^{-1}\).
For \(c=L_i,R_i\) respectively, \(T\) sends \(x_j\) to \(x_i x_j,x_i^{-1}x_j\) when \(b=L_j\), and to \(x_jx_i^{-1},x_jx_i\) when \(b=R_j\).
These are precisely the four permitted transvections on tuples.
Applying \(T^r,b(h),T^{-r}\) successively gives \(z^{-r}h z^r y\) in the signed target coordinate.
Conjugating as on the left of (2) replaces \(z\) in this multiplier by \(gz\) and restores the source coordinate.
The multiplier for \(V_r(g)\) is \((gz)^{-r}z^r\), since the neighboring \(z^s z^{-s-1}\) cancel to \(z^{-1}\) in increasing order of \(s\).
Conjugating the multiplier for \(U_r(h)\) by this product gives exactly \((gz)^{-r}h(gz)^r\).
Evaluation at the identity homomorphism of the free product detects equality of the inverse automorphisms.

For \(g\in I_c\) the image of \(c(g)\) is trivial.
Once the preceding \(r-1\) factors have trivial image, (2) gives commutation of \(f(U_r(g^{-1}))\) with all \(f(U_r(h))\), including at \(r=1\) with the empty prefix.
The map \(f\circ U_r\) therefore kills \([I_c,M]=I_c\).
Choosing \(p\) to be the order of the permutation induced by \(T\) puts \(T^p\) in \(\Gamma\) independently of \(h\).
Conjugation inside \(\Gamma\) yields \(I_c\le J_b\), hence \(I_c=[I_c,M]\le I_b\).
The reverse pair gives equality, and an intermediate index exists even for \(m=2\).

Since \(f_c\) maps onto \(Q_c\), centrality there tests exactly \([g,M]\subseteq J_c\).
The second commutator argument makes this equivalent to \([g,M]\subseteq I\), the test for \(gI\in Z(M/I)\).
If any \(J_c=M\), perfectness forces \(I=M\), which also covers trivial images.
Pulling a finite-index subgroup back under a surjection preserves its index, and the composite map has exactly the required coordinate restrictions.

### The augmentation kernel and the two LEF obstructions

The common additive kernel \(D\) of the root maps in C483 exists for every finite image.
Conjugation by elementary transpositions identifies the kernels in characteristic two, and placing the kernel entry in either slot of the distinct-index commutator gives both ideal inclusions.
Detection of the marked word is unnecessary for these steps.
For proper \(D\), the finite unit group of the quotient ring receives only the trivial map from \(P\).
Thus \(D\) contains every \(p-1\), also for the full ring, and their linear span is the augmentation ideal.
With \(s\) the section by constant matrices, \(\theta=\theta\circ s\circ\epsilon_*\) follows on the elementary generators and hence throughout \(G\).
Row additions and their products giving row interchanges suffice over \(\mathbb F_2\), so the section is defined on the entire indicated special linear group.
For any finite-index \(L\le K_0\), the action on \(G/L\) is finite and kills \(K_0\).
The stabilizer of the coset \(L\) then forces \(K_0=L\).

The unit and a finite symmetric generating set of \(P\) generate the group algebra as a ring.
Addition and the root commutator generate all elementary matrices from the corresponding finite list.
For a word in \(K_0\), the initial and final prefix representatives are both \(1\), so the products of \(t s (t')^{-1}\) telescope to the word with every factor in \(K_0\).
Any nontrivial finitely generated abelianization would have a nontrivial finite quotient.
This proves perfectness of \(K_0\) and applies also to \(P\).
In the induction of C121 with \(G,K_0\), displacement squared is the average of the squared displacements by the finitely many subgroup elements from \(s^{-1}r=r'v\).
Almost invariant unit vectors therefore induce almost invariant unit vectors, and a nonzero invariant function is constant with nonzero \(K_0\)-fixed value by covariance.

The two overlapping diagonal matrices constructed in C483 have commutator \(d([x,y])\), so perfectness puts all \(d(P)\) in \(G\).
The group basis gives injectivity and augmentation gives \(d(P)\le K_0\).
Both choices of \(M\) consequently meet the hypotheses.
For \(M=K_0\), noncentrality of the image of \(d(w)\) propagates for that same \(w\).
Mere nontriviality makes the image of \(d(P)\) a nontrivial perfect group, so some \(d(p)\) has noncentral image.
This \(p\) is chosen before varying \(b\) and survives in every \(Q_b/Z(Q_b)\), hence also in \(Q_b\).
The prefix test of C483 works for any word representing this \(p\).
Including the identity, generators, inverses and prefixes of the relators and this word in the image forces a partial embedding to give a finite group satisfying the relators and detecting \(p\).
This contradicts the finite quotient hypothesis in both cases.
For \(H_m\), survival of \([d(w),e_{12}(1)]\) in the ambient coordinate ensures survival of \(d(w)\) on restriction because every finite-index subgroup contains the image of \(K_0\) in each coordinate.
The argument needs no membership of \(e_{12}(1)\) in \(K_0\).

### Source scope and limits

I found no missing mathematical premise or substantive source issue.
I checked [EJZ10, arXiv v2, Theorem 1.1, p. 1](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) for the finitely generated unital associative ring above at rank three.
I also checked [BW15b, arXiv v3, Theorem A, p. 2](../../literature/pdf/BW15b.pdf#page=2) on proper finite-index subgroups of finitely presented groups.
I accept those statements at the indicated scopes without auditing the source proofs.
For the existence of the single marked presentation and detecting quotient I rely on C483, part 3, with R425's coverage of its construction.
Only the finite-transversal argument of C121 reviewed in R158 is used here.
For comparison, [DW13, arXiv v3, Corollaries 3.20–3.21, p. 31](../../literature/pdf/DW13--arxiv-v3.pdf#page=31) give the classical Schreier finite-generation conclusion by taking the preimage of \(K_0\) in a finite-rank free group mapping onto \(G\), then projecting a finite basis.
C487 supplies its own direct calculation.
This review of exact homomorphisms gives no estimate on intersections of components in approximate actions and leaves [A0007](../../tasks/Yin_T_A0007_v1.md#contract) open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0487_v1.md#statement) | All ranks from two, finite-index restrictions and quotients, common commutators and central kernels, both coefficient subgroups and both LEF obstructions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0487_v1.md#argument) | Whole proof including (1), the four signed actions in (2), induction, the augmentation kernel and the marked word application. |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0487_v1.md#decision-initial) | The open candidate and its declared inputs at the inspected revision. |
| [Finding](#finding) | [C483](../../claims/Yin_C_A0483_v1.md#decision-reviewed-nielsen-quotient) | Coordinate conventions, tuple faithfulness, common kernels in the full group, the finite quotient test, elementary generation, property (T), the marked presentation, its diagonal embedding and finite prefix test. |
| [Finding](#finding) | [C121](../../claims/Yin_C_A0121_v1.md#decision-property-t-bending-test) | Finite-index induction for property (T) with ambient group \(G\) and subgroup \(K_0\). |
| [Finding](#finding) | [EJZ10](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) | Theorem 1.1 for the elementary group over the group algebra in C483. |
| [Finding](#finding) | [BW15b](../../literature/pdf/BW15b.pdf#page=2) | Theorem A underlying the existence argument in C483. |
| [Finding](#finding) | [DW13](../../literature/pdf/DW13--arxiv-v3.pdf#page=31) | Comparison with the free group case of the Schreier formula for finite generation only. |
