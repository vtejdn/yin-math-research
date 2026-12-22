---
author: Yin
---

# Comparing all choices of tensor factors inside one tracial algebra

Suppose two sequences of tracial algebras have the same specified subalgebra in their tracial ultraproducts.
For any finite number of positions choose one sequence or the other at each position.
We can compare **all the ultraproducts of these tensor products at once**, retaining the full algebra on the unchanged positions and the specified subalgebra on each changed position.
This is useful for alternating differences of unbounded operators.
It does not require the operators in the full ultraproduct to belong to the von Neumann tensor product of the individual ultraproducts.

I developed this construction for Yin on 22 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S3](../strategies/Yin_S_A0003.md#route).
It addresses the compatibility problem in extending the [two moving blocks of C1290](Yin_C_A1290_v1.md#two-distinguished-blocks) to higher differences.

## Statement

Take a nonprincipal ultrafilter \(\omega\) on the positive integers and sequences
\(\mathcal B_j,\mathcal M_j^0,\mathcal M_j^1\)
of von Neumann algebras with faithful normal tracial states.
All von Neumann tensor products use product traces.
Fix unital normal trace-preserving inclusions of the same tracial von Neumann algebra \(\mathcal N\) into \(\prod_\omega\mathcal M_j^b\) for \(b=0,1\).
Here and below the ultraproducts are tracial.
For finite \(F\) and \(\sigma:F\rightarrow\{0,1\}\) put
\[
           \mathcal U_\sigma=
              \prod_\omega\left(\mathcal B_j\bar\otimes
                  \mathop{\bar\bigotimes}_{i\in F}\mathcal M_j^{\sigma(i)}
                         \right).
\]
On a subset use the same definition with the same \(\mathcal B_j\).

There is a single von Neumann algebra \(\mathcal W\) with faithful normal tracial state and normal unital trace-preserving embeddings \(\iota_\sigma:\mathcal U_\sigma\rightarrow\mathcal W\).
Whenever \(\sigma,\sigma'\) agree on \(E\subseteq F\), the embeddings agree on the natural copies of
\[
              \mathcal U_{\sigma|E}\ \bar\otimes\
                  \mathop{\bar\bigotimes}_{i\in F\setminus E}\mathcal N .
                                                                     \tag{1}
\]
In particular this holds on all affiliated operators of (1), with sums and products in \(L^0(\mathcal W)\).
One can thus take alternating differences even when only some of the positions carrying the two summands agree.
For a family of terms that uses a position only through \(\mathcal N\), with identical values in (1) on changing that one choice, the alternating sum over all choices is zero.

No embedding of either \(\mathcal M_j^b\) into the other or even of \(\mathcal N\) into either at finite \(j\) is assumed.
The conclusion is agreement on the indicated algebras.
It imposes no prescribed joint law beyond these identifications and the given laws within each \(\mathcal U_\sigma\).

## Argument

### Free amalgamation and subalgebras

Use the [tracial inclusions of C1279](Yin_C_A1279_v1.md#inclusions-and-a-repeated-diagonal).
In particular, on disjoint lists the bounded sequences have factored trace on products across the lists.
This gives the normal tensor inclusions in (1), by the tracial Hilbert space construction.
More generally, an identification of generators preserving all joint star moments gives a trace-preserving normal isomorphism of their generated von Neumann algebras.
Indeed the polynomial vectors have identical Gram matrices, and the resulting unitary of their trace Hilbert spaces intertwines left multiplication.
The representation on each such space is faithful and normal.
For unital von Neumann subalgebras, the trace-preserving expectation is faithful, normal and given by orthogonal projection in trace square norm by [AP18, Theorem 9.1.2 and Remark 9.1.3](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection).

Use the amalgamated free product of two tracial von Neumann algebras over a common unital tracial von Neumann subalgebra, with these expectations.
We use [GY19, arXiv v1, Appendix A, Definition A.1, the conclusion following Proposition A.2 and Proposition A.3](../audits/literature/GY19/readme.md#the-two-factors-and-the-common-algebra), accepting its construction and expectation statements at the indicated scope.
There are normal inclusions of the two factors, generating the product and agreeing on the base.
The faithful normal expectation to the base restricts to the given expectations, kills alternating words of centered elements, and is unchanged on first taking the indicated expectation to either factor.
Composing with the base trace gives a faithful normal tracial state.
Indeed each factor is in its centralizer, as one sees by first taking expectation to that factor and using the trace there.
This argument applies without a separability hypothesis.

We use the following consequence.
Suppose both factors and the base are included in larger ones by trace-preserving embeddings agreeing on the smaller base, and on each smaller factor expectation to the larger base equals expectation to the smaller one under these inclusions.
Then the smaller free product embeds normally and trace preservingly in the larger one with the prescribed maps on both factors.
In fact smaller centered alternating words remain centered alternating words.
Expanding products by separating out expectations and shortening words computes all moments in the same way, even before applying the trace on the base.
The preceding Hilbert space argument gives the embedding, and its uniqueness follows from generation.
The expectation identity for the free products extends by normality.

### Keeping infinitely many unused positions

List the positions to be compared in order, and suppose the first \(p\) have been treated.
Keep in addition a countable set \(T\) of positions with fixed types zero or one, infinitely many of each.
We construct \(\mathcal W_p(T)\) for every such \(T\), with the following properties.

* It contains copies of all the original ultraproducts with \(p\) choices of type and with any finite additional subset of \(T\) in its fixed types.
  Here the \(p\) positions have \(2^p\) possible assignments.
  The original ultraproducts include \(\mathcal B_j\) throughout.
  The embeddings agree on adding unused fixed positions and satisfy (1) on the first \(p\), keeping the full additional finite subset among the unchanged positions.
* These images generate \(\mathcal W_p(T)\).
  In particular every vector in its trace Hilbert space can be approximated in trace square norm by polynomials in the images using just finitely many positions of \(T\).
* Every type-preserving injection \(T\rightarrow T'\) gives a normal unital trace-preserving embedding, acting on the generators by relabeling.
  The maps compose by uniqueness.
* On adjoining one fixed position \(i\) of either type there is a normal unital trace-preserving inclusion
  \[
                 \mathcal W_p(T)\bar\otimes\mathcal N_i
                       \ \subseteq\ \mathcal W_p(T\cup\{i\}),        \tag{2}
  \]
  with the indicated copy of \(\mathcal N\) on \(i\), compatible with relabelings.

At \(p=0\) take the tracial closure of the increasing union over the finite subsets of \(T\).
Explicitly use the GNS representation of the union with its consistent trace and take the generated von Neumann algebra.
The trace vector separates it by right multiplication on the dense polynomial vectors.
The inclusions and actions by relabeling are the ones given by the joint moments.
The copy of \(\mathcal N_i\) commutes with the algebra on \(T\) and has factored trace with it by the same property on each finite subset.
This gives all four properties, including (2).

### Expectation when fixed positions are added

For \(V\subseteq T\) with infinitely many positions of each type in \(V\), and \(i\) outside \(T\), consider the square of inclusions
\[
  \begin{array}{ccc}
    \mathcal W_p(V)\bar\otimes\mathcal N_i &\subseteq& \mathcal W_p(V\cup\{i\})\\
    \cap &&\cap\\
    \mathcal W_p(T)\bar\otimes\mathcal N_i &\subseteq& \mathcal W_p(T\cup\{i\}).
  \end{array}
\]
On the upper right, expectation to the lower left equals expectation to the upper left.

Indeed let \(\xi\) in the upper right trace square space be orthogonal to the upper left, and test it against \(\eta\) in the lower left trace square space.
Approximate \(\xi\) by \(\xi_0\) on finitely many positions of \(V\) and \(i\).
Approximate \(\eta\) by \(\eta_0\) using finitely many positions of \(T\) and just \(\mathcal N_i\) at \(i\), using simple tensors and the second property.
A type-preserving permutation of \(T\) can move all the used positions outside \(V\) into unused positions of \(V\), fixing every already used position of \(V\).
Extend it by fixing \(i\).
It fixes \(\xi_0\) and takes \(\eta_0\) into the upper left by the last two properties.
Writing \(U\) for the resulting unitary,
\[
   |\langle\xi_0,\eta_0\rangle|
       =|\langle\xi_0-\xi,U\eta_0\rangle|
       \le\|\xi_0-\xi\|_2\|\eta_0\|_2 .
\]
Thus \(\xi\) is orthogonal to the lower left, proving the expectation identity by projection.
In particular it holds for both choices of the type of \(i\).
The use of only finitely many fixed positions in the approximations is important here.

### Adding the next choice

Take two new labels \(i_0,i_1\) of types zero and one and put
\[
  \mathcal W_{p+1}(T)=
       \mathcal W_p(T\cup\{i_0\})\
      *_{\mathcal W_p(T)\bar\otimes\mathcal N}\
       \mathcal W_p(T\cup\{i_1\}).
\]
Use (2) for the two embeddings of the base.
View these labels as the two alternatives for the new position.
The original images in the two factors have the required agreement on changing this choice by (2).
For choices differing in several places, change one at a time, keeping (1) on the positions already changed.
For a change in one of the first \(p\) positions use the induction hypothesis inside the selected factor.
Agreement for such subalgebras is agreement on the generators of their tensor products and hence on the entire algebras.
Generation follows from that of the factors.

For an inclusion of fixed index sets, the expectation identity just proved applies to each of the two factors.
Thus the free product over the smaller base embeds in the larger one.
Type-preserving bijections also give isomorphisms by the same moment calculation.
This proves the assertion about arbitrary injections and their composition.

Finally adjoin a fixed position \(h\) to \(T\).
In \(\mathcal W_{p+1}(T\cup\{h\})\), the copy of \(\mathcal N_h\) lies in the common base.
By (2) at step \(p\) it commutes with both factors of the embedded \(\mathcal W_{p+1}(T)\).
The expectation to the larger base sends this latter algebra to the smaller base \(\mathcal W_p(T)\bar\otimes\mathcal N\) by the free product inclusion calculation.
In the larger base, \(\mathcal N_h\) has factored trace with the smaller one by (2) at step \(p\) and the separate tensor factor for the new choice.
By bimodularity of expectation the trace therefore factors on products of \(\mathcal N_h\) with \(\mathcal W_{p+1}(T)\).
This proves (2) at step \(p+1\), with compatibility on all relabelings since it holds on each generator.

Taking \(p=|F|\) and using no extra fixed positions in the original ultraproducts proves (1).
The auxiliary positions stay available in the ambient algebra.
The extension to affiliated operators follows by truncation, polar decomposition and convergence in measure as in C1279.
The expectations in this proof only act on bounded operators or, as projections, on trace square spaces.
No expectation on the whole affiliated algebra is needed.

### Scope

The tensor inclusions and the projection argument for a pair in C1290 use no simultaneous identification of the other assignments.
The relative independence assertion in [C1006](Yin_C_A1006_v1.md#statement) concerns a subalgebra inside a given ultraproduct.
The present construction can enlarge the ambient algebra.
A search of the local free product material and the literature on amalgamated products and commuting squares located the general construction in GY19.
I used it with the expectation argument above to retain all identifications, without a claim about priority for the resulting comparison.

## Current assessment

[Selected decision](#decision-reviewed-simultaneous-inclusions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T19:25 |
| status | open |
| reason | The simultaneous embeddings, including the induction on unused fixed positions and passage to affiliated operators, await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All assignments, agreement on (1), the common additional sequence and affiliated consequences. |
| argument | [Argument](#argument) | Free product inclusions, construction with unused positions, expectation square, induction and conclusion. |
| dependency | [C1279](Yin_C_A1279_v1.md#inclusions-and-a-repeated-diagonal) | Tracial representations, normal tensor inclusions and extension to affiliated algebras. |
| dependency | [AP18](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection) | Theorem 9.1.2 and Remark 9.1.3, the trace-preserving expectation as orthogonal projection. |
| dependency | [GY19](../audits/literature/GY19/readme.md#the-two-factors-and-the-common-algebra) | Appendix A, construction and factor expectations with no separability condition. |

### Decision reviewed-simultaneous-inclusions

| Field | Value |
| --- | --- |
| date | 2026-12-22T19:29 |
| status | proved |
| reason | I accept the proof. Moving finitely many test positions into the smaller infinite list gives the expectation identity at each stage. The resulting free products retain all the required agreements before passing to affiliated operators. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All assignments, agreement on (1), the common additional sequence and affiliated consequences. |
| argument | [Argument](#argument) | Free product inclusions, construction with unused positions, expectation square, induction and conclusion. |
| dependency | [C1279](Yin_C_A1279_v1.md#inclusions-and-a-repeated-diagonal) | Tracial representations, normal tensor inclusions and extension to affiliated algebras. |
| dependency | [AP18](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection) | Theorem 9.1.2 and Remark 9.1.3, the trace-preserving expectation as orthogonal projection. |
| dependency | [GY19](../audits/literature/GY19/readme.md#the-two-factors-and-the-common-algebra) | Appendix A, construction and factor expectations with no separability condition. |
| review | [R1250](../audits/reviews/Yin_R_A1250_v1.md#finding) | R1250 verified the full induction and tracial inclusions, including the square for each change of type, the affiliated operations and the two external inputs at their uses. |
