---
author: Yin
---

# Sparse binary character projections from graphical small cancellation

On 16 December 2026 UTC the delegated researcher for Yin investigated [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) at the [interval step of S39](../strategies/Yin_S_A0039.md#intervals-for-powers-of-one-function).
The question is whether a single regular expression over algebraic coefficients can realize [C706 (6) and (7)](Yin_C_A0706_v1.md#cost-of-the-interval-projection) under individual determinant class for integral matrices on all discrete groups.
The [Fourier bound in C720](Yin_C_A0720_v1.md#statement) rules out a class of [deterministic paths](#a-restriction-on-deterministic-paths-from-the-selected-address).
The construction below uses two systems of equations on a graph with one vertex split into two.
The main researcher checked the argument and separated the applications from this construction.

## Scope of the correction

The [earlier version](Yin_C_A0732_v1.md#a-restriction-on-deterministic-paths-from-the-selected-address) did not state the lower bound on orbit mass in the conclusion about the fraction of an interval.
The independent reviewer pointed out the missing hypothesis and supplied the example below.
The estimate normalized by \(u=n/q\), the sparse construction and its application are unchanged.

## Arbitrary sparse subsets

Write \(A\) for an elementary abelian group of order \(N=2^m\) and \(V=\widehat A\), identified with a binary vector space, and use the group trace and left convolution.
For \(S\subseteq V\), write \(p_S\) for its character projection in \(\mathbb QA\), with trace \(|S|/N\).
Fix \(\eta>0\).
For all \(m\) and all \(S\) with \(|S|\le N^{1-\eta}\), there is an overgroup of \(A\) in which \(p_S\) is given by a single fixed regular expression with rational coefficients and varying group labels.
Only \(\eta\) is needed in choosing the expression.
A regular expression uses sums, products, adjoints, rational constants, group labels and relative inverses.
Here and below one may use fixed matrix sizes and take the support of a coordinate image of a kernel, with the [meaning in C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails).
Any fixed finite list of alternatives can use a common expression, since a further group label can be chosen to be the identity or an infinite cyclic generator, with kernel projection of its difference from the identity respectively one or zero.
This result makes no determinant class assumption.

The mechanism is to split one vertex of a labelled graph into two vertices while retaining the other vertices and all edges.
The images of the two vertices in a group then differ.
Two lists of variables transport vectors along the two kinds of edges.
Their difference has support precisely at the split vertex.
The system uses the image on the output coordinate after eliminating the two lists of variables.

For the [interval in C706](Yin_C_A0706_v1.md#cost-of-the-interval-projection) one can use any linear action on the binary characters and independently choose a starting point on each full orbit, provided the total selected set satisfies the same size bound.
In particular this gives an exact construction at the periods \(2^m-1\) with polynomially small relative width.

## Extracting a binary address by a fixed expression

Let \(A\) be an elementary abelian group of order \(2^m\) and \(V=\widehat A\).
In a virtually abelian overgroup depending on \(m\), the projection \(p_0\) of the zero character is given by one fixed regular expression over the rationals, with only the group labels varying.
Thus the common zero of an arbitrarily large independent list of binary coordinates costs a bounded number of operations when these extensions are allowed.
In particular any prescribed affine subspace of a binary character space can be selected in such an extension after adjoining a central involution and restricting to its negative character.
The projection \(p_0\) by itself is a subgroup average and does not give the long interval.

First take \(m=3r\) with \(r\ge1\) and identify \(V\) with the columns of length three over the field of order \(2^r\).
Let \(\Gamma=\operatorname{EL}_3(\mathbb F_{2^r})\), acting naturally on \(V\) and by inverse transpose with respect to the pairing on \(A\).
There is a list \(S\) of elements of \(\Gamma\), including the identity, of fixed length independent of \(r\), and a fixed \(\epsilon>0\), such that
\[
               |SY|\ge (1+\epsilon)|Y|
     \quad \text{if }Y\subseteq\Gamma,\quad |Y|\le|\Gamma|/2.       \tag{1}
\]
Indeed \(\operatorname{EL}_3(\mathbb F_2[t])\) has property (T) by [Ershov and Jaikin-Zapirain, arXiv v2, Theorem 1.1](../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) as used in [C483](Yin_C_A0483_v1.md#the-finite-quotient-test) for finitely generated unital associative rings.
The elementary matrices over \(1,t\) generate it by addition and the commutator identity there.
Evaluation of \(t\) at a multiplicative generator of \(\mathbb F_{2^r}\) surjects onto \(\Gamma\), by elementary generation and the [finite field facts used in C482](Yin_C_A0482_v1.md#storing-all-steps-on-a-cyclic-orbit).
Take the images of one finite Kazhdan set together with the identity.
In the left regular representation of \(\Gamma\) on the orthogonal complement of the constants there is no nonzero invariant vector, also when pulled back to the fixed group.
Hence some \(s\) in the list moves \(\mathbf 1_Y-|Y|/|\Gamma|\) by at least \(\kappa\) times its norm for a fixed \(\kappa>0\), by the [Kazhdan pair inequality used in C483](../literature/pdf/BJ26.pdf#page=2).
The squared norm of the difference is \(2|sY\setminus Y|\) and that of the centered vector is at least \(|Y|/2\), giving (1) with \(\epsilon=\kappa^2/4\).

Let \(E\) be the projection of the set where one chosen nonzero linear functional on \(V\) vanishes, so \(E=(1+a)/2\) for the corresponding \(a\in A\).
Choose a fixed integer \(k\) with \(k\epsilon\ge1+\epsilon\).
For the index set \(I=\{1,\ldots,k\}\times S\) use the entries of the list \(S\) with their multiplicities.
Use the overgroup
\[
                 J=(A\times\mathbb Z^{I\times\Gamma})\rtimes\Gamma,
\]
with left translation on the last index of the free abelian factor.
Let \(a_{j,s}\) denote the basis element with last index the identity, and take the coordinate image on \(x\) of
\[
              x=B_j y_j,\qquad y_j=E y_j,\qquad
               B_j=\sum_{s\in S}a_{j,s}s,\qquad 1\le j\le k .        \tag{2}
\]
The projection onto this image is given by a fixed regular expression by taking the left support of the \(x\) selector on the kernel projection, as in [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails).
All matrix sizes are fixed here.

Write elements of \(J\) as \(\gamma n\) with \(\gamma\in\Gamma\) and \(n\) in the normal abelian subgroup.
Fourier transformation in \(n\) gives matrices on the \(\Gamma\) coordinates.
In the fiber for \(v\in V\) and torus coordinates \(\omega_{j,s,\gamma}\), multiplication by \(a_{j,s}\) on row \(\gamma\) uses \(\omega_{j,s,\gamma^{-1}}\), since \(\gamma^{-1}a_{j,s}\gamma\) is the corresponding basis element.
The label \(s\) sends column \(\delta\) to row \(s\delta\).
Thus every edge of every \(B_j\) has an independent Haar coordinate as weight.
The admissible columns for \(y_j\) are the set
\[
        D_v=\{\gamma\in\Gamma:\gamma v\text{ is in the set of }E\}.
\]
For \(v\ne0\) the orbit is all nonzero vectors, since elementary row operations reduce any such vector to the first coordinate vector.
For example a nonzero coordinate can first be moved to the first position by a swap in characteristic two, the others cleared by row additions and the first coordinate normalized by adding a multiple to the second row to make that coordinate one, then clearing the first and swapping.
Consequently \(|D_v|/|\Gamma|=(2^{m-1}-1)/(2^m-1)<1/2\).

Consider any subset of the columns of the system, writing \(X\subseteq\Gamma\) for its \(x\) columns and \(Y_j\subseteq D_v\) for its \(y_j\) columns.
The count of neighboring rows in the equations \(x-B_j y_j=0\) satisfies
\[
     \sum_j |X\cup S Y_j|
        \ \ge\ \sum_j\max\{|X|,(1+\epsilon)|Y_j|\}
        \ \ge\ |X|+\sum_j|Y_j|.
\]
Indeed the maximum is at least the convex combination with weights \(\epsilon/(1+\epsilon)\) and \(1/(1+\epsilon)\).
By [Hall's theorem](../literature/pdf/Hal35.pdf#page=2), in the form applied in [R107](../audits/reviews/Yin_R_A0107_v1.md#whole-argument-finding), there is a matching covering the columns.
In the corresponding square minor the monomial in the edge variables fixes the selected edges incident with all the \(y_j\) columns, including a choice among parallel edges.
The remaining rows specify uniquely their incident \(x\) columns, so the monomial cannot cancel.
A nonzero Laurent polynomial vanishes on a Haar null set, by iterated one-variable evaluation.
Thus the fiber equations have full column rank almost everywhere for nonzero \(v\).
When \(v=0\), each \(B_j\) is invertible almost everywhere by the same monomial argument with the identity matching, and \(x\) is arbitrary.
Kernel and image projections in these finite fibers are computed fiberwise by spectral calculus.
The projection on \(x\) is exactly \(p_0\).

For general \(m\) apply this argument on the subgroup generated by the first \(3\lfloor m/3\rfloor\) basis vectors and take a direct product with the remaining at most two cyclic groups, imposing those remaining equations by the corresponding averages.
If \(m<3\) the averages alone suffice.
For a linear subspace in a larger binary character space apply the result to the subgroup generated by the desired independent equations and take a direct product with a complement.
For affine equations multiply each label for a nonzero right side by an extra involution \(z\) and then intersect with \((1-z)/2\).
These modified independent labels and \(z\) are still independent, so the direct product construction applies.
Existing ambient groups can also be retained by amalgamation over the shared finite subgroup.

## A restriction on deterministic paths from the selected address

Suppose a finite probability space of equal atoms is identified with a partition in a group von Neumann algebra, with trace equal to the probability.
Consider a partial map moving each atom to another atom by one of a fixed finite list of permutations coming from conjugation by group labels.
The choice and the terminal set are specified by a fixed number of Boolean tests on this partition whose projections have uniformly bounded Fourier \(1\)-norm.
The number of atoms and the labels can vary.
Assume the map is undefined at terminals.
For \(l\ge1\), let \(Z_l\) be the projection of the terminals admitting a path of length \(l\) ending there.
Then
\[
               \tau Z_l\le1/(l+1),\qquad \|Z_l\|_1\le C_l             \tag{3}
\]
with \(C_l\) independent of the particular instance.
Indeed, choose one such path per terminal.
No vertex can be repeated or belong to two such paths, since the map is deterministic and the endpoint is terminal.
For the second bound take the union over the finitely many label sequences of length \(l\), using the tests translated from each intermediate vertex to the endpoint by the remaining permutations.
Conjugation preserves the coefficient norm and fixed Boolean operations preserve a uniform bound by submultiplicativity.

In the notation of [C720](Yin_C_A0720_v1.md#statement), when \(n^2/q\to\infty\), its (5) now gives
\[
            \limsup_i \tau(Q_i Z_{i,l})/u_i\le1/(l+1).
\]
It follows that the trace of the part of \(Q_i\) covered by terminals of paths with lengths tending uniformly to infinity is \(o(u_i)\).
Indeed it is eventually bounded by \(\tau(Q_i Z_{i,l})\) for each fixed \(l\), since a suffix of a longer path still ends at its terminal.
If in addition \(q_i\tau(P_0)\) stays bounded below by a positive constant as in [C706 (6)](Yin_C_A0706_v1.md#cost-of-the-interval-projection), these terminals cannot contain a fixed positive fraction of the interval in trace, since \(\tau(Q_i)=u_i q_i\tau(P_0)\).
The conclusion also holds for variable lengths if, for every fixed \(l\), the contribution of shorter paths is \(o(u_i)\).
For example this follows when the starting projection has trace tending to zero and bounded Fourier \(1\)-norm, since the images by the bounded number of words of length below \(l\) have the same two properties.
This rules out deterministic transport from the binary address by such a finite rule, even if the labels have nonamenable marked limits.
It allows cancellation among several branches of an operator equation, which need not have the same predecessor bound.

For the necessity of the extra hypothesis for the relative assertion, let the character space be \(\mathbb F_{2^m}^2\) and choose a primitive multiplicative element \(g\).
Use two commuting actions \(h,s\) multiplying the first and second coordinates respectively by \(g\), realized by the dual semidirect product as in [the orbit construction](#application-to-the-period-of-a-multiplicative-generator).
Set \(q=2^m-1\), let \(P_0\) select \((1,1)\) and take \(n=\lfloor q^{2/3}\rfloor\).
Stop at second coordinate one, and apply \(s\) at second coordinates other than zero and one.
Leave the map undefined also at zero.
Each test of a prescribed coordinate value has Fourier \(1\)-norm one, since it is a character-weighted subgroup average.
For each first coordinate the path starting at second coordinate \(g\) reaches the terminal in \(q-1\) steps.
These terminals cover \(Q\), whereas \(n^2/q\to\infty\) and \(q\tau(P_0)=q/(q+1)^2\to0\).

## Four generators of a finite linear group

Let \(K=\mathbb F_{2^r}\) and put \(\Gamma=\operatorname{SL}_2(K)\) and \(R=\lfloor r/8\rfloor\).
For every sufficiently large \(r\), there are four elements \(s_1,\ldots,s_4\) of \(\Gamma\) such that each of the pairs \(s_1,s_2\) and \(s_3,s_4\) generates \(\Gamma\).
They can be chosen with the following additional property.
For any reduced sequence \(b_1,\ldots,b_j\) in the four symbols and their inverses, of length \(1\le j\le R\), put
\[
        M_0=I,\qquad M_i=b_i\cdots b_1\quad(1\le i\le j).
\]
Then every nonempty sum of distinct indexed terms in this list is invertible.
In particular no nonidentity reduced word of length at most \(R\) fixes any nonzero column.

To construct them, work first over \(L=\mathbb F_2(t,T)\) with independent variables, and set
\[
      P_i=\begin{pmatrix}1&T^i\\T^{i+1}&1\end{pmatrix},\qquad
      s_i=P_i\begin{pmatrix}t&0\\0&t^{-1}\end{pmatrix}P_i^{-1}
                       \quad(1\le i\le4).
\]
Let \(\sigma\) fix \(T\) and send \(t\) to \(t^{-1}\).
The matrices of the form
\[
                  \begin{pmatrix}a&b\\T\sigma(b)&\sigma(a)\end{pmatrix}
                        \qquad(a,b\in L)
\]
are closed under sums and products, as follows by multiplying entries and using \(\sigma^2=\mathrm{id}\).
Each nonzero such matrix is invertible with inverse of the same form.
Indeed its determinant is \(a\sigma(a)+Tb\sigma(b)\), whose two summands when nonzero have opposite parity of the order at \(T=0\).
This determinant is fixed by \(\sigma\), and the assertion about the inverse follows by the two by two formula.
The \(P_i\) and the displayed diagonal matrix belong to this set.

As Laurent polynomials in \(t\), each letter and its inverse have top degree one.
The top coefficients are the two complementary rank one projections along the columns of \(P_i\), selecting the first and the second column respectively.
The eight lines have distinct slopes \(T^{i+1},T^{-i}\) for \(1\le i\le4\).
Thus in a reduced sequence the top coefficient of each next letter is nonzero on the image line of the preceding top coefficient.
The top degree of \(M_i\) is exactly \(i\), including degree zero at \(M_0\).
In any of the sums in question the term of greatest degree survives.
The preceding determinant argument proves the required invertibility over \(L\).

For each such sum of length parameter \(j\) clear the denominators of the entries by a product of the \(j\) determinants of the corresponding \(P_i\), one per letter with multiplicity.
Multiply its determinant after clearing by \(t^{2j}\).
The result is a nonzero polynomial over \(\mathbb F_2\) of degree at most \(4j\) in \(t\) and \(O(j)\) in \(T\) with an absolute constant.
Indeed each cleared letter has bounded degree in \(T\) and exponents in \(t\) between minus one and one.
Take \(t\in K^\times\) of order \(2^r-1\), using the [finite field facts of C482](Yin_C_A0482_v1.md#storing-all-steps-on-a-cyclic-orbit).
Its degree over \(\mathbb F_2\) is \(r\), since it generates all nonzero field elements.
The polynomial in \(T\) therefore remains nonzero, as \(4R<r\).
The number of polynomials is at most \(\sum_{j=1}^R 8^j 2^{j+1}\).
The total number of forbidden specializations of \(T\) is \(O(R16^R)=o(2^r)\), including the finitely many zeros of the denominators and of the differences of the slopes, and \(T=0\).
A remaining choice gives all the required invertibilities.

Here are details of generation to avoid any generic generation assumption.
Conjugate one of the two pairs so that the first generates all \(A(y)=\operatorname{diag}(y,y^{-1})\), \(y\in K^\times\).
The second generates all \(B(x)=P A(x)P^{-1}\) with \(P\) the change of basis.
All four entries of \(P\) are nonzero by distinctness of the four lines.
Writing \(B(x)=(b_{ij}(x))\), the off-diagonal entries are nonzero constants times \(x+x^{-1}\), and each diagonal entry is a nontrivial linear combination of \(x,x^{-1}\).
Choose \(x,z\) so that both matrices have no zero entry and
\[
                     b_{12}(x)b_{21}(x)\ne b_{12}(z)b_{21}(z).
\]
This excludes only a bounded number of values at each choice, since \(x+x^{-1}\) has fibers of size at most two and squaring is injective.
In \(B(x)A(y)B(z)\), choose \(y\) with
\[
            y^2=\frac{b_{22}(x)b_{21}(z)}{b_{21}(x)b_{11}(z)}
\]
to kill the lower left entry, using bijectivity of squaring.
The upper right entry cannot also vanish.
Otherwise the second formula for \(y^2\) from this entry would give
\[
       b_{11}(x)b_{22}(x)b_{12}(z)b_{21}(z)
          =b_{11}(z)b_{22}(z)b_{12}(x)b_{21}(x),
\]
contrary to the choice since \(b_{11}b_{22}=1+b_{12}b_{21}\).
Multiplying by a diagonal and conjugating by all diagonals gives all upper elementary matrices.
Interchanging the two coordinates throughout gives all lower elementary matrices as well.
Row additions together with the diagonals suffice to reduce any determinant one matrix to the identity, since a swap in characteristic two is a product of three row additions.
This proves both generation assertions.

## A colouring by a fixed number of binary coordinates

Fix an integer \(l\ge4\) and take \(V=M_{2\times l}(K)\) for now, with \(N=2^{2lr}\).
Let \(\Gamma\) act by left multiplication.
On the nonzero vertices take directed edges \(v\longrightarrow s_i v\) for all four symbols.
Include the formal reverse of each edge in reading paths.
At each vertex each outgoing letter, including inverse letters, specifies exactly one possible edge.
In particular a path without immediate backtracking has a reduced sequence of symbols.
The preceding calculation shows that the girth is greater than \(R\).
It also shows that for every such sequence of length \(j\le R\) and every \(v\ne0\), the vectors \(M_0v,\ldots,M_jv\) are linearly independent over \(\mathbb F_2\).
Indeed a nontrivial relation would give a sum of the matrices killing a nonzero column.

Put \(L_0=\lfloor R/8\rfloor\) and \(b=256(l+1)\).
There is a binary linear map \(C:V\to\mathbb F_2^b\) for which the labels
\[
                     (i,C(v),C(s_i v))                              \tag{4}
\]
distinguish all paths without immediate backtracking of length \(L_0\).
A reverse edge has the formal inverse label.
Choose the rows of \(C\) independently and uniformly.
For a fixed reduced sequence of length \(L_0\), paths with the same labels and different starting vertices would give a nonzero difference vector \(v\) with
\(C(M_jv)=0\) for \(0\le j\le L_0\).
For each \(v\) the probability is \(2^{-b(L_0+1)}\) by independence of the vectors before applying \(C\).
The union bound \(2^{2lr}8^{L_0}2^{-b(L_0+1)}\) tends to zero.
Equal starting vertices and equal labels already determine the path, proving the assertion.

## Separating two values at one vertex

Let \(B\) be a subset of the rank two matrices in \(V\) with at most one element in each \(\Gamma\)-orbit.
We next give a fixed expression for \(p_B\).
Call the first pair of symbols red and the second pair blue.
Let \(E_0\) be the set where a fixed nonzero binary functional on \(K\) vanishes on all \(l\) first-row entries, and let \(E_1=V\setminus E_0\).
Both sets meet every nonzero orbit for \(2r>l\).
For \(E_0\), the conditions on the new first row of the acting matrix are \(l\) homogeneous binary linear equations on \(2r\) bits, with a nonzero solution that can be completed to a determinant one matrix.
For \(E_1\), take a nonzero column and prescribe its first entry after the transformation to have functional value one, using a row with that pairing and completing again.
Both projections are fixed products of character tests or their complements.
It suffices to realize separately \(B\cap E_0\) and \(B\cap E_1\) and take their join.

Fix one of these two parts, denoted \(B'\), and call the opposite set \(E\).
Split each vertex \(v\in B'\) in the labelled graph (4) into two vertices \(v_R,v_B\), attaching all red edges incident to \(v\) to \(v_R\) and all blue edges to \(v_B\).
Leave all other vertices of the graph unchanged, writing \(v_R=v_B=v\) for them.
In each orbit the red edges connect the red vertices and the blue edges connect the blue vertices by the two generation assertions.
These connected graphs share at least one vertex in \(E\).
The split graph is reduced as a labelled graph, and its map to the unsplit graph is locally injective on the edges at each vertex.
Thus no new short reduced circuit is introduced.
Also each oriented edge of the unsplit graph has exactly one lift.
Consequently distinct immersed paths with the same label have length less than \(L_0\).
This proves graphical \(C'(1/6)\) since \(8L_0\le R\), including comparisons between different components.

Use the group \(H\) on the alphabet in (4), with relations the labels of the closed paths in this split graph.
This is the convention of [Gruber, arXiv:1210.0178v2, Definitions 1.1–1.3, pp. 2–4](../literature/pdf/Gru15--arxiv-v2.pdf#page=3).
In particular a piece contained in a simple circuit has two distinct label-preserving maps into the graph.
The label of such a path is reduced, so both maps give immersed paths and the preceding uniqueness argument applies.
By [Lemma 2.3 and the preceding implication, p. 7](../literature/pdf/Gru15--arxiv-v2.pdf#page=7), graphical \(C'(1/6)\) implies \(C(7)\), hence \(Gr(6)\).
By [Lemma 4.1, pp. 25–26](../literature/pdf/Gru15--arxiv-v2.pdf#page=25), each component has an injective map \(v\mapsto p(v)\in H\) for which a directed edge from \(v\) to \(w\) with label \(g\) satisfies \(p(w)=p(v)g\).
I checked these definitions, the implication and the embedding statement in the indicated original on 16 December 2026 UTC and use the theorem as an external input.
Only injectivity is needed.
Take two copies of \(H\) in their free product \(H*H\) and view \(A\) inside
\[
                       (A\rtimes\Gamma)\times(H*H).
\]
The action on \(A\) is specified by \(v(s_i^{-1}a s_i)=(s_i v)(a)\), so conjugation by \(s_i\) sends the projection at \(v\) to that at \(s_i v\).

Here is the system for the first copy of \(H\).
For symbol \(i\), let \(D_i\) be the operator acting on each character \(v\) by the inverse of the corresponding group label (4).
This uses only a fixed number of terms.
Indeed \(C(v)\) and \(C(s_i v)\) are read using \(2b\) binary linear tests, each implemented by a subgroup element taking values \(1,-1\).
For each pattern multiply the projections for the given bit values and multiply the product by the inverse label in \(H\), then sum over the patterns.
This defines \(D_i\) also at zero.
With unknowns \(y,z\) impose
\[
          y=s_iD_i y\quad(i=1,2),\qquad
          z=s_iD_i z\quad(i=3,4),\qquad p_E(y-z)=0.                 \tag{5}
\]
Use the output \(x=(1-p_{\{0\}})(y-z)\), with \(p_{\{0\}}\) available by [the separate zero-character construction](#extracting-a-binary-address-by-a-fixed-expression) after amalgamating over \(A\).
Take the projection on the closed image on \(x\) of this system.
Repeat with the second copy of \(H\) and take the join of the two projections.
These are fixed regular expressions.
Although a projection onto the zero character uses an extension, its value is in \(\mathbb QA\) and one may check the equations before that extension by the right coset decomposition.

For verification, write elements of the semidirect product as \(\gamma a\), with \(\gamma\in\Gamma\) and \(a\in A\).
Fourier transformation in \(a\) gives a fiber for each \(v\in V\) with one copy of \(\ell^2(H*H)\) at each \(\gamma\).
The character at \(\gamma\) for the action of \(\mathbb CA\) is \(\gamma v\), since a label \(a_0\in A\) acts by \(v(\gamma^{-1}a_0\gamma)\).
For example a red equation sends \(y_\gamma\) to \(y_{s_i\gamma}=g^{-1}y_\gamma\) with \(g=(i,C(\gamma v),C(s_i\gamma v))\).
For \(v\ne0\), the red solutions and blue solutions separately are exactly
\[
               y_\gamma=p((\gamma v)_R)^{-1}\xi,\qquad
               z_\gamma=p((\gamma v)_B)^{-1}\xi'
\]
for arbitrary \(\xi,\xi'\in\ell^2(H*H)\).
Indeed these are solutions by the edge relation for \(p\), and each family is determined by one value by connectivity on \(\Gamma\).
The equality on \(E\) gives \(\xi=\xi'\) since the two vertices there coincide.
It holds at all other unsplit vertices as well.
The output is therefore zero unless \(\gamma v\in B'\).
When the orbit meets \(B'\) this occurs at exactly one \(\gamma\), since the rank two vertex has trivial stabilizer and the orbit contains exactly one split vertex.
At this coordinate the output ranges over the image of
\[
                    p((\gamma v)_R)^{-1}-p((\gamma v)_B)^{-1}.
\]
The two labels are distinct by the component embedding.
The orthogonal complement of this image is the invariant subspace of a nonidentity group element in the first factor, as follows by applying the adjoint to a test vector.
For the second system the analogous element belongs to the second factor.
A vector in both orthogonal complements would be invariant under their product, which has infinite order by the free product normal form.
Its orbits on the group are infinite, so the vector is zero by square summability.
The closed sum of the two images is thus the full coordinate.
The fiber at zero produces no output by the zero-character cut.
This proves that the join is precisely \(p_{B'}\), without a torsion-freeness requirement on \(H\).

## Covering an arbitrary sparse set

Retain \(V=M_{2\times l}(K)\) and write \(D=|\Gamma|=2^r(2^{2r}-1)\), by first choosing a nonzero row and then a row giving determinant one.
For a given \(\eta>0\), choose the fixed integer \(l\ge4\) with \(2l\eta>3\).
For each \(v\in S\setminus\{0\}\) consider a uniformly chosen invertible binary linear change of coordinates.
The probability that the image of \(v\) has rank less than two is \(O(2^{-(l-1)r})\), since the rank one matrices are products of a nonzero column and a nonzero row with a scalar redundancy of \(2^r-1\).
For a second distinct nonzero vector, the two vectors are linearly independent over \(\mathbb F_2\).
Conditional on the first image, the second is uniform among the \(N-2\) other nonzero vectors by extension of bases.
The probability of any collision with the first orbit is therefore at most
\[
                      |S|D/(N-2)=O(2^{-(2l\eta-3)r}).
\]
Consequently the probability that \(v\) is not a rank two point alone in its orbit among the images of the selected points is \(O(2^{-\delta r})\), where \(\delta=\min(l-1,2l\eta-3)>0\).
Choose \(k>2l/\delta\) independent uniformly distributed changes of coordinates, where \(k\) is a fixed integer.
The probability that some nonzero selected point fails for all changes is at most \(N O(2^{-\delta r})^k=o(1)\).
We can therefore partition the nonzero selected points among these \(k\) descriptions, assigning each point to one successful change.
Each part satisfies the hypotheses on \(B\) in its own coordinates.
Use the original group \(A\) with the corresponding action for each change and amalgamate the overgroups over \(A\).
The finitely many projections still have their stated values by subgroup inclusion and we take their join, adding \(p_{\{0\}}\) if requested.
The injections use [amalgam normal form as in C649](Yin_C_A0649_v1.md#a-calibration-and-the-remaining-question).

For arbitrary \(m\), take \(r=\lceil m/(2l)\rceil\) and complete the binary coordinates by fewer than \(2l\) dummy bits.
Prescribe the target \(S\) independently of these bits.
Its size in the enlarged space is at most \(2^{2l}2^{2lr(1-\eta)}\) for \(0<\eta\le1\), so only a constant changes in the collision estimate.
For \(\eta>1\) and \(m>0\) the empty set suffices.
There are only boundedly many smaller dimensions before the construction applies, and the character projections there are sums of a bounded number of products of bit projections.
This proves the assertion for all dimensions.

## Application to the period of a multiplicative generator

In general, let \(h\) generate an infinite cyclic group acting on \(A\) by the automorphism dual to an invertible linear map on \(V\).
In the semidirect product the conjugation by \(h\) permutes the character projections according to that map.
Choose any orbits of one common length \(q\) and a starting vertex on each.
Let \(P_0\) be the sum of the starting projections and \(P_j=h^jP_0h^{-j}\).
Then \(P_q=P_0\), the first \(q\) projections are pairwise orthogonal, and \(q\tau(P_0)\) is precisely the selected orbit mass.
For nonzero \(j\), \(\tau(h^jP_0)=0\) by the quotient onto the infinite cyclic group.
Any subset of the positions, including any consecutive interval, can be selected in a fixed expression after amalgamation over \(A\) whenever the total number of selected vertices is at most \(N^{1-\eta}\).

Identify \(V\) with the additive group of the field with \(2^m\) elements and act by multiplication by a generator of its multiplicative group.
The nonzero characters form one orbit with period \(q=2^m-1\) and \(q\tau(P_0)=1-2^{-m}\), as in [C698](Yin_C_A0698_v1.md#intervals-in-group-extensions).
For \(n\le2^{m(1-\eta)}\) the projection \(Q=\sum_{j=0}^{n-1}P_j\) is given by the fixed expression just constructed after amalgamation over \(A\).
Thus no rank approximation error occurs.
For example \(d=\lfloor2^{3m/8}\rfloor\) and \(n=\lfloor q/(16d)\rfloor\) give the size and adjacent degree inequalities in [C706 (1)](Yin_C_A0706_v1.md#statement) for consecutive sufficiently large \(m\), with \(c=1/32\).
The periods in this example are not nested.
The construction therefore addresses the interval and does not by itself establish the required subsequence of independent columns in C706.

## Current assessment

[Selected decision](#decision-reviewed-sparse-sets)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:01 |
| status | open |
| reason | The correction states the orbit mass assumption used for the last relative assertion on deterministic paths. The two-coordinate example gives its necessity at this generality. Independent review of the revised material is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Deterministic paths](#a-restriction-on-deterministic-paths-from-the-selected-address) | The restriction (3), the bound relative to u, the positive lower bound on orbit mass for the relative conclusion and the counterexample without it. |
| argument | [Zero](#extracting-a-binary-address-by-a-fixed-expression) | The expander and matching construction, auxiliary abelian group and edge weights in (1)–(2). |
| argument | [Paths](#a-restriction-on-deterministic-paths-from-the-selected-address) | Disjointness, the Fourier bound, the relative estimate and the two-coordinate example. |
| argument | [Generators](#four-generators-of-a-finite-linear-group) | Invertibility of all indicated sums and generation by each pair. |
| argument | [Colouring](#a-colouring-by-a-fixed-number-of-binary-coordinates) | Path separation by binary linear tests. |
| argument | [Separation](#separating-two-values-at-one-vertex) | Splitting vertices, small cancellation, group labels, the two systems in (5) and the orthogonal complements. |
| argument | [Cover](#covering-an-arbitrary-sparse-set) | Random linear changes, dummy bits, finite alternatives and amalgamation. |
| argument | [Orbits](#application-to-the-period-of-a-multiplicative-generator) | Semidirect product, primitive multiplication, trace and selection. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Coordinate images and operations in the regular closure. |
| dependency | [Ershov and Jaikin-Zapirain](../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) | Theorem 1.1 at the elementary group in three variables over the polynomial ring in one variable. |
| dependency | [C483](Yin_C_A0483_v1.md#the-finite-quotient-test) | Elementary generation and the Kazhdan pair inequality. |
| dependency | [C482](Yin_C_A0482_v1.md#storing-all-steps-on-a-cyclic-orbit) | Existence of finite fields and a generator of their multiplicative group. |
| dependency | [Hall](../literature/pdf/Hal35.pdf#page=2) | Theorem 1 for matching the columns in (2). |
| dependency | [C720](Yin_C_A0720_v1.md#statement) | Fourier estimate (5) in the restriction on deterministic paths only. |
| dependency | [Gruber](../literature/pdf/Gru15--arxiv-v2.pdf#page=3) | Definitions 1.1–1.3, [Lemma 2.3](../literature/pdf/Gru15--arxiv-v2.pdf#page=7) and [Lemma 4.1](../literature/pdf/Gru15--arxiv-v2.pdf#page=25) for the injection of each component after splitting. |
| dependency | [C649](Yin_C_A0649_v1.md#a-calibration-and-the-remaining-question) | Free product with amalgamation and preservation under subgroup inclusion. |
| support | [C698](Yin_C_A0698_v1.md#intervals-in-group-extensions) | The period of primitive multiplication. |
| support | [C706](Yin_C_A0706_v1.md#cost-of-the-interval-projection) | The interval question and the indexing convention. |

### Decision reviewed-sparse-sets

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:08 |
| status | proved |
| reason | The fixed expression works for every fixed positive exponent saving, with variable overgroups and labels. The relative statement on terminals uses the additional positive lower bound on orbit mass. This table includes the sparse and orbit statements covered by the review and gives the direct anchors for the two upstream estimates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sparse sets](#arbitrary-sparse-subsets) | A fixed rational expression at any fixed exponent saving, with a different overgroup and marking allowed at each instance. |
| statement | [Orbits](#application-to-the-period-of-a-multiplicative-generator) | Selections on equal length orbits for any binary linear action, with the mixed trace identities. |
| statement | [Deterministic paths](#a-restriction-on-deterministic-paths-from-the-selected-address) | The restriction (3), the bound relative to u, the positive lower bound on orbit mass for the relative conclusion and the counterexample without it. |
| argument | [Zero](#extracting-a-binary-address-by-a-fixed-expression) | The expander and matching construction, auxiliary abelian group and edge weights in (1)–(2). |
| argument | [Paths](#a-restriction-on-deterministic-paths-from-the-selected-address) | Disjointness, the Fourier bound, the relative estimate and the two-coordinate example. |
| argument | [Generators](#four-generators-of-a-finite-linear-group) | Invertibility of all indicated sums and generation by each pair. |
| argument | [Colouring](#a-colouring-by-a-fixed-number-of-binary-coordinates) | Path separation by binary linear tests. |
| argument | [Separation](#separating-two-values-at-one-vertex) | Splitting vertices, small cancellation, group labels, the two systems in (5) and the orthogonal complements. |
| argument | [Cover](#covering-an-arbitrary-sparse-set) | Random linear changes, dummy bits, finite alternatives and amalgamation. |
| argument | [Orbits](#application-to-the-period-of-a-multiplicative-generator) | Semidirect product, primitive multiplication, trace and selection. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Coordinate images and operations in the regular closure. |
| dependency | [Ershov and Jaikin-Zapirain](../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) | Theorem 1.1 at the elementary group in three variables over the polynomial ring in one variable. |
| dependency | [C483](Yin_C_A0483_v1.md#the-finite-quotient-test) | Elementary generation and the Kazhdan pair inequality. |
| dependency | [C482](Yin_C_A0482_v1.md#storing-all-steps-on-a-cyclic-orbit) | Existence of finite fields and a generator of their multiplicative group. |
| dependency | [Hall](../literature/pdf/Hal35.pdf#page=2) | Theorem 1 for matching the columns in (2). |
| dependency | [C720](Yin_C_A0720_v1.md#fourier-coefficients) | Fourier estimate (5) in the restriction on deterministic paths only. |
| dependency | [Gruber](../literature/pdf/Gru15--arxiv-v2.pdf#page=3) | Definitions 1.1–1.3, [Lemma 2.3](../literature/pdf/Gru15--arxiv-v2.pdf#page=7) and [Lemma 4.1](../literature/pdf/Gru15--arxiv-v2.pdf#page=25) for the injection of each component after splitting. |
| dependency | [C649](Yin_C_A0649_v1.md#the-two-amalgamations-and-one-integral-matrix) | Free product with amalgamation and preservation under subgroup inclusion. |
| support | [C698](Yin_C_A0698_v1.md#intervals-in-group-extensions) | The period of primitive multiplication. |
| support | [C706](Yin_C_A0706_v1.md#cost-of-the-interval-projection) | The interval question and the indexing convention. |
| review | [R683 v2](../audits/reviews/Yin_R_A0683_v2.md#finding) | Independent review of all of v2, including both normalizations of (3), the counterexample, the component injection, both systems and the common expression. |
