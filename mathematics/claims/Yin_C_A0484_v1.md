---
author: Yin
---
# Bounded multiplicities in diagonal actions and local embeddings of a quotient by a finite group

This project deduction for [A0007](../tasks/Yin_T_A0007_v1.md#contract) concerns the [finite quotient strategy](../strategies/Yin_S_A0019.md#route).
The coordinate group in [C483](Yin_C_A0483_v1.md#decision-reviewed-nielsen-quotient) has a stronger obstruction than failure of local finite embeddings.
Even killing a finite normal subgroup cannot give such embeddings.
The argument below uses this obstruction to test the sizes of components for the diagonal action of two copies of that group.

## Statement

Let \(K\) be an infinite finitely generated Kazhdan group with a fixed finite symmetric generating set \(S\).
Use [sofic approximations by permutations](../audits/literature/BS15/Yin_U001.md#bs15-u001) on finite sets with uniform measure.
Generator permutations are extended to words by composition, with inverse letters acting by the inverse permutations.
For each fixed word the fixed-point proportion tends to one or zero according as it is trivial or nontrivial in \(K\).
An expanding approximation has connected generator graphs with a common positive lower bound for their edge Cheeger constants.
We keep multiplicities of edges.

### A coloring criterion

Let \(X_n,Y_n\) be two expanding sofic approximations of \(K\), written \(x\mapsto sx\) and \(y\mapsto sy\) for \(s\in S\).
Suppose there are finite color sets \(\Lambda_n\), a separate blank symbol \(0\), and functions
\[
        f_n:X_n\times Y_n\longrightarrow\Lambda_n\cup\{0\}
\]
with the following properties.

* For every \(s\in S\), the probability that \(f_n(sx,sy)\ne f_n(x,y)\) tends to zero.
* For some \(\delta>0\), the nonblank entries have density at least \(\delta\).
* For some integer \(L\) independent of \(n\), each individual nonblank color occurs at most \(L\) times in each row and at most \(L\) times in each column.

Then there is a finite normal subgroup \(N\) of \(K\) such that \(K/N\) is locally embeddable into finite groups (LEF).

### Consequences for two commuting actions

Suppose that no quotient of \(K\) by a finite normal subgroup is LEF.
This hypothesis holds for the coordinate group \(K\) of C483.
Then the following assertions hold.

1. For any \(X_n,Y_n\) as above, partition the product into cells with all but \(o(|X_n||Y_n|)\) diagonal generator edges internal to cells.
   The size of the cell at a uniform pair divided by \(\min(|X_n|,|Y_n|)\) tends to infinity in probability.

2. On finite sets \(V_n\) take two systems of permutations \(\alpha_s,\beta_s\) such that \(\alpha_s\beta_t\) and \(\beta_t\alpha_s\) agree off \(o(|V_n|)\) vertices for every \(s,t\).
   Suppose \(\alpha,\beta,\gamma\), where \(\gamma_s=\alpha_s\beta_s\), each give sofic approximations of \(K\), and the combined generator graph of \(\alpha,\beta\) is expanding.
   For each of the three systems change the generator permutations on \(o(|V_n|)\) vertices per generator so that their components have a uniform positive Cheeger bound, with singletons allowed.
   Write \(A(v),B(v),D(v)\) for the three resulting cells at a uniform vertex \(v\), in the order \(\alpha,\beta,\gamma\).
   For any fixed \(k_0,L_0\ge1\),
   \[
       \Pr\bigl\{ |A(v)\cap B(v)|\le k_0,\quad
                   |D(v)|\le L_0\min(|A(v)|,|B(v)|)\bigr\}
                       \longrightarrow 0.                         \tag{1}
   \]
   The assertion also holds without the combined expansion hypothesis if the combined graph too admits an expander decomposition by changing the permutations on \(o(|V_n|)\) vertices, and the restrictions to the resulting components are taken as explained [below](#passing-to-an-expanding-combined-component).

## Argument

### Expansion and a bound on the number of close rows

We suppress \(n\) and take all limits along the sequences being considered.
On an expander \(Z\), a map \(h\) into any finite-dimensional real \(\ell^1\) space satisfies
\[
 \mathbb E_z\|h(z)-\mathbb E h\|_1
       \le \frac{2}{h_0 |Z|}\sum_{\{z,z'\}\in E(Z)}\|h(z)-h(z')\|_1 ,          \tag{2}
\]
where \(h_0>0\) is a lower bound for expansion.
Indeed, apply [Kun and Thom, KT26, Lemma 2.5, p. 5](../literature/pdf/KT26--arxiv-v3.pdf#page=5) to each real coordinate, and use that replacing its median by its mean costs at most a factor two by the triangle inequality.
This also applies to singletons, on which the left side vanishes.
In particular (2) applies to vectors of point masses, with no dependence on the number of possible labels.
When using it on a disjoint union of expanders, average the cell bounds with weights proportional to cell size.

Define the row distance
\[
          d_X(x,x')=\Pr_y\{f(x,y)\ne f(x',y)\}
\]
and the column distance \(d_Y\) by interchanging \(X,Y\).
Let \(e_s(x)=\Pr_y\{f(sx,sy)\ne f(x,y)\}\).
It has mean \(o(1)\), and
\[
       |d_X(sx,sx')-d_X(x,x')|\le e_s(x)+e_s(x').                \tag{3}
\]
The row density of nonblank entries changes by at most \(e_s(x)\) under \(s\).
By (2) all but \(o(|X|)\) rows have density at least \(\delta/2\).
Call these rows good for the next counting argument.
If \(x\) is good, there are at most \(M=\lceil 4L/\delta\rceil\) rows \(x'\) within distance \(\delta/4\) of \(x\).
Indeed each such row agrees with \(x\) on a nonblank entry on at least a \(\delta/4\) fraction of columns, and at any column the number of such agreements is at most \(L\).
The same count bounds the number of good rows within that distance of any row, even a bad one.

For each row, sort its distances to all rows including itself, cap at \(\delta/4\), and take the first \(M\) values, padding with the cap if needed.
Each of these \(M\) functions changes by \(o(1)\) in probability under each generator.
To see this, choose a threshold tending to zero slowly enough that \(e_s\) exceeds it on only \(o(|X|)\) rows.
For almost every good \(x\), all neighbors up to the cap of \(x\) and all inverse images of neighbors up to the cap of \(sx\) avoid this exceptional set.
Indeed both \(x\) and \(sx\) are good with probability tending to one, and the bound \(M\) applies to good rows near either exceptional set or its image.
Equation (3) then compares the capped distances under the permutation \(x'\mapsto sx'\), and sorting preserves a uniform error bound.

By (2) and passage to a subsequence the sorted values converge in probability to constants.
Choose \(0<\eta_X<\delta/4\) strictly below all positive limiting values, with any such \(\eta_X\) allowed if all are zero.
On a set \(X^*\) of relative size \(1-o(1)\) each row is good and all its distances at most \(\eta_X\) are at most \(\epsilon_n\) for some \(\epsilon_n\to0\).
Thus on \(X^*\) the relation \(d_X\le\eta_X\) is an equivalence relation for large \(n\), since \(2\epsilon_n<\eta_X\).
Each class has size at most \(M\) and diameter \(o(1)\) uniformly.
Put the remaining points in singleton classes and denote the class map by \(q_X\).
Apply the same argument to the columns, obtaining \(Y^*,\eta_Y,q_Y\) on a common subsequence.

For every generator \(s\) there is a permutation of the row classes, denoted \(s_X'\), such that
\[
                    q_X(sx)=s_X' q_X(x)
                    \quad\text{for all but }o(|X|)\text{ points}.           \tag{4}
\]
Indeed remove the exceptional \(x\) for which \(x\) or \(sx\) lies outside \(X^*\) or \(e_s(x)\) exceeds a threshold tending slowly to zero.
Among the remaining points equality of classes is preserved in both directions by (3) and the uniform gap.
This gives a partial injection on classes, which extends to a permutation.
The corresponding assertion holds for \(q_Y\).

### A finite tuple of rows

For \(\mathbf x=(x_1,\ldots,x_r)\in X^r\) put \(p_{\mathbf x}(y)=(f(x_i,y))_{i=1}^r\).
Call a column \(y\) ambiguous for \(\mathbf x\) if this tuple of colors is entirely blank or if it also occurs at some \(z\) with \(q_Y(y)\ne q_Y(z)\).
Let \(b(\mathbf x)\) be the fraction of ambiguous columns.
For \(r=2l\) with independent uniform rows,
\[
       \mathbb E b(\mathbf x)
          \le (1-\delta/2)^l + L(1-\eta_Y)^l + o(1).              \tag{5}
\]
For a column in \(Y^*\) the first \(l\) entries contain a nonblank color except with probability at most the first term.
Once there is such an entry, at most \(L\) columns can agree with the first \(l\) colors.
For each of those in \(Y^*\) from a different class, agreement on the remaining \(l\) entries has probability at most \((1-\eta_Y)^l\).
The columns outside \(Y^*\) and their collisions with nonblank tuples together affect at most \((L+1)|Y\setminus Y^*|\) columns for any fixed tuple of rows.
This proves (5).

Fix \(l\) large enough for the first two terms together to be less than \(\eta_X/16\), and keep \(r=2l\) fixed from now on.
The function \(b\) is almost invariant in mean under the diagonal action on \(X^r\).
For a generator \(s\), the matching \(y\mapsto sy\) preserves the tuples of colors for \(\mathbf x,s\mathbf x\) except on a mean fraction \(o(1)\) by the hypotheses.
It preserves the column classes up to a permutation with the same error bound by (4).
If a column is exceptional for either comparison, it can change ambiguity elsewhere only on its old or new nonblank fiber, each of size at most \(L\).
Blank tuples are already declared ambiguous.
This proves the assertion.

Write \(u(\mathbf x)\) for the fraction of columns whose \(q_Y\)-class contains two different values of \(p_{\mathbf x}\).
Its mean is \(o(1)\).
Indeed each class has at most \(M\) members and any two of them disagree on a uniformly vanishing fraction of rows, so a union bound over the pairs and the \(r\) rows suffices.

We use [Alekseev and Thom, AT26, Theorem 2.5, p. 4](../literature/pdf/AT26.pdf#page=4), the labeled form of Kun's expander decomposition theorem.
The diagonal action on \(X^r\) is a sofic approximation of \(K\), since fixed-point proportions are raised to the \(r\)-th power.
After the allowed \(o(|X|^r)\) generator edits, choose a single expanding component \(C=C_n\) along a subsequence with the following properties.

* The restrictions to \(C\) form a sofic approximation of \(K\).
* For almost every \(\mathbf x\in C\), all entries lie in \(X^*\), \(u(\mathbf x)=o(1)\) and \(b(\mathbf x)<\eta_X/4\).
* The edited generator maps on \(C\) agree with the diagonal maps off a vanishing fraction of \(C\).
  Equations (4) for all entries of the tuple also hold there up to a vanishing exceptional fraction.
  The mean on \(C\) of \(\sum_{s,i} e_s(x_i)\) tends to zero.

Here and below, a quantity is \(o(1)\) on almost every point if it is bounded by a sequence tending to zero outside sets of vanishing relative size.
To justify the selection, weight components by size.
Each of the required vanishing errors has weighted mean tending to zero, including any fixed finite list of word tests.
The mean absolute deviation of \(b\) from its own component average has the same property by (2) and almost invariance.
By (5), components with average \(b<\eta_X/8\) have weight bounded below by a positive constant for large \(n\).
Select among them by Markov's inequality, increasing the word lists to all words along a subsequence.
This gives all stated conditions.

### Quotienting the chosen component by row classes

Set \(q(\mathbf x)=(q_X(x_i))_{i=1}^r\) on \(C\).
Its fibers have size at most \(M^r\).
Let \(\nu\) be the counting measure of these labels with multiplicity on the full product of row class sets.
For every \(s\) the permutation \(s'=(s_X')^{\times r}\) satisfies
\[
          \|s'_*\nu-\nu\|_1=o(|C|)
\]
by (4) and the selection of \(C\).
Since all masses are bounded integers, \(\nu(q(\mathbf x))\) is almost invariant on \(C\).
Indeed the number of labels for which the masses at the label and its translate differ is \(o(|C|)\), and each has bounded multiplicity.
By (2) one integer \(j_n\) between one and \(M^r\) occurs on a fraction \(1-o(1)\) of the points.
Let \(W=W_n\) consist of all labels of mass \(j_n\).
The law of \(q(\mathbf x)\) for uniform \(\mathbf x\in C\) is within \(o(1)\) in total variation of uniform measure on \(W\).
For convenience give all exceptional points an arbitrary label in \(W\) for the resulting map \(q_0:C\to W\).
The permutation \(s'\) restricts to a partial bijection of \(W\) missing \(o(|W|)\) points, and we complete it to \(\bar s\in\operatorname{Sym}(W)\).
Thus \(q_0(s\mathbf x)=\bar s q_0(\mathbf x)\) with probability tending to one.
We use the completed permutations for generators and their inverses for inverse letters.
The same agreement holds for every fixed word.

### Recovering nearly equivariant permutations

On \(C\times C\) consider the probability vector
\[
     M_{\mathbf x,\mathbf z}
        =\operatorname{Law}_{y\in Y}\bigl(p_{\mathbf x}(y),p_{\mathbf z}(y)\bigr).
\]
Its mean \(\ell^1\) change under simultaneous generators tends to zero, by coupling \(y\) with \(sy\), using the row errors on \(C\) and the bound of two on the distance between probability vectors.
Apply AT26, Theorem 2.5, to the diagonal on \(C\times C\), again a sofic approximation of \(K\).
By (2), on all but a vanishing fraction of the pairs the vector is \(o(1)\) from its mean on its edited cell.
Restrict also to the pairs satisfying the good tuple conditions for both entries and \(q_0=q\) for both.

Within any one cell these retained pairs give a partial bijection between the labels of their entries.
Indeed, consider two retained pairs \((\mathbf x,\mathbf z),(\mathbf x',\mathbf z')\) in the same cell with \(q(\mathbf x)=q(\mathbf x')\).
The row diameters give \(\Pr_y\{p_{\mathbf x}(y)\ne p_{\mathbf x'}(y)\}=o(1)\).
Therefore
\[
              \|M_{\mathbf x,\mathbf z}-M_{\mathbf x,\mathbf z'}\|_1=o(1).
\]
Discard ambiguous columns for \(\mathbf x\) and all classes on which either target tuple is nonconstant.
Outside this discarded set each fiber of \(p_{\mathbf x}\) lies in one column class and each target tuple is constant on it.
The discarded set is a union of whole fibers, since every fiber meeting different classes is ambiguous.
On a remaining fiber where the two target tuples disagree, the joint laws have disjoint support at that first color tuple.
It follows that
\[
 \Pr_y\{p_{\mathbf z}(y)\ne p_{\mathbf z'}(y)\}
 \le b(\mathbf x)+u(\mathbf z)+u(\mathbf z')
       +\tfrac12\|M_{\mathbf x,\mathbf z}-M_{\mathbf x,\mathbf z'}\|_1
 <\eta_X
\]
for large \(n\).
The gap gives \(q(\mathbf z)=q(\mathbf z')\).
Exchanging the two entries proves injectivity as well.

For a cell \(E\) of the edited diagonal on \(C\times C\) complete this partial bijection arbitrarily to a permutation \(\theta_E\) of \(W\).
Give \(E\) weight \(|E|/|C|^2\).
Under these weights, both marginals of the uniform law on \(E\) differ from uniform measure on \(C\) by \(o(1)\) in mean total variation.
In fact, for the first marginal, the histogram of cell labels as the second entry varies uniformly changes by \(o(1)\) in mean \(\ell^1\) under a generator acting on the first entry.
This follows by applying the same generator to the uniform second entry, since the edits affect only a vanishing fraction of pairs.
Apply (2) on \(C\) to this histogram.
The resulting bound on the distance of the joint law of the first entry and the cell label from the product law is precisely the asserted mean marginal bound.
The second marginal follows in the same way.

For a uniform pair and its simultaneous translate by \(s\), both pairs are retained, their cell is the same, and \(q_0\) respects both generator steps, all with probability \(1-o(1)\).
Hence \(\bar s\theta_E\) and \(\theta_E\bar s\) agree at the first label except with probability \(o(1)\).
By the marginal bound just proved, we have
\[
            \mathbb E_E d_{\rm Ham}(\bar s\theta_E,\theta_E\bar s)=o(1)       \tag{6}
\]
for normalized Hamming distance.
Moreover if \(E\) has the stated weights and \(w\) is independently uniform on \(W\), then
\[
       \operatorname{Law}(w,\theta_E w)
                  =\operatorname{Unif}(W)^{\otimes 2}+o(1)                   \tag{7}
\]
in total variation.
Indeed replacing \(w\) conditionally on \(E\) by the first label of a random pair in \(E\) costs \(o(1)\) by the first marginal bound and the distribution of \(q_0\).
The second label is then \(\theta_E w\) on the retained pairs, and the original two entries are independent uniform points of \(C\) after averaging over \(E\).

### The finite kernel and the ergodic centralizer

For any sequence of subsets \(U_n\subseteq W_n\), put \(p_n=|U_n|/|W_n|\).
By (7) the mean normalized symmetric difference between \(U_n\) and \(\theta_E U_n\) is \(2p_n(1-p_n)+o(1)\).
By (6) one can choose a cell at each \(n\) with all commutator errors tending to zero and symmetric difference at least \(2p_n(1-p_n)-o(1)\).
Indeed deleting cells with errors above a slowly vanishing threshold loses vanishing weight.

Take \(U_n\) to be the fixed set of any fixed word on \(W_n\).
Its symmetric difference with the image by such a permutation has vanishing normalized size, by commutation up to the sum of the errors over the word.
Thus, along a common subsequence, every word has limiting fixed fraction zero or one.
The words with limiting fraction one form a normal subgroup by the bi-invariant Hamming metric.
It contains the relations of \(K\) by the near equivariance of \(q_0\), its nearly uniform law and soficity on \(C\).
Write \(N\triangleleft K\) for its image in \(K\).
Then \(W_n\) gives a sofic approximation of \(K/N\).

In fact \(|N|\le M^r\).
For any fixed finite list of distinct elements of \(N\), their word permutations on \(C\) send a uniform point to distinct points with probability tending to one.
With the same probability these points all have the original \(q_0\)-label and avoid the exceptional set where \(q_0\ne q\).
The bound on the fibers of \(q\) proves the assertion.

Take a nonprincipal ultrafilter on this subsequence.
The approximation gives a sofic embedding of \(K/N\) into the metric ultraproduct of \(\operatorname{Sym}(W_n)\).
Its centralizer acts ergodically on the associated Loeb space.
For any internal set represented by \(U_n\), the selected permutations above give a centralizer element moving it by measure at least \(2p(1-p)\) in symmetric difference, where \(p\) is its Loeb measure.
Internal sets approximate measurable sets in measure, since they form the generating algebra before completion.
If an invariant set had measure strictly between zero and one, taking sufficiently close internal approximations would contradict that bound, as their displacement could be at most twice their distance from the invariant set.
The quotient \(K/N\) is Kazhdan by pullback of representations.
By [AT26, Theorem A, p. 2](../literature/pdf/AT26.pdf#page=2) it is LEF.
This proves the coloring criterion.

### A product of two expanding models

Suppose a positive fraction along a subsequence of \(X_n\times Y_n\) belongs to cells of size at most \(L_0\min(|X_n|,|Y_n|)\).
Color by the cell label there and leave all other entries blank.
The vector of the relative color frequencies within a row changes by \(o(1)\) in mean \(\ell^1\) under each generator, by moving columns simultaneously.
Apply (2) on \(X_n\).
In terms of counts, the sum over rows and nonblank colors of absolute deviations from the corresponding mean counts is \(o(|X_n||Y_n|)\).
All mean counts are at most \(L_0\).
Thus blanking entries with row count for their color greater than \(2L_0\) loses a vanishing fraction, since every such count is at most twice its deviation.
Apply the column argument to the original coloring and blank those excesses too.
The remaining coloring still has positive density and vanishing invariance errors.
The criterion contradicts the hypothesis on \(K\), proving the first consequence.

### Intersections in a common expanding model

Write \(V=V_n\), \(v\) uniform on \(V\), and \(I(v),J(v),T(v)\) for the labels of \(A(v),B(v),D(v)\) respectively.
For the cells \(A_i,B_j,D_t\), write \(a_i,b_j,d_t\) for their sizes.
Every combined generator induces a permutation of \(I\)-labels up to errors on \(o(|V|)\) vertices, and likewise for \(J\).
Indeed the \(\alpha\)-generators preserve \(I\) up to the edits.
For a \(\beta\)-generator, color the points in each \(A_i\) by the \(I\)-labels of their images.
All but \(o(|V|)\) edges have equal colors at their endpoints by approximate commutation and the edits.
By [KT26, Lemma 2.4, p. 4](../literature/pdf/KT26--arxiv-v3.pdf#page=4), the total number outside a largest color in each cell is \(o(|V|)\).
The inverse permutation gives a reverse choice, so the two choices are mutual for all but \(o(|V|)\) vertices.
Complete the resulting partial bijection arbitrarily.
Interchanging the two systems gives the other label action.

Each of \((I,J),(I,T),(J,T)\) has joint law within \(o(1)\) in total variation of the product of its marginals.
For example, consider the conditional histogram of \(T\) given \(I\), evaluated at \(I(v)\).
It is almost invariant under \(\alpha\).
It is also almost invariant under \(\gamma\), since this transports \(I\) by a permutation up to negligible error and preserves \(T\) up to negligible error.
Explicitly, the count table of \((I,T)\) differs in \(\ell^1\) from its transport by \(o(|V|)\).
Normalizing its rows gives mean \(\ell^1\) error \(o(1)\), since the cost from the change of row totals is bounded by the same count error before division by \(|V|\).
Since \(\beta_s=\alpha_s^{-1}\gamma_s\), (2) on the combined graph proves the assertion.
For \((J,T)\) use \(\beta,\gamma\) with \(\alpha_s=\gamma_s\beta_s^{-1}\), and for \((I,J)\) use \(\alpha,\beta\) directly.

We will also use the following counting observation.
If a pair of labels is transported up to \(o(|V|)\) errors by a permutation of the pairs, the sum of absolute changes of the pair counts is \(o(|V|)\).
For any fixed bound \(R\), the predicate that the count of the observed pair is at most \(R\) is therefore preserved off \(o(|V|)\) vertices.
Indeed only \(o(|V|)\) pairs can have different integer counts, and each crossing of the threshold has at most \(R\) successfully transported vertices.

Suppose (1) fails along a subsequence with probability bounded below.
Put \(k_{ij}=|A_i\cap B_j|\).
The event \(k_{IJ}\le k_0\) is almost invariant under both systems by the counting observation.
By combined expansion its probability tends to one.
The product law estimates give, with probability tending to one,
\[
   \frac{a_I b_J}{|V|}\le 2k_{IJ},\qquad
   |A_I\cap D_T|\le \frac{2a_I d_T}{|V|},\qquad
   |B_J\cap D_T|\le \frac{2b_J d_T}{|V|}.                         \tag{8}
\]
Indeed, for each pair the sum of the absolute differences between the counts and the product predictions is \(o(|V|)\).
Where either is more than twice the other, the observed count is at most twice that difference.
On the event in (1), (8) bounds the two intersections with \(D_T\) by \(R=4k_0L_0\).

For each label pair \((i,j)\) with \(1\le k_{ij}\le k_0\), choose the first label \(t\), in any fixed ordering, that occurs on \(A_i\cap B_j\) and satisfies
\[
                  |A_i\cap D_t|\le R,\qquad |B_j\cap D_t|\le R .    \tag{9}
\]
Leave the color blank if none qualifies or if the pair count is outside the stated interval.
The resulting coloring of the pairs has positive nonblank density under the joint law, hence also under the product law.
It is asymptotically invariant under the label permutations induced by \(\gamma_s\).
Indeed \(\gamma_s\) preserves \(T\) and transports \(I,J\) off \(o(|V|)\) vertices.
By the counting observation both predicates in (9) are stable off a further \(o(|V|)\) vertices, using the corresponding pairs with \(T\).
Discard source and target pairs of size at most \(k_0\) touched by any failure or its image in the respective cell.
This discards at most \(k_0\) times the number of failures on each side.
On the remaining small pairs with small target, transport is bijective on all their points and preserves the list of qualifying labels.
Crossings of the small-count threshold affect only \(o(|V|)\) vertices.
This proves invariance in the joint law, hence in the product law too.

Choose an expanding \(\alpha\)-cell \(U\) and an expanding \(\beta\)-cell \(V'\) on which the restricted edited actions give sofic approximations of \(K\).
We may require that the distribution of \(J(x)\) for \(x\) uniform on \(U\) is within \(o(1)\) of the global \(J\)-law, and similarly for \(I(y)\) on \(V'\).
Indeed these conditional errors have vanishing weighted means by the product law for \(I,J\).
We may also require on the chosen cells that \(k_{IJ}\le k_0\) with probability \(1-o(1)\) and that the generator edits and errors in the induced label actions have vanishing fractions.
All these choices follow by size-weighted selection with increasing finite lists of word tests, as for \(C\) above.

Color \((x,y)\in U\times V'\) by the color of \((I(y),J(x))\).
This pair of labels has asymptotically the product law.
The diagonal step given by the edited \(\alpha_s\) on \(U\) and the edited \(\beta_s\) on \(V'\) induces the same label permutations as \(\gamma_s\) up to negligible errors, since \(\beta_s\) preserves \(J\) and \(\alpha_s\) preserves \(I\) up to the edits.
Blank also all rows with \(|U\cap B_{J(x)}|>k_0\) and all columns with \(|V'\cap A_{I(y)}|>k_0\).
This loses vanishing density.
For fixed \(x\), a given nonblank \(t\) can occur on at most \(R\) labels \(I(y)\), because each such label contributes a point to \(B_{J(x)}\cap D_t\).
Each label accounts for at most \(k_0\) remaining columns.
The symmetric bound holds in each column, giving a contradiction by the coloring criterion with \(L=\lceil Rk_0\rceil\).

### Passing to an expanding combined component

If the combined graph requires edits, first decompose it by the assumed edits, retaining all original finite word tests up to vanishing global error.
In the original three cell systems each edited cell has almost all its points in one combined component in the following weighted sense.
Color by the combined component containing a point.
In each system only \(o(|V_n|)\) edges cross colors, since its generator steps are words of bounded length in the combined generators up to the edits.
The largest-color estimate used above gives a total of \(o(|V_n|)\) exceptions in that system.

Use the edited combined permutations for \(\alpha,\beta\) and their products for \(\gamma\).
If the event in (1) has positive mass along a subsequence, choose one combined component at each stage with a positive fraction of that event and with vanishing errors for all fixed word tests, commutations and edits.
Require also a vanishing fraction of vertices belonging to original cells with less than \(1-o(1)\) of their mass in the selected component, in each of the three systems.
This is possible by the preceding weighted estimate and Markov's inequality with a slowly vanishing threshold.
Apply AT26, Theorem 2.5, on these selected expanding models to obtain the three new partitions there.

For each system the original and new cells at a typical selected vertex have symmetric difference \(o(1)\) times their original size.
Indeed, color the new cells by original cell labels at the vertices.
Only a vanishing fraction of new edges cross these labels, so most vertices are in the most frequent label of their new cell.
In reverse, on original cells mostly contained in the selected component, color by new cell labels, with an extra color for points outside.
The sum of the outside sizes of those original cells is \(o(1)\) times the selected size, by their uniform containment.
Edges touching the outside and all generator disagreements together thus contribute a vanishing relative error.
Expansion gives mutual majority choices except on a vanishing fraction of selected points.
For the matched pairs the sum of symmetric differences is negligible relative to the selected size, yielding the assertion by Markov's inequality.
For intersections of the first two cell systems, remove the exceptional vertices where either matching fails.
On the remaining vertices the pairs of labels are in bijection.
Only a vanishing fraction of vertices from original pairs of size at most \(k_0\) can acquire any additional point from the exceptional set in their new pair, since each such point can affect at most \(k_0\) of these vertices.
Thus the new intersection bound still holds on the event in question up to negligible loss.
The size comparison holds there with \(2L_0\) in place of \(L_0\), contradicting the already proved expanding case.

### Scope for the determinant question

In [C483, failure of local finite embeddings](Yin_C_A0483_v1.md#failure-of-local-finite-embeddings), a finitely presented group \(P\) without nontrivial finite quotients has a nontrivial image in \(K\).
Every homomorphism from \(P\) into a LEF group is trivial by the finite prefix test there.
If \(K/N\) were LEF for finite \(N\), the image of \(P\) would lie in \(N\), again impossible.
This uses the map from \(P\), since knowing only that \(K/Z(K)\) is not LEF would not by itself give the required argument for an arbitrary finite kernel.

Under the soficity hypothesis of C483 the two coordinate copies at distinct indices commute and their diagonal is conjugate to a coordinate by (4) there.
Their combined group is a quotient of \(K\times K\), hence Kazhdan by the commuting fixed-space projections as in C483.
Thus the combined decomposition required for (1) is available by AT26, Theorem 2.5.
Conclusion (1) leaves open the case of unbounded intersection sizes.
In that case (9) need not give a bounded number of occurrences per row or column, so the passage to bounded classes and the finite kernel does not apply.

On 13 December 2026 UTC the search concerned centralizers, diagonal products of expanding sofic approximations, and local finite embeddings for Kazhdan groups.
I accept [AT26, arXiv v1, Theorems A and 2.5](../literature/pdf/AT26.pdf#page=2) and [KT26, arXiv v3, Lemmas 2.4 and 2.5](../literature/pdf/KT26--arxiv-v3.pdf#page=4) for the stated uses.
I checked those statements and the applicable hypotheses, including the labeled decomposition and the metric ultraproduct centralizer, without an independent audit of the full source proofs.

## Current assessment

[Selected decision](#decision-reviewed-bounded-colors)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T19:46 |
| status | open |
| reason | The coloring criterion, finite kernel, diagonal cell estimates and component selection await mathematical review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounded multiplicities, a quotient by a finite normal subgroup and both diagonal component obstructions. |
| argument | [Argument](#argument) | Row and column classes, tuple separation, recovery of nearly equivariant permutations, ergodicity and transfer from intersecting cells. |
| dependency | [C483](Yin_C_A0483_v1.md#decision-reviewed-nielsen-quotient) | The group detected in the coordinate image and the conjugation and Kazhdan properties used in the application. |
| dependency | [BS15](../audits/literature/BS15/Yin_U001.md#bs15-u001) | Free-presentation criterion for sofic approximations. |
| dependency | [AT26](../literature/pdf/AT26.pdf#page=2) | Theorem A for ergodic centralizers, and Theorem 2.5 on p. 4 for the labeled expander decompositions. |
| dependency | [KT26](../literature/pdf/KT26--arxiv-v3.pdf#page=4) | Lemmas 2.4 and 2.5, pp. 4–5, for the majority and median bounds. |

### Decision reviewed-bounded-colors

| Field | Value |
| --- | --- |
| date | 2026-12-13T20:20 |
| status | proved |
| reason | The bounded occurrence hypothesis gives a quotient with finite kernel and ergodic permutation centralizer, hence a local finite embedding. The component consequences follow at the indicated bounded intersection and size scales. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounded multiplicities, a quotient by a finite normal subgroup and both diagonal component obstructions. |
| argument | [Argument](#argument) | Row and column classes, tuple separation, recovery of nearly equivariant permutations, ergodicity and transfer from intersecting cells. |
| dependency | [C483](Yin_C_A0483_v1.md#decision-reviewed-nielsen-quotient) | The group detected in the coordinate image and the conjugation and Kazhdan properties used in the application. |
| dependency | [BS15](../audits/literature/BS15/Yin_U001.md#bs15-u001) | Free-presentation criterion for sofic approximations. |
| dependency | [AT26](../literature/pdf/AT26.pdf#page=2) | Theorem A for ergodic centralizers, and Theorem 2.5 on p. 4 for the labeled expander decompositions. |
| dependency | [KT26](../literature/pdf/KT26--arxiv-v3.pdf#page=4) | Lemmas 2.4 and 2.5, pp. 4–5, for the majority and median bounds. |
| review | [Independent finding R426](../audits/reviews/Yin_R_A0426_v1.md#finding) | Whole argument, including extraction over products, concentration in the tuple cells, the finite kernel, and passing to combined components. |
