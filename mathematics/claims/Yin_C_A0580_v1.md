---
author: Yin
---

# Soficity on groups with polynomial word problem, integral ranks and the determinant bound

The main agent for Yin developed this argument on 14 December 2026 UTC for [S32](../strategies/Yin_S_A0032.md#mechanism) and [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0004](../tasks/Yin_T_A0004_v1.md#contract).
In the [earlier separation in C559](Yin_C_A0559_v1.md#statement) the selection of a quotient used the halting oracle.
Here one machine program monitors all the mixed determinant and rank tests, and an independent input to that same program controls soficity.
The decisive change is [soficity of an entire group with a prescribed word algorithm](Yin_C_A0577_v1.md#statement) under the halting hypothesis.
The [word length estimate on cyclic powers in C578](Yin_C_A0578_v1.md#statement) allows us to identify one word in countably many groups.

## Statement

There is a **two-generator torsion-free nonsofic group \(G\) with deterministic polynomial-time word problem** with both properties
\[
  \begin{aligned}
       \mathcal P_{G^l}(A)&\ge0
                     &&(A\in M_k(\mathbb Z[G^l]),\ k\ge1),\\
       \operatorname{rk}_{G^l}(B)&\in\mathbb Z
                     &&(B\in M_{m,n}(\mathbb C[G^l]),\ m,n\ge1)
  \end{aligned}                                                    \tag{1}
\]
for every positive integer \(l\).
Use the regular trace summed on matrix diagonals, left convolution and the integral of the logarithm over **positive** singular values for \(\mathcal P\).
In particular \(G\) satisfies the original determinant bound of one even on singular integral matrices with the kernel omitted.
Its complex group algebra has division closure a division ring in the affiliated algebra, as does that of each power.

Write \(\operatorname{Rad}_{\rm sof}(G)\) for the intersection of kernels of homomorphisms from \(G\) into sofic groups.
For this **one** group \(G\) with the fixed pair of generators the following sets of explicit words have the indicated many-one complexities.
\[
 \begin{array}{ll}
     w\in\operatorname{Rad}_{\rm sof}(G)
                         &\Sigma^0_2\text{-complete},\\
     \langle v,w\rangle\le G\text{ is sofic}
                         &\Pi^0_2\text{-complete}.
 \end{array}                                                       \tag{2}
\]
Here \(\Pi^0_2\) means definability by \(\forall n\exists m\) with a decidable predicate and \(\Sigma^0_2\) its dual.
The same first complexity holds with homomorphisms into torsion-free sofic groups only.
The second completeness also holds for pairs of words in the [fixed two-generator finitely presented torsion-free group \(V_*\) of C561](Yin_C_A0561_v1.md#the-two-universal-groups), without any rank or determinant hypothesis on that ambient group.

More precisely, for a standard effective enumeration \((\Phi_i)\) of the one-input machines, there are uniformly computable words \(\sigma_i,\tau_i,\omega_i\) in the two generators of \(G\) with \(\omega_i\) of infinite order such that
\[
  \begin{aligned}
        \Phi_i \text{ halts on all natural inputs}
            &\ \Longleftrightarrow\ L_i=\langle\sigma_i,\tau_i\rangle
                                           \text{ is sofic}\\
            &\ \Longleftrightarrow\ \omega_i\notin
                                       \operatorname{Rad}_{\rm sof}(G).
  \end{aligned}                                                      \tag{3}
\]
In the positive case a torsion-free sofic quotient detects \(\omega_i\) with infinite order.
The marked groups \(L_i\) have a common algorithm for their word problems taking polynomial time in the explicit word length plus the bit length of \(i\).
The substitutions into the two generators of \(G\) need only be computable.
The groups \(L_i\), with these markings, converge to a solvable group as \(i\to\infty\).

All finite direct products chosen with repetitions from \(G,L_0,L_1,\ldots\) satisfy (1), and the determinant assertion still holds after taking a product with any sofic group.
Both assertions still hold with an extra group \(H\) in which every finite multiplication table embeds in some \(I+3M_r(\mathbb Z_3)\), allowing the size to vary.
Use the finite table convention in [C559](Yin_C_A0559_v1.md#statement).

In particular no algorithm recognizes the nonsofic groups from word problem algorithms, even restricted to this family of two-marked groups with all the above bounds.
Here recognition means halting exactly on positive instances among valid word problem algorithms.
This gives a negative answer to [Rauzy, Problem 5.4.25, p. 108](../literature/pdf/Rau22.pdf#page=108), repeated as [Problem 6.4.7, p. 118](../literature/pdf/Rau22.pdf#page=118).
Recognition of soficity under the same restriction is impossible as well.
None of these assertions requires an algorithm deciding whether an arbitrary program is a word problem algorithm.

This group \(G\) has a recursive presentation.
We make no finite presentation claim for \(G\) or the \(L_i\).
The construction proves the two bounds on the indicated groups, leaving the universal lower-bound and rank questions open.

## Argument

### Testing a family simultaneously

For a countable effectively given list of finite markings with uniform word problem algorithm, consider the two requirements
\[
 \begin{array}{ll}
   D(Q) &\text{for every finite direct product }Q
                                      \text{ of entries of the list},\\
   A(Q\times H)&\text{for every such }Q\text{ and every }H\le
                        I+3M_r(\mathbb Z_3),\quad r\ge1 ,
 \end{array}                                                       \tag{4}
\]
where \(D\) and \(A\) denote the separate determinant and rank assertions on one group as in [C575](Yin_C_A0575_v1.md#statement).
Use arbitrary repetitions and nonempty lists of factors.
Failure of (4) is semidecidable uniformly.
Indeed enumerate the finite products, for which a word is tested on all coordinates.
The [effective tests of C559](Yin_C_A0559_v1.md#an-effective-class-and-a-diagonal-machine) applied to their markings use only the multiplication bits and rational arithmetic.
We recall precisely what this entails.

First use all polynomial majorants of the logarithm with zero omitted in [C466, (2)–(3)](Yin_C_A0466_v1.md#a-rational-logarithm-approximation).
If a strict negative trace appears, \(D(Q)\) fails, and any such failure is found.
If the determinant requirements all hold they also hold with every sofic extra factor by [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions).
All subgroups of the indicated matrix groups are residually finite by finite three-adic reduction and hence sofic.
For the rank tests enumerate their realizable finite multiplication patterns by [C559](Yin_C_A0559_v1.md#testing-all-three-adic-factors-effectively).
On each such pattern test the rational intervals of [C575, (5)](Yin_C_A0575_v1.md#effective-tests-and-the-universal-marked-quotient) for the regular representations of algebraic coefficient fields in the power basis.
These intervals are required to meet the multiples of the corresponding field degree.
With the determinant requirements true this detects every failure of the rank condition and no false one, by C559.
If a determinant requirement is false, any reported failure still correctly rejects the conjunction.
The procedure is uniform in the number of named group elements since the moment expansions are finite.
The tests for the individual products already include products of all their powers.

Under (4) the two assertions extend to the stated groups with finite table embeddings.
Such a group is sofic by embedding each finite test into a residually finite matrix group and then separating the finite table by a finite quotient.
On each finite marking it is a limit of its tables in those groups, applying the embeddings to successive word balls.
The determinant bound with the extra factor applies directly, and [C476](Yin_C_A0476_v1.md#statement) gives convergence of the complex ranks on the approximating products with their common determinant bound.
The ranks remain integral.
Subgroups preserve both assertions by the regular coset decomposition.

### A program with two halting conditions

Fix also a standard enumeration of programs with three natural number inputs.
For \(x,i,j\in\mathbb N\) let \(e(x,i,j)\) code the empty-input machine that runs the program numbered \(x\) on \((x,i,j)\).
These codes are computable by writing the numbers into a simulation program.
For the moment \(x\) is arbitrary.

Apply [C576](Yin_C_A0576_v1.md#statement) at all those empty-input indices.
For preparation of the \((i,j)\)-th group take, when unflagged, the group \(K_{e(x,i,j)}\) with the infinite order generator of [C578](Yin_C_A0578_v1.md#statement).
If flagged use an infinite cyclic group with its generator, recording the flag.
Denote the prepared group by \(K_{ij}(x)\) and its distinguished generator by \(w_{ij}(x)\).
These are uniform terminating preparations and the word problems have bounds (1) of C578 with a common exponent and computable constants.
The powers of each distinguished element have the length lower bound there, also in the cyclic substitute.

Apply the [countable construction of C579](Yin_C_A0579_v1.md#statement) to this family.
It gives two-marked groups \(L(x), L_i(x)\) with marked epimorphisms \(L(x)\to L_i(x)\) and words \(\omega_i(x)\) carrying the common cyclic generators of the rows.
The two letters for \(L(x)\) have the same names at every row projection.
All these word problems are decidable uniformly in \(x,i\).
For a fixed \(x\) the bound for \(L_i(x)\) is polynomial in the word length plus the binary length of \(i\).
In particular, applying those word algorithms requires no decision whether any of the simulated machines \(e(x,i,j)\) halt.
The enumerator of records in C579 needs only a fixed interpreter and the finite parameter \(x\), and the table construction of C576 uses the **code** of the machine.

Let \(\mathcal B(x)\) be the condition that either some flag occurs or (4) fails on the list
\[
                   L(x),\quad L_i(x)\ (i\ge0),\quad
                                  K_{ij}(x)\ (i,j\ge0).             \tag{5}
\]
It is semidecidable uniformly in \(x\) by dovetailing the preparations and the tests above.
Take \(d\) to be the index of the following program on \((x,i,j)\).
Run \(\Phi_i(j)\) and this semidecision of \(\mathcal B(x)\) in parallel and halt as soon as either halts.
All the instructions, including how to form \(e(x,i,j)\), were specified before taking this index.
In particular
\[
      e(d,i,j)\text{ halts}
        \quad\Longleftrightarrow\quad
                  \Phi_i(j)\text{ halts}\ \text{or}\ \mathcal B(d).  \tag{6}
\]

If \(\mathcal B(d)\) held, all these empty-input machines would halt.
No flag could occur by C576.
Then all \(K_{ij}(d)\) would be sofic by [C577](Yin_C_A0577_v1.md#statement), and their mixed products would satisfy the additional rank hypotheses of C579 by [C578, part 2](Yin_C_A0578_v1.md#statement).
Consequently **every** finite product required in (5) would satisfy (4) by [C579, part 3](Yin_C_A0579_v1.md#statement).
This contradicts both alternatives for \(\mathcal B(d)\).
Therefore \(\mathcal B(d)\) is false.
There are no flags, all of (4) holds, and each \(e(d,i,j)\) halts precisely when \(\Phi_i(j)\) halts.
We did not infer a mixed product assertion from separate assertions about the factors.

Suppress \(d\) from now on.
If \(\Phi_i\) is total, the entire row is sofic and \(L_i\) is sofic by [C579](Yin_C_A0579_v1.md#the-sofic-quotients).
Otherwise one \(K_{ij}\) has \(w_{ij}\) killed in every sofic quotient by C578.
The same is true of its common image \(\omega_i\) in \(L\) by restriction to \(K_{ij}\), and then in \(L_i\) by the marked epimorphism.
In both groups the element has infinite order by the embedded row in C579.
Thus \(L_i\) is nonsofic in this case.
The first equivalence in (3) follows for the row groups.

### One polynomial word problem for the ambient group

We use a second application of the [two shifts in C579](Yin_C_A0579_v1.md#the-sparse-marking).
This time start from
\[
           C=\left(\bigoplus_{i\ge0} L_i\right)\times\langle z'\rangle
\]
where the independent last factor is infinite cyclic.
Enumerate \(h_1=z'\) and \(h_{2i+2},h_{2i+3}\) equal to the respective two generators of \(L_i\) times \(z'\).
In \(\mathcal W(\mathcal W(C))\), with \(\mathcal W(U)=U^{\mathbb Z}\rtimes\mathbb Z\), take the outer shift \(b\) and a function \(a\).
It has the inner shift at position \(1\), the step function of \(h_n\) at position \(2^n\) for \(n\ge1\) and identity elsewhere.
The step function takes the value \(h_n\) at nonnegative inner coordinates only.
Put \(G=\langle a,b\rangle\).

The unique differences of the powers of two give
\[
              V_n=[b^{1-2^n}a b^{2^n-1},a],\qquad
              \sigma_i=V_{2i+2}V_1^{-1},\qquad
              \tau_i=V_{2i+3}V_1^{-1}                               \tag{7}
\]
as in [C579, (5)](Yin_C_A0579_v1.md#the-sparse-marking), using the commutator \(xyx^{-1}y^{-1}\).
The \(V_n\) are the indicated \(h_n\) at outer site \(1\) and inner site \(0\).
Thus the pair in (7) realizes exactly the marked \(L_i\) in \(G\).
Use for \(\omega_i\) in (3) the word of C579 on that pair.
When \(L_i\) is nonsofic for the reason given after (6), restricting any homomorphism to a sofic target to this copy kills \(\omega_i\).
When \(\Phi_i\) is total, projection of \(C\) onto \(L_i\) induces a homomorphism on both wreath products to \(\mathcal W(\mathcal W(L_i))\).
The target is torsion-free and sofic by [C555](Yin_C_A0555_v1.md#two-generators-suffice).
The image of \(G\) still contains the original copy of \(L_i\) there, so detects \(\omega_i\) with infinite order.
This proves (3), including the assertion for torsion-free quotients.
Since some program is nowhere defined, \(G\) is nonsofic.
Both shifts preserve torsion-freeness by considering the base group and the infinite cyclic quotient.
The group really needs two generators since cyclic groups are sofic.

For its word problem, in a word of length \(N\ge1\) the translated step positions originally at \(2^n>4N\) cannot overlap any other original position after shifts of absolute value at most \(N\).
As in [C579](Yin_C_A0579_v1.md#the-word-problem), every sum of exponents for the same translate of \(a\) must vanish, since each \(h_n\) has infinite order.
Once this holds one only needs the inner shift at position \(1\) and positions \(2^n\le4N\).
At each of the at most \(6N+1\) possible translated coordinates, move the inner shifts to the right, testing their total displacement, and evaluate the remaining step functions on the intervals between their at most \(N\) endpoints.
At each interval one word of length at most \(N\) on the \(h_n\) must be tested in \(C\).
Separate its last cyclic exponent and the words in the finitely many \(L_i\).
Here \(i\le \log_2(4N)\), and the word problem in each row is uniformly polynomial in \(N\) plus the bit length of \(i\).
The total number of these operations is polynomial, with the empty input immediate.
This gives the claimed complexity on \(G\).
The padding used inside the first family is accounted for by C579, regardless of the cost of the substitutions in (7).

The marked convergence assertion uses only the first family.
In the row quotients \(L_i\) of C579, consider the group obtained by killing every \(A_i\) of that construction, keeping its last cyclic coordinate \(z\) and both shifts.
The image is solvable since both bases are products of solvable groups of bounded derived length, with at most one added derived step per shift.
For fixed \(N\), only finitely many records of C579 with position \(P_n\le4N\) matter to all words of length at most \(N\).
For \(i\) large none comes from row \(i\), so every such \(h_n\) is replaced by \(z\), with exactly the same behavior on the isolated positions by infinite order.
This is the word test of the indicated solvable limit.
It proves convergence, even with a computable bound on the index needed for any specified length by simulating that finite prefix.

### The two estimates on the ambient group

By (4)–(6) all finite products of the \(L_i\), with repetitions allowed, have the determinant and rank properties there.
They retain the determinant bound with the extra infinite cyclic coordinate at every power by the sofic factor argument of C559.
For ranks with the indicated additional \(H\), adjoin each independent infinite cyclic coordinate using the [integer rank transfer of C509](Yin_C_A0509_v1.md#statement).
Every fixed finite tuple in powers of \(C\) involves only finitely many row factors.
Thus (4) holds on all powers of \(C\).

Both applications of \(\mathcal W\) preserve these properties by [C555 on the determinant bound](Yin_C_A0555_v1.md#the-determinant-family-and-changes-of-word-problem-degree) and the [version of the rank argument with the determinant hypothesis alone in C559](Yin_C_A0559_v1.md#selecting-the-marking-and-changing-its-degree).
More explicitly, on the unrestricted base use finite coordinate projections separating the nonidentity elements in each finite list.
On a finite marking, the projected products with \(H\) have a common determinant bound by the sofic factor argument.
Therefore C476 gives integral ranks on the base, and the successive rank differences of C509 give integral ranks through the shifts.
The determinant bound itself passes through the shifts by the polynomial trace test compressed to boxes in C555.
These arguments need the separate properties for powers of \(C\), with no assumption that \(C\) is sofic.
Restrict to \(G\) and its powers.
All stated mixed products of \(G\) with its marked subgroups embed into these powers.
This proves (1) and the extra assertions by the finite table argument after (4).
The division ring conclusion follows from the [integral rank criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) since all powers here are torsion-free.

### Complexity of detection and of subgroup soficity

We include the upper bounds to distinguish the two quantifier orders in (2).
For a finitely generated group \(J\) given by a recursive enumeration of relators, detection of a word \(w\) in a sofic quotient is a \(\Pi^0_2\) condition.
For every \(n\ge2\) ask for some finite permutation tuple for the generators, on a nonempty finite set, for which the relations enumerated in the first \(n\) steps move at most a fraction \(1/n\) each and \(w\) moves at least a fraction \(1-1/n\).
These are finite decidable tests.
A detecting sofic quotient supplies them by approximating the finite word calculations there, with error small enough to handle the finitely many multiplication steps.

Conversely choose one tuple for each \(n\) and pass to a subsequence on which the moved fractions of all words converge.
Words with limiting moved fraction zero form a normal subgroup by the triangle inequality and conjugation invariance of normalized Hamming distance.
All enumerated relators belong to it, and \(w\) does not.
On the quotient, choose representatives for a prescribed finite multiplication table.
The products agree with errors tending to zero, and differences of distinct elements move a fraction bounded below by a common positive number for this finite table eventually.
Take a fixed Cartesian power of the permutation set to make the fixed fraction of every tested difference as small as desired, since fixed fractions are raised to that power.
Product errors increase by at most that fixed power as a factor, and can be made arbitrarily small by taking the tuple sufficiently late.
This proves soficity of the quotient by the finite table definition.
For detection in torsion-free sofic quotients also require, for each of the first \(n\) pairs \((v,k)\) of words and positive integers, that either \(v\) moves at most \(1/n\) or \(v^k\) moves at least \(1-1/n\).
These extra tests hold in the forward direction by torsion-freeness on the finite list, and in the reverse direction force the quotient just constructed to be torsion-free.

For a two-generated subgroup of a recursively presented group, relators on its pair are uniformly enumerable by enumerating the words in the pair that become consequences of the ambient relations.
A group is sofic if and only if every nonidentity element is detected by some sofic quotient.
Indeed for a finite set use finitely many quotients separating its pairwise differences and take their product.
This gives finite approximations by restriction to the finite multiplication table, and the reverse direction uses the identity map.
Thus for each word in the pair, either there is a proof that it is trivial or it passes every detection test just described.
In the \(\forall n\exists m\) test one can allow \(m\) to supply that finite proof in place of the permutation tuple.
Quantifying also over the words preserves the \(\Pi^0_2\) form.
This gives the upper bounds including the case of \(V_*\).

Totality of \(\Phi_i\) is \(\Pi^0_2\)-complete.
Indeed it asks that for each input some finite run halts.
For any decidable predicate \(R(i,n,m)\) the program on \(n\) searching for a witness \(m\) has a computable code from \(i\) and is total exactly for \(\forall n\exists m\,R(i,n,m)\).
Now (3) gives both hardness results by the computable substitutions.
For the fixed finitely presented group \(V_*\), the word problem algorithm for \(G\) gives a recursive presentation by listing all trivial words.
The [embedding in C561](Yin_C_A0561_v1.md#the-two-universal-groups) puts \(G\) inside \(V_*\).
Two fixed words for the image of its generators suffice for the reduction of subgroup soficity.
This last assertion concerns existence of a reduction for that fixed pair of groups.
It requires no decision procedure for the word problem of \(V_*\) and no extension of homomorphisms from \(G\) to \(V_*\).

### Recognition from a word algorithm

Both totality and its complement fail to be computably enumerable.
For example nonhalting on empty input reduces to totality by making a program halt on \(n\) exactly when the original has not halted within \(n\) steps.
It also reduces to nontotality by making a program ignore its input and simulate the given computation.
Nonhalting is not computably enumerable by the diagonal halting argument of [C495](Yin_C_A0495_v1.md#the-sofic-radical-is-not-computably-enumerable).
By (3) the two recognition problems would respectively enumerate these two sets.

The precise numbering of [Rauzy, Section 1.2.3.1, p. 31](../literature/pdf/Rau22.pdf#page=31) records the number of generators and a program for equality of pairs of coded words with output zero for equality.
A single explicit word test gives this by decoding the inputs and applying the test to the quotient of the two words.
Thus a name in that numbering for \(L_i\) is computable uniformly from \(i\).
An algorithm recognizing nonsofic groups on all valid names would in particular recognize the nontotal indices using these names.
Our polynomial complexity statement refers to ordinary explicit words, without any requirement concerning the running time of the decoding convention in the thesis.
I inspected the public doctoral thesis of 24 June 2022, [pp. 29–34](../literature/pdf/Rau22.pdf#page=29) for the convention and [pp. 108 and 118](../literature/pdf/Rau22.pdf#page=108) for the question.
Printed and PDF page numbers agree there.
This is a statement and convention reference only.
The bounded literature search on 14 December 2026 UTC covered computability of soficity, the sofic radical and word problem algorithms.
The proof uses the earlier finite test inputs with their stated source limitations, in particular the [nonhalting bound checked for BCV24](../audits/literature/BCV24/Yin_U001.md#bcv24-u001).
No priority or publication claim is made.

## Current assessment

[Selected decision](#decision-reviewed-simultaneous-detection)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T08:25 |
| status | open |
| reason | The simultaneous diagonal program, single ambient group, two completeness claims and their full proof chain await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All bounds and ranks, markings, complexities, the restrictions on sofic targets, the fixed finitely presented ambient case and the recognition question. |
| argument | [Argument](#argument) | Whole argument including (1)–(7), the simultaneous test, absence of flags, the two distinct uses of the sparse construction, upper and lower bounds and the exact coding convention. |
| dependency | [C576](Yin_C_A0576_v1.md#statement) | The group on an unflagged input, the halting case and the effective data before any halting decision. |
| dependency | [C577](Yin_C_A0577_v1.md#statement) | Soficity of the whole graph in the halting case. |
| dependency | [C578](Yin_C_A0578_v1.md#statement) | Marker powers, the polynomial bound with effective constants, detection obstruction on the kernel and mixed ranks in the halting case. |
| dependency | [C579](Yin_C_A0579_v1.md#statement) | The amalgamated words, projection to a row, uniform word algorithms, mixed product preservation and the second sparse construction. |
| dependency | [C559](Yin_C_A0559_v1.md#argument) | Effective closed tests including all three-adic factors, the sofic factor assertion, passage to local embeddings and the two separate shift arguments. |
| dependency | [C575](Yin_C_A0575_v1.md#effective-tests-and-the-universal-marked-quotient) | Rank divisibility tests of (5) there, also for the extra products by C559. |
| dependency | [C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Polynomial trace majorants of the logarithm with zero omitted. |
| dependency | [C555](Yin_C_A0555_v1.md#two-generators-suffice) | Shift permanence for soficity and the [determinant calculation for powers](Yin_C_A0555_v1.md#the-determinant-family-and-changes-of-word-problem-degree). |
| dependency | [C509](Yin_C_A0509_v1.md#statement) | Integral rank transfer through shifts. |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Rank convergence with a common determinant bound. |
| dependency | [C561](Yin_C_A0561_v1.md#the-two-universal-groups) | Inclusion of the recursively presented group in the fixed finitely presented group for the subgroup question. |
| dependency | [C495](Yin_C_A0495_v1.md#the-sofic-radical-is-not-computably-enumerable) | Nonenumerability of nonhalting and the finite test background via C576, including the [scope at BCV24](../audits/literature/BCV24/Yin_U001.md#bcv24-u001). |
| dependency | [L1](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Integral regular ranks and the complex division closure for torsion-free groups. |
| support | [Rau22](../literature/pdf/Rau22.pdf#page=108) | Problems 5.4.25 and 6.4.7 on pp. 108 and 118, and the word algorithm convention in Section 1.2.3.1 on p. 31. |

### Decision reviewed-simultaneous-detection

| Field | Value |
| --- | --- |
| date | 2026-12-14T08:46 |
| status | proved |
| reason | The single program forces the bounds on the whole list through the implication from halting to soficity of the entire graph and the mixed rank calculation. The two applications of the shifts preserve the required bounds. Detection of the distinguished elements and soficity of the marked subgroups each test totality, giving the two completeness assertions and the failure of recognition in both directions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All bounds and ranks, markings, complexities, the restrictions on sofic targets, the fixed finitely presented ambient case and the recognition question. |
| argument | [Argument](#argument) | Whole argument including (1)–(7), the simultaneous test, absence of flags, the two distinct uses of the sparse construction, upper and lower bounds and the exact coding convention. |
| dependency | [C576](Yin_C_A0576_v1.md#statement) | The group on an unflagged input, the halting case and the effective data before any halting decision. |
| dependency | [C577](Yin_C_A0577_v1.md#statement) | Soficity of the whole graph in the halting case. |
| dependency | [C578](Yin_C_A0578_v1.md#statement) | Marker powers, the polynomial bound with effective constants, detection obstruction on the kernel and mixed ranks in the halting case. |
| dependency | [C579](Yin_C_A0579_v1.md#statement) | The amalgamated words, projection to a row, uniform word algorithms, mixed product preservation and the second sparse construction. |
| dependency | [C559](Yin_C_A0559_v1.md#argument) | Effective closed tests including all three-adic factors, the sofic factor assertion, passage to local embeddings and the two separate shift arguments. |
| dependency | [C575](Yin_C_A0575_v1.md#effective-tests-and-the-universal-marked-quotient) | Rank divisibility tests of (5) there, also for the extra products by C559. |
| dependency | [C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Polynomial trace majorants of the logarithm with zero omitted. |
| dependency | [C555](Yin_C_A0555_v1.md#two-generators-suffice) | Shift permanence for soficity and the [determinant calculation for powers](Yin_C_A0555_v1.md#the-determinant-family-and-changes-of-word-problem-degree). |
| dependency | [C509](Yin_C_A0509_v1.md#statement) | Integral rank transfer through shifts. |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Rank convergence with a common determinant bound. |
| dependency | [C561](Yin_C_A0561_v1.md#the-two-universal-groups) | Inclusion of the recursively presented group in the fixed finitely presented group for the subgroup question. |
| dependency | [C495](Yin_C_A0495_v1.md#the-sofic-radical-is-not-computably-enumerable) | Nonenumerability of nonhalting and the finite test background via C576, including the [scope at BCV24](../audits/literature/BCV24/Yin_U001.md#bcv24-u001). |
| dependency | [L1](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Integral regular ranks and the complex division closure for torsion-free groups. |
| support | [Rau22](../literature/pdf/Rau22.pdf#page=108) | Problems 5.4.25 and 6.4.7 on pp. 108 and 118, and the word algorithm convention in Section 1.2.3.1 on p. 31. |
| support | [Chi14](../literature/pdf/Chi14--arxiv-v4.pdf#page=6) | Lemma 4.1 on p. 6 with Section 2.1 on p. 3 for the standard totality problem, as checked in R525. |
| review | [Independent finding R525](../audits/reviews/Yin_R_A0525_v1.md#finding) | The complete construction, its source inputs and both complexity arguments, including the convention of Rauzy and the totality reference. |
| review | [Independent finding R528](../audits/reviews/Yin_R_A0528_v1.md#finding) | A second full review from the game reduction, including the weak source threshold, coloring estimates, marked algorithms, product bounds and the spare code convention on p. 30 of Rauzy. |
