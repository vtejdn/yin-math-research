---
author: Yin
---

# Counting lifts of nonzero maximal minors can lose arbitrarily much on every finite selection

A strategic investigation for Yin on 1 January 2027 UTC proposed a lower bound for volume by counting bases above a common input basis under a signed inverse.
I tested it on the words of [C2870 v2](Yin_C_A2870_v2.md#collecting-coefficients-and-splitting-the-spectral-law) on [S49](../strategies/Yin_S_A0049.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
Even a very small orthogonal perturbation can force the estimate to lose an arbitrary amount per column for every finite choice of translates and every signed inverse.
The actual operator has a fixed spectral gap.

## Statement

### A sufficient test by counting bases

Let \(T\) be an injective integral square group matrix with the signed left inverses from [C2865](Yin_C_A2865_v1.md#statement).
Precisely, on every finite set of individual input sites the ordinary matrix of convolution with all rows meeting those sites has a left inverse with at most one nonzero entry per column, equal to a sign.
Let \(Q\) be a dyadic orthogonal word on \(d\) direct copies with the same extension options as C2870 v2.
Select any nonempty finite set \(E\) of sites, each an input type and a group label.
Take the ordinary coefficient arrays \(D=Q_E,\ S=T^{\oplus d}D\), with columns indexed by \(E\).
Thus the columns of \(D\) are the images of the individual basis vectors at \(E\).
Write \(m=|E|\).
Use the finite row set \(U\) of \(D\) after deleting unused rows.
Restrict the convolution to \(U\) and its incident outputs, retain all those output rows in \(S\), and take **any** such signed left inverse \(L\) on this restriction.
Thus \(LS=D\) and \(D^*D=I_m\).

For each \(m\)-element \(I\subset U\) with \(\pi_D(I)=|\det D_{I,:}|^2>0\), let
\[
 c_I=\#\{J: |J|=m,\ \det S_{J,:}\ne0,\ \det L_{I,J}\ne0\}.
\]
Every counted \(J\) chooses one output assigned to each \(i\in I\) by a nonzero entry of \(L\).
Put \(n_i=\#\{j:L_{ij}\ne0\}\) for \(i\in U\).
Then \(c_I\ge1,\ n_i\ge1\), and summing on positive \(\pi_D\) gives
\[
 \det(S^*S)
 \ \ge\ M(D,S,L):=\sum_I\frac{\pi_D(I)}{c_I}
 \ \ge\ \det\!\left(D^*\operatorname{diag}(1/n_i)D\right)
 \ \ge\ \exp\left(-\sum_{i\in U}(DD^*)_{ii}\log n_i\right).           \tag{1}
\]
The middle quantity \(M\) is the probability that two independent uniform choices from the fiber above one basis sampled from \(\pi_D\) coincide.
In particular, to prove \(\mathcal P(T)\ge-kB\) for the summed regular trace of the logarithm on the positive singular values in size \(k\), it suffices to obtain \(M\ge e^{-2mB}\) for one such inverse and one balanced set per word, uniformly in \(d,Q\).
Here balanced means the same positive number of sites per input type.

### Failure on one positive invertible input

Let \(G\) be free of rank sixteen with symmetric generating set \(\mathcal S\) of size 32 from a free basis.
Fix \(k=66\) and the matrix
\[
                      T=\left(29-\sum_{s\in\mathcal S}s\right)I_k .
\]
This \(T\) has the signed inverse property and
\(T\ge(29-2\sqrt{31})I\).
There is a \(c>0\) such that for every sufficiently large even \(R\) one can choose a word \(Q\) on the original \(k\) coordinates with group support in the radius \(R\) ball and arbitrarily small \(\|Q-I\|>0\) for which
\[
         M(D,S,L)\le e^{-c Rm}
        \quad\text{for every nonempty finite \(E\) and every \(L\) above}. \tag{2}
\]
In contrast \(\det(S^*S)\ge(29-2\sqrt{31})^{2m}\).
The failure concerns counting all nonzero lifts, with no cutoff on their weight.

## Argument

### The inequalities and the lower-bound test

The law \(\pi_D\) has total mass one by Cauchy–Binet.
Every row of \(L\) is nonzero by the left inverse property.
Apply Cauchy–Binet to \(LS=D\) at each \(I\).
Every nonzero determinant of \(L_{I,J}\) is a sign, and one \(J\) can be counted for at most one \(I\) since every column of \(L\) selects at most one row.
Hence \(c_I\ge1\) on the specified support, and Cauchy–Schwarz gives
\(\pi_D(I)/c_I\le\sum_{J\ {\rm counted\ at}\ I}|\det S_{J,:}|^2\).
Summation proves the first inequality.
For the second use \(c_I\le\prod_{i\in I}n_i\) and expand the determinant with the diagonal weights by Cauchy–Binet.
The inclusion probability of \(i\) is \((DD^*)_{ii}\), by differentiating \(\det(D^*\operatorname{diag}(t_i)D)\) at all \(t_i=1\).
Jensen applied to the exponential gives the final inequality.

For a balanced choice, Hadamard gives
\[
 \frac{\log\det(S^*S)}{2m}
        \le \frac{1}{kd}\sum_{a=1}^{kd}\log\|T^{\oplus d} Qe_a\|_2 ,
\]
where \(e_a\) is the corresponding type at the identity.
Indeed each translate has the same length.
The infimum of the right side is \(\mathcal P(T)/k\) by C2870 v2 (4).
This proves the sufficient test.

### A tree operator

Use the tree with edges between \(g\) and \(sg\), and distance from \(g\) to \(h\) given by the length of \(hg^{-1}\).
Orienting toward one end decomposes adjacency into a parent term of norm \(\sqrt{31}\) and its adjoint, giving the stated spectral gap.
For the signed inverse orient instead away from a root.
Solve \(Tf=y\) on arbitrary configurations with \(f=0\) at the root and distribute
\[
       \sum_{\text{children }w\text{ of }v} f(w)
                        =29 f(v)-f(\text{parent of }v)-y(v)
\]
among separate child slots, omitting the parent at the root.
There are at most \(31\) terms counting multiplicities, each a signed copy or zero by induction.
The choices can be made without using the values of \(y\).
Restrict to finite output sets by taking the other values zero and retaining the incident inputs.
Transposition then gives the finite signed left inverses since \(T\) is real symmetric on the sites.
The argument applies separately in each type.

### A word close to the identity with prescribed nonvanishing

Fix \(R=2t\ge6\).
For a group-ring matrix \(Q\), denote its coefficient at \(w\) by \(Q(w)\).
There is a constant \(a_R>0\) such that at every sufficiently small \(\delta>0\) we can choose the word with
\[
  \|Q-I\|<\delta,\qquad
  |Q(w)_{ii}|\ge a_R\delta\quad (1\le |w|\le R,\ 1\le i\le k),\qquad
  Q(w)=0\quad(|w|>R).                                                 \tag{3}
\]
To see this use a diagonal translation \(P\) with two slots each for the 32 letters and the identity.
First allow ordinary special orthogonal matrices \(C_l\) and a real skew matrix \(K\) of norm less than \(1/2\).
Set
\[
              W=P C_t\cdots P C_1,\qquad
              Q_0=W^*\exp(\delta K)W .
\]
Then \(\|Q_0-I\|\le\delta\|K\|\) by integrating the derivative.

For each required \(w,i\) the coefficient at \(w\) in the \(ii\) entry of \(W^*KW\) is a real analytic function of the parameters, not identically zero.
Indeed split \(w=v^{-1}u\) with both lengths at most \(t\), and pad the two paths by idle moves.
At each step assign the two paths to different slots for their prescribed moves, using the two copies if the moves agree.
Signed permutations of determinant one in \(C_2,\ldots,C_t\) can send the two preceding slots to the required ones with positive sign, since one can choose the determinant on the unused slots.
In \(C_1\) send \(e_i\) to the normalized sum of the two first slots and complete to an oriented orthonormal basis.
Choose \(K\) supported on the final pair, with a nonzero skew entry of absolute value below \(1/2\).
The diagonal term is a nonzero scalar times \(v^{-1}u-u^{-1}v\).
The two labels are distinct by torsion-freeness.

A common parameter choice exists.
For example connect any choice of coins to a witnessing one by paths obtained from finite products of plane rotations with angles varying linearly, and interpolate the skew matrix linearly.
Plane rotations suffice by eliminating entries of the columns successively in ordinary Euclidean space.
The resulting analytic function of the path parameter cannot vanish on an interval and be nonzero at its endpoint.
Each nonvanishing condition is therefore open and dense, and there are only finitely many.
Fix such parameters.
The linear term in \(\delta\) now gives the lower estimates in (3) with slack for all sufficiently small \(\delta\).
By the [ordinary rotation construction in C2870 v2](Yin_C_A2870_v2.md#realizing-plane-rotations-with-the-fixed-four-coordinate-operation) approximate each ordinary factor, including the exponential, by the allowed ordinary dyadic words.
Use the same shifts, taking the exact adjoint for the left copy of the walk.
The support stays within radius \(R\).
The operator norm errors can be made arbitrarily small at this fixed \(\delta\), and bound the errors in each coefficient, proving (3).

### Many choices forced by every signed inverse

Fix any \(E,L\).
Write \(F\) for the group labels of \(E\) and \(\mathcal T\) for their finite tree hull.
For a selected column \(i=(a,g)\), every site of type \(a\) at distance at most \(R\) from \(g\) belongs to \(U\), by (3) and \(\delta<1\).
In particular \(E\subset U\).
Read the row \(L_{i,:}\) at output sites of type \(a\) as a function \(f\) with values \(0,1,-1\), putting zero elsewhere on that tree.
Since \(L\) is a left inverse, and \(T\) is symmetric without mixing of types,
\[
              29 f(v)-\sum_{w\sim v} f(w)=\mathbf1_{\{v=g\}}
                                      \quad(\operatorname{dist}(v,g)\le R).
\]
There is a nonzero neighbor of \(g\) since \(29 f(g)-1\ne0\).
At each nonzero vertex at distances one through \(R\), at least 28 neighbors further out have nonzero values.
In particular there are at least 28 nonzero positions at distance two.

There are at most \(m/26\) vertices of \(\mathcal T\) of degree at least 28 in that hull.
For a nontrivial tree this follows by summing degrees minus two, since every leaf belongs to \(F\).
For a single vertex it holds directly.
Across all the selected \(i\), a fixed tree position can be used as a nonzero position at most \(k\) times, once for each output type, by the signed column condition on \(L\).
Thus all but at most \(km/(28\cdot26)\) of the selected sites have a nonzero position \(v\) at distance two which is either outside the hull or has hull degree below 28.

For such an \(i\), fix \(v\) and take a nonzero child away from the hull.
If \(v\) is outside the hull all children are away from it because \(g\) belongs to the hull.
If \(v\) is inside, fewer than 28 of the edges there belong to the hull.
Continue branching away from \(g\).
This gives at least
\[
                              b=28^{R-2}
\]
output rows \(j\) assigned to \(i\) at distance \(R+1\) from \(g\).
All paths from these rows to labels of \(F\) pass through \(v\).
Choose a subset \(G_0\) of the indicated good sites with centers at pairwise distances greater than four and \(|G_0|\ge\eta m\), for the absolute constant \(\eta=1/(2k|B_4|)\) using the cardinality of a radius four ball.
Indeed more than half the sites are good and each greedy choice removes at most \(k|B_4|\) sites.

For each \(i\in G_0\) retain \(b\) of its rows \(j\).
In \(S_{j,i}\) only the unique inward neighbor contributes by the propagation bound.
Its magnitude is at least \(a_R\delta\) by (3).
A different selected center \(g'\) contributing to the same output must lie within distance two of \(v\) since \(j\) has distance \(R-1\) from \(v\) and \(S\) has propagation at most \(R+1\).
In particular \(\operatorname{dist}(g,g')\le4\) and the distance from \(j\) to \(g'\) is at least \(R-1>1\).
Hence all entries in the row come from \(T(Q-I)\) and have magnitude at most \(61\delta\).
The row \(S_{j,:}/S_{j,i}\) equals one in position \(i\), zero at all other \(G_0\) columns, and is bounded entrywise by \(61/a_R\).

### A probability estimate using the minors as polynomials

Independently choose one of the \(b\) rows uniformly at every \(i\in G_0\).
Form an array \(V\) of the shape of \(D\) with row at \(i\in G_0\) equal to the chosen normalized row, and zero elsewhere.
Its column norms are at most \(C_R=61\sqrt{k|B_4|}/a_R\), by the support and entry bounds.
In every column indexed by \(G_0\), \(V\) is exactly the corresponding coordinate vector.
Thus those columns of \(D-V\) have norms at most \(\delta\), uniformly over all choices.

Set \(h=\lceil |G_0|/2\rceil\).
For a row set \(I\) of size \(m\) introduce
\[
                        P_I(z)=\det(D-V+zV)_{I,:}.
\]
For each fixed outcome of the choices we have
\[
           \sum_{I:\,\deg P_I<h}\pi_D(I)
                    \le (2+2C_R)^{2m}\delta^{\eta m}.                 \tag{4}
\]
Indeed on those indices \(P_I(1)\) is the sum of the coefficients below degree \(h\).
For the vector of all minors, expand in the columns.
Each term of low degree takes fewer than \(h\) columns from \(V\), so at least \(|G_0|-h+1\ge\eta m/2\) columns are small columns of \(D-V\).
By Cauchy–Binet the Euclidean norm of that vector of minors is the volume of the chosen array, at most \((1+C_R)^m\delta^{\eta m/2}\) by Hadamard.
There are at most \(2^m\) choices.
Sum the norms and square, giving (4).

If \(\deg P_I\ge h\), expand instead in rows about \(z=1\) using \(D+(z-1)V\).
At least one determinant replacing at least \(h\) rows of \(D_{I,:}\) by the chosen normalized rows is nonzero.
Expand the remaining original rows by \(LS=D\).
There is a nonzero output determinant in this expansion, using one output assigned to each \(i\in I\), including at least \(h\) of the random choices at their own indices.
The disjointness of the fibers makes the corresponding submatrix of \(L\) a signed permutation.
So this is a basis counted by \(c_I\).

For each fixed counted basis the probability of agreement at \(h\) or more indices is at most \(2^m b^{-h}\), by the union bound over subsets and independence.
Thus for each \(I\) of positive input weight
\[
    1\le \Pr(\deg P_I<h)+c_I\, 2^m b^{-h}.
\]
Divide by \(c_I\ge1\) and average under \(\pi_D\).
By (4),
\[
                  M(D,S,L)\le(2+2C_R)^{2m}\delta^{\eta m}
                                    +2^m b^{-h}.
\]
Since \(h\ge\eta m/2\) and \(b=28^{R-2}\), the second term is at most \(e^{-2c Rm}\) for some absolute \(c>0\) and large \(R\).
Choose \(\delta\) so small in terms of \(R\) that the first has the same bound.
Increasing the threshold on \(R\) absorbs the factor two.
This proves (2) with the word chosen before any selection or inverse.
The spectral lower bound on \(\det(S^*S)\) follows immediately from \(D^*D=I\).

The example leaves open tests retaining the sizes and signs of the individual minors in each fiber.
Counting every nonzero lift equally also bounds the two simpler expressions in (1) from above, so none of these three lower estimates suffices uniformly in the words even at this one input.

## Current assessment

[Selected decision](#decision-reviewed-lift-counts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T05:07 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The collision probability bound for determinant volume and its failure uniformly on all selections at a fixed positive invertible input. |
| argument | [Argument](#argument) | A tree recurrence for every signed inverse, a finite product of translations and dyadic reflections, and determinant polynomials for the simultaneous probability bound. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | The word class, approximation by ordinary rotations, and the per-column cost in (4). |
| support | [C2865](Yin_C_A2865_v1.md#decision-reviewed-signed-lifts) | Signed sections and tree recursion, specialized here to regular adjacency. |
| support | [C2874](Yin_C_A2874_v1.md#decision-reviewed-copied-index) | Balanced selections and the comparison using the actual sizes of exterior coordinates. |

### Decision reviewed-lift-counts

| Field | Value |
| --- | --- |
| date | 2027-01-01T05:12 |
| status | proved |
| reason | A fixed spectral gap is compatible with exponentially small collision lower estimates at every finite selection and every signed inverse for a common word. This excludes the unweighted count as a sufficient method on those tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The collision probability bound for determinant volume and its failure uniformly on all selections at a fixed positive invertible input. |
| argument | [Argument](#argument) | A tree recurrence for every signed inverse, a finite product of translations and dyadic reflections, and determinant polynomials for the simultaneous probability bound. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | The word class, approximation by ordinary rotations, and the per-column cost in (4). |
| support | [C2865](Yin_C_A2865_v1.md#decision-reviewed-signed-lifts) | Signed sections and tree recursion, specialized here to regular adjacency. |
| support | [C2874](Yin_C_A2874_v1.md#decision-reviewed-copied-index) | Balanced selections and the comparison using the actual sizes of exterior coordinates. |
| review | [R2864](../audits/reviews/Yin_R_A2864_v1.md#finding) | The full volume comparison, near-identity words, simultaneous inverse count and low-degree estimates. |
