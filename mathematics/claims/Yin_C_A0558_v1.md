---
author: Yin
---

# A single finite test for sofic quotients with a positive case of integral ranks

This construction by the main agent for Yin on 14 December 2026 UTC concerns [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract) via [S29](../strategies/Yin_S_A0029.md#mechanism).
The [earlier argument of C555](Yin_C_A0555_v1.md#a-uniform-bound-in-the-halting-case) gave a computable sequence of presentations, with torsion-free subgroups of bounded index in the positive case.
Here a diagonal action retains the generator displacements of a single finitely presented Kazhdan cover.
The positive case uses [C557](Yin_C_A0557_v1.md#statement) and admits a fixed congruence quotient known before the coloring is chosen.

## Statement

For a discrete group \(K\) consider the following rank condition.
For every \(l\ge1\) and every subgroup \(H\) of
\[
                        I+3M_d(\mathbb Z_3),\qquad d\ge1,           \tag{1}
\]
all finite rectangular complex group-ring matrices on \(K^l\times H\) have integral regular rank.
Here the matrix group is taken as discrete, \(H\) may be trivial and the trace on a matrix is the sum of the group traces.

There is an algorithm which, given an empty-input Turing machine \(M\), outputs a finite list \(R\) of words in \(F(a,b)\) and a single word \(w\) there with the following alternatives.

* If \(M\) halts, the equations \(R=1\) and the inequality \(w\ne1\) have a solution generating a **torsion-free sofic group satisfying the rank condition**.
* If \(M\) never halts, there is **no solution in any sofic group**, with or without torsion.

In particular this is a many-one reduction of halting to the existence of a sofic quotient detecting one word, already for presentations on two letters.
The same reduction works with the torsion-free and rank restrictions added on the positive side.
All the positive examples satisfy the omitted-zero determinant lower bound of one on all their finite powers by soficity.
The claim does not say that the group defined by the output presentation is sofic when a detecting sofic quotient exists.

## Argument

### One choice of the vector length

Use the [finite permutation test of C495](Yin_C_A0495_v1.md#a-computable-test-of-the-action-on-a-finite-set) for \(M\), in the notation of [C494, (1)](Yin_C_A0494_v1.md#statement).
It has alphabet \(B\), distinguished \(J\), and a finite nonempty list of alternatives \(\mathcal L\).
Halting gives a finite passing model everywhere with involutive permutations and central \(J\).
Nonhalting excludes passing fractions tending to one.
As in [C555](Yin_C_A0555_v1.md#a-uniform-bound-in-the-halting-case) we use only the weak nonhalting bound on values of finite-dimensional strategies, via [C495 on recovery](Yin_C_A0495_v1.md#recovering-a-quantum-strategy-in-the-limit) and the [BCV24 source inspection](../audits/literature/BCV24/Yin_U001.md#bcv24-u001).

Put
\[
       D=\mathbb Z\langle u,v,x_b\ (b\in B)\rangle,\qquad
       d_0=2+|B|,\qquad H_7={\rm EL}_7(D).
\]
Use the finitely presented group \(\Delta\) mapping onto \(H_7\) in [EJZ10, arXiv v2, Theorem 6.9, pp. 39–40](../literature/pdf/EJZ10--arxiv-v2.pdf#page=39).
Over \(\mathbb Z\) with basis \(1\), the generators are the elementary symbols with entry \(1\) or one of the \(d_0\) indeterminates, and the relations (E1)–(E6) are explicit.
Take the set \(S\) of these letters and their inverses.
The bound of that theorem and Proposition 6.7, (6.6), gives a Kazhdan constant at least
\[
     \frac{1}{6\sqrt{d_0+1}\big(\sqrt{140/3+130}+12\big)}
                        \ \ge\ \kappa_*:=\frac1{200(d_0+1)} .      \tag{2}
\]
Adding inverses does not change the maximum displacement.
For the strict inequality used to obtain this bound on p. 38 use the [cyclic reordering of the three subgroups](../audits/literature/EJZ10/Yin_U001.md#the-order-of-the-three-subgroups) in Corollary 3.3(b).
The printed ordering would give equality in that intermediate test.
The same bound works on every quotient with the images of these generators by pulling back unitary representations.

Choose by integer search a positive even \(a_0\) with
\[
              2\frac{2^{a_0}-1}{2^{7a_0}-1}<\kappa_*^2/4,
                           \qquad r=7a_0 .
\]
Apply [the word prescriptions of C494](Yin_C_A0494_v1.md#words-to-be-used-in-the-coloring-rules) with **seven** blocks of size \(a_0\).
For clarity, send \(u,v\) in the specialization to the cycle on the \(a_0\) slots and the projection on slot zero, and \(x_b\) to the same pullback by \(b\) in every slot.
A generator or its inverse changes only the block at its row index.
The products \(u^i v u^{a_0-j}\) give internal matrix units for \(0\le i,j<a_0\).
Block elementary additions with polynomial entries can be written as words by addition within one root group and commutators through a third index, then lifted to the named generators of \(\Delta\).
This gives every binary elementary addition on two coordinates in different blocks.
One more commutator gives an addition within a block.
The same construction with an extra \(x_b\) gives the additions with the pullback multiplier.
Elimination gives words \(t_U\) for all \(U\in{\rm GL}_r(\mathbb F_2)\).
Pairing the \(r\) slots and using the two-coordinate diagonal formula of C494 gives \(h_b\) acting by the pullback on every slot in the exact model, since there \(b=b^{-1}\).
For the opposite signed letter take the inverse word.

Use the [finite coloring rules in C494](Yin_C_A0494_v1.md#the-finite-list-at-each-pair-of-indices) with these words and seven row blocks.
Use the finite relators of \(\Delta\) and all commutators of its generators with the alphabet \(B\).
Use one letter for each inverse pair in \(S\).
No further relations on \(B\) are used.
This is one computable finite instance.
In the halting case the [binary function table of C494](Yin_C_A0494_v1.md#the-table-of-binary-functions) gives an exact model with acting quotient
\[
                           \Lambda=F(B)\times H_7 .                \tag{3}
\]
Indeed the nonzero vector of differences for \(J\) transforms by invertible binary block additions, and pullback by a generator preserves the individual difference since it commutes with \(J\).
All the tests on the table and on its first coordinate thus work at the new length, and the relators of the cover hold by projection to \(H_7\).

### A finite presentation and the converse for its quotients

Use the construction in [C557](Yin_C_A0557_v1.md#the-relations-and-the-transfer-of-orders).
Here the group \(P\) there can be given by a finite presentation on its displayed generators, allowing additional central letters with their defining relations.
For \(L={\rm EL}_3(\mathbb Z)={\rm SL}_3(\mathbb Z)\) use [the presentation in Felder and Varchenko, FV01, arXiv v1, (26), p. 30](../literature/pdf/FV01.pdf#page=30), attributed there to Milnor.
On generators \(e_{ij}=I+E_{ij}\), take the commuting relations for \(i\ne l,\ j\ne k\) in the pair \(e_{ij},e_{kl}\), the relations \([e_{ij},e_{jk}]=e_{ik}\) for distinct indices and \((e_{13}e_{31}^{-1}e_{13})^4=1\).
For \(N(D_0)\) in C557 take the \(U_i\) on a basis of \(D_0\), the three \(V_i(1)\) and the \(Z\)'s on the same basis.
Make the \(Z\)'s central and the \(U\)'s and the \(V\)'s each commuting within their family.
Set \([U_i(d),V_k(1)]=Z(\delta_{ik}d)\) on basis elements.
Collection into \(V,U,Z\) order gives a normal form, unique by its image in the displayed coordinate law of C557.
Add the prescribed conjugations on these generators by each elementary letter using its integral action and its inverse.
Moving all elementary letters to the right proves the semidirect product presentation by the same normal form.
All the extra relations of C557 are finite.
Write \(w_*=[x,Z(j)]\), with the trivial presentation and trivial word allowed as there for the empty list of patterns.

Suppose a sofic quotient detects \(w_*\).
In the [extraction proof of C557](Yin_C_A0557_v1.md#the-relations-and-the-transfer-of-orders) the finite sets \(Y_n\) are subsets of the original sofic approximation of relative size at least \(1/2-o(1)\).
The permutations on them agree with the original generator permutations except at \(o(|Y_n|)\) vertices.
The same is true of inverse letters and paths of any fixed length, by summing errors over the successive visited vertices.
Thus on the letters of \(\Delta\) the resulting permutations are a sofic approximation of **its image** \(H_0\) in that quotient, including the fixed fraction test for every word nontrivial in the image.
The image may be finite and distinct generating symbols could have the same image.

Use the diagonal image
\[
               H^\dagger=\operatorname{im}(\Delta\to H_0\times H_7)
\]
instead.
This group is infinite, its named generators and their inverses are distinct by projection to \(H_7\), and (2) holds.
The group \(H_7\) is residually finite by reducing integer coefficients and killing all sufficiently long words in the free algebra as in [C494](Yin_C_A0494_v1.md#one-infinite-group-for-all-the-vector-lengths).
Take the product of \(Y_n\) with a finite regular quotient set of \(H_7\) separating every nonidentity word value on the ball of radius \(n\).
Act on the second coordinate through \(H_7\), let \(B\) fix it and pull back all colors from \(Y_n\).
For a fixed word the fraction of points fixed in this diagonal action is the product of the two fixed fractions.
It tends to one precisely for identities in both factors and to zero otherwise.
This proves the required approximation of \(H^\dagger\).
All coloring and commutation errors are unchanged.

Apply [C493](Yin_C_A0493_v1.md#statement) to \(H^\dagger\), with each generator changing at most \(a_0\) entries, the color alternatives in \(\mathcal L\) as positive loops and \(J\) as the single forbidden loop.
Its strict inequality follows from (2) and the choice of length.
Consequently the finite permutation test has passing fractions tending to one.
Hence the machine halts.
In particular no assumption on soficity or residual finiteness of the finitely presented cover \(\Delta\) was made.

### The extra rank condition in the halting case

In (3) let \(\Lambda'\) impose reduction to the identity modulo three at zero free symbols in \(H_7\).
The [three-adic argument of C557](Yin_C_A0557_v1.md#the-specified-acting-group) works with elementary size seven here.
In detail the integer constant term of a finite-order matrix of this kernel is the identity by the level-three calculation, and its first nonzero homogeneous correction could not disappear under a positive power.
Thus the kernel is torsion-free since \(F(B)\) is also torsion-free.
On the truncated word module send each indeterminate to three times left concatenation as there.
This gives homomorphisms to groups of the form (1) separating every finite list of nonidentity values eventually, with the size of the module multiplied by seven.
Include the embeddings of the free group and of \(L'\) of C557 in further diagonal blocks.
The argument applies also to
\[
                            (L'\times\Lambda')^l\times H
\]
for every subgroup \(H\) of (1), by using the identity representation of \(H\) as one more diagonal block.
These products have integral ranks by [JZ19, Corollary 1.2(4)](../audits/literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) on (1) and the [marked rank convergence of C476](Yin_C_A0476_v1.md#statement) on the residually finite images, exactly as in C557.
It suffices everywhere to use finitely generated subgroups of \(H\) by restriction to the finite supports in a test.

Consequently part 2 of C557 applies.
Use its actual [group \(J'\)](Yin_C_A0557_v1.md#the-subgroup-of-bounded-index) inside the group \(J\) of the exact model.
For any additional \(H\) above the [vertex argument of C557](Yin_C_A0557_v1.md#integral-ranks-of-the-vertex-powers) gives the rank conclusion on \((V')^l\times H\).
Indeed the base just treated is sofic and satisfies complex strong Atiyah, and \(H\) acts trivially on the triangular blocks, with no change to the representations detecting the kernel.
Now [replace the vertex factors one at a time](Yin_C_A0557_v1.md#passing-through-the-loops-with-direct-factors), carrying the countable extra \(H\) in \(W_0\).
This gives integral ranks on \((J')^l\times H\).
Thus \(J'\) is torsion-free and sofic and satisfies the rank condition of the statement.

### One system on this subgroup

All the finite quotients used to define \(J'\) are known from the original data.
In the notation of [C557](Yin_C_A0557_v1.md#the-subgroup-of-bounded-index), put
\[
                  E=(L/L')\times(\Lambda/\Lambda').
\]
Both factors can be tabulated by taking the images of their generators and closing under multiplication in the finite matrix groups of sizes three and seven over \(\mathbb F_3\).
For (3) this uses just evaluation at zero followed by reduction modulo three.
The projection \(P\to E\) for the exact model is determined by the same data.
The \(L\)-letters project to the first factor, the letters corresponding to (3) to the second, and the other letters are killed.
If \(\mathcal A\) is empty use the inconsistent single inequality \(1\ne1\) for the output and stop.
Otherwise these prescriptions respect the relators of \(P\) even without a model by (3) of C557 and the projection \(\Delta\to H_7\).
In particular \(w_*\) projects to the identity.

For each generator \(y\) of \(P\) introduce \(|E|\) variables \(f_y(e)\), \(e\in E\).
Insert \((f_y,\bar y)\) into each relator using the multiplication of \(K^E\rtimes E\) with the left translation action, where \(K\) is the group in which the variables will be solved.
Take all coordinate equations in \(K\).
Take the single inequality \(f_{w_*}(1)\ne1\) on the computed coordinate of the distinguished word.
This one finite system is effective.

In the halting case use \(K=J'\).
With a section \(s:E\to J\) taking the identity to the identity, the [section map of C555](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) sends \(q\in J\) to \((f_q,\bar q)\) with
\[
                         f_q(e)=s(e)^{-1}q s(\bar q^{-1}e).
\]
The two middle section factors cancel in multiplication.
Apply this map to the prescribed images in \(J\) of the generators of \(P\).
The inequality holds because the image of \(w_*\) in \(J\) is nontrivial and belongs to \(J'\), and its coordinate at the identity equals that image.
Conversely a solution in any sofic \(K\) gives a homomorphism of \(P\) to the sofic group \(K^E\rtimes E\) detecting \(w_*\), by the same finite-product approximation as in C555.
The converse already proved forces halting.

### Two generators preserving the rank condition

For any torsion-free sofic group \(K\) with the rank condition, the unrestricted wreath product
\[
                     \mathcal W(K)=K^{\mathbb Z}\rtimes\mathbb Z
\]
with translation has all three properties.
For soficity and torsion-freeness use [C555](Yin_C_A0555_v1.md#two-generators-suffice).
For ranks, on \((K^{\mathbb Z})^l\times H\) each finite marking is a marked limit of its projections to finitely many copies of \(K\) with \(H\) unchanged.
Choose those copies to separate each of the required nonidentity elements on successive balls.
The image groups satisfy the rank condition needed for the marking by hypothesis, and are sofic by products and restriction.
Apply [C476](Yin_C_A0476_v1.md#statement) with the [sofic determinant bound](../audits/literature/ES05/Yin_U001.md#es05-u001) to see that the ranks on the limit are integral.
The extension to \(\mathcal W(K)^l\times H\) has quotient \(\mathbb Z^l\).
For example take one infinite cyclic factor at a time.
In [C509, (1)](Yin_C_A0509_v1.md#statement) the rank on an extension by an infinite cyclic group is the limit of successive differences of integral ranks over the kernel.
The entries of the finite sections still belong to its complex group ring.
Thus each extension has integral ranks.

Finally substitute the words of [C555, (5)](Yin_C_A0555_v1.md#two-generators-suffice) for the variables in this system, numbering them \(1,\ldots,m\).
Explicitly use
\[
                   [b^{1-2^i}a b^{2^i-1},a]\qquad(1\le i\le m).
\]
The construction by two shifts there realizes any given tuple in a single copy of \(K\) in \(\mathcal W(\mathcal W(K))\).
The subgroup generated by the two elements inherits the rank condition by restriction.
In the reverse direction a solution in any sofic group after substitution gives the original tuple of values in that same group.
This proves both alternatives.

### Sources and limits

For the single presentation the new external inputs are the numerical inequality of [EJZ10, Proposition 6.7 and Theorem 6.9](../literature/pdf/EJZ10--arxiv-v2.pdf#page=39) in the integer case and the [finite presentation of the three-dimensional group in FV01](../literature/pdf/FV01.pdf#page=30).
The displayed constant and generating symbols in EJZ10 and the full list (26) in FV01 were checked against those editions.
These results are accepted at statement level.
The [attribution in FV01, p. 39](../literature/pdf/FV01.pdf#page=39) is to Milnor's introduction to algebraic K-theory.
The book itself was not needed for this use of (26).
The acting quotient in the exact model uses the elementary group, while the actual sofic approximation on the extracted subset is first for a possibly different image.
The diagonal step accounts for this difference.
The game, approximation and regular rank inputs retain the source limitations of the cited claims.
This result gives a finite test, with no bound on its size intended for practical computation.

## Current assessment

[Selected decision](#decision-reviewed-single-test)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T04:14 |
| status | open |
| reason | The reduction to one finite system, its source constants and all rank conditions await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Single pair on two letters, sofic alternatives, rank condition with extra factors and the determinant bound. |
| argument | [Argument](#argument) | Whole proof including (1)–(3), the diagonal approximation, congruence quotient and both shifts. |
| dependency | [C495](Yin_C_A0495_v1.md#a-computable-test-of-the-action-on-a-finite-set) | Finite permutation test and its converse at the [weak nonhalting threshold](../audits/literature/BCV24/Yin_U001.md#bcv24-u001). |
| dependency | [C494](Yin_C_A0494_v1.md#words-to-be-used-in-the-coloring-rules) | Elementary words, local rules and binary table applied with seven blocks. |
| dependency | [C493](Yin_C_A0493_v1.md#statement) | Recovery of passing fractions from the actual diagonal sofic approximation. |
| dependency | [EJZ10](../literature/pdf/EJZ10--arxiv-v2.pdf#page=39) | Proposition 6.7 and Theorem 6.9 over the integers at size seven, with (6.6). |
| dependency | [FV01](../literature/pdf/FV01.pdf#page=30) | Presentation (26) in the arXiv v1 edition, with the attribution stated there. |
| dependency | [C557](Yin_C_A0557_v1.md#argument) | Heisenberg construction, extraction on a positive proportion, graph and rank comparison with extra factors. |
| dependency | [C555](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) | Section embedding, finite products and two-letter substitution including permanence of soficity. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) | Corollary 1.2(4) for the discrete matrix groups in (1). |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Marked rank convergence on sofic groups. |
| dependency | [C509](Yin_C_A0509_v1.md#statement) | Formula (1) for the ranks on extensions by an infinite cyclic group. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | Integral inequality for sofic groups. |

### Decision reviewed-single-test

| Field | Value |
| --- | --- |
| date | 2026-12-14T04:41 |
| status | proved |
| reason | The diagonal action retains the uniform displacement bound and restores the named generators. Both the finite presentation and the projection to the two congruence groups are computable. The one-coordinate test and shift substitution therefore give one finite pair with the claimed alternatives. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Single pair on two letters, sofic alternatives, rank condition with extra factors and the determinant bound. |
| argument | [Argument](#argument) | Whole proof including (1)–(3), the diagonal approximation, congruence quotient and both shifts. |
| dependency | [C495](Yin_C_A0495_v1.md#a-computable-test-of-the-action-on-a-finite-set) | Finite permutation test and its converse at the [weak nonhalting threshold](../audits/literature/BCV24/Yin_U001.md#bcv24-u001). |
| dependency | [C494](Yin_C_A0494_v1.md#words-to-be-used-in-the-coloring-rules) | Elementary words, local rules and binary table applied with seven blocks. |
| dependency | [C493](Yin_C_A0493_v1.md#statement) | Recovery of passing fractions from the actual diagonal sofic approximation. |
| dependency | [EJZ10](../literature/pdf/EJZ10--arxiv-v2.pdf#page=39) | Proposition 6.7 and Theorem 6.9 over the integers at size seven, with (6.6). |
| dependency | [FV01](../literature/pdf/FV01.pdf#page=30) | Presentation (26) in the arXiv v1 edition, with the attribution stated there. |
| dependency | [C557](Yin_C_A0557_v1.md#argument) | Heisenberg construction, extraction on a positive proportion, graph and rank comparison with extra factors. |
| dependency | [C555](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) | Section embedding, finite products and two-letter substitution including permanence of soficity. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) | Corollary 1.2(4) for the discrete matrix groups in (1). |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Marked rank convergence on sofic groups. |
| dependency | [C509](Yin_C_A0509_v1.md#statement) | Formula (1) for the ranks on extensions by an infinite cyclic group. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | Integral inequality for sofic groups. |
| review | [Independent finding R502](../audits/reviews/Yin_R_A0502_v1.md#finding) | All assertions including the numerical bound after cyclic reordering, the use of the positive fraction in C557 and preservation of ranks including the extra factors. |
| support | [Numerical check](../audits/literature/EJZ10/Yin_U001.md#ejz10-u001) | At size seven the cyclic order of the three subgroups gives the strict inequality in the proof of the stated bound. |
