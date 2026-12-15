---
author: Yin
---

# Connected affine incidence groups with a uniform obstruction in every nontrivial image

For [A0007](../tasks/Yin_T_A0007_v4.md#contract), [A0008](../tasks/Yin_T_A0008_v2.md#contract) and [S40](../strategies/Yin_S_A0040.md#current-question), the main researcher for Yin sought a group in which every nontrivial quotient still has the strict local rank deficit.
On 15 December 2026 UTC the delegated researcher developed the following two constructions using expansion of the point graph and independent choices of the edge injections.
The main researcher combined them with the [direct split inclusions](Yin_C_A0652_v1.md#statement).
Here the points, full lines, groups and incidence presentation are precisely of the type in [JZ26, Theorem 3.6](../literature/pdf/JZ26.pdf#page=14).
The first construction uses more holes than in Proposition 4.1 of that paper.
The [second construction](#connected-examples-in-the-smaller-hole-range) satisfies the exact hole count range of that proposition and has a connected incidence graph.
No extra vertices, stable letters or other groups are adjoined.
These are existence results for choices of the incidence data and injections.

## Statement

Fix a prime \(p\).
For \(q=p^h\) sufficiently large take any odd prime \(\ell\) such that
\[
            D=\ell+1,\qquad q\mid D,\qquad q^{100}\le D<q^{101}.
\]
Existence in this range is the external input [JZ26, Lemma 4.8](../audits/literature/JZ26/Yin_U001.md#the-matrix-identity-and-actual-parameters).
Use \(b=140,\ n=12b=1680,\ \Omega=\mathbb F_q^n,\ N=q^n,\ \omega=Dq^{-121}\).
Here \(N\) denotes the number of ambient points and \(G\) denotes the initial incidence group.
We will construct a set of holes \(O\) in the lower set of [JZ26, p. 13](../literature/pdf/JZ26.pdf#page=13), with
\[
                         3Nq^{-121}\le m=|O|\le6Nq^{-121}.                 \tag{1}
\]
There is a family \(F\) of full affine lines on \(V=\Omega\setminus O\) of point degree \(D\) and incidence girth at least fourteen, with the following property.
Use \(K_v=C_\ell^2\) at each \(v\), assign the \(D\) different subgroups of order \(\ell\) bijectively to the incident lines and choose the injections from \(L_f=C_\ell\) as below.
Let \(G\) be the colimit identifying these cyclic groups as in [JZ26, p. 8](../literature/pdf/JZ26.pdf#page=8).
Then for any group homomorphism \(\psi:G\to B\) with nontrivial image,
\[
                     \sum_{v\in V}\frac1{|\psi(K_v)|}<m .                 \tag{2}
\]
This graph can be taken connected and has exactly \(q\) points per line.
By [the local embedding theorem](../audits/literature/JZ26/Yin_U001.md#the-group-before-the-stable-letters) and [the interpolation construction](../audits/literature/JZ26/Yin_U001.md#the-matrix-identity-and-actual-parameters) the local groups embed, \(G\) is word-hyperbolic and the required matrices \(W_v\) exist with ranks \(r_v\le1\), since \(|V|<m\ell^2\).
Consequently [C644](Yin_C_A0644_v1.md#statement) applies to every such image, including \(G\) itself.
The [finite power argument](Yin_C_A0652_v1.md#statement) using the word bound proved below gives failure of stable finiteness of \(\mathbb F_p[G^a]\) for some finite \(a\).
In its explicit formula one may use the word length parameter \(M=(10N)^{80}\).
These assertions do not determine stable finiteness of \(\mathbb F_p[G]\) itself.

There is also a connected example with \(3N/D^2\le m\le 6N/D^2\) and the other incidence, degree, girth, lower set and group conditions above.
Here \(|V|<m\ell^2\) follows from \(3(D-1)^2>D^2\) for large \(D\).
For this example the conclusion replacing (2) is
\[
                      \sum_v\frac{r_v}{|\psi(K_v)|}<m
                   \quad\text{for every nontrivial image},
\]
using the matrices of the [slice construction](#quotient-test-for-the-connected-graph).
One can use \(M=(10q^{1598})^{6640}\) in [C652 (2)](Yin_C_A0652_v1.md#statement).
For both connected examples, the determinant bound and evaluation faithfulness at \(p\) fail in every nontrivial quotient.
One pair of matrices on the indicated power of each example has the exact defect ideal and persistence of [C652 (3)](Yin_C_A0652_v1.md#statement).
We also give a [limitation of the numerical tests](#what-the-estimate-says-about-a-constant-number-of-powers) on boundedly many powers.
Hyperlinearity remains undecided.

## Argument

### Direction spaces and the holes

We use the direction spaces and the local trades in [JZ26, Section 4.2](../literature/pdf/JZ26.pdf#page=22) with an additional choice of hyperplanes.
Partition the indices \(j\in\{1,\ldots,D\}\) into \(D/q\) bundles of size \(q\), with bundle index \(\rho(j)\).
Write \(Q=\mathbb F_{q^b}\) and identify \(\Omega\) as an \(\mathbb F_q\)-space with \(Q^{12}\).
Assign distinct \(\xi\in Q\) to each bundle and each index, possible since \(D+D/q<q^b\).
For each label use the space
\[
                      Q(1,\xi,\ldots,\xi^{11}).
\]
Every twelve or fewer of these spaces are in direct sum by the Vandermonde determinant.
Throughout the construction \(W_r\) indexed by a bundle refers to a plane and \(W_v\) indexed by a point refers to an incidence matrix.
In each bundle space choose an \(\mathbb F_q\)-plane \(W_r\) and one direction \(\eta_r\) in it.
Assign the other \(q\) directions \(d_j\) in that plane bijectively to the indices of its bundle.
In each index space choose an \(\mathbb F_q\)-hyperplane \(E_j\) of dimension \(b-1\).
Set \(U_j=d_j\oplus E_j\).

Choose the hyperplanes so that every nontrivial additive character of \(\Omega\) is trivial on at most 70 of the \(E_j\).
Indeed the kernel of any such character contains at most eleven whole index spaces, since twelve span \(\Omega\).
On each remaining space it contains at most one \(\mathbb F_q\)-hyperplane, since two distinct ones would span that space.
For independent uniform choices the probability of containment there is at most \(q^{1-b}\), by the number of hyperplanes.
A union bound over the \(N\) characters and choices of 60 indices gives probability at most \(N(Dq^{1-b})^{60}\le q^{1680-38\cdot60}=o(1)\) of sixty such additional containments.
Thus at most eleven whole spaces and at most 59 further containments suffice for the bound of 70.

Let \(S_0\) be the set of points whose coordinate indices in a fixed enumeration of \(\mathbb F_q\) sum to at most \(\lfloor(q-2)/2\rfloor\).
It has cardinality \(\binom{\lfloor(q-2)/2\rfloor+n}{n}\ge c_n N\) for large \(q\), since \(n\) is fixed.
Select each of its points independently with probability \(\theta=5Nq^{-121}/|S_0|=O(q^{-121})\).
The size lies between \(4Nq^{-121}\) and \(6Nq^{-121}\) with probability tending to one by the variance bound.

Two occupancy conditions hold simultaneously with probability tending to one.
For a fixed sufficiently large constant \(C_0\) and \(J=\lceil C_0 q^{21}\rceil\) they are
\[
 \begin{split}
   |O\cap(C+W_r)|&\le J
                 &&(C\text{ a coset of }U_j,\ \text{all }j,r),\\
   |O\cap(x+\textstyle\bigcup_r W_r)|&\le100
                 &&(x\in\Omega).
 \end{split}                                                              \tag{3}
\]
For the first there are at most \(ND^2\) tests, each on at most \(q^{b+2}\) points, and the bound \((e q^{b+2}\theta/J)^J\le2^{-J}\) follows by a union bound over \(J\)-subsets.
For the second, the set has size at most \(Dq\).
The probability of 100 or more selected points there is at most \((Dq\theta)^{100}=O(q^{-1900})\), sufficient after summing over \(N\) choices.
Both conditions persist under deletion.

As in [JZ26, Lemmas 4.3–4.4, pp. 23–24](../literature/pdf/JZ26.pdf#page=23), mark both points of every selected pair sharing a coset of \(W_r\) for any \(r\).
For each pure replacement polygon of length four or six, mark the points in every tuple consisting of a selected witness for each of its sides.
Delete all marked points to obtain \(O\).
Here a replacement step lies in direction \(\eta_r\) and a witness for its supporting line \(f\) lies in \((f+W_r)\setminus f\).
Here and in the pure replacement count we only consider polygons with distinct supporting lines and with adjacent labels different, including cyclically.
All witnesses for distinct sides of such a polygon are necessarily distinct.
Indeed the polygon lies in a translate of the sum of its direction lines, and the witness plane of each side meets this translate just in that side.
Two planes with different labels intersect only at a point of the two supporting lines if at all, by the direct sum of the \(W_r\).
For equal labels distinct supporting lines have disjoint planes.

For completeness the number of pair candidates is at most \(NDq\).
Every label in a closed replacement polygon of at most six sides must occur at least twice and at most half the length, by directness and cyclic nonadjacency.
Four sides therefore have two labels twice each and at most \(O(ND^2)\) choices before witnesses, counting a starting point, the labels and one step per label.
Six sides have two labels three times each or three labels twice each, with \(O(N(D^2q^2+D^3))\) choices by leaving the last step of each label determined.
There are at most \(q^2\) choices of witness per side.
Thus the expected number of marked points divided by \(Nq^{-121}\) is
\[
          O\bigl(Dq\theta+D^2q^8\theta^3+
                    (D^2q^{14}+D^3q^{12})\theta^5\bigr)=o(1).
\]
Markov's inequality now yields \(O\) with (1), (3) and the desired exclusions.
Put \(T_r=\bigcup_{o\in O}(o+W_r)\).
By (3) and \(U_j\cap W_r=d_j\) for \(r=\rho(j)\), with zero intersection otherwise,
\[
            |C\cap T_r|\le
           \begin{cases}
                   Jq & (r=\rho(j)),\\
                   J  & (r\ne \rho(j)).
           \end{cases}                                                     \tag{4}
\]

### Random partitions before the changes at holes

For every \(j\) and coset \(C\) of \(U_j\) take an independent variable consisting of a uniform plane \(\Pi_{j,C}\le E_j\) and a uniform direction in that plane.
The affine cosets in \(C\) of \(d_j\oplus\Pi_{j,C}\) will be called slabs as in [JZ26, p. 24](../literature/pdf/JZ26.pdf#page=24).
Initially partition each \(C\) into lines parallel to the sampled direction, disregarding holes.
This gives \(D\) independent partitions of \(\Omega\) after the holes and all direction spaces have been fixed.
The following estimates refer to this initial independent sampling, before any resampling.

Let \(P_j\) be the operator on \(\ell^2(\Omega)\) that averages over the other \(q-1\) points of the line in the \(j\)-th partition.
It is a symmetric contraction, since it is symmetric with nonnegative entries and row sums one.
The direction in each coset is marginally uniform amongst the directions in \(E_j\).
Thus the expected operator averages translations by the nonzero elements of \(E_j\).
For a nontrivial additive character its eigenvalue is \(1\) if the character is trivial on \(E_j\), and \(-1/(q^{b-1}-1)\) otherwise.
The characters give an orthogonal basis by the coordinate Fourier sums for an elementary abelian group.
Writing \(\pi_\Omega\) for the projection onto constants, the expectation of \(D^{-1}\sum_j P_j\) is within \(70/D+1/(q^{b-1}-1)\) of \(\pi_\Omega\) in operator norm.

For \(Y_j=P_j-\mathbb E P_j\), any word in the expansion of \(\mathbb E\operatorname{Tr}(\sum_jY_j)^{100}\) having a label appearing only once contributes zero by conditioning on the other labels.
The remaining words involve at most fifty distinct indices, so there are \(O(D^{50})\) of them.
Each trace is bounded in absolute value by \(N2^{100}\).
The even power trace dominates the operator norm to that power, so
\[
 \mathbb P\!\left(\left\|D^{-1}\sum_j Y_j\right\|>q^{-30}\right)
              \le O(N D^{-50}q^{3000})=o(1).
\]
This gives a two-sided estimate with the identity contribution removed.

For a fixed \(x\in V\), a hole in \(x+d_j\) can occur for at most 100 indices, by (3) since these directions are distinct and \(x\) is not a hole.
For other indices the probability of any hole in the slab through \(x\) is at most
\[
                 J p_*,\qquad p_*=\frac{q^2-1}{q^{b-1}-1}\le2q^{3-b}.
\]
Indeed each difference with a hole in \(C=x+U_j\) has nonzero \(E_j\)-component, and this component belongs to \(\Pi_{j,C}\) with probability \(p_*\).
These tests are independent across indices.
With probability tending to one, every \(x\in V\) has at most 200 further indices of this kind with a hole in its slab, since \(N(DJp_*)^{200}=O(q^{1680-15\cdot200})=o(1)\).

### Excluding short polygons while controlling each point

Use the bad events of [JZ26, Sections 4.4–4.5, pp. 24–28](../literature/pdf/JZ26.pdf#page=24).
One type puts two holes of one \(C\) in the same slab.
Each such event has probability \(p_*\) since the holes are in different cosets of \(W_{\rho(j)}\).
The second type uses a closed path of three to six nonzero steps, with cyclically adjacent labels distinct, and at least one generic step.
A generic step \(G_j\) belongs to \(U_j\) with nonzero \(E_j\)-component.
A replacement step \(R_r\) belongs to \(\eta_r\) with both endpoints in \(T_r\).
For a labeled path the event requires the \(E_j\)-component of every generic step to belong to the plane of the corresponding \(j,C\).

The calculation below checks the changes to the estimates in that source at the larger occupancy (4).
All constants may depend on the fixed dimension.
Write \(\mu\) for the largest sum of probabilities of bad events involving any one variable.
We claim
\[
                            \mu=O(D q^{-122}).                             \tag{5}
\]
The following counts concern a fixed variable \(j,C\).
For polygon events start at its occurrence, with bounded multiplicities for ordering the steps and choosing an orientation.
Every generic label occurs twice or three times since its \(E_j\)-components sum to zero and it cannot occur in consecutive positions.
There are at most twelve of the independent direction spaces involved.
For two occurrences of the same generic label, in one cyclic direction there are one or two intervening steps with other labels.
For three occurrences use one intervening step for any chosen pair.
The sum of these intervening steps is outside \(U_j\).
Indeed a different generic index contributes a nonzero component in its own \(E\)-space, and if all are replacement steps there are one or two different directions independent of \(d_j\).
Thus the cosets of \(U_j\) for the two occurrences differ.
The event has probability \(p_*^{m_G}\) with \(m_G\) the total number of generic steps.

In the table a list gives the multiplicities of the distinct labels of that kind.
The last column is an upper bound up to a constant for the number of events using \(j,C\).

| Generic | Replacement | Count |
| --- | --- | --- |
| two holes | none | \(J^2\) |
| \(2,2\) | none | \(Dq^{3b}\) |
| \(2\) | \(2\) | \(J^2(q^3+D)\) |
| \(2,2\) | \(1\) | \(q^{3b+2}\) |
| \(2,2,2\) | none | \(D^2 q^{4b+1}\) |
| \(3,3\) | none | \(Dq^{5b}\) |
| \(3,2\) | \(1\) | \(q^{4b+2}\) |
| \(2,2\) | \(2\) | \(J^2D^2q^{2b+3}\) |
| \(3\) | \(3\) | \(J^2Dq^{b+4}\) |
| \(2\) | \(2,2\) | \(J^2D^2q^4\) |

For a single generic label its direction \(d_j\) and all the replacement directions are independent, so each replacement label occurs at least twice.
This leaves the alternating rectangle and the two indicated six-step cases.
For two generic labels a single replacement direction requires both indices in its bundle by directness of the planes \(W_r\) and distinctness of the three directions.
Two different replacement directions cannot be canceled by the two generic labels since each would require both indices in its own bundle.
These facts and cyclic nonadjacency exhaust the possibilities with two or three generic labels.

For two generic labels \(j,k\), once the other steps are specified one remaining step of each label is determined, since \(U_j\cap U_k=0\).
Choose the starting point in \(C\), the other label in at most \(D\) ways and all but the last step of each label.
This gives \(D q^{3b}\) and \(D q^{5b}\) with no replacements.
With one replacement there are at most \(q\) choices for the other index and \(q\) for that replacement vector, yielding \(q^{3b+2}\) and \(q^{4b+2}\).
With three generic labels each occurring twice, choose the starting point and one vector for each label.
For the remaining three vectors the linear map summing the three subspaces has kernel dimension at most one, since only the three \(d\)-directions in a common plane can contribute a relation.
This gives \(D^2 q^{4b+1}\).

For the alternating rectangle with one generic label, choose both endpoints of the first step in \(C\cap T_r\) and a replacement vector.
The two opposite steps are then determined, giving the count \(J^2(q^3+D)\) by (4) and summing over \(D/q\) labels.
With multiplicities \(3\) and \(3\) alternating, choose these endpoints, one further generic vector and two replacement vectors.
Using \(|C\cap T_r|\le Jq\) and at most \(D\) labels gives \(J^2Dq^{b+4}\).
With two replacement labels occurring twice each, the first generic step is flanked by replacements, fixing a set \(C\cap T_r\) for each endpoint, possibly with different \(r\).
Choose the two labels, both endpoints and one vector of each replacement label, giving the bound \(J^2D^2q^4\).

For multiplicities \(2,2\) and \(2\), first suppose the fixed generic step is adjacent to a replacement.
There are at most \(D^2/q\) choices of the other generic index and the replacement label.
Choose the endpoint on a replacement in at most \(Jq\) ways, then one vector of each generic label and both replacement vectors.
This gives at most \(JD^2 q^{2b+2}\) choices.
Otherwise the cyclic order is \(j,k,r,j,r,k\), with \(r\) a replacement.
Choose the vector of the first \(k\)-step and the two replacement vectors, with at most \(q^{b+2}\) choices.
The coset \(C'\) of the second \(j\)-step is \(C\) translated by the first \(k\)-step and the first replacement.
Choose its endpoints in \(C'\cap T_r\) in at most \(J^2q^2\) ways.
Closure now determines the remaining two generic steps and the initial point.
Both estimates fit the displayed bound.

Multiplying these counts by \(p_*\) for two holes and \(p_*^{m_G}\) for the polygon rows, and substituting \(J=O(q^{21})\) and \(b=140\), yields the following bounds in table order:
\[
 \begin{gathered}
 q^{-95},\quad Dq^{-128},\quad (q^3+D)q^{-232},\quad q^{-126},\quad
 D^2q^{-261},\\
 Dq^{-122},\quad q^{-123},\quad D^2q^{-223},\quad Dq^{-225},
       \quad D^2q^{-228}.
 \end{gathered}
\]
They imply (5) since \(q^{100}\le D<q^{101}\).

#### A bound on resampling at one point

Resample all variables of any currently occurring bad event using fresh independent values, repeating until there are none.
For any fixed set \(\mathcal T\) of \(D\) variables, let \(k_0=\lceil D^2q^{-121-1/2}\rceil\).
We show that the probability of at least \(k_0\) resampling steps meeting \(\mathcal T\) is at most
\[
                \sum_{s\ge k_0}(24e\mu D/k_0)^s.                           \tag{6}
\]
We give the details because a bound only on the expected total number of changes would not control each point.
This is the witness tree argument of [Moser and Tardos, Section 2, Lemma 2.1, pp. 4–6](../literature/pdf/MT10--arxiv-v3.pdf#page=5), with a forest of roots meeting the specified set.

Fix independent infinite tables of values for every variable, using the first value initially and advancing one place on resampling.
If such a finite prefix occurs, stop at the \(k_0\)-th meeting and scan the log backwards.
When an event overlaps a retained node in at least one variable, attach it as child of a deepest such node.
When there is no overlap but the event meets \(\mathcal T\), make it a new root.
Otherwise omit it.
There are \(s\ge k_0\) retained vertices.
Root scopes are disjoint, and the roots may be ordered by a chosen least variable of \(\mathcal T\) in each scope.
Children may be ordered deterministically by labels, since siblings sharing a variable are impossible under the deepest attachment rule.

Two retained nodes involving the same variable have unequal depths, with strictly greater depth for the earlier event.
Every earlier occurrence of that variable in the prefix is retained since it overlaps the later retained node.
Thus for a given labeled forest the table index used for the test of a variable at a node is one plus the number of strictly deeper nodes using that variable.
All these tests use disjoint table entries.
The probability for the fixed forest is bounded by the product of its event probabilities, regardless of the choice of violated events in the resampling algorithm.

There are at most \(4^s\) ordered forest shapes on \(s\) vertices by writing one opening and one closing parenthesis per vertex in depth first order.
For a fixed shape with \(r\) roots, choosing their distinct representatives in \(\mathcal T\) and summing probabilities gives at most \(\binom Dr\mu^r\) for the roots.
At each nonroot the summed weight of labels touching the parent is at most \(6\mu\) since the parent uses at most six variables.
Summing from the leaves therefore bounds the total weight by \(\binom Dr\mu^r(6\mu)^{s-r}\) for this shape.
For \(s\ge k_0\) and \(\alpha=k_0/D\le1\),
\[
         \sum_{r\le\min(D,s)}\binom Dr 6^{-r}
               \le \alpha^{-s}(1+\alpha/6)^D
               \le (eD/k_0)^s .
\]
This proves (6).

Apply (6) to the \(D\) variables through each fixed \(x\in\Omega\).
By (5) its ratio is \(O(q^{-1/2})\) and \(k_0\ge q^{78+1/2}\).
A union bound over \(N\) points tends to zero.
Thus with probability tending to one each point has fewer than \(6k_0\) indices for which its variable was resampled.
The algorithm must terminate on this event, since infinitely many steps on the finite variable set would meet the set for some point infinitely often.
Choose a realization also satisfying both estimates on the initial independent partitions.

### The final affine point graph

For the resulting planes use the sampled direction in every slab without a hole.
There is at most one hole in each remaining slab.
In such a slab use the partition of [JZ26, Lemma 4.6, p. 28](../literature/pdf/JZ26.pdf#page=28) with its unique line of direction \(d_j\) through the hole, all other lines having nonzero \(\Pi_{j,C}\)-component in their direction.
Indeed writing the slab as \(o+\Pi+\mathbb F_q\delta\), choose a linear operator \(J_0\) on \(\Pi\) without an eigenvector over \(\mathbb F_q\) by using multiplication by an element of \(\mathbb F_{q^2}\setminus\mathbb F_q\).
For each nonzero linear functional \(\gamma\) on \(\Pi\), take the line of points \(o+x+\gamma(J_0x)\delta\) with \(\gamma(x)=1\).
Every point outside the axis determines a unique such \(\gamma\) since \(x,J_0x\) form a basis, proving the partition.

For each hole \(o\) and each bundle \(r\), remove the \(q\) lines through \(o\) in directions \(d_j\) of this bundle.
Add the \(q-1\) parallel lines of direction \(\eta_r\) in \(o+W_r\) other than \(o+\eta_r\).
As in [the trade (7) of JZ26](../literature/pdf/JZ26.pdf#page=22) these two families each cover \((o+W_r)\setminus(o+\eta_r)\) once and no point of \((o+\eta_r)\setminus\{o\}\).
The cosets of \(W_r\) through distinct holes are disjoint for fixed \(r\).
Thus the trades preserve degree \(D\) on \(V\), remove all lines through holes and create no repetitions.
The generic directions have nonzero \(E_j\)-component, whereas replacement lines have directions \(\eta_r\), so distinct labels cannot give the same line.
Within each label the lines are disjoint.
There are no incidence cycles of length four since distinct affine lines meet in at most one point.
Any remaining cycle of length less than fourteen would give a polygon with three to six sides.
With a generic side it is excluded by resampling, and without one it is excluded by the hole choice, since each side has its hole as a witness and only four or six sides are possible.

Let \(P\) be the transition matrix on \(V\) that chooses one of the \(D\) lines through a point uniformly and then one of its other \(q-1\) points uniformly.
Write \(\pi_V\) for the normalized averaging projection.
We obtain
\[
               \|P-\pi_V\|\le\epsilon,\qquad
               \epsilon=D q^{-121-1/4}=o(\omega).                        \tag{7}
\]
Indeed at \(x\in V\) with an unchanged variable and an originally hole-free slab the line in that index is unchanged.
The initial number of indices whose slab through \(x\) contained a hole was at most 300.
At most \(6k_0\) other indices had a variable through \(x\) resampled.
Each removed incident line in a trade can be paired at the point with its unique replacement in that trade.
Thus the absolute row sum of the change from the compression of \(D^{-1}\sum_j P_j\) to \(P\) on \(V\) is at most \(2(300+6k_0)/D\).
Both matrices are symmetric, so the same is an operator norm bound by the row and column sum estimate.
The compression of \(\pi_\Omega\) differs from \(\pi_V\) in norm by \(m/N\).
Adding these bounds and \(70/D+1/(q^{b-1}-1)+q^{-30}\) from the initial partitions proves (7).
In particular \(\epsilon\le q^{-19}\) for the allowed parameter range.

For \(A\subseteq V\), write \(a=|A|/|V|\) and let \(e(A,A)\) count ordered pairs of distinct points of \(A\) on a common line.
Then
\[
             D(q-1)|A|(a-\epsilon)\le e(A,A)
                          \le D(q-1)|A|(a+\epsilon)                       \tag{8}
\]
by evaluating (7) on the indicator.
Moreover \(\|P1_A-a1_V\|_2^2\le\epsilon^2 |A|\) for the counting norm.

### Choosing the injections

Fix for each incidence \(v\in f\) a nonzero vector \(u_{vf}\) on the assigned direction in \(K_v=\mathbb F_\ell^2\), using all directions once at each vertex.
For a generator \(g_f\) of \(L_f\) choose its image \(a_{vf}u_{vf}\) with independent uniform \(a_{vf}\in\mathbb F_\ell^\times\).
For each incident pair \(v,h\), let \(\lambda_{vh}\) be a fixed nonzero linear form with kernel the direction assigned to \(h\) at \(v\).

We can choose the scalars so there is no subset \(S\subseteq V\) with \(s=|S|/|V|\ge\omega/4\) and choices \(h_v\ni v\) for \(v\in S\) having the following compatibility.
Retain at each \(v\in S\) all its incidences other than \((v,h_v)\), and let \(F_S\) be the lines used by these incidences.
Compatibility means that there are nonzero scalars \(y_v,z_f\in\mathbb F_\ell^\times\) for \(v\in S, f\in F_S\) such that
\[
              z_f=a_{vf}\lambda_{v h_v}(u_{vf})\,y_v
                   \quad\text{for every retained incidence}.              \tag{9}
\]
Only the nonzero assignments occur in this test.

Indeed let \(i_f\) count the retained incidences at \(f\) and put \(I=\sum_f i_f=(D-1)|S|\).
Removing one incidence per point costs at most \(2(q-1)|S|\) ordered pairs.
Since \(i_f\le q\), (8) gives
\[
   I-|F_S|
       \ \ge\ q^{-1}\sum_f i_f(i_f-1)
       \ \ge\ \frac{q-1}{q}\bigl(D(s-\epsilon)-2\bigr)|S| .
\]
For \(s\ge\omega/4\) this implies \(I-|F_S|-|S|\ge Ds|S|/8\) for all sufficiently large \(q\).
For a fixed \(S,(h_v)\) the probability of compatibility is at most
\((\ell-1)^{|S|+|F_S|-I}\) by a union bound over the scalar assignments, since the incidence coefficients used in (9) are independent.
There are at most \((D+1)^{|V|}\) choices of the subset and the \(h_v\).
Since \(D\omega^2=D^3q^{-242}\ge q^{58}\), the total probability tends to zero.
Fix a choice with this exclusion.

In a quotient where \(K_v\) has cyclic image of order \(\ell\), it has exactly one kernel direction, the \(h_v\) in (9).
All surviving lines incident there have the same cyclic image subgroup.
On any connected component of the retained incidences among such points the surviving line groups therefore have the same image subgroup.
Writing images as exponents of a generator of that subgroup gives (9), with a separate generator allowed per component.
Thus (9) excludes a large set of points of this kind even in an infinite quotient.

### From many killed lines to explicit words

Let \(Z\subseteq F\) be any set with \(q|Z|/|V|\ge\omega\).
We prove that every element of every \(L_f\) is a product of at most \((10N)^{80}\) elements from the groups \(L_z,\ z\in Z\).
The products are taken in \(G\) itself.
In particular no conjugates are needed.

During the proof enlarge \(Z\) in rounds, writing \(z=q|Z|/|V|\) for its current incidence count per point.
Let \(C\) be the set of points with at least two selected lines and \(S\) those with exactly one, with proportions \(c,s\).
In one round select all lines incident to \(C\).
At such a point every element of any line is a product of elements on two previously selected lines.

Also take the retained incidence graph on \(S\) as in (9), with \(h_v\) the unique selected line at \(v\).
Select all its lines on components where (9) is inconsistent.
To justify the word lengths for this step, fix any line \(f\) in such a component.
Propagate nonzero scalars along a spanning tree from this line by (9).
There is an edge at which the two endpoint values disagree, since otherwise the component would be compatible.
The tree paths to the endpoints and this edge give a closed walk based at \(f\) with nonidentity scalar multiplier.
Each simple tree path uses at most \(|S|\) point vertices and at most \(2|S|+1\) edges.
The walk has at most \(4|S|+4\) edges.

At each passage from a line \(f_1\) through \(v\) to \(f_2\), an arbitrary power of \(g_{f_1}\) equals a power of \(g_{f_2}\) times a power of \(g_{h_v}\) by the two-dimensional local group law.
The exponent at \(f_2\) is obtained from the exponent at \(f_1\) by the ratio of their nonzero coefficients \(a_{vf_i}\lambda_{v h_v}(u_{vf_i})\), first divided by second.
This is the reciprocal of the scalar propagation along (9).
Following the walk and substituting at the first factor each time expresses \(g_f^a\) as \(g_f^{\gamma a}\) followed by at most \(2|S|+2\) powers of previously selected generators, with \(\gamma\ne1\).
Multiplying on the left by \(g_f^{-\gamma a}\) and varying \(a\in\mathbb F_\ell\) gives every power of \(g_f\).
Thus an entire round multiplies the preceding word length bound by at most \(10N\), without assuming that factors from different vertices commute.

Write \(Z',z',C',c'\) for the data after one round.
The compatible components on \(S\) together involve fewer than \(\omega |V|/4\) points, since their assignments could be combined into (9) on their union.
If \(s\ge z/2\), at least \((s-\omega/4)|V|\ge z|V|/4\) points have all \(D\) lines selected after the round.
Hence \(z'\ge Dz/4\).
If \(s<z/2\), the points of \(C\) account for more than \(z|V|/2\) incidences on selected lines.
If a selected line contains \(t\) points of \(C\), its contribution is bounded by \(t\le1+t(t-1)\).
By (8),
\[
             z/2\le z/q +D(q-1)c(c+\epsilon).
\]
When \(c\le q^{-10}\), we have \(z'\ge Dc\ge z/(4q(c+\epsilon))\ge z q^8\) for large \(q\).
Thus until \(c\ge q^{-10}\) the quantity \(z\) grows each round by at least \(q^8\).
Since initially \(z\ge\omega\ge q^{-21}\) and always \(z\le D<q^{101}\), at most sixteen rounds suffice to reach \(c\ge q^{-10}\).

At any point outside \(C'\), at most one incident line can meet \(C\), so \(P1_C\le1/D\) there.
For \(c\ge q^{-10}\), (7) therefore gives
\[
              1-c'\le\frac{\epsilon^2 c}{(c-1/D)^2}
                          \le4\epsilon^2/c<1/2.
\]
Once \(c\ge1/2\), apply the same estimate to the deviation of \(P1_{V\setminus C}\) from its mean \(1-c\).
At points outside \(C'\) this deviation is at least \(c-1/D\ge1/4\).
It follows that
\[
                     1-c'\le16\epsilon^2(1-c)\le q^{-37}(1-c).
\]
After 46 more rounds the complement has cardinality less than one since \(|V|\le q^{1680}\).
One final round selects every line.
Fewer than 80 rounds have been used, proving the word bound.

Finally let \(Z\) be the lines killed by a homomorphism in (2).
If \(q|Z|/|V|\ge\omega\), the preceding argument forces the homomorphism to be trivial, since all the local groups are generated by their lines.
Otherwise, the count in [C644, equation (5)](Yin_C_A0644_v1.md#application-to-incidence-groups-and-their-quotients) with one column per vertex gives
\[
      \sum_v\frac1{|\psi(K_v)|}
          =\frac{|V|+(\ell-1)q|Z|}{\ell^2}
          <\frac{|V|+(\ell-1)\omega |V|}{\ell^2}<m .
\]
The last strict inequality follows from (1), since \(D^2 q^{-121}\ge q^{79}\) and \(\ell=D-1\).
For the actual ranks \(r_v\le1\), any set of weight at least \((m\ell^2-\sum_vr_v)/(\ell-1)\) has \(q|Z|\ge (m\ell^2-|V|)/(\ell-1)>\omega |V|\).
Thus the same word bound applies to the weighted test, proving the stated finite power consequence.

### Connected examples in the smaller hole range

The same existence conclusion for failure on a finite direct power holds with the exact hole count range of [JZ26, Proposition 4.1, p. 21](../literature/pdf/JZ26.pdf#page=21), still without adding any points or changing the affine line size.
The incidence graph can be required to be connected.
The comparison for all nontrivial quotients in this construction uses matrices supported on selected slices.
It does not assert (2) with one column for every point of the ambient space.
Neither construction decides the behavior of an arbitrary graph from the cited proposition.

#### Slices and direction choices

Keep \(p,q,\ell,D,\omega,n=1680\) as above, put \(n_0=1598\), \(N_0=q^{n_0}\), and write
\[
             \Omega=\mathbb F_q^{n_0}\times\mathbb F_q^{82}.
\]
Write \(\Omega_y\) for the slice with last coordinates \(y\in\mathbb F_q^{82}\).
Choose
\[
      u=q^{203}/D^2,\qquad k_0'=\lceil u\rceil
\]
active slices with coordinate index sum of \(y\) at most \(\lfloor q/4\rfloor\) in the enumeration used for the lower set.
This is possible since \(q<u\le q^3\) and there are \(\binom{\lfloor q/4\rfloor+82}{82}\) such choices.
Use \(4N_0 q^{-121}\) holes on each active slice with coordinate index sum of the first \(n_0\) coordinates at most \(\lfloor q/4\rfloor-2\).
Use no holes on the other slices.
The global hole set is in the required lower set and
\[
       m=4 k_0' q^{1477}
          =4\frac{\lceil u\rceil}{u}\frac{N}{D^2}
                   \in[3N/D^2,6N/D^2].                                     \tag{10}
\]

In the first \(n_0\) coordinates take 82 disjoint hyperplanes \(H_a=\{x:x_1=t_a\}\), where the \(t_a\) have distinct indices greater than \(q/2\).
For each \(1\le a\le82\) choose a different index \(j_a\) among the \(D\) partition indices.
All slices will use the same bundles and index designations but can have different direction spaces.
In each slice require \(E_{j_a}\) and \(W_{\rho(j_a)}\) to lie in the direction space \(\{x:x_1=0\}\).
Thus the cosets of \(U_{j_a}\) meeting \(H_a\) are contained in it.
No hole lies on any \(H_a\).

We verify that the smaller dimension allows all the needed choices.
Within a slice call \(G_j\) or \(R_r\) a label as in the bad event counts.
A generic label uses \(E_j,W_{\rho(j)}\), a replacement label uses \(W_r\).
For any six or fewer labels in one slice require all the distinct spaces they use to be in direct sum.
For any four or fewer labels across the entire family of slices require the same in \(\mathbb F_q^{n_0}\), treating the spaces of different slices as distinct.
Repeated uses of a space in one slice count only once.
These are the directness conditions actually needed, since all polygon tests have at most six steps and the tests across slices below have at most four horizontal steps.
The pair and occupancy tests use only the intersections of an index space with its bundle plane and the other planes.

Choose independent uniform subspaces \(E_j,W_r\) of dimensions 139 and 2, respectively, in the indicated hyperplane when constrained and otherwise in the full \(n_0\)-space.
For any fixed list using at most \(L\) basis vectors in total, the probability of a dependence is at most \(2L q^{L-1597}\).
Indeed expose the bases in order, at each step choosing uniformly outside the span of the previous basis vectors of that one space.
The available set has size at least \(q^{1597}/2\) and the span of all previous vectors has size at most \(q^L\).
For the first condition \(L\le846\) and the number of lists is \(O(q^{82}D^6)\).
For the second \(L\le564\) and the number is \(O((q^{82}D)^4)\).
The two union bounds tend to zero by \(82+606+846<1597\) and \(4\cdot183+564<1597\).

For every nontrivial additive character in a slice the probability that it is trivial on a fixed unconstrained \(E_j\) is at most \(q^{-139}\).
Indeed its kernel contains a unique maximal \(\mathbb F_q\)-subspace of codimension one.
To see this, write the character as \(\chi_0\circ L\) for a fixed nontrivial character \(\chi_0\) of the additive group of \(\mathbb F_q\) and an \(\mathbb F_q\)-linear form \(L\).
Such expressions are distinct since any nonzero linear form is onto, and their number equals the number of characters.
Containment therefore requires every basis vector of \(E_j\) to belong to \(\ker L\), with conditional probability at most \(1/q\) per vector.
The union bound \(q^{82}N_0(D q^{-139})^{60}=o(1)\) permits at most 59 such unconstrained spaces per nontrivial character in each slice.
Even including all 82 constrained indices, the numerator 70 in the preceding operator estimate can be replaced by 141.
Thus all these direction requirements can be met simultaneously.

Use the construction through (8) separately in every slice.
For an active slice the smaller lower set still has size at least a fixed positive multiple of \(N_0\).
Use selection probability \(5N_0q^{-121}\) divided by that size.
The variance bound gives at least \((9/2)N_0q^{-121}\) initially with probability tending to one.
The expected deletion count is \(o(N_0q^{-121})\), so we may require at most \((1/2)N_0q^{-121}\) deletions, then delete additional holes before choosing slabs to obtain exactly \(4N_0q^{-121}\).
In a slice without holes the occupancy, marking and hole conditions are automatic and replacement events are absent.
The estimates through (8) remain valid with \(N_0\) in place of \(N\) and the new constant 141.
All probability bounds used there are uniform once the directness and character conditions hold.
After choosing the direction spaces we only need existence separately in each slice, since the choices of holes, slabs and internal partitions in distinct slices no longer constrain each other.

#### Connecting the slices by full lines

Initially the disjoint union of the slice graphs already has the required degree, girth, affine lines, lower set and (10).
The [finite bipartite graph presentation of JZ26, p. 8](../literature/pdf/JZ26.pdf#page=8) and Theorem 3.6 do not impose connectedness.
Before any changes this presentation gives a free product of the slice groups, since there is no relation between slices.
For this disconnected example choose the injections on each active slice by (9), so the argument for the first construction applies to each active slice.
Each active factor embeds by the retraction killing the other factors and gives failure of stable finiteness on a finite power of the free product.
This argument alone would permit nontrivial quotients killing every active factor, for instance the retraction to any inactive slice group, which is nontrivial by the local embedding theorem.

For the connected construction, in each \(H_a\) in every slice remove all lines of partition \(j_a\).
They form a partition there, since \(U_{j_a}\) is parallel to \(H_a\) and the slab and trade rules leave these lines in place in this hole-free hyperplane.
For every \(x\in H_a\) add the full lines
\[
              \{(x,y+\lambda e_a):\lambda\in\mathbb F_q\}
\]
as \(y\) ranges over representatives modulo \(\mathbb F_q e_a\), where \(e_a\) is the corresponding coordinate vector in the last 82 coordinates.
These new lines are called vertical.
The remaining lines are called horizontal.
Each point in these hyperplanes exchanges exactly one horizontal line for one vertical line, since the hyperplanes are disjoint.
All points retain degree \(D\).

Each slice remains connected by the horizontal lines.
Indeed its initial point transition matrix \(P\) satisfied (7), so for any subset of at most half the points the number of ordered pairs from it to its complement was at least \(D(q-1)(1/2-\epsilon)\) times its size by (8).
At most \(q-1\) pairs per point were removed.
This leaves a positive cut, proving the assertion.
The vertical lines then connect all slices, since they permit all single-coordinate changes of \(y\).
Every line has points, so the incidence graph is connected.

A new incidence cycle of length less than fourteen would give a closed polygon of at most six sides with at least one vertical side.
Vertical sides cannot be consecutive since each point is on at most one vertical line.
There must be two or three of them since the total displacement in the last coordinates is zero.
All are in the same coordinate direction since a coordinate occurring only once cannot cancel.
With two vertical steps there are two horizontal paths in distinct slices.
Each has nonzero displacement in the first coordinates, since the two distinct vertical lines project onto the same affine line of last coordinates and must therefore have different first coordinates.
With three vertical steps there are three distinct slices and one nonzero horizontal step in each.
In either case there are at most four horizontal steps.
By the direct sum condition across slices their displacements can sum to zero only if the total in each slice is zero.
This is impossible, proving the girth bound.

#### Quotient test for the connected graph

Choose the injection scalars for the connected graph as in (9).
We impose the same incompatibility conclusion in each slice on every subset \(S\) of at least \(\omega/4\) of its points.
Within one slice a vertical line is treated as incident to just one point, and the test (9) makes no requirement at its other points.
In the ordered pair estimate the exchange of one line per point removes at most \((q-1)|S|\) pairs before any \(h_v\) is omitted.
Thus \(D(s-\epsilon)-2\) is replaced by \(D(s-\epsilon)-3\), giving the same lower bound \(Ds|S|/8\) on the excess number of incidences for large \(q\).
The random scalar argument remains valid.
The incidence scalars in different slices can be chosen separately even for a common vertical line, since the edge injections of a fixed cyclic generator are independent choices.

In a slice \(\Omega_y\) let \(V_y\) be its remaining points.
For any selected line set \(Z\) in the whole graph put
\[
        z_y=|V_y|^{-1}\sum_{v\in V_y}|\{f\in Z:v\in f\}|.
\]
If \(z_y\ge\omega\), all line elements incident to the slice are products of length at most \((10N_0)^{80}\) in elements of the initially selected lines.
To verify this, use the same rounds inside the slice and include the vertical lines as single incidence leaves.
The inconsistent component argument and length bounds apply unchanged.
If \(s<z_y/2\), the estimate now reads
\[
                   z_y/2\le z_y/q+c+D(q-1)c(c+\epsilon)
\]
because the selected horizontal lines number at most \(z_y|V_y|/q\), and vertical incidences on \(C\) number at most \(c|V_y|\).
Here \(C,c,S,s\) refer to this slice.
For \(c\le q^{-10}\) this still gives
\[
       z_y'\ge Dc\ge\frac{z_y}{4(D^{-1}+q(c+\epsilon))}\ge z_y q^8
\]
for large \(q\).
In the large \(c\) argument use the original slice matrix \(P\).
At a point outside \(C'\) one of the original lines may have been removed, so \(P1_C\le 2/D\).
Replacing \(1/D\) by \(2/D\) in both complement estimates does not change \(4\epsilon^2/c\) or \(16\epsilon^2(1-c)\) as upper bounds for large \(q\).
This proves the asserted bound in each slice.

Once all lines in one slice are selected, every neighboring slice differing in coordinate \(a\) has all vertical lines through \(H_a\) selected.
Thus \(z_y\ge q^{1597}/|V_y|\ge1/q>\omega\) there.
All slices are reached by at most 82 coordinate changes.
Concatenating the word expressions gives the common bound
\[
                             M=(10N_0)^{80\cdot83}.                         \tag{11}
\]

For each active slice construct interpolation columns as on [JZ26, pp. 13–14](../literature/pdf/JZ26.pdf#page=13), initially using the lower degree \(\lfloor q/4\rfloor-2\) in the first \(n_0\) coordinates.
To each coordinate polynomial for a hole \(o\) in this slice apply the multiplier
\[
                    \prod_{a=1}^{82}\frac{x_1-t_a}{o_1-t_a}.
\]
The denominators are nonzero, the interpolation values at the holes are unchanged, and the total degree is at most \(\lfloor(q-2)/2\rfloor\) for large \(q\).
Set \(W_v=-x_v x_v^{\mathsf T}\) on this slice using its resulting interpolation column \(x_v\), supported on the matrix block indexed by the holes of this slice.
Take \(W_v=0\) on the inactive slices.
The sums on horizontal lines are zero by the degree bound and the sum over all remaining points is the identity of size \(m\), since the sum over each full slice before deleting holes is zero.
Indeed the sum of any polynomial of degree at most \(q-2\) on a full affine line vanishes by the sums of powers over the field, and one may partition a full slice into parallel lines.
On a vertical line every matrix vanishes by the multiplier.
This is a block construction of the required incidence matrices, with each \(r_v=\operatorname{rank}W_v\le1\).
We do not claim these particular matrices arise from a single family of low degree polynomials on the entire ambient space.

A nontrivial image of the connected group must have \(z_y<\omega\) in each slice for its killed lines.
Otherwise (11) would kill the entire group.
The elementary count by local kernels in each active slice gives
\[
       \sum_{v\in V_y}\frac1{|\psi(K_v)|}
          =\frac{|V_y|+(\ell-1)z_y |V_y|}{\ell^2}
            <4 N_0 q^{-121}.
\]
Summing over the active slices proves \(\sum_v r_v/|\psi(K_v)|<m\) for every nontrivial image.
For a general selected set \(Z\), if all active slices have \(z_y<\omega\), the same numerical bound with the incidence counts of \(Z\) gives
\[
        \sum_v r_v+(\ell-1)\sum_{f\in Z}\sum_{v\in f}r_v
                      <m\ell^2 .
\]
Thus every set above or at the weighted threshold activates at least one slice, so (11) applies.
The finite power conclusion follows again from [the weighted incidence estimate](Yin_C_A0652_v1.md#statement).
This example satisfies the exact numeric range in (10), all the affine and degree conditions and connectedness.
It uses different direction choices and partitions from those in the proof of Proposition 4.1 of JZ26.

For either connected example the word estimates give (1) in C652 and the stated values of its word length parameter.
Thus [C652](Yin_C_A0652_v1.md#which-homomorphisms-preserve-the-failure) gives the assertions about the same matrix pair.
The [integral and completed evaluation comparison](Yin_C_A0644_v1.md#application-to-incidence-groups-and-their-quotients) gives the other two failures since the indicated weighting works in every nontrivial image.
For the first construction connectedness follows from (7), since a proper component would give a nonconstant fixed vector orthogonal to the constants.

### What the estimate says about a constant number of powers

The exponent obtained above depends on \(q\).
Here is a limitation of the numerical tests using only the finite subgroups, the lower bound on the augmentation generators and the diagonal incidence inequalities.
They cannot by themselves give an exponent independent of \(q\), even at a fixed prime.
This does not show that any group ring in a fixed degree is stably finite.

For this calculation take \(k=\overline{\mathbb F}_p\) and use \(P_v=\ell^{-2}\sum_{x\in K_v} x\), \(s_{g_f}=1-\ell^{-1}\sum_{x\in L_f}x\) on the embedded local groups.
Fix \(a_0\ge1\).
For \(a\le a_0\) and a finite subgroup \(C\le G^a\), give an idempotent over \(kC\) the following numerical value.
Keep each coordinate independently with probability \(3/4\), let \(\pi_S\) denote projection to the coordinates kept, and average the normalized regular dimensions of the image idempotent over \(k[\pi_S(C)]\).
Take the trivial group for \(S=\varnothing\).
These numbers are nonnegative, additive and normalized.
They are compatible with finite subgroup inclusions by the coset decomposition of each finite image, and with conjugations and permutations.
For products on disjoint coordinates they multiply by independence and the dimension formula for tensor products.
Conditioning on a finite subgroup idempotent of positive value on disjoint coordinates therefore leaves them unchanged.
The value on \(\bigoplus_f s_{g_f}\), interpreted by summing the individual cyclic evaluations, is \((3/4)(1-1/\ell)|F|\ge1\).
Thus the same lower bound holds for the sum over external products in every degree considered.

For either connected construction let \(T=\sum_v r_v\) for the actual interpolation matrices.
Then \(m/T\le18q^{-121}\) for large \(q\).
Indeed, in the first construction or on any active slice in the second, take one coordinate polynomial for a hole \(o\).
Its value at \(o\) is one and its degree is at most \((q-2)/2\).
Every affine line through \(o\) contains at least \(q/2\) other points with nonzero value by the one-variable root bound.
Those lines partition the other points after removing \(o\).
Thus at least half the ambient points in that space have nonzero value.
After deleting the holes at least one third of the original points have interpolation column nonzero and hence contribute rank one.
Comparing with (1) or summing the slice estimates proves the bound.

For any homomorphism \(G\to G^a\) the image of each \(P_v\) has numerical value at least \(4^{-a}\), since the event of keeping no coordinates sends it to one.
Consequently
\[
             \sum_v r_v\,\operatorname{value}(P_v\text{ in the image})
                  \ \ge\ 4^{-a_0}T\ \ge\ m
\]
for all sufficiently large \(q\) depending on \(a_0\).
This passes all these incidence inequalities, including averages over the diagonal maps with independent bits.
The numbers have only been defined on finite subgroup tests and their indicated sums.
We have no extension to a state on the entire projective class group respecting all its split inclusions.
An absolute exponent would require additional information beyond the listed tests or an argument of a different kind.

### Sources and limits

The passage from the existence theorem of JZ26 to (2) requires the choices of holes, direction spaces, planes and injections above.
On 15 December 2026 UTC the local [JZ26 inspection](../audits/literature/JZ26/Yin_U001.md#jz26-u001) supplied the group presentation, the local embedding and the external prime range at the depth recorded there.
The delegate also checked pp. 7–10, 13–14 and 20–29 of the local preprint for the presentation and absence of a connectivity hypothesis, the interpolation theorem, trades, counts, partitions and the extent to which the counts depend on hole occupancy.
The modified probabilities, two-sided operator norm estimate, simultaneous resampling bound, quotient argument and construction joining the slices are derived here.
A search on witness trees and resampling after local comparison with the [local lemma argument in Ope26a](../audits/literature/Ope26a/Yin_U001.md#girth-twelve-line-geometry-and-linnik-input) led to MT10, arXiv v3, Section 2.
The deepest attachment and independent table argument there is the source of the proof of (6), which includes the additional forest and counting steps here.
Neither a full review of JZ26 or MT10 nor any priority claim is intended.

## Current assessment

[Selected decision](#decision-reviewed-affine-images)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T16:40 |
| status | open |
| reason | Both the construction with a larger set of holes and the connected construction in the prescribed numerical range require verification of the sampling bounds, the preservation of girth and the propagation of the line equations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both connected constructions, the two distinct deficit inequalities, the word bounds, image consequences, and the limitation of the numerical tests. |
| argument | [Argument](#argument) | Direction spaces, marking, resampling, point transition operator, edge injections, word propagation, connecting the slices, weighted interpolation and bounded powers. |
| dependency | [JZ26, Proposition 3.1](../audits/literature/JZ26/Yin_U001.md#the-group-before-the-stable-letters) | Presentation, local embedding and word-hyperbolicity at girth at least fourteen. |
| dependency | [JZ26, Theorem 3.6 and Lemma 4.8](../audits/literature/JZ26/Yin_U001.md#the-matrix-identity-and-actual-parameters) | The interpolation argument on the lower set, including Lemmas 3.4 and 3.5, and the stated prime range. |
| dependency | [C644](Yin_C_A0644_v1.md#statement) | Counts and violations of the determinant bound and evaluation faithfulness for every nontrivial image. |
| dependency | [C652](Yin_C_A0652_v1.md#statement) | Explicit finite power using the indicated word bounds and the same defect ideal. |
| support | [JZ26, Section 4](../literature/pdf/JZ26.pdf#page=21) | Proposition 4.1 parameter range, direction spaces, exclusion of short polygons, slab partitions and replacement lines through p. 29. |
| support | [Moser and Tardos, Lemma 2.1](../literature/pdf/MT10--arxiv-v3.pdf#page=5) | Deepest overlapping attachment and independent resampling table entries as sources of the proof for several roots. |

### Decision reviewed-affine-images

| Field | Value |
| --- | --- |
| date | 2026-12-15T16:48 |
| status | proved |
| reason | The review checks both connected constructions, the slice weighting in the smaller range, the propagation bounds and the finite-power consequences. The initial reference to items 3.4 and 3.5 now uses their actual heading Lemma. No claim concerns hyperlinearity or failure of stable finiteness in degree one. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both connected constructions, the two distinct deficit inequalities, the word bounds, image consequences, and the limitation of the numerical tests. |
| argument | [Argument](#argument) | Direction spaces, marking, resampling, point transition operator, edge injections, word propagation, connecting the slices, weighted interpolation and bounded powers. |
| dependency | [JZ26, Proposition 3.1](../audits/literature/JZ26/Yin_U001.md#the-group-before-the-stable-letters) | Presentation, local embedding and word-hyperbolicity at girth at least fourteen. |
| dependency | [JZ26, Theorem 3.6 and Lemma 4.8](../audits/literature/JZ26/Yin_U001.md#the-matrix-identity-and-actual-parameters) | The interpolation argument on the lower set, including Lemmas 3.4 and 3.5, and the stated prime range. |
| dependency | [C644](Yin_C_A0644_v1.md#statement) | Counts and violations of the determinant bound and evaluation faithfulness for every nontrivial image. |
| dependency | [C652](Yin_C_A0652_v1.md#statement) | Explicit finite power using the indicated word bounds and the same defect ideal. |
| support | [JZ26, Section 4](../literature/pdf/JZ26.pdf#page=21) | Proposition 4.1 parameter range, direction spaces, exclusion of short polygons, slab partitions and replacement lines through p. 29. |
| support | [Moser and Tardos, Lemma 2.1](../literature/pdf/MT10--arxiv-v3.pdf#page=5) | Deepest overlapping attachment and independent resampling table entries as sources of the proof for several roots. |
| review | [R604](../audits/reviews/Yin_R_A0604_v1.md#finding) | Independent assessment of the whole statement, construction and bounded-power numerical test including attribution and upstream review applicability. |
