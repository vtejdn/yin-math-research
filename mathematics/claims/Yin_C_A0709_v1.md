---
author: Yin
---

# Recovery from short relations and a single integral test for abelian descent

The main researcher for Yin suggested asking which short relations determine an affiliated function on a fixed marked abelian subgroup.
The delegated researcher developed the following tests on 15 December 2026 UTC for [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The short words which land in the subgroup must be read with their actual values when comparing two ambient groups.
In a double of the same group, ordinary relations and membership tests suffice for comparing nearby markings.
We use this distinction both for exact recovery and for a compactness argument on rational formulas.

## Statement

Let \(\mathcal G\) be either of the following classes.

* All discrete groups.
* All torsion-free discrete groups, under the additional assumption that [complex strong Atiyah for torsion-free groups](../tasks/Yin_T_A0001_v1.md#contract) fails.

Assume individual determinant class throughout \(\mathcal G\), with zero omitted as in [A0006](../tasks/Yin_T_A0006_v2.md#contract).
Use left convolution, the group von Neumann algebra \(M_G\) with trace summed on matrix diagonals as \(\operatorname{tr}\), its affiliated algebra \(U_G\) and \(\operatorname{rk}\) for the trace of the range projection.
For a conjugation-stable subfield \(K\subseteq\mathbb C\), let \(R_K(G)\) and \(E_K(G)\) be the actual regular closure of \(KG\) and its rank closure there.
For a torsion-free abelian subgroup \(A\le G\), use \(C_A=\operatorname{Frac}(\mathbb C A)\), and let \(G^{[s]}\) be the free product of \(s\) copies of \(G\) over \(A\).
We call the following the universal descent assertion in this class.
\[
                 E_{\mathbb C}(G)\cap U_A=C_A
                 \qquad(G\in\mathcal G,\ A\le G
                      \text{ torsion-free abelian}).                  \tag{1}
\]

Fix a finite scalar regular expression \(g\) over \(K\) on \(l\) group labels and \(0\le\delta<1/2\).
Use \(g_G\) for its evaluation on a chosen list \(x\) of labels in \(G\).
Consider functions
\[
           f\in E_{\mathbb C}(G)\cap U_A,\qquad
                                 \operatorname{rk}(f-g_G)\le\delta .  \tag{2}
\]
For \(R\ge1\) record for each word \(w\) of length at most \(R\) on the labels and their inverses the value
\[
            \eta_R(w)=
               \begin{cases}
                  w(x) & w(x)\in A,\\
                  \bot & w(x)\notin A ,
               \end{cases}                                           \tag{3}
\]
where \(\bot\) is a symbol outside \(A\).

1. There is a radius \(R\) depending only on \(g,\delta\) and the class such that (3) determines \(f\) exactly among all instances of (2) with the same \(A\).
   The finitely many recorded elements generate a subgroup \(A_0\) with \(f\in U_{A_0}\).
   In any realization of the same data, even without (2) there, a fixed finite expression over \(K\) recovers \(f\) on a bounded number of copies amalgamated over \(A\).
   One can use the relative presentation containing just \(A_0\), the \(l\) labels and the relations \(w=\eta_R(w)\) with \(\eta_R(w)\ne\bot\), taking the universal torsion-free quotient when required.
2. Assertion (1) is equivalent to the following uniform conclusion.
   For every such fixed \(g,\delta\), all possible \(f\) in (2) are given by a finite list of quotients of group-ring sums in the recorded elements, allowing complex coefficients.
   One can use a fixed finite collection of ordinary word and subgroup membership tests to select a quotient.
   This permits unbounded lengths for the recorded elements in an independently given basis of \(A\).
   Even when \(A\) and its basis are fixed, the number of different functions in (2) need not be finite.
3. For (1) it suffices to test \(R_{\mathbb Q}(V)\cap U_A\subseteq C_A\) on all finitely generated free abelian subgroups of the single finitely presented two-generator group \(V\) of [C561](Yin_C_A0561_v1.md#the-two-universal-groups), using \(V_{\rm all}\) or \(V_*\) in the respective class.
   In fact there are a single countable free abelian subgroup \(B\le V\), an infinite-order element \(a\in V\), a fixed finite integral word matrix \(Y(t)\) with constants in \(V\), and a selection \(L\) of two coordinates of its input such that (1) is equivalent to
   \[
        s\big(\mathbb E_B(L\pi_{\ker Y(a^j)} L^*)\big)
                       \ \in M_2(C_B)\qquad(j\ge1).                 \tag{4}
   \]
   Here \(s\) denotes support and \(\mathbb E_B\) the entrywise trace-preserving subgroup expectation.
   The same \(a,B,Y,L\) work for every \(j\).
   The test uses no quantitative lower bound on the positive trace of a selected subspace.
   It does not assert an effective choice of a basis for \(B\) or verify the tests in (4).

## Comparing groups on the same abelian subgroup

We use the [graph recovery and short word bound of C705](Yin_C_A0705_v1.md#a-uniform-support-bound).
For \(m=\lceil(1-2\delta)^{-1}\rceil\) put \(s=2m\).
There is a fixed expression \(\Phi\) over \(K\) in the \(s\) lists of labels such that in every instance of (2),
\[
                             \Phi_{G^{[s]}}=f .
\]
Explicitly, take the graphs of the \(s\) evaluations of \(g\), meet consecutive pairs, join the \(m\) meets, then recover the function from the left column of the result by a relative inverse.
The formula is defined also on other inputs, without a prior assertion that the resulting projection is a graph.
All subgroup inclusions preserve traces and the relative inverses by right coset decomposition.
The free products over subgroups used here stay in the selected class by normal form.

For any fixed finite regular expression, its rank on a marked group in the class is continuous for the marked group topology, by the [graph equations of C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) and [C489, part 3](Yin_C_A0489_v1.md#statement) or [C491, part 3](Yin_C_A0491_v1.md#statement).
Indeed one takes the difference of the nullities before and after setting the output to zero in its graph system.
Thus markings agreeing on sufficiently many initial word tests have ranks differing by less than \(1/5\).
This is uniform by the compactness argument with finite words in the [short word bound of C705](Yin_C_A0705_v1.md#a-uniform-support-bound).
Take \(R\) large enough for this estimate on the difference of two evaluations of \(\Phi\), and also large enough for the short word bound on (2).

Let \(G'\) with its \(l\) labels contain the same abelian group \(A\) and have the same data (3).
Compare
\[
                     G^{[s]} *_{A} (G')^{[s]}
                        \quad\text{and}\quad G^{[2s]} .
\]
They agree on all relation tests of length at most \(R\) in the \(2s\) marked lists.
Indeed in reducing a word, each syllable at each step is represented by a word of length at most the initial length, in one list of labels.
If it lies in \(A\), the same word read in any other list gives exactly the same element of \(A\) by (3).
Thus one can move it to the neighboring syllable using this same word without increasing total length.
Both reductions have the same membership tests and proceed identically.
A reduced word involving more than one group is nontrivial, and a final one-group word is the identity precisely when (3) gives the identity.
This proves the agreement, even if a short syllable in \(A\) would require a very long word in its chosen basis.

The difference of the two evaluations vanishes in \(G^{[2s]}\), so
\[
              \operatorname{rk}\big(f-\Phi_{(G')^{[s]}}\big)<1/5    \tag{5}
\]
in the mixed amalgam, passing to subgroups generated by the marked lists for the continuity argument.
If \(G'\) also gives an instance \(f'\) of (2), then \(\Phi_{(G')^{[s]}}=f'\).
The [field conclusion of C699](Yin_C_A0699_v1.md#the-gap-on-a-virtually-abelian-subgroup) for the common \(A\) implies \(f=f'\), since a nonzero difference would have rank one.

Without assuming (2) in \(G'\), apply the same graph recovery to (5) with error bound \(1/5\) in four copies of the mixed amalgam over \(A\).
The resulting formula uses only the labels in the four copies of \((G')^{[s]}\).
These copies generate \((G')^{[4s]}\) by normal form.
Hence \(f\) is recovered by that formula over \(K\) in \((G')^{[4s]}\), with its original value as an affiliated operator on \(A\).
This direction uses \(f\) in the complex rank closure of the mixed group, supplied by the initial \(G\).
It makes no assumption on that membership in \(G'\).

### A presentation using only the recorded relations

Put \(A_0=\langle\eta_R(w):\eta_R(w)\ne\bot\rangle\le A\).
The short word bound gives \(f\in U_{A_0}\).
Replacing the target subgroup by \(A_0\) does not change any value in (3).
Use the quotient
\[
             \Lambda=(A_0*F(x_1,\ldots,x_l))/
                  \langle\!\langle w(x)\eta_R(w)^{-1}:
                         \eta_R(w)\ne\bot\rangle\!\rangle
\]
with precisely the words from (3).
The map to \(G\) given by the recorded subgroup and the original labels is the identity on \(A_0\), so this subgroup embeds in \(\Lambda\).
If required, take the universal torsion-free quotient by the [recursive rule in C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words), taking the least normal subgroup of relators closed under \(u^b\mapsto u\) for \(b\ge1\).
The map to \(G\) then still exists and \(A_0\) still embeds.
All prescribed equations hold.
If any word marked by \(\bot\) represented an element of \(A_0\), its image in \(G\) would lie there, impossible.
This gives the required realization over \(A_0\).
The same reasoning works with \(A\) itself in place of \(A_0\), giving the realization over all of \(A\).

Since \(A_0\) is finitely generated free abelian, in the unrestricted case the presentation over \(A_0\) is an ordinary finite presentation once the actual recorded elements are specified in a basis.
In the torsion-free case the presentation after taking the quotient is recursive, meaning that its relators are computably enumerable.
There is no uniform bound here for the lengths of those coordinates.
Finite amalgams over \(A_0\) preserve these respective presentation properties by taking the vertex relations and identifying its finite generating lists.
This proves part 1.

In particular for a fixed countable \(A\) and fixed expression there are at most countably many possible functions in (2) across all ambient groups in the class.
The same is true on taking the union over all expressions over a countable field, with arbitrary finite label lists.
If one bounds the lengths of the recorded values in a fixed finite generating set of \(A\), the number of functions for a fixed expression is finite.
For the limitation take \(A=G=\langle h\rangle\) infinite cyclic, with its generator fixed, and the two labels \(h,h^N\) for varying \(N>0\).
Let \(g\) return the second label and \(f=h^N\).
Even at error zero these give infinitely many functions.
All subgroup membership tests are the same, and any fixed finite list of ordinary relation tests on these labels and the basis stabilizes as \(N\to\infty\), by the linear exponents in \(N\).
Thus the ordinary finite tests alone cannot determine the function.

## Finite lists of rational formulas

Use the compact space of groups generated by an \(l\)-tuple, with a distinguished torsion-free abelian subgroup \(A\).
Record both the ordinary word tests and the tests of membership in \(A\).
Indeed the true relations form the kernel of the free group map, and the words in \(A\) form a subgroup containing that kernel.
The conditions that this subgroup modulo the kernel be abelian and torsion-free are closed on the two lists of bits, using commutators and positive powers.
The class condition is closed as well.
Diagonal subsequences on the countably many words give compactness.

For any fixed \(s\) the marked amalgam \(G^{[s]}\) depends continuously on this decorated marking.
As before one can move a syllable in \(A\) unchanged between copies.
All the syllable tests in this self-amalgam require only the two lists of bits and no coordinates for elements of \(A\).
The same holds for an additional doubling over \(A\).

Let \(\Phi\) be the expression from part 1 and write \(u=\Phi_{G^{[s]}}\).
Take the subspace given by the two conditions
\[
                     u\in U_A,\qquad
                     \operatorname{rk}(u-g_G)\le\delta              \tag{6}
\]
with \(g_G\) in the first copy.
This subspace is closed.
Indeed affiliation in the first condition is equivalent to rank zero for the difference of the two copies of \(u\) in the further double, by Fourier support of the graph projection.
The rank continuity in part 1 applies to both conditions.

Every instance of (2) is seen in this subspace.
If the original labels do not generate \(G\), take the subgroup \(G_0\) they generate and replace \(A\) by \(A\cap G_0\).
The given \(f\) lies in \(U_{A\cap G_0}\) by part 1.
The \(s\) copies of \(G_0\) in \(G^{[s]}\) generate their free product over \(A\cap G_0\) by the same normal form.
The recovered expression still has value \(f\) there, and (6) holds.
This reasoning needs no prior proof that \(f\) belongs to \(E_{\mathbb C}(G_0)\).

Suppose (1) holds.
At any point of (6), \(u\in C_A\).
In fact \(u\in C_{A_0}\) with \(A_0\) generated by the recorded short words as above.
The short word bound applies to \(u\) in \(G^{[s]}\) with \(g_G\) on the first list, giving \(u\in U_{A_0}\).
For any subgroup \(A_0\le A\) one has \(C_A\cap U_{A_0}=C_{A_0}\).
Indeed write \(u=P/Q\) with \(P,Q\in\mathbb C A,\ Q\ne0\) and split \(P,Q\) into parts on the finitely many cosets of \(A_0\) in their supports.
Multiply \(Q u=P\) by the strictly positive bounded function \(1/(1+|u|)\) in \(M_{A_0}\), making the other multiplier \(u/(1+|u|)\) bounded as well.
The disjoint Fourier cosets separate, giving the original equation on each coset separately by canceling the bounded multiplier in the affiliated algebra.
Take one coset with nonzero denominator and cancel the common coset representative.

Thus there are two group-ring expressions \(P,Q\) in the finitely many named words representing elements of \(A_0\), with fixed complex coefficients at this point, such that \(Q\ne0\) and \(Q u=P\).
In a neighborhood of the point the chosen words still belong to \(A\) and \(Q\) remains nonzero by finitely many relation tests.
Within (6) there, \(Q u-P\) is in the field on \(A\) and its rank can only be zero or one.
By continuity it stays zero in a smaller neighborhood.
We have obtained an open cover by cylinders carrying rational formulas.
Compactness gives a finite subcover, and choosing the first matching cylinder needs just a fixed finite set of word and subgroup membership tests.
The formulas use products of the named short words, irrespective of how those words are expressed in a basis of \(A\).
This gives part 2 in the forward direction.
Conversely take any \(f\in E_{\mathbb C}(G)\cap U_A\) and one approximant \(g_G\) within \(1/4\) in rank over \(\mathbb C\).
The finite-list assertion gives \(f\in C_A\), proving (1).

## A single ambient group

We use the [short word and coefficient reductions of C705](Yin_C_A0705_v1.md#statement).
If (1) fails, there is a finitely generated free abelian \(A\) with
\[
                         f\in R_{\mathbb Q}(G)\cap U_A,\qquad f\notin C_A .
                                                                        \tag{7}
\]
By the presentation in part 1 with error zero, \(f\) with exactly the same value belongs to the actual rational regular closure of a group containing this \(A\) in the selected class, finitely presented in the unrestricted case and recursively presented in the torsion-free case.
Here use the full \(A\) in the relative presentation.
By [C561](Yin_C_A0561_v1.md#the-two-universal-groups), this group embeds in \(V\).
Thus the first test of part 3 suffices.
We will use (7) on \(V\) itself, identifying \(A\) with its image.

Both versions of \(V\) contain every countably generated recursively presented group of the corresponding class.
For the torsion-free assertion this is [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) followed by the embedding in C561.
For the unrestricted assertion use [Chiodo, Theorem 2.2, p. 3](../literature/pdf/Chi14--arxiv-v4.pdf#page=3) as in [C478](Yin_C_A0478_v1.md#one-fixed-group) to embed such a group in a finitely presented group, then use C561.
We use the embedding statements at that scope.

## A fixed expression for a positive part of the graph

We give the coding argument in detail because here it is important to preserve two output coordinates of a graph.
It will suffice to obtain their projection on a single nonzero auxiliary subspace.
No lower bound independent of the graph size is needed.

### A nontrivial scalar projection

Fix a finitely generated recursively presented group \(P\) of the class with a scalar projection \(p\in R_{\mathbb Q}(P)\) of trace strictly between zero and one.
With torsion allowed take the group of order two and its averaging projection.
Here is why the other class also supplies such a fixed choice.
By [C491](Yin_C_A0491_v1.md#argument) failure of complex strong Atiyah gives a torsion-free group with a rational expression for a projection of trace \(1/2\).
Use its finitely many labels as a marking.
By the rank continuity used in part 1 and the [dense recursively presented markings of C561](Yin_C_A0561_v1.md#the-two-universal-groups), a recursively presented torsion-free marking gives the same expression rank strictly between zero and one.
Take the left support there to get the required projection.
One can use the relative inverse at every inverse occurrence so that the expression is defined throughout.
No assumption of a recursively presented group with projection trace exactly \(1/2\) is needed.

### Exactly one selected site

For a positive integer \(N\ge2\), in the group \(P^N\rtimes\langle S\rangle\) let \(S\) be an infinite cyclic generator rotating the \(N\) factors in order.
Write \(p_i=S^i p_0 S^{-i}\) for the corresponding copies of \(p\), numbered from \(0\) to \(N-1\).
The commuting \(p_i\) and their complements partition the identity into nonzero bit-string projections by independence.
Put
\[
                         \Pi=p_0\prod_{i=1}^{N-1}(1-p_i).
\]
We need a fixed expression for \(\Pi\).
With an independent infinite cyclic generator \(c\), or more generally a bounded operator \(C\) on a separate direct factor, use the expression adapted from [C491, (4)](Yin_C_A0491_v1.md#computing-a-power-by-a-cyclic-shift),
\[
             W(C)= S^{1-N} C p_{N-1}
                           (1-S C(1-p_{N-1}))^\dagger p_0 .           \tag{8}
\]
Here \({}^\dagger\) denotes the relative inverse, and \(S^{1-N}, S^{-1}\) and \(c^N\) may each be taken as single group labels.

On the sum of all nonempty bit strings the shift in the geometric inverse dies within \(N\) steps, since every string reaches a marked last position.
That sum reduces the displayed operators.
For an initial string \(y\) with site zero marked let \(b\in\{1,\ldots,N\}\) be the smallest number with site \(N-b\) marked.
Among the powers from zero through \(N-1\) only the power \(b-1\) reaches the final selection before the shift dies.
Consequently \(W(C)\) acts on its input subspace as \(S^{b-N} C^b\).
The target string is the one rotated to bring that next mark to zero.
This is a permutation of the strings with site zero marked, since one recovers the original string by rotating back to the preceding mark.
For \(b=N\) only site zero is marked.
Thus
\[
                       \Pi=p_0\wedge
                                \pi_{\ker(W(c)-c^N W(1))}.           \tag{9}
\]
Indeed for \(b<N\) the difference on that string is injective by the Haar spectrum of \(c\), and the outputs for distinct strings are orthogonal.
Moreover \(\Pi W(C)\Pi=\Pi C^N\).
This last identity permits powers of a fixed expression on an independent factor with no dependence of formula size on \(N\).

### The two sets of matrix coordinates

For the data take two independent direct factors \(P^N\rtimes\langle S_i\rangle\) for \(i=1,2\), with initial projections \(p^{(i)}_0\).
Let \(T_i\) be the projection to the strings having exactly one marked site, at any position in factor \(i\).
The projections \(\Pi^{(i)}_b=S_i^b\Pi^{(i)} S_i^{-b}\) for \(0\le b<N\) partition \(T_i\), with \(\Pi^{(i)}\) the projection in (9) on that factor.
Use a third independent factor (8)–(9) of the same length \(N\) with its single initial projection denoted by \(E\).
All three factors are independent of \(V\).

There is a fixed expression for \(E T_i\).
Take another independent infinite cyclic \(z\) and put
\[
                  C_i=S_i\big(z p^{(i)}_0+1-p^{(i)}_0\big).
\]
By (8) on the third factor, \(E C_i^N\) has fixed expression size.
On a string with \(b\) marked sites, \(S_i^{-N}C_i^N\) is \(z^b\), since each site is tested once and the site projections commute.
Hence
\[
                      E T_i=E\wedge\pi_{\ker(E S_i^{-N} C_i^N-E z)} .
\]
This equality uses injectivity of \(z^b-z\) for \(b\ne1\).
Write \(M=E T_1 T_2\), a nonzero projection now given by a fixed expression.

On \(M\), the two sets of translated initial projections give matrix units in each of two \(N\)-dimensional coordinates.
For one coordinate these are \(S_i^a\Pi^{(i)} S_i^{-b}\) for \(0\le a,b<N\), restricted to \(M\).
The orthogonality of the translated projections proves the matrix unit identities.
Equivalently one may use \(p^{(i)}_0 T_i=\Pi^{(i)}\) for the initial position.
All the matrix units commute with the original \(V\).
In this representation the projection on the initial pair of positions is
\[
                          F=M p^{(1)}_0 p^{(2)}_0 .
\]
Its trace is positive because each specified bit string in each independent factor has positive probability.

### An arbitrary matrix of signed group elements

Suppose \(D\) is any \(N\)-by-\(N\) matrix with entries zero or signed elements of \(V\).
We realize its action between the two sets of positions by a fixed regular expression.
First take the data group \(V\times\langle b\rangle\) with \(b\) infinite cyclic and a further direct factor freely generated by \(u_0,u_1,v_0,v_1,x\).
Use the site and marker groups above as separate direct factors.
On the first set of sites let
\[
           A_1=S_1\big(u_0(1-p^{(1)}_0)+u_1 p^{(1)}_0\big)
\]
and similarly use \(v_0,v_1\) on the second to define \(A_2\).
Then \(M S_i^{-N} A_i^N M\) has fixed expression size by (8) on the third factor.
It is diagonal on the two position coordinates.
At each position there is a positive word of length \(N\) with one occurrence of the letter with index one, according to when the unique marked site is tested.
The words are distinct at the different positions in that coordinate.
The product of the two operators on \(M\) is therefore
\[
                 U=\sum_{i,j=0}^{N-1}
                           E\Pi^{(1)}_i\Pi^{(2)}_j w_{ij},
\]
with distinct positive words \(w_{ij}\) in the two disjoint alphabets.
Put \(X=U x U^*\), with corresponding diagonal entries \(x_{ij}=w_{ij}x w_{ij}^{-1}\).

For an arbitrary list of group labels \(g_{ij}\in V\times\langle b\rangle\), use the [free list construction of C482](Yin_C_A0482_v1.md#reading-a-list-of-group-elements-by-binary-addresses).
The \(x_{ij}\) freely generate by the reduced words between powers of \(x\).
The \(g_{ij}x_{ij}\) do so by projection to the free factor.
Adjoin a stable letter \(r\) on the data and free factors taking \(x_{ij}\) by conjugation to \(g_{ij}x_{ij}\).
It commutes with the site and marker groups, which remain separate direct factors.
Thus \(r X r^{-1}X^*\) gives exactly the diagonal list on \(M\).
Two such lists can use two stable letters, since the base embeds at each step by [HNN normal form](Yin_C_A0377_v3.md#normal-form-source).
To obtain the diagonal \(\Delta\) of the signed entries of \(D\), for each entry \(g,-g,0\) take the respective pair
\[
                          (b g,g),\qquad (g,b g),\qquad(1,1).
\]
Subtract the two list operators and multiply on the right by \((b-1)^\dagger\).
The element \(b-1\) is injective by its Haar spectrum.
The result on each position is the prescribed signed entry and the operator is zero off \(M\).

For \(i=1,2\), put
\[
          B_i=M\big(1-(1-p^{(i)}_0)S_i\big)^\dagger p^{(i)}_0 M .
\]
On \(M\) this is the sum of the matrix units from the initial position to every position of the \(i\)-th coordinate.
Indeed the shift dies on returning to that position and its geometric inverse from the initial position uses exactly the powers zero through \(N-1\).
Consequently \(Y_0=B_2^*\Delta B_1\) from positions \((0,j)\) to positions \((i,0)\) is precisely \(D\).
The first factor applied to an input copies the \(j\)-th value to every \(i\), multiplication by \(\Delta\) gives the individual terms \(D_{ij}\) there, and \(B_2^*\) adds over \(j\).
These operations use matrix units commuting with \(V\), so each copy of an entry acts in the original group representation.

### Extracting a graph

Use \(D\) to present the graph of any \(f\in R_{\mathbb Q}(V)\) as the coordinate image of its kernel, by [C516, (3)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails).
One can always impose the entry restriction used above.
Clear scalar denominators and split each term, with repetition for the integer multiplicity, onto a fresh copy of the input variable of that term.
Adjoin the equations identifying the copies with their originals.
Padding by zero rows or unused columns makes the system square, and we order the variables with the distinguished input and output in positions zero and one.
The two-coordinate image is unchanged.

Set
\[
       J_0=(M p^{(1)}_0)\wedge\pi_{\ker Y_0},\qquad
       L_0=\binom{F}{F S_2^{-1}},\qquad
                       Z=\operatorname{lp}(L_0 J_0),                \tag{10}
\]
where \(\operatorname{lp}\) denotes the left support.
In the matrix units \(J_0\) is the copy of the kernel projection of \(D\) on the positions \((0,j)\).
The two rows of \(L_0\) read positions zero and one of the second coordinate back at the initial pair.
Thus
\[
                                  Z=F P_f,                          \tag{11}
\]
where \(P_f\) is the original graph projection of size two and \(F\) is applied diagonally.
The representation by the matrix units is a normal faithful copy of the matrix algebra over \(M_V\) on this corner.
Indeed the map from the orthogonal sum of \(N^2\) copies of the initial subspace \(F\) to \(M\) given by the respective units is unitary.
The group \(V\) acts identically on each copy and the independent nonzero \(F\) preserves the faithful representation of \(M_V\).
Hence kernels and closed coordinate images correspond under this representation.
This proves (11) also when the graph equations have nonunique auxiliary solutions.

Everything in (10) is a fixed finite regular expression in a fixed number of group labels.
All the varying powers of group elements in formulas for the marked operators, such as \(S_i^{-N}\), are single labels.
The variable lists only prescribe the relations of the group.
The resulting group is recursively presented.
Indeed all base groups are finitely generated and recursively presented, and the direct products, cyclic actions by permutations and HNN identifications use only finite additional lists of generator relations for each \(N\).
The HNN extensions embed each base and preserve torsion-freeness in the second class by normal form.
Thus the resulting group belongs to \(\mathcal G\).

Use [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) once more for the map \(Z\) itself, with two free input coordinates and two output coordinates, clearing rational coefficients.
This gives a fixed integral word matrix \(D_*(y_1,\ldots,y_l)\) and a fixed selection \(L\) of two coordinates of its input column, namely the two output variables for \(Z\).
Here and below \(l\) denotes the fixed number of group labels of this matrix, taken positive.
The support of \(L\pi_{\ker D_*} L^*\) for the constructed marking is \(Z\), by the graph description and \(Z\) being a projection.
For every bounded positive operator, the support of its subgroup expectation equals that of the expectation of its support projection.
Both are the least subgroup projection dominating the support, by faithfulness on the complementary compression.
If \(f\) is as in (7) on \(V\), then
\[
                   s\big(\mathbb E_A(L\pi_{\ker D_*} L^*)\big)
                     =s(\mathbb E_A Z)=P_f,                         \tag{12}
\]
because \(F\) is in independent direct factors and its trace is positive.
All the matrices and labels just constructed embed in \(V\) by its universality.
The subgroup \(A\) in (12) then means its image under the embedding, and the identity is unchanged by the right coset decomposition and the Fourier formula for expectation.

## Fixing the subgroup and all but one power

We consolidate the subgroups appearing in (12) using another recursively presented group.
Start again with \(V\).
Enumerate all finite tuples of words in its generators whose entries commute pairwise.
These conditions are computably enumerable by enumerating the true word relations in the finite presentation.
Repetitions are harmless.
For the tuple of index \(i\) denote its generated abelian subgroup by \(A_i\).
Take the external direct sum \(B'=\bigoplus_i A_i'\) of abstract copies.
It has a countable recursive presentation.
Use a block of letters for each tuple, put in all the word relations detected for that tuple in \(V\), and impose commutation between different blocks.
These are exactly the direct sum relations, since every word involves just finitely many blocks.

Start from \(V*B'\), and for each \(i\) adjoin a stable letter taking \(A_i\) onto \(A_i'\) by the given correspondence of generators.
Each such identification is an isomorphism by construction.
The base embeds by HNN normal form, also for the countable union by treating each finite sublist.
The resulting group \(W\) has a recursive presentation and remains torsion-free in that class.
Inside it take
\[
                          B=\bigoplus_{i:\,A_i\ {\rm torsion\!-\!free}} A_i' .
\]
This is free abelian of countably infinite rank, since each chosen block is finitely generated and free abelian and the list includes infinitely many nontrivial cyclic examples.
In the unrestricted class no enumeration of the torsion-free blocks is needed for the presentation of \(W\).

Any tuple of labels in (12) can now be conjugated by the stable letter for its subgroup, so that \(A\) becomes a summand \(A_i'\) of \(B\).
Then the support of the expectation in (12) taken over \(B\) is still the transported graph projection.
Indeed the subgroup of the conjugated labels and the conjugated original copy of \(V\) lie in the same conjugate of \(V\), whose intersection with \(B'\) is exactly \(A_i'\) by normal form.
To see the intersection statement, a word in the conjugate of \(V\) represented by conjugating a member outside \(A_i\) is reduced with two stable letters, so cannot lie in the base.
Subsequent extensions preserve this comparison.
Hence the expectations onto \(B\) and \(A_i'\) agree on this conjugate.
The transported \(f\) cannot become rational over \(B\), by \(C_B\cap U_{A_i'}=C_{A_i'}\) proved above.
Its graph projection therefore has an entry outside \(C_B\), since graph recovery by the left column works over a field.

Finally enumerate all \(l\)-tuples \((y_{1,j},\ldots,y_{l,j})\), \(j\ge1\), of words on the countable generating set of \(W\).
In \(W\times F(a,x)\) use the free family
\[
                    u_{i,j}=a^{lj+i} x a^{-(lj+i)}
                                   \qquad(1\le i\le l,\ j\ge1).
\]
As in [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words), projection to the free factor proves freeness also of the family \(y_{i,j}u_{i,j}\).
Adjoin a stable letter \(v\) sending the first family to the second by conjugation.
This again gives a recursively presented group of the class, so embed it in \(V\), retaining the indicated names for the images.
Use
\[
                 u_i(t)=t^l a^i x a^{-i} t^{-l},\qquad
                 Y(t)=D_*\big((v u_i(t) v^{-1}u_i(t)^{-1})_{i=1}^l\big).
\]
Now \(Y(a^j)\) realizes precisely the evaluation of \(D_*\) on the \(j\)-th tuple.
The subgroup \(B\), the constants, the matrix and the coordinate selection are all fixed.
If (1) fails, the transported instance of (12) gives a failure of (4) for one of these tuples.

Conversely, assuming (1), the support in (4) is over the complex rank closure of a countable amalgam over \(B\) by the [join of copies in C699](Yin_C_A0699_v1.md#a-dimension-bound-for-disjoint-lists), applied to the support of \(L\pi_{\ker Y(a^j)}L^*\).
That amalgam belongs to the same class and \(B\) is torsion-free abelian.
Thus (1) puts the support over \(C_B\).
This completes part 3.

## Current assessment

[Selected decision](#decision-reviewed-recovery-from-relations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:51 |
| status | open |
| reason | A short list with actual values permits exact transport of a graph. Check the different lists used for compactness and for recovery, and both directions of the proposed single expression test, including the trace cost. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Short data, exact recovery, finite formula lists and the equivalent tests on one group, all under the stated class hypotheses. |
| argument | [Relative presentation](#comparing-groups-on-the-same-abelian-subgroup) | Comparing two realizations, reconstruction in four blocks and exact scope of the relative presentation. |
| argument | [Formula lists](#finite-lists-of-rational-formulas) | Markings with membership tests, compactness, full rank of differences on the subgroup and uniform choice of a formula. |
| argument | [Ambient group](#a-single-ambient-group) | The passage from (7) to the universal group in each class. |
| argument | [Fixed expression](#a-fixed-expression-for-a-positive-part-of-the-graph) | Detecting one marked site, the two position coordinates, arbitrary entries, graph extraction and (8)–(12). |
| argument | [Fixed subgroup](#fixing-the-subgroup-and-all-but-one-power) | Enumerating commuting tuples, the intersection in the enlarged group, the last HNN extension and the converse to the test (4). |
| dependency | [C705](Yin_C_A0705_v1.md#statement) | Short-word support, recovery below one half and coefficient comparison on finitely generated free abelian groups. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Uniform graph systems over the group ring and the rank of the coordinate image. |
| dependency | [C489](Yin_C_A0489_v1.md#statement) | Continuity on marked groups under the unrestricted premise. |
| dependency | [C491](Yin_C_A0491_v1.md#statement) | The two torsion-free premises, the half projection and [cyclic shift](Yin_C_A0491_v1.md#computing-a-power-by-a-cyclic-shift). |
| dependency | [C699](Yin_C_A0699_v1.md#the-gap-on-a-virtually-abelian-subgroup) | Field on the subgroup, and [recovery of an expected support](Yin_C_A0699_v1.md#a-dimension-bound-for-disjoint-lists). |
| dependency | [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Universal torsion-free quotient, embeddings of recursive groups and conjugates realizing a countable list. |
| dependency | [C561](Yin_C_A0561_v1.md#the-two-universal-groups) | Both universal groups and density of recursive presentations. |
| dependency | [Chiodo](../literature/pdf/Chi14--arxiv-v4.pdf#page=3) | Theorem 2.2, countable recursive presentations in the [unrestricted application of C478](Yin_C_A0478_v1.md#one-fixed-group). |
| dependency | [C482](Yin_C_A0482_v1.md#reading-a-list-of-group-elements-by-binary-addresses) | Two free lists realizing arbitrary group labels. |
| dependency | [C377 v3](Yin_C_A0377_v3.md#normal-form-source) | HNN normal form and the preservation of the subgroup. |

### Decision reviewed-recovery-from-relations

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:06 |
| status | proved |
| reason | The support formula uses actual values across realizations, whereas the compact family of membership tests selects formulas when universal descent holds. The fixed matrix detects every failure but no estimate on its selected trace or algorithm for the instances follows. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Short data, exact recovery, finite formula lists and the equivalent tests on one group, all under the stated class hypotheses. |
| argument | [Relative presentation](#comparing-groups-on-the-same-abelian-subgroup) | Comparing two realizations, reconstruction in four blocks and exact scope of the relative presentation. |
| argument | [Formula lists](#finite-lists-of-rational-formulas) | Markings with membership tests, compactness, full rank of differences on the subgroup and uniform choice of a formula. |
| argument | [Ambient group](#a-single-ambient-group) | The passage from (7) to the universal group in each class. |
| argument | [Fixed expression](#a-fixed-expression-for-a-positive-part-of-the-graph) | Detecting one marked site, the two position coordinates, arbitrary entries, graph extraction and (8)–(12). |
| argument | [Fixed subgroup](#fixing-the-subgroup-and-all-but-one-power) | Enumerating commuting tuples, the intersection in the enlarged group, the last HNN extension and the converse to the test (4). |
| dependency | [C705](Yin_C_A0705_v1.md#statement) | Short-word support, recovery below one half and coefficient comparison on finitely generated free abelian groups. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Uniform graph systems over the group ring and the rank of the coordinate image. |
| dependency | [C489](Yin_C_A0489_v1.md#statement) | Continuity on marked groups under the unrestricted premise. |
| dependency | [C491](Yin_C_A0491_v1.md#statement) | The two torsion-free premises, the half projection and [cyclic shift](Yin_C_A0491_v1.md#computing-a-power-by-a-cyclic-shift). |
| dependency | [C699](Yin_C_A0699_v1.md#the-gap-on-a-virtually-abelian-subgroup) | Field on the subgroup, and [recovery of an expected support](Yin_C_A0699_v1.md#a-dimension-bound-for-disjoint-lists). |
| dependency | [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Universal torsion-free quotient, embeddings of recursive groups and conjugates realizing a countable list. |
| dependency | [C561](Yin_C_A0561_v1.md#the-two-universal-groups) | Both universal groups and density of recursive presentations. |
| dependency | [Chiodo](../literature/pdf/Chi14--arxiv-v4.pdf#page=3) | Theorem 2.2, countable recursive presentations in the [unrestricted application of C478](Yin_C_A0478_v1.md#one-fixed-group). |
| dependency | [C482](Yin_C_A0482_v1.md#reading-a-list-of-group-elements-by-binary-addresses) | Two free lists realizing arbitrary group labels. |
| dependency | [C377 v3](Yin_C_A0377_v3.md#normal-form-source) | HNN normal form and the preservation of the subgroup. |
| support | [Hungerford on abelian groups](../literature/pdf/Hun74.pdf#page=104) | Theorem II.2.6(ii), in the torsion-free case for the finite-rank blocks. |
| review | [R660](../audits/reviews/Yin_R_A0660_v1.md#finding) | Independent verification of the two kinds of finite data, exact graph recovery, both classes of presentations and equivalence to the single sequence of tests. |
