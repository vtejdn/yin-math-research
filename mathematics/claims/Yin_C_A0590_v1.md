---
author: Yin
---

# Finitely presented nonsofic groups with the determinant bound, integral ranks and a polynomial word problem

The main agent for Yin developed this argument on 14 December 2026 UTC for [S32](../strategies/Yin_S_A0032.md#a-finitely-presented-replacement), [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0004](../tasks/Yin_T_A0004_v1.md#contract).
The [separation in C580](Yin_C_A0580_v1.md#statement) gave a recursively presented group with a polynomial word algorithm.
The [new finite presentations in C586](Yin_C_A0586_v1.md#statement) and the [whole-group approximation in C588](Yin_C_A0588_v1.md#statement) allow a separate construction entirely within finitely presented groups.
We keep one short test word while moving the rest of the [two-generator construction of C589](Yin_C_A0589_v1.md#statement) far enough away to absorb the preparation cost.

## Statement

### A single group

There exists a **two-generator finitely presented torsion-free nonsofic group** \(G\) with deterministic polynomial-time word problem such that for every \(b\ge1\)
\[
 \begin{aligned}
           \mathcal P_{G^b}(A)&\ge0
                       &&(A\in M_n(\mathbb Z[G^b]),\ n\ge1),\\
           \operatorname{rk}_{G^b}(B)&\in\mathbb Z
                       &&(B\in M_{j,k}(\mathbb C[G^b]),\ j,k\ge1).
 \end{aligned}                                                       \tag{1}
\]
Use the regular trace summed on matrix diagonals, left convolution, rank of the closed range and the integral of the logarithm over **positive** singular values for \(\mathcal P\).
In particular the division closure of \(\mathbb C[G^b]\) in the affiliated algebra is a division ring.
The infinite order word
\[
                        w=[b_0^{-1}a b_0,a],\qquad [x,y]=xyx^{-1}y^{-1}
                                                                      \tag{2}
\]
in its two generators \(a,b_0\) is killed in every sofic quotient, with or without torsion.

### A uniform family

Fix a standard effective enumeration \((M_i)_{i\ge0}\) of empty-input machines.
One can compute from \(i\) a finite presentation on \(a,b_0\) for a torsion-free group \(G_i\) satisfying (1) and having the following properties.

* There is **one** deterministic word algorithm taking polynomial time in the binary length of \(i\) plus the explicit word length, without having to read the whole presentation.
* The word (2) has infinite order in every \(G_i\), and every finite quotient kills it.
  We have
  \[
       M_i\text{ halts}
        \quad\Longleftrightarrow\quad G_i\text{ is sofic}
        \quad\Longleftrightarrow\quad
           w\text{ survives in some sofic quotient of }G_i.            \tag{3}
  \]
  In the positive case the quotient may be taken torsion-free with the image of \(w\) of infinite order.
* The marked groups converge effectively to one torsion-free sofic group as \(i\to\infty\).
  The word (2) has infinite order in the limit as well.

Consequently even with both a finite presentation and a polynomial word algorithm supplied, there is no algorithm that halts exactly on the nonsofic groups among these inputs.
The same is true for recognition that all sofic quotients kill the fixed word (2).
The construction proves existence and gives terminating algorithms for the presentations.
It does not give a feasible size bound on the resulting finite presentations or assert that the index-to-presentation map runs in polynomial time.
The \(\Pi^0_2\) hardness for recognizing soficity of subgroups in [C580](Yin_C_A0580_v1.md#complexity-of-detection-and-of-subgroup-soficity) concerned a different problem.
Here the set of indices in the positive case of (3) is exactly the ordinary halting set.

### Products, wreath products and rational evaluations

Each nonempty finite direct product of the \(G_i\), allowing different indices and repetitions, satisfies both assertions of (1).
The assertions remain true after multiplying such a product by any group whose every finite multiplication table embeds in some \(I+3M_d(\mathbb Z_3)\), with \(d\) allowed to vary, in the [sense of C559](Yin_C_A0559_v1.md#statement).

Let \(\mathcal L\) consist of groups built in finitely many steps from the \(G_i\) by nonempty finite direct products and the operation
\[
               P\longmapsto J\wr P=J^{(P)}\rtimes P
\]
for a finite cyclic or infinite cyclic \(J\), using the left translation action and the restricted base.
Every \(P\in\mathcal L\) satisfies \(D(P)\), the first assertion of (1) on the single group \(P\), also after multiplication by any sofic group.
In particular for each prime \(p\) the [two rational evaluation rings of C587](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse) on \(P\) are isomorphic by evaluation of the same expressions.
For a row \(B\), square \(A\) and column \(C\) over \(\mathbb ZP\), with \(A\) invertible modulo \(p\), if \(BA^{-1}C\) modulo \(p\) has support size \(s\ge1\), then the affiliated evaluation has rank at least \(1/(2s-1)\).
Every group in \(\mathcal L\) has stably finite group algebra over every field.
No assertion of integral ranks on the entire class \(\mathcal L\) is intended.

The family can also be chosen to avoid any **one prescribed computably enumerable list** of forbidden finite marked word patterns that are impossible in all two-marked sofic groups.
The resulting family may depend on the list.
The conclusions separate several conditions from soficity, and leave the universal bounds and ranks in the three indicated Tasks open.

## Argument

### Making the word uniform

We first give an effective construction from any family of the input groups \(K\) of C589, indexed by a pair \((x,i)\) of natural numbers.
Assume a terminating preparation produces a finite presentation, a word algorithm, an integer \(c_{x,i}\ge1\) and an ordered marking \(h_1,\ldots,h_m\) with \(h_1\) of infinite order.
The word algorithm takes at most \(c_{x,i}(N+1)^d\) steps with a common constant \(d\) on words of length \(N\).
We allow the preparation to take arbitrarily long.
The inputs used below meet these hypotheses even before the special program \(x\) has been chosen.

Choose a fixed deterministic implementation of the preparation including writing the marking, the algorithm description and a unary string of length \(c_{x,i}\).
Include a delay of at least \(i+1\) steps.
Let \(T=T(x,i)\) be its exact running time, chosen so that \(T\ge m,c_{x,i},i+1\).
In particular this preparation does not include computing the two-generator presentation or the positions below.
Use \(W(K)\) of [C589 (2)](Yin_C_A0589_v1.md#making-each-generator-a-commutator), with generators \(u,v_1,\ldots,v_m\) satisfying \([v_j,u]=h_j\).
Let \(D_0=2(m+1)\), \(L=2D_0^2+1\) and \(P_0=100(T+1)\).
Use the following \(D_0\) positions instead of those in C589.
\[
      p_1=0,\qquad p_2=1,\qquad
      p_{j+2}=P_0(Lj+j^2) \quad (1\le j\le D_0-2),
      \qquad M=4p_{D_0}+1.                                         \tag{4}
\]
Place the list \(u,v_1,\ldots,v_m\) twice in order on the cyclic set of size \(M\).
The resulting element is \(a\), and the translating element \(b_0\) generates an infinite cyclic group as in [C589 (3)](Yin_C_A0589_v1.md#a-finite-cyclic-set-of-coordinates).
Denote the two-generated subgroup by \(G(x,i)\).

The nonzero ordered differences are distinct.
For the positions other than \(1\), divide by \(P_0\) and apply the estimate of C589 also allowing the index zero.
The differences involving \(1\) have residues \(1\) or \(-1\) modulo \(P_0\), with distinct values for either sign.
Since the absolute differences are less than \(M/2\), this proves the assertion modulo \(M\).
All positions except the first two have cyclic distance at least \(P_0-1\) from every other position.
The two occurrences of every letter again supply surjection onto every pair of coordinates.
These are exactly the features required for the finite presentation in C589, using [BHMS13, Theorem 3.7](../literature/pdf/BHMS13--arxiv-v1.pdf#page=15).
All the embedding, soficity and mixed rank arguments there apply to (4), with the changed length bound for the embedding words allowed here.
Crucially (2) always gives \(h_1\) at position zero, by the first two positions.

### The two visible letters on short words

Let
\[
           W_*=\langle u,v\mid [u,vuv^{-1}]=1\rangle .
\]
This is (2) of C589 for the infinite cyclic group with its generator, since that generator is \(vuv^{-1}u^{-1}\).
In particular \(W_*\) is torsion-free and sofic, and \([v,u]\) has infinite order.
The subgroup on \(u,v_1\) of every \(W(K)\) is precisely a copy of \(W_*\).
Indeed the vertex subgroup \(\langle h_1\rangle\times\langle u\rangle\) contains the two associated subgroups for \(v_1\).
A reduced HNN word on this smaller vertex with \(v_1\) remains reduced on the larger vertex, since membership in these same subgroups does not change.
The further letters embed the preceding group by HNN normal form.
This proves the assertion, including the case of the cyclic substitute used below.

Take the marked group \(G_*\) inside \(W_*^{(\mathbb Z)}\rtimes\mathbb Z\) with generator \(a\) equal to \(u\) at zero, \(v\) at one and identity elsewhere, and \(b_0\) the shift.
It is torsion-free and sofic by [C555](Yin_C_A0555_v1.md#two-generators-suffice) and restriction to a subgroup.
The commutator (2) has the value \([v,u]\) at zero and is trivial elsewhere.
The word problem is polynomial by moving the shifts to the right, testing displacement and testing the remaining coordinate words by the [word algorithm of C589](Yin_C_A0589_v1.md#making-each-generator-a-commutator).

For a word of length \(N<T\) its value is the identity in \(G(x,i)\) exactly when it is the identity in \(G_*\).
Indeed moving the shifts to the right, their total must be zero in either case.
The shifts of individual occurrences of \(a^{\pm1}\) have absolute value at most \(N\).
The first two positions with their translates occupy the interval \([-N,1+N]\), embedded without identifications in the cyclic set.
The remaining positions with their translates are mutually separated from these and from each other, except for repetitions of the same translate of the same position.
Triviality in the first interval is the test in \(G_*\).
It forces the signed exponent sum at each translate of \(a\) to vanish.
Indeed in the corresponding coordinate apply the homomorphism \(W_*\to\mathbb Z\) sending \(u\) to one and \(v\) to zero.
Consequently all the isolated coordinates also vanish.
This proves the equivalence and the effective convergence since \(T\ge i+1\).

For the uniform algorithm simulate the preparation for at most \(N\) steps.
If it has not finished, use the preceding short word test.
Otherwise \(m,c_{x,i},T\le N\) and (4) gives \(M\) bounded by a fixed polynomial in \(N+1\).
Use the coordinate algorithm of C589.
Its calls to the input word algorithm on lengths at most \(N^2+N\) have a uniform polynomial bound, since the preparation has finished and the common exponent is fixed.
All descriptions produced within \(N\) steps can be interpreted with polynomial overhead by explicitly scanning the finite transition table for each simulated step and using tapes of length at most the initial length plus the elapsed time.
The same procedure simulates the truncated preparation with input length including the binary lengths of \(x,i\).
Thus the running time is polynomial in \(N+1\) and those binary lengths, including the case \(N=0\).
The terminating computation of the finite presentation from (4) is separate.

### Simultaneous tests with finite presentations

We describe the preparation without making any halting decision.
Use a standard enumeration of programs on pairs of natural numbers.
For \(x,i\) form a code \(e(x,i)\) of the empty-input machine that runs program number \(x\) on \((x,i)\).
This is a fixed algorithm on codes.

Run the terminating preparation of [C586](Yin_C_A0586_v1.md#statement) for \(e(x,i)\).
If its pruned test is empty, record the flag and use an infinite cyclic group with its generator as a temporary input for the construction above.
Otherwise take \(\widehat K_{e(x,i)}\) of C586, listing \(\widehat\omega_{e(x,i)}\) first among its generators.
It is torsion-free with this first generator of infinite order.
The effective presentation and the uniform exponent for the word algorithm are part of C586.
These computations use the program **code**, including the finite coloring test of [C585](Yin_C_A0585_v1.md#conclusions).
In particular neither the clock used in (4) nor the word algorithms have to wait for the encoded machine to halt.
This gives \(G(x,i)\) for every \(x,i\).

For each \(x\) let \(\mathcal E(x)\) be the disjunction of the following three conditions, with the optional fourth condition when a forbidden list is supplied.

1. Some flag occurs.
2. On some nonempty finite direct product of the \(G(x,i)\) with repetitions, the determinant test fails, or the complex rank test fails with one of the additional subgroups of \(I+3M_d(\mathbb Z_3)\).
3. On some group built as in \(\mathcal L\) from this family, the determinant test fails.
4. Some \(G(x,i)\) exhibits one of the prescribed forbidden patterns.

The determinant test on a group is \(D\) there.
For the rank test use all rectangular complex matrices with the stated product trace.
In item 2 it suffices to consider subgroups of the specified three-adic matrix groups, before passing to the local embeddings.

There is a single semidecision of \(\mathcal E(x)\).
For items 1 and 4 use the terminating preparations and the word tests.
Item 2 is exactly the [simultaneous test of C580](Yin_C_A0580_v1.md#testing-a-family-simultaneously).
For clarity, that test enumerates products, integral matrices and polynomial majorants of the logarithm with zero omitted.
Any negative trace found rejects the determinant assertion.
If the determinant assertions hold, they also hold with an extra sofic factor by [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions).
In that case enumerate the finite three-adic patterns and the rational intervals for nullities of the multiplication representations of algebraic coefficient matrices.
Every required rank failure is detected by a violation of the divisibility test there, including a failure with complex coefficients by [C476](Yin_C_A0476_v1.md#statement).
When a determinant assertion fails we already have rejection of the conjunction, so the use of this implication causes no false result.
For item 3 we can uniformly list the expressions building the groups.
All have computable finite markings and uniform word algorithms.
On a wreath product keep the finite list of lamp values at sites in the preceding group and collect equal sites by its word algorithm.
The cyclic base operations are explicit.
The same [rational majorants of C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) therefore semidecide a determinant failure here as well.
Dovetail all the tests.
Nothing in this procedure asks whether a given input is sofic.

Let \(d_*\) be the number of the following program on \((x,i)\).
Run \(M_i\) and the semidecision of \(\mathcal E(x)\) in parallel, and halt as soon as either halts.
The preceding algorithms are specified for all \(x\) before choosing this program.
In particular
\[
            e(d_*,i)\text{ halts}\ \Longleftrightarrow\
                         M_i\text{ halts or }\mathcal E(d_*).            \tag{5}
\]

Suppose \(\mathcal E(d_*)\) held.
Then all \(e(d_*,i)\) would halt and no flag would occur by C586.
Every input would have the exact finite coloring of the required action.
By [C588](Yin_C_A0588_v1.md#statement), **all** the input groups \(\widehat K_{e(d_*,i)}\) would be sofic and satisfy the mixed integral rank assertion required by C589.
Thus all \(G(d_*,i)\) would be sofic, and all their finite products would have the rank and determinant assertions by [C589](Yin_C_A0589_v1.md#mixed-products-in-the-sofic-case).
Also every constructed group in item 3 would be sofic.
For the finite cyclic base use [the finite permutation argument of C587](Yin_C_A0587_v1.md#finite-cyclic-coordinates).
For an infinite cyclic base, on each finite test reduce all the finitely many integer lamp values, including the values in differences, modulo a sufficiently large integer so the nontrivial differences stay nontrivial.
The top is unchanged and the test then embeds into one with finite cyclic base.
This gives the required approximation, and products use products of permutation models.
By [Elek and Szabó, Theorem 5](../audits/literature/ES05/Yin_U001.md#es05-u001), item 3 cannot hold.
By the stipulated soundness of the optional list, item 4 cannot hold either.
This contradicts \(\mathcal E(d_*)\).

We conclude that \(\mathcal E(d_*)\) is false.
Take \(G_i=G(d_*,i)\).
Items 2 and 3 supply the stated bounds on the selected groups even when some of the machines do not halt.
This use of the positive case does not infer a mixed rank theorem from separate theorems on the individual groups.
For the extra groups with finite table embeddings, the [last step in C580 after (4)](Yin_C_A0580_v1.md#testing-a-family-simultaneously) applies unchanged.
On any finitely generated part of the extra group approximate increasing word balls in the indicated matrix groups.
These approximants are sofic by finite reduction and so is the limit by the finite tests.
All products with the selected group have a common determinant bound by C559, so complex rank convergence gives the required integral values by C476.
The determinant assertion for all the groups of \(\mathcal L\) times arbitrary sofic groups is the same product theorem of C559.

### Detection with the fixed word

By (5) the actual machine at \(e(d_*,i)\) now halts exactly when \(M_i\) halts.
In the positive case the whole group \(G_i\) is sofic by C588 and C589.
Taking the identity map detects (2).
In the other case every homomorphism of \(\widehat K_{e(d_*,i)}\) to a sofic group kills the first generator by [C586](Yin_C_A0586_v1.md#detection-forces-a-coloring).
By restriction to its embedded copy every such map from \(G_i\) also kills (2).
The element has infinite order, so the group cannot be sofic.
This proves (3).

In every case the element \(Z(j)\) of [C586](Yin_C_A0586_v1.md#the-loops-and-the-doubling-automorphism) is conjugate to its square in \(\widehat P_{e(d_*,i)}\).
Its order in every finite image is odd, since squaring must preserve that order.
The letter \(x_0\) commutes with \(Z(2j)=Z(j)^2\), so in any finite image it commutes with \(Z(j)\) itself.
Thus \(\widehat\omega_{e(d_*,i)}=[x_0,Z(j)]\) dies there.
A homomorphism of the finite-index subgroup \(\widehat K_{e(d_*,i)}\) to a finite group has kernel of finite index in the whole group.
The action on cosets of this kernel has kernel contained in it.
Consequently the indicated commutator dies also under the original homomorphism of the subgroup.
This proves the finite quotient assertion by restriction from \(G_i\).

A recognizer for either of the two negative conditions, even with the two sets of data in the statement, would semidecide nonhalting on empty input.
Both the finite presentation and a name for the polynomial word algorithm are computable from \(i\), with \(d_*\) fixed.
Nonhalting is not computably enumerable by the [diagonal argument of C495](Yin_C_A0495_v1.md#the-sofic-radical-is-not-computably-enumerable).
This proves the recognition assertion.
The effective convergence and the word length bound were proved directly from (4).
For the single group in the statement take any explicit machine with an infinite loop in the given enumeration, with the optional list empty.
The [division ring criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) applies to all its powers by (1).

### Evaluation at every prime

For each \(P\in\mathcal L\), both \(P\) and the wreath products in [C587 (2)](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse) again belong to \(\mathcal L\).
Thus the isomorphism, the quantitative assertion and stable finiteness in positive characteristic follow from [C587](Yin_C_A0587_v1.md#quantitative-comparison-and-consequences).
In characteristic zero the finitely many field elements occurring in a proposed failure generate a field embeddable in \(\mathbb C\).
Indeed send a finite transcendence basis to algebraically independent complex numbers and extend through the finite algebraic extension.
For the existence of the complex tuple, a field finitely generated over \(\mathbb Q\) is countable and has only countably many algebraic elements in \(\mathbb C\), so induction suffices.
Now use the faithful group-ring representation in the finite matrix von Neumann algebra, where a square left or right inverse is two-sided by equality of the two support traces.
This gives stable finiteness over all fields.

The finite presentation assertion uses the algorithm of BHMS13 at the scope stated in C589.
The source qualifications for the finite coloring reduction are those of [C585](Yin_C_A0585_v1.md#statement), [C586](Yin_C_A0586_v1.md#sources-and-limits) and [C588](Yin_C_A0588_v1.md#sources-and-limits), including the [weak nonhalting threshold of BCV24](../audits/literature/BCV24/Yin_U001.md#bcv24-u001).
We need no exact level of the first successful finite Kazhdan test and do not claim to have executed that search.
There is no assertion of a logarithmic lower bound for matrices over arbitrary torsion-free groups.

## Current assessment

[Selected decision](#decision-reviewed-finite-presentation-separation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T09:59 |
| status | open |
| reason | The finite presentations and common word algorithm, simultaneous tests and both directions of the soficity criterion await independent whole-chain review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All group properties, the fixed word, the uniform algorithm, finite presentations and recognition, mixed and iterated products and optional forbidden tests. |
| argument | [Argument](#argument) | Whole argument including (1)–(5), the short and long word tests, simultaneous semidecision, absence of flags, the two types of quotients and the limits of the construction. |
| dependency | [C585](Yin_C_A0585_v1.md#decision-reviewed-nielsen-action) | Effective fixed group and coloring test from the machine code. |
| dependency | [C586](Yin_C_A0586_v1.md#decision-reviewed-finite-coloring-graphs) | Presentation and word bounds, marker order, finite index, halting case and restriction in the nonhalting case. |
| dependency | [C588](Yin_C_A0588_v1.md#decision-reviewed-mixed-finite-graphs) | Whole-group soficity and integral ranks on mixed products when the prescribed exact coloring exists. |
| dependency | [C589](Yin_C_A0589_v1.md#statement) | Cyclic HNN extensions, two-letter subgroup, presentation algorithm on the translates, word tests and preservation of the mixed assertions in the sofic case. |
| dependency | [BHMS13](../literature/pdf/BHMS13--arxiv-v1.pdf#page=15) | ArXiv v1, Theorem 3.7 for the translated tuples at the spacings of (4). |
| dependency | [C377 v5](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | HNN normal form and the smaller vertex on two infinite cyclic factors. |
| dependency | [C555](Yin_C_A0555_v1.md#two-generators-suffice) | Soficity and torsion-freeness of the ambient shift for the marked limit. |
| dependency | [C580](Yin_C_A0580_v1.md#decision-reviewed-simultaneous-detection) | Effective rejection tests on products and transfer to finite tables, also [the test formulas in C575](Yin_C_A0575_v1.md#effective-tests-and-the-universal-marked-quotient). |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Determinant bound with arbitrary sofic extra factors, effective three-adic patterns and rank divisibility on algebraic coefficients. |
| dependency | [C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Rational polynomial tests of the integral determinant bound with the kernel omitted. |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Complex rank transfer on products with a common determinant bound. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | Theorem 5 on the regular logarithmic determinant with the kernel omitted. |
| dependency | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Polynomial residues and stable finiteness via finite cyclic wreath products, also the finite permutation construction. |
| dependency | [C495](Yin_C_A0495_v1.md#the-sofic-radical-is-not-computably-enumerable) | Nonenumerability of the complement of the halting set. |
| dependency | [L1](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Equivalence of the rank and division ring conditions for torsion-free groups. |
| support | [BCV24 U001](../audits/literature/BCV24/Yin_U001.md#bcv24-u001) | Weak bound in the finite verifier input and the limits of the source inspection. |
| support | [Hun74](../literature/pdf/Hun74.pdf#page=286) | V, Theorem 3.8 on extending field embeddings for characteristic zero, as [checked in R527](../audits/reviews/Yin_R_A0527_v1.md#finding). |

### Decision reviewed-finite-presentation-separation

| Field | Value |
| --- | --- |
| date | 2026-12-14T10:19 |
| status | proved |
| reason | The finite graph construction and the two-generator embedding preserve both regular estimates in the halting case. The diagonal program then forces the estimates on all the selected groups and the additional tests while retaining the prescribed halting behavior. The two adjacent positions give the common word and the short input algorithm. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All group properties, the fixed word, the uniform algorithm, finite presentations and recognition, mixed and iterated products and optional forbidden tests. |
| argument | [Argument](#argument) | Whole argument including (1)–(5), the short and long word tests, simultaneous semidecision, absence of flags, the two types of quotients and the limits of the construction. |
| dependency | [C585](Yin_C_A0585_v1.md#decision-reviewed-nielsen-action) | Effective fixed group and coloring test from the machine code. |
| dependency | [C586](Yin_C_A0586_v1.md#decision-reviewed-finite-coloring-graphs) | Presentation and word bounds, marker order, finite index, halting case and restriction in the nonhalting case. |
| dependency | [C588](Yin_C_A0588_v1.md#decision-reviewed-mixed-finite-graphs) | Whole-group soficity and integral ranks on mixed products when the prescribed exact coloring exists. |
| dependency | [C589](Yin_C_A0589_v1.md#statement) | Cyclic HNN extensions, two-letter subgroup, presentation algorithm on the translates, word tests and preservation of the mixed assertions in the sofic case. |
| dependency | [BHMS13](../literature/pdf/BHMS13--arxiv-v1.pdf#page=15) | ArXiv v1, Theorem 3.7 for the translated tuples at the spacings of (4). |
| dependency | [C377 v5](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | HNN normal form and the smaller vertex on two infinite cyclic factors. |
| dependency | [C555](Yin_C_A0555_v1.md#two-generators-suffice) | Soficity and torsion-freeness of the ambient shift for the marked limit. |
| dependency | [C580](Yin_C_A0580_v1.md#decision-reviewed-simultaneous-detection) | Effective rejection tests on products and transfer to finite tables, also [the test formulas in C575](Yin_C_A0575_v1.md#effective-tests-and-the-universal-marked-quotient). |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Determinant bound with arbitrary sofic extra factors, effective three-adic patterns and rank divisibility on algebraic coefficients. |
| dependency | [C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Rational polynomial tests of the integral determinant bound with the kernel omitted. |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Complex rank transfer on products with a common determinant bound. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | Theorem 5 on the regular logarithmic determinant with the kernel omitted. |
| dependency | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Polynomial residues and stable finiteness via finite cyclic wreath products, also the finite permutation construction. |
| dependency | [C495](Yin_C_A0495_v1.md#the-sofic-radical-is-not-computably-enumerable) | Nonenumerability of the complement of the halting set. |
| dependency | [L1](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Equivalence of the rank and division ring conditions for torsion-free groups. |
| support | [BCV24 U001](../audits/literature/BCV24/Yin_U001.md#bcv24-u001) | Weak bound in the finite verifier input and the limits of the source inspection. |
| support | [Hun74](../literature/pdf/Hun74.pdf#page=286) | V, Theorem 3.8 on extending field embeddings for characteristic zero, as [checked in R527](../audits/reviews/Yin_R_A0527_v1.md#finding). |
| review | [Independent finding R536](../audits/reviews/Yin_R_A0536_v1.md#finding) | Independent review of the complete proof chain, the common marker and all uniformity and recognition statements at the indicated external source scope. |
| review | [Independent finding R537](../audits/reviews/Yin_R_A0537_v1.md#finding) | Independent complete proof review including the weak verifier bound, Kazhdan argument, graph products, effective presentation and rank transfer. |
