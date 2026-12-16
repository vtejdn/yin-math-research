---
author: Yin
---

# Kazhdan groups in column approximations with coefficients acting on trees

A delegated researcher for Yin developed this argument on 15 December 2026 UTC for [A0007](../tasks/Yin_T_A0007_v4.md#contract) along [S43](../strategies/Yin_S_A0043.md#next-step-and-decision-conditions).
The main researcher extended the argument from a central involution to any finitely generated normal subgroup killed by all maps to sofic groups.
One could try to prove the determinant bound for the dyadic block group by [general approximations with coefficients satisfying the bound](Yin_C_A0458_v1.md#statement).
This would allow errors on a small fraction of columns, beyond the exact relations considered in [the earlier finite obstruction](Yin_C_A0707_v1.md#statement).
We rule out that method with the indicated coloring groups as coefficients.

The argument applies to a Kazhdan group acting approximately on a finite set with labels in a group acting on a tree.
On one expanding component the labels can be changed by a choice of coordinates at each site so that almost all of them belong to a single vertex stabilizer.
The displacement of a label in the tree need not be bounded.
A continuous choice of scale and a subsequent choice of a level set of a vector coefficient are both needed in the proof.

## Statement

### Column distance

For a nonempty finite set \(X\) and a discrete group \(G\), write \(M(X,G)\) for the group of monomial matrices with one entry of \(G\) in each row and column.
Write an element as \((\sigma,c)\), with \(\sigma\in\operatorname{Sym}(X)\) a permutation and \(c(x)\in G\) its entry in position \((\sigma x,x)\).
Thus it acts on \(X\times G\) by \((x,h)\mapsto(\sigma x,c(x)h)\).
Give it the bi-invariant distance
\[
           d_X\big((\sigma,c),(\pi,b)\big)
             =\Pr_{x\in X}\big[(\sigma x,c(x))\ne(\pi x,b(x))\big].
\]
The probability on each finite set is uniform.
Multiplication on the left preserves column equality and multiplication on the right permutes the column tests.
Write \(\ell_X(U)=d_X(U,I)\).
With a further nonempty finite set \(Y\) we can substitute the monomial entries into the outer matrix, giving a homomorphism
\[
                  M(Y,M(X,G))\longrightarrow M(Y\times X,G).       \tag{1}
\]
It cannot increase the column distance.

Let \(\Gamma\) be a finitely generated group with a finite marking \(S\).
Assign to its generators arbitrary matrices in \(M(X_n,G_n)\) and denote the resulting homomorphism on the free group by \(\rho_n:F_S\to M(X_n,G_n)\).
A word \(w\) survives these assignments if
\[
   \ell_{X_n}(\rho_n(r))\longrightarrow0
                      \quad(r\in\ker(F_S\to\Gamma)),\qquad
   \liminf_n\ell_{X_n}(\rho_n(w))>0 .                                \tag{2}
\]
The assignments may vary at every index, including the coefficient group, and the kernels tested in (2) refer to the original group.
Equivalently one can ask for survival under a homomorphism into a metric ultraproduct of such groups with these distances, allowing the sequences to be chosen.
For one direction use a free ultrafilter.
For the other choose representatives of the finitely many generators and a sequence of indices testing successively longer finite lists of relations and preserving a fixed positive lower bound at \(w\).
Indices may repeat in this selection.

### Passing to a vertex

Suppose \(\Gamma\) has property (T), each \(G_n\) acts without inversions on a nonempty simplicial tree \(T_n\), and (2) holds.
After passing to a subsequence one can obtain (2) with the groups \(G_n\) replaced by **one vertex stabilizer in each \(G_n\)**, using possibly different finite sets of columns.

Consequently, if every vertex stabilizer is sofic, every word surviving (2) survives in a sofic image of \(\Gamma\).
In particular **every finitely generated Kazhdan subgroup of a metric ultraproduct of these monomial groups is sofic**.
There is no uniform bound required on the size of the quotient graph, the valence of the trees, the lengths of labels or the sizes of stabilizers.

### Normal subgroups in the common kernel

Write \(S(\Gamma)\) for the intersection of kernels of all homomorphisms from \(\Gamma\) to sofic groups.
Suppose \(\Gamma\) has property (T), \(N\triangleleft\Gamma\) is finitely generated, \(N\subseteq S(\Gamma)\), and \(w\) represents an element of \(N\).
Fix any finitely presented group \(A\) mapping onto \(N\).
One can always take a finitely generated free group.
There is no survival in (2) with coefficient groups from the following family.

* Start with groups acting without inversions on trees with sofic vertex stabilizers.
  This includes all sofic groups and every group \(Q(e)\) in [C696, (5)](Yin_C_A0696_v1.md#the-central-line-at-the-vertex-and-at-the-edges) or [C697, (6)](Yin_C_A0697_v1.md#the-loops), at all indices where defined.
  Also include groups \(G\) in which each nontrivial image \(J\le G\) of \(A\) has nontrivial image under some homomorphism of its normalizer \(N_G(J)\) to a sofic group.
* Take subgroups, arbitrary direct products, finite extensions, extensions with kernel receiving only trivial homomorphisms from \(A\), and restricted permutational wreath products of any two groups in the family, for arbitrary actions.
  These operations may be iterated with no bound on the depths as \(n\) varies.
* Having obtained this family one may use as coefficients any groups whose finite multiplication tables embed into members of the family, with different targets allowed on different tables.

In particular, with \(A=N=C_2\), the normalizer condition asks only for each involution to survive in a sofic image of its centralizer, and the extension kernel need only contain no involution.
In the [condition on centralizers](#an-exact-condition-on-each-coefficient-group) one may in fact allow a different target of monomial matrices for every involution.
The conclusion applies with
\[
                  \Gamma=K_0(\mathbb Z[1/2])/z(\mathbb Z),\qquad
                  j=z(1/2)\bmod z(\mathbb Z)
\]
of [C659](Yin_C_A0659_v1.md#a-finitely-presented-hyperlinear-example).
Thus this group has no general approximation in the sense used in [C458](Yin_C_A0458_v1.md#general-approximations) with coefficients from that family.
In particular the exclusion includes the mixed direct products and iterated cyclic lamps tested in [C700](Yin_C_A0700_v1.md#the-diagonal-choice), also with an extra sofic factor.
The assertion concerns approximation via these coefficients.
It does not decide the determinant bound on the block group.

## Retaining an expanding component

The choice of marking does not affect (2).
Express the new generators by fixed words and use the relations equating any two expressions for the same element.
We can and do use a finite symmetric set of generators of \(\Gamma\), keeping a separate free letter for each of its members.
We continue to write \(S\) for this generating set.
In the assertion about survival there is no trivial source to consider.

For \(s\in S\) write
\[
                        \rho_n(s)=(\sigma_{n,s},c_{n,s}).
\]
We first show that in proving the two conclusions about (2) we may assume a uniform expansion bound on the entire finite set used at each stage.
The operation used here can enlarge or shrink that set.
We require some \(\alpha>0\) independent of \(n\) with
\[
      \sum_{s\in S}|\{x\in U:\sigma_{n,s}x\notin U\}|
           \ \ge\ \alpha\min(|U|,|X_n\setminus U|)
                                      \qquad(U\subseteq X_n).        \tag{3}
\]

Pass to a subsequence so that the permutation lengths of all words have limits, by countability.
The permutations induce a homomorphism to a metric permutation ultraproduct.
Its image \(B\) is a Kazhdan quotient of \(\Gamma\), by pullback of unitary representations.
It is sofic by [the Cartesian power argument of C658](Yin_C_A0658_v1.md#sofic-images-and-the-common-involution).
In particular if \(w\) represents a member of \(S(\Gamma)\), its permutation part moves a fraction tending to zero.

To make the permutations a sofic approximation of \(B\), take a sofic approximation of \(B\) on finite sets \(Y_n\) and use the product permutations on \(X_n\times Y_n\), taking the old coefficients independently of the second site.
For any word mapping to the identity of \(B\), both permutations have moved fraction tending to zero.
For any word nontrivial in \(B\), the second one has fixed fraction tending to zero.
Relation errors in (2) still tend to zero by the union bound, and the length at \(w\) cannot decrease.
This step also works for finite \(B\), with its regular actions.
Keep the notation \(X_n\) for the enlarged set.

Choose one representative in \(S\) for each nonidentity member of its image in \(B\).
For infinite \(B\) apply [Kun's theorem as stated by Alekseev and Thom, arXiv:2608.05362v1, Theorem 2.5, p. 4](../literature/pdf/AT26.pdf#page=4) on this symmetric generating set of \(B\).
The input is precisely a sofic approximation in the [free group and edge convention on p. 3](../literature/pdf/AT26.pdf#page=3).
It supplies permutations differing from the input ones on a vanishing fraction of the points, whose components have the bound (3), with singletons allowed.
Use these edited permutations also for the other letters in \(S\) with the same image, and the identity on the letters trivial in \(B\).
This only changes each permutation by a vanishing fraction, because equalities in \(B\) are respected asymptotically.
Every component is preserved by all the new permutations.
The bound using the full list follows by keeping the terms for the chosen representatives.

For finite \(B\) one may instead edit to regular orbits and singleton points.
Take one fixed representative word per element, using the empty word for the identity.
At all but a vanishing fraction of sites their values give the full multiplication table in the permutations and distinct sites for distinct elements.
These good sites are a union of free orbits, since the table and distinction tests at a point imply the same tests at each translate by associativity.
Use these actions and the identity on the other sites.
The regular orbits have bounded size and are connected for the chosen generators, so admit a common positive bound (3).
For \(B=1\) every component is a singleton.

In these edits keep the original generator labels.
The column distances from the original monomials vanish, also on each fixed word by bi-invariance.
Hence (2) still holds.
Take an increasing exhaustion of the relations by finite lists.
At each successive stage choose an index large enough that the sum of errors on the current list tends to zero, with the length at \(w\) bounded below by a fixed \(\delta>0\).
The sum is an average of the corresponding sums on components, weighted by component size.
Outside components of vanishing total weight it tends to zero uniformly, by discarding those above the square root of the average, with a vanishing positive allowance if needed.
At least one remaining component has length at \(w\) at least \(\delta/2\) for large indices.
Restrict to that component, retaining all its labels.
This proves the reduction.

We use two elementary consequences of (3).
If colors, with any number of possible values, change across a total of \(o(|X_n|)\) generator edges, one color occurs on all but \(o(|X_n|)\) points.
Apply (3) to each class other than a largest class and sum, as in [C553](Yin_C_A0553_v1.md#the-action-on-components).
For a real function \(b(x)\) with
\(\sum_s\mathbb E_x|b(\sigma_{n,s}x)-b(x)|=o(1)\),
if a strict majority has \(b(x)\ge b_1\) then \(b(x)\ge b_0\) on all but \(o(|X_n|)\) points for any fixed \(b_0<b_1\).
Indeed apply (3) to \(\{b<u\}\) and integrate from \(b_0\) to \(b_1\).
This bounds \(\alpha(b_1-b_0)\Pr[b<b_0]\) by the displayed sum.

## A field of vertices

Assume \(\Gamma\) has property (T), (3) holds and the relations converge in (2), without requiring survival of \(w\) for the moment.
Suppose \(G_n\) acts without inversions on \(T_n\), and write \(V_n\) for its vertex set.
We show that there are maps \(v_n:X_n\to V_n\) such that
\[
           \sum_{s\in S}\Pr_x\big[
              v_n(\sigma_{n,s}x)\ne c_{n,s}(x)v_n(x)\big]\to0 .      \tag{4}
\]
The conclusion is equality of vertices away from the exceptional columns, even for unbounded valence and unbounded displacement.

### Choosing a scale

Write \(d\) for path distance on a tree with unit edges.
For a positive real \(t\) put
\[
      m_n(t)=\inf_{v:X_n\to V_n}
         \sum_{s\in S}\mathbb E_x
              \left[1-\exp\left(-\frac{d(v(\sigma_{n,s}x),
                                           c_{n,s}(x)v(x))}{t}\right)\right].
\]
The function is Lipschitz in \(\log t\) with constant \(|S|/\exp(1)\), by the derivative bound on each term uniform in its distance.
It tends to zero as \(t\to\infty\) for each fixed \(n\), by taking any one map.
If (4) fails, after passing to a subsequence every map has sum of failure probabilities at least some fixed \(\delta>0\).
Then \(m_n(t)\ge\delta(1-e^{-1/t})\) by integrality of distances between vertices.

Choose a Kazhdan constant \(\kappa>0\) for \(S\) in the convention of [Burton and Juschenko, p. 2](../literature/pdf/BJ26.pdf#page=2).
For any unitary representation and vector \(f\), its distance to the invariant vectors is at most \(\kappa^{-1}\max_{s\in S}\|s f-f\|\).
Such a constant for this finite generating set follows from a Kazhdan pair by expressing its listed elements as bounded length words in \(S\).
Fix
\[
                     0<a<\delta,\qquad
                        \sqrt{2a}/\kappa<1/100 .
\]
There are \(t_n>0\) with \(m_n(t_n)=a\) and maps \(v_n^0\) attaining cost at most \(a+1/n\) at these scales.

### An exact representation in the limit

For every \(n\) we use unit vectors \(k_v\) indexed by \(V_n\) with
\[
                         \langle k_v,k_w\rangle=e^{-d(v,w)/t_n}.      \tag{5}
\]
Here is a direct construction of the positive kernel, related to [the tree distance calculation in Bekka, de la Harpe and Valette, pp. 89–90](../literature/pdf/BHV08--draft-2007.pdf#page=96).
On any finite list of vertices use the finitely many edges on paths from a fixed root to those vertices.
For each edge take two unit vectors with inner product \(e^{-1/t_n}\).
In the tensor product use the second vector when the edge belongs to the path to \(v\), and the first otherwise.
The paths differ on \(d(v,w)\) edges, proving positivity on the list.
Thus the formal span of all the \(k_v\), modulo zero norm and completed, gives a complex Hilbert space \(\mathcal K_n\).
Every tree automorphism acts unitarily by \(k_v\mapsto k_{g v}\).
Denote the representation of \(G_n\) so obtained by \(\lambda_n\).

On \(\mathcal H_n=L^2(X_n,\mathcal K_n)\) with normalized counting measure, take the genuine representation \(U_n\) of the **free group** given by
\[
             (U_n(s)f)(\sigma_{n,s}x)=\lambda_n(c_{n,s}(x))f(x).
\]
The formula holds on words with their own permutations and labels by multiplication.
Set \(f_n(x)=k_{v_n^0(x)}\).
Then
\[
                  \sum_{s\in S}\|U_n(s)f_n-f_n\|^2
                                          \le 2a+2/n                \tag{6}
\]
by (5).

Pass to a further subsequence so that all pairwise inner products of \(U_n(g)f_n\), \(g\in F_S\), have limits.
Use this limiting Gram matrix to define vectors \(f_g\) in a Hilbert space by the formal span construction just used.
Left multiplication of the indices preserves the inner products and gives a unitary representation on the completed span.
If \(g,h\) have the same value in \(\Gamma\), then \(f_g=f_h\).
Indeed \(\rho_n(g)\) and \(\rho_n(h)\) agree on a fraction tending to one of the columns.
On the corresponding output sites the two vectors agree, and at every site both have norm one.
Their squared distance tends to zero.
Thus the limiting representation factors through \(\Gamma\) since all indices with the same value are identified.
This is where (2) is used, before applying property (T).

For \(f=f_1\) the distance to the invariant subspace is at most \(\sqrt{2a}/\kappa\) by (6).
Its orthogonal projection \(p\) onto that subspace lies in the closed convex hull of its orbit.
Indeed a sequence in the hull with norms approaching the infimum is Cauchy by the parallelogram identity, since its pairwise midpoints are again in the hull.
The unique minimum norm vector is invariant by uniqueness.
All vectors in the hull have the same projection \(p\), proving the claim.
Choose finite convex combinations of the \(f_g\) tending to \(p\).

By a diagonal choice of a further subsequence we obtain vectors \(\eta_n\in\mathcal H_n\) with
\[
  \begin{split}
   &\|\eta_n(x)\|\le1\quad(x\in X_n),\qquad \|\eta_n-f_n\|<1/50,\\
   &\sum_{s\in S}\mathbb E_x\delta_{n,s}(x)=o(1),\qquad
    \delta_{n,s}(x)=
         \|\eta_n(\sigma_{n,s}x)-\lambda_n(c_{n,s}(x))\eta_n(x)\|.
  \end{split}                                                        \tag{7}
\]
In fact first fix one of the convex combinations.
Use the same coefficients on the finitely many \(U_n(g)f_n\).
The norm bound at each point is automatic.
The distance from \(f_n\) and all the generator displacements in \(L^2\) tend to the corresponding values in the limiting representation by the Gram convergence.
Let the combinations approach \(p\), choosing a sufficiently late index after each choice, and use Cauchy–Schwarz on the displacements.
This proves (7).
No property (T) estimate was applied to the finite assignments as representations of \(\Gamma\).

### From vector coefficients to vertices

At a site \(x\) set
\[
       a_x(v)=\operatorname{Re}\langle\eta_n(x),k_v\rangle,\qquad
       b(x)=\sup_{v\in V_n}a_x(v).
\]
The sum of the mean changes of \(b\) under the generators is \(o(1)\), since for \(y=\sigma_{n,s}x\) and \(g=c_{n,s}(x)\) we have
\[
                  |a_y(gv)-a_x(v)|\le\delta_{n,s}(x)
                                    \qquad(v\in V_n).
\]
A strict majority of sites have \(b(x)\ge0.95\), since a point with \(\|\eta_n(x)-f_n(x)\|\le0.05\) has this property and (7) bounds the exceptional fraction by \((0.02/0.05)^2\).
By (3) and its real function consequence, the good sites \(b(x)\ge0.9\) have proportion tending to one.

For every good site and \(0.8\le r\le0.89\) the set
\[
                       C_x(r)=\{v:a_x(v)\ge r\}
\]
is nonempty and its diameter \(D_x(r)\) is at most \(2t_n\).
Indeed for \(v,w\in C_x(r)\) the norm of \(k_v+k_w\) is at least \(2r\) by (7).
By (5) this gives \(e^{-d(v,w)/t_n}\ge2r^2-1\ge0.28>e^{-2}\).
The diameter is nonincreasing in \(r\).

We recall the metric center of a bounded nonempty set \(E\) of vertices.
Its diameter is attained, being a bounded set of integer distances, and the midpoint \(z_E\) of a pair realizing the diameter minimizes the greatest distance to the set.
In fact for a pair \(v,w\) with midpoint \(z\) and any point \(p\) of the metric tree,
\[
                 \max(d(p,v),d(p,w))=d(p,z)+d(v,w)/2 .
\]
This follows by projecting \(p\) to their path.
For a diameter pair every element of \(E\) therefore has distance at most \(\operatorname{diam}(E)/2\) to the midpoint.
The displayed formula gives uniqueness and shows for \(E\subseteq F\) that
\[
                    d(z_E,z_F)\le
                      \tfrac12(\operatorname{diam}(F)-\operatorname{diam}(E)).
\]
Centers are vertices or edge midpoints and are equivariant under isometries.

Use a single uniform threshold \(r\in[0.82,0.87]\) for all good sites.
If \(x,y\) are good, \(y=\sigma_{n,s}x\), \(g=c_{n,s}(x)\) and \(\delta=\delta_{n,s}(x)\le0.01\), then both \(g C_x(r)\) and \(C_y(r)\) lie between \(C_y(r+\delta)\) and \(C_y(r-\delta)\).
Their centers have distance at most
\[
                           D_y(r-\delta)-D_y(r+\delta).
\]
For example compare both centers to the center of the outer set.
Averaging in \(r\), the difference has mean at most \(80\,\delta t_n\).
Indeed the two intervals in the integrals are translates by \(2\delta\), and the integrand is between zero and \(2t_n\) before taking their difference.
The centers depend measurably on the threshold, since on an interval where a diameter stays constant the nesting estimate fixes the center.

Round every edge midpoint to one chosen endpoint, consistently on each \(G_n\)-orbit of edges.
This is possible because there are no inversions.
Leave vertices fixed.
Equal centers give exactly the same rounded vertex, including after transport by \(g\).
For distinct centers the distance is at least \(1/2\), so moving the two centers by at most \(1/2\) each multiplies the distance by at most three.
Use the rounded centers as a field \(v\), with arbitrary values on the sites that are not good.

Since \(1-e^{-u}\le u\) for \(u\ge0\), the mean cost at scale \(t_n\) for such an edge is at most \(240\,\delta\).
The other edges have vanishing total proportion by (7) and the estimate on good sites, and cost at most one each.
Summing and averaging over the common threshold gives total cost \(o(1)\).
This contradicts \(m_n(t_n)=a>0\).
It proves (4), with no division by a diameter after passing to a limit.

## Passing to coefficients in one stabilizer

Apply (4) after the reduction to (3).
Color a site by the \(G_n\)-orbit of its chosen vertex.
The total number of generator edges crossing colors is \(o(|X_n|)\).
By expansion one orbit contains the chosen vertices at a fraction tending to one of the sites.
Fix a representative \(v_*\) of that orbit.
Choose \(b_x\in G_n\) with \(b_x v_*=v_n(x)\) on these sites, arbitrarily elsewhere.
Conjugating all monomials by the same diagonal change of basis replaces the generator labels by
\[
                          b_{\sigma_{n,s}x}^{-1} c_{n,s}(x)b_x .
\]
This preserves every length in (2).
By (4) the displayed labels belong to the stabilizer of \(v_*\) off a vanishing fraction of columns for each generator.
Replace the exceptions by the identity.
Every fixed word changes by a vanishing column distance since the generating set is fixed and column distance is bi-invariant.
This proves the assertion on passing to a vertex.

If all the resulting stabilizers are sofic, the monomial groups over them are sofic.
Each is a finite extension of a finite product of the stabilizer, by [the finite extension argument of C555](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups).
For any finite list of word tests choose permutation models of these monomial groups that approximate their **column lengths** as follows.
Take permutation approximations for the coefficient group on the finitely many labels and products that occur, replacing the action on the group component of \(X_n\times G_n\) by this permutation model.
A moved site has every point in its fiber moved.
On a fixed site the word is tested by the coefficient, whose permutation has moved fraction near one or zero according as that coefficient is nonidentity or identity.
Choose the precision after fixing the finite set of columns and the tested words.
Thus the permutation lengths can be made arbitrarily close to all the corresponding column lengths.
Applying this on growing lists in (2) gives a homomorphism to a metric permutation ultraproduct preserving \(w\).
That target is sofic by C658.
This last approximation uses the actual lengths.
Knowing only that each monomial group is abstractly sofic would not by itself control a relation with nonzero but small column length.

In particular, take a finitely generated Kazhdan subgroup of the stated metric ultraproduct with sofic stabilizers.
Every nonidentity word in that subgroup survives in a sofic image by the preceding conclusion.
The subgroup is sofic.
Indeed a finite list of nonidentity words survives simultaneously by taking the finite product of the individual sofic images, and the permutation tests for the finite list can then be imposed in this product.

## Reduction for a normal subgroup

### One conjugacy class on a component

Fix a finite presentation of \(A\), and words \(w_1,\ldots,w_k\) representing in \(\Gamma\) the images of its generators in \(N\).
Assume survival of \(w\) under (2) in arbitrary coefficient groups \(G_n\).
After the reduction to (3), the permutation of each \(w_i\) moves a vanishing fraction of the sites.
Indeed these permutations induce a homomorphism of \(\Gamma\) into a metric permutation ultraproduct, a sofic group by [C658](Yin_C_A0658_v1.md#sofic-images-and-the-common-involution), and the \(w_i\) represent members of \(S(\Gamma)\).
This reasoning applies on every subsequence of the selected components, hence gives convergence, including when a new set of components was chosen.

At sites \(x\) fixed by all these permutations write \(a_i(x)\) for the label of \(w_i\) and put
\[
                        J_x=\langle a_1(x),\ldots,a_k(x)\rangle .
\]
Use \(a_i(x)=1\) and \(J_x=1\) at the remaining sites.
All but a vanishing fraction of sites satisfy the relators of \(A\) on their labels, since there are finitely many relators, their images hold in \(\Gamma\) and all the label products on those sites are taken at a single site.
Thus \(J_x\) is an image of \(A\) off the exceptional set.
A positive fraction bounded away from zero have \(J_x\ne1\), since \(w\) agrees in \(\Gamma\) with a fixed word in the \(w_i\).

For every \(s\in S\) express each \(s w_i s^{-1}\) and \(s^{-1}w_i s\) in \(\Gamma\) by fixed words in the \(w_j\), using normality.
Evaluating these finitely many equalities gives
\[
          J_{\sigma_{n,s}x}=c_{n,s}(x)J_x c_{n,s}(x)^{-1}
                               \quad\text{off }o(|X_n|)\text{ sites}. \tag{8}
\]
Indeed the first expressions give inclusion of the right side in the left and the second give the reverse, discarding also the exceptions to the fixed-site condition at both endpoints.
The conjugacy class of \(J_x\) is therefore an almost constant color by (3), and its predominant value is a class of nontrivial images of \(A\).
Choose \(J\) in that class at each index.
At sites of this color write \(J_x=b_x J b_x^{-1}\), using arbitrary \(b_x\) elsewhere.
The same diagonal change as for the vertex transforms (8) into membership of the new generator label in \(N_{G_n}(J)\).
Change the exceptional generator labels to the identity.
After this change the \(w_i\) still have labels generating exactly \(J\) at a fraction tending to one of the sites, since they are fixed words and a vanishing change in column distance persists under their evaluation.
For \(A=N=C_2\) take just one word for the nontrivial element.
It now gives the constant diagonal with the nontrivial value in \(J\) up to vanishing column error.

### An exact condition on each coefficient group

For a group \(G\) require that for **every** nontrivial image \(J\le G\) of \(A\) there exist a group \(L\) acting without inversions on a tree with sofic vertex stabilizers, a nonempty finite set \(Z\), and a homomorphism
\[
                 \psi:N_G(J)\longrightarrow M(Z,L)
        \quad\text{such that at each column some member of }
                 \psi(J)\text{ differs from the identity}.           \tag{9}
\]
There is no uniformity requirement on the objects chosen for different \(J\) or different groups.
In the special case of an involution the proof below also preserves the stronger requirement that its image be a constant diagonal with nontrivial entry, if the initial maps have that property.
For the finite permutation case we then use the finite permutation group as \(L\) with one site.

If each \(G_n\) has (9), apply the preceding observation and choose (9) for the resulting \(J\).
Apply \(\psi\) entrywise to the new generator labels and then (1).
The maps cannot increase relation errors.
At a fraction tending to one of the outer sites the labels of the \(w_i\) generate \(J\) and their permutations fix the site.
At each inner site at least one of their images differs from the identity column.
Indeed monomials equal to the identity at a given column form a subgroup.
Therefore the sum of the lengths of the \(w_i\) is at least \(1-o(1)\).
One of these finitely many words survives along a subsequence.
The assertion on passing to a vertex yields a sofic image detecting that member of \(N\), a contradiction.
This proves the exclusion for the entire class (9), including sequences taken from different parts of the class.

### Verification under the operations

For a group acting on a tree as in (9) take the identity on the normalizer into the group itself and one position.
For a sofic image of the normalizer retaining a nontrivial image of \(J\), use a one-vertex tree and one position.
Thus both initial alternatives in the statement work.

A subgroup inherits (9) by restricting the homomorphism.
In an arbitrary direct product project to a factor in which \(J\) has nontrivial image.
The projected normalizer normalizes the projected subgroup, which is an image of \(A\).
The same argument applies to a quotient map with kernel receiving only trivial homomorphisms from \(A\).

Suppose \(H\le G\) has finite index and \(H\) has (9).
If \(J\) has nontrivial image in the finite permutation action on \(G/H\), use that finite image as the sofic target with one position.
Otherwise \(J\le H\), and \(N_H(J)\) has finite index in \(N_G(J)\).
Use representatives \(r_x\) in \(N_G(J)\) of the left cosets of \(N_H(J)\).
The coset action with labels
\[
                           r_{a x}^{-1} a r_x
                                  \qquad(a\in N_G(J))
\]
gives a homomorphism to the monomial group with these cosets as sites and coefficients in \(N_H(J)\), by cancellation of successive representatives.
Every element of \(J\) fixes all these cosets, and the labels of \(J\) in each column range over all of \(J\) by normality in \(N_G(J)\).
Now substitute (9) for \(H\) and use (1), preserving the condition in every column.
If \(J\) has order two its nonidentity element has the same label in each column before this substitution.

Take a restricted wreath product \(G=B^{(X)}\rtimes H\) for any \(H\)-set \(X\), where \(B,H\) have (9).
A subgroup \(J\) with nontrivial projection to \(H\) is handled by projection.
Otherwise it lies in the base.
The union of the supports of its elements is finite and nonempty, since \(J\) is finitely generated.
Choose one site \(x_0\) in that union and take its orbit \(Z_0\) under the projected action of \(N_G(J)\).
This orbit stays within the union, since conjugation preserves the subgroup.
Write \(J_x\) now for the evaluation of \(J\) at a site \(x\) of the orbit.
For \(a=(b,k)\in N_G(J)\), the action on \(Z_0\) has labels \(b(kx)\) on the arrow from \(x\) to \(kx\).
This gives a homomorphism to \(M(Z_0,B)\), since the coefficient of a product at its destination is the product of successive labels in the order of composition.
The elements of \(J\) give diagonals with the entries at \(x\) ranging over \(J_x\).
The normalizer condition gives
\[
                          b(kx)J_x b(kx)^{-1}=J_{kx}.
\]
Choose \(d_x\in B\) with \(J_x=d_x J_{x_0}d_x^{-1}\), possible by the orbit condition.
Changing coordinates by these \(d_x\)'s gives coefficients in \(N_B(J_{x_0})\), with the entries of \(J\) now ranging over the nontrivial image \(J_{x_0}\) of \(A\) in every column.
For \(J\) of order two the nonidentity element therefore has a constant nontrivial diagonal.
Use (9) for \(B\) and then (1).
This proves (9) for the wreath product.
All these computations are exact.
In particular arbitrarily many such operations on a coefficient group precede the single use of (8), so there is no accumulated approximation error depending on their number.

Finally suppose every finite multiplication table of each \(G_n\) embeds in some group with (9).
At each index use only finitely many tests, exhausting the relations and retaining \(w\).
Include every generator label, its inverse and all partial products in the column evaluations of these words, together with the identity.
A table embedding preserves each tested label product and whether it is the identity.
Using the same permutations therefore preserves the tested lengths exactly.
Passing along an exhaustion would give (2) with coefficients satisfying (9), which was excluded.

## Application to the dyadic block group

In the block group of C659 the indicated word \(j\) is a central involution killed by every homomorphism to a sofic group.
The group is finitely generated and has property (T) by [de Cornulier, corrected manuscript, Proposition 2.7, p. 4](../literature/pdf/Cor07--corrected-2010.pdf#page=4), with \(p=2\), the two middle blocks of size three and the two outside blocks of size one in [Definition 2.4](../literature/pdf/Cor07--corrected-2010.pdf#page=3).
It is the quotient by the integral center in that proposition.

For the \(Q(e)\) in C696 and C697 take their [actions on the trees of their HNN presentations](Yin_C_A0586_v1.md#the-subgroup-and-its-presentation).
We recall why the vertices are sofic even without an exact coloring, as in [the vertex calculation](Yin_C_A0707_v1.md#the-vertices-are-always-sofic).
Deleting the full last star entry gives the vertex of a residually finite group by [C696](Yin_C_A0696_v1.md#two-residually-finite-groups) or [C697](Yin_C_A0697_v1.md#compatibility-on-every-loop).
A second map deletes all the other sites and the site permutations, retaining the whole star.
The two maps are jointly injective because the first kernel is just the last star line modulo \(2\mathbb Z\), on which the second is injective.
For soficity of the second image use the star group with dyadic columns, which also contains the subgroup with integral columns in C696.
First omit the cyclic scaling generator.
Exhaust this group by rows and columns in \(2^{-m}\mathbb Z\), last entry in \(2^{-2m}\mathbb Z/2\mathbb Z\), and linear matrices in \(\mathrm{SL}_3(\mathbb Z)\).
These groups are residually finite by scaling row and column by \(2^m\) and last entry by \(2^{2m}\), reducing at arbitrarily large multiples of \(2^{2m+1}\) and retaining the last entry modulo \(2^{2m+1}\).
The scaling is compatible with the row-column pairing.
Use the union and then [the cyclic extension argument of C555](Yin_C_A0555_v1.md#two-generators-suffice).
This proves the required vertex property by taking the product and restricting to a subgroup.

For \(A=C_2\), every group whose finite residual contains no involution also satisfies (9), since each involution can be retained in a finite image.
This includes the groups \(H\) of [C700](Yin_C_A0700_v1.md#the-finite-residual) with free finite residual and its torsion-free groups \(K,W(K),B\).
Thus the indicated operations on all these groups give coefficients covered by the exclusion.

To compare with [general approximations](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions), choose a representative of each orbit for the free action of the coefficient group, taking inverses to change a right action of word letters to a left action.
In coordinates a generator acts by a permutation of this finite set with group entries, as in the definition of \(M(X,G)\).
Explicitly in the convention of a free left coefficient action and a commuting right word action, use the points \(h^{-1}r_x\) with \(r_x\) the representatives.
If \(r_x s^{-1}=a^{-1}r_y\), the right action of \(s^{-1}\) takes \(h^{-1}r_x\) to \((a h)^{-1}r_y\), giving column \(x\) with label \(a\).
A word fixes the entire orbit pointwise exactly when its column has the identity label at the original site, and otherwise it fixes no point of the orbit.
The required word tests therefore give (2), even with length tending to one at \(w\).
This is impossible for the block group and these coefficients.

The exclusion of (2) also gives a uniform implication on any fixed finite presentation of this group and word \(w\) for \(j\).
For each \(\varepsilon>0\) there is a \(\delta>0\) such that relator lengths below \(\delta\) force \(\ell_X(\rho(w))<\varepsilon\) throughout the stated family.
Otherwise a sequence contradicts (2), since every relation is a fixed finite product of conjugates of the relators and their inverses and the lengths are bi-invariant and subadditive.
Finite presentability is [checked in C659](Yin_C_A0659_v1.md#the-finite-presentation-input-and-a-correction-in-degree-two).
No effective value of \(\delta\) is asserted.

## Sources and scope

On 15 December 2026 UTC we checked the labeled expansion theorem on pp. 3–4 of Alekseev and Thom, arXiv:2608.05362v1, at statement level, as in [C553](Yin_C_A0553_v1.md#sources-and-scope).
We checked the Kazhdan pair convention of Burton and Juschenko and the indicated property (T) application of de Cornulier at the cited passages.
The tree distance interpretation in Bekka, de la Harpe and Valette, draft of 23 February 2007, is a comparison for (5), which has its direct proof above.
A bounded web search on approximate cocycles on trees, sofic approximations of Kazhdan groups and expansion returned the expander decomposition and centralizer methods.
We did not find the vertex reduction (4) there.
No priority claim is intended.

For a Kazhdan source the argument for (4) uses only convergence of the relations, the expansion bound and exact actions of the coefficient groups on their trees.
In particular it gives no transfer of the labels of arbitrary normalizers of a Kazhdan subgroup to the same vertex stabilizer.
The conclusion on the block group therefore does not automatically apply to the free extension in C467.

## Current assessment

[Selected decision](#decision-reviewed-vertex-stabilizers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:31 |
| status | open |
| reason | Test the choice of a scale with no displacement bound and the transfer of a whole set of generators of a normal subgroup. Separate exact operations on coefficient groups from successive approximate substitutions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Column lengths (1)–(2), reduction to a vertex, soficity and the normal subgroup obstruction with a fixed finitely presented group mapping onto it. |
| argument | [Components](#retaining-an-expanding-component) | Amplification at the permutation image, edits, selection, and consequences of (3). |
| argument | [Vertex field](#a-field-of-vertices) | The scale, representation in the limit, estimates (4)–(7) and rounding. |
| argument | [One stabilizer](#passing-to-coefficients-in-one-stabilizer) | Change of coordinates, label replacement and approximation with sofic coefficients. |
| argument | [Normalizer](#reduction-for-a-normal-subgroup) | Conjugacy of images of the finite presentation, nontriviality in every column and closure operations, (8)–(9). |
| argument | [Block group](#application-to-the-dyadic-block-group) | Coefficient families, comparison to general approximations and uniform exclusion for each prescribed length. |
| dependency | [Alekseev and Thom](../literature/pdf/AT26.pdf#page=4) | Kun's theorem in the form of Theorem 2.5 and the edge convention on p. 3. |
| dependency | [C658](Yin_C_A0658_v1.md#sofic-images-and-the-common-involution) | Soficity of images in permutation ultraproducts. |
| dependency | [C555](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) | Finite and cyclic extensions of sofic groups. |
| dependency | [de Cornulier](../literature/pdf/Cor07--corrected-2010.pdf#page=4) | Property (T) for the integral central quotient by Proposition 2.7. |
| dependency | [C659](Yin_C_A0659_v1.md#a-finitely-presented-hyperlinear-example) | The central involution, its vanishing in sofic images and finite presentation of the group. |
| dependency | [C586](Yin_C_A0586_v1.md#the-subgroup-and-its-presentation) | Tree actions for the HNN presentations. |
| dependency | [C696](Yin_C_A0696_v1.md#two-residually-finite-groups) | Vertex quotient for the first family. |
| dependency | [C697](Yin_C_A0697_v1.md#compatibility-on-every-loop) | Vertex quotient for the second family. |
| dependency | [C700](Yin_C_A0700_v1.md#the-finite-residual) | Free finite residual, torsion-free examples and the scope of the product tests. |
| support | [C707](Yin_C_A0707_v1.md#the-vertices-are-always-sofic) | Earlier vertex calculation with the two coordinate projections. |
| support | [C553](Yin_C_A0553_v1.md#the-action-on-components) | Earlier comparison on components with small boundary. |
| support | [Burton and Juschenko](../literature/pdf/BJ26.pdf#page=2) | Convention for Kazhdan constants. |
| support | [Bekka, de la Harpe and Valette](../literature/pdf/BHV08--draft-2007.pdf#page=96) | Tree distance in Hilbert space, compared with the direct tensor construction. |
| support | [Jaikin-Zapirain](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | General approximations as used in [C458](Yin_C_A0458_v1.md#general-approximations). |

### Decision reviewed-vertex-stabilizers

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:53 |
| status | proved |
| reason | The limiting Hilbert representation and the common threshold give a field of exact vertices outside sets of vanishing relative size. The normalizer calculation passes the exclusion through arbitrary depths of the stated exact operations. Neither a determinant sign on the block group nor a conclusion for unrestricted unitary approximations follows. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Column lengths (1)–(2), reduction to a vertex, soficity and the normal subgroup obstruction with a fixed finitely presented group mapping onto it. |
| argument | [Components](#retaining-an-expanding-component) | Amplification at the permutation image, edits, selection, and consequences of (3). |
| argument | [Vertex field](#a-field-of-vertices) | The scale, representation in the limit, estimates (4)–(7) and rounding. |
| argument | [One stabilizer](#passing-to-coefficients-in-one-stabilizer) | Change of coordinates, label replacement and approximation with sofic coefficients. |
| argument | [Normalizer](#reduction-for-a-normal-subgroup) | Conjugacy of images of the finite presentation, nontriviality in every column and closure operations, (8)–(9). |
| argument | [Block group](#application-to-the-dyadic-block-group) | Coefficient families, comparison to general approximations and uniform exclusion for each prescribed length. |
| dependency | [Alekseev and Thom](../literature/pdf/AT26.pdf#page=4) | Kun's theorem in the form of Theorem 2.5 and the edge convention on p. 3. |
| dependency | [C658](Yin_C_A0658_v1.md#sofic-images-and-the-common-involution) | Soficity of images in permutation ultraproducts. |
| dependency | [C555](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) | Finite and cyclic extensions of sofic groups. |
| dependency | [de Cornulier](../literature/pdf/Cor07--corrected-2010.pdf#page=4) | Property (T) for the integral central quotient by Proposition 2.7. |
| dependency | [C659](Yin_C_A0659_v1.md#a-finitely-presented-hyperlinear-example) | The central involution, its vanishing in sofic images and finite presentation of the group. |
| dependency | [C586](Yin_C_A0586_v1.md#the-subgroup-and-its-presentation) | Tree actions for the HNN presentations. |
| dependency | [C696](Yin_C_A0696_v1.md#two-residually-finite-groups) | Vertex quotient for the first family. |
| dependency | [C697](Yin_C_A0697_v1.md#compatibility-on-every-loop) | Vertex quotient for the second family. |
| dependency | [C700](Yin_C_A0700_v1.md#the-finite-residual) | Free finite residual, torsion-free examples and the scope of the product tests. |
| support | [C707](Yin_C_A0707_v1.md#the-vertices-are-always-sofic) | Earlier vertex calculation with the two coordinate projections. |
| support | [C553](Yin_C_A0553_v1.md#the-action-on-components) | Earlier comparison on components with small boundary. |
| support | [Burton and Juschenko](../literature/pdf/BJ26.pdf#page=2) | Convention for Kazhdan constants. |
| support | [Bekka, de la Harpe and Valette](../literature/pdf/BHV08--draft-2007.pdf#page=96) | Tree distance in Hilbert space, compared with the direct tensor construction. |
| support | [Jaikin-Zapirain](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | General approximations as used in [C458](Yin_C_A0458_v1.md#general-approximations). |
| support | [Bekka, de la Harpe and Valette on positive kernels](../literature/pdf/BHV08--draft-2007.pdf#page=373) | Example C.2.2(iii) and Theorem C.3.2, with Theorem C.1.4 and the proof of Proposition 1.1.5 for the representation and closed convex hull comparisons in R659. |
| review | [R659](../audits/reviews/Yin_R_A0659_v1.md#finding) | Independent check of every assertion including the uniform scale argument, subgroup formulation, the comparison to general approximations, the examples and the source attributions. |
