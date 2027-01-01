---
author: Yin
---

# Sampling lifts by the magnitudes of their minors can still lose arbitrarily much

For Yin on 1 January 2027 UTC on [S49](../strategies/Yin_S_A0049.md#route) I tested how much the counting bound of [C2875](Yin_C_A2875_v1.md#statement) improves if tiny minors receive small weights.
For a single positive invertible input the improvement still leaves an unbounded loss per column.
This time the proof needs quantitative control of the sizes throughout the outer layers of a ball.

## Statement

Take the arrays \(D=Q_E,\ S=T D\) in [C2875](Yin_C_A2875_v1.md#a-sufficient-test-by-counting-bases) with \(m=|E|\ge1\) and a signed left inverse \(L\) on the support of \(D\) with all incident outputs.
Thus \(D^*D=I_m,\ LS=D\), and each column of \(L\) has at most one nonzero entry, equal to a sign.
Use maximal minors \(d_I=\det D_{I,:}\) and \(s_J=\det S_{J,:}\).
A lift \(J\mapsto I\) has \(s_J\ne0\) and \(\det L_{I,J}\ne0\).
Write
\[
  \pi(I)=|d_I|^2,\qquad
  a_I=\sum_{J\mapsto I}|s_J|,\qquad
  \rho_I(J)=|s_J|/a_I,\qquad
  q_I=\sum_{J\mapsto I}\rho_I(J)^2
\]
where the conditional probabilities are used only for \(\pi(I)>0\).
Then \(\pi\) is a probability law.
For the number \(c_I\) of lifts one has
\[
   \sum_I\frac{\pi(I)}{c_I}\ \le\
   M_*:=\sum_I\pi(I)q_I\ \le\ \det(S^*S) .                            \tag{1}
\]
Here and below terms at zero input weight may be omitted.
The middle term averages the probability of agreement of two independent lifts sampled with weights proportional to the absolute minors.

Take the free group on sixteen generators with symmetric alphabet \(\mathcal S\) of size 32 and fix
\[
             k=128,\qquad T=\left(29-\sum_{s\in\mathcal S}s\right)I_k .
\]
This operator has the required signed inverses and \(T\ge(29-2\sqrt{31})I\).
There is a constant \(c>0\) such that for every sufficiently large even \(R\) there is a dyadic orthogonal word \(Q\) of [C2870 v2](Yin_C_A2870_v2.md#statement) on the original \(k\) coordinates with support of radius at most \(R\) and \(\|Q-I\|\le 2 e^{-R/2}\) satisfying
\[
              M_*\le e^{-cRm}
       \qquad\text{for every nonempty finite \(E\) and every \(L\)} .     \tag{2}
\]
The word is chosen before the selection of translated columns or of the inverse.
In particular, for any lists of at most \(e^{cRm/2}\) lifts per \(I\), even choosing the largest ones, their mean \(\rho_I\)-mass under \(\pi\) is at most \(e^{-cRm/4}\).
Also for some \(c'>0\) one has
\[
          \sum_I\pi(I)\frac{|d_I|}{a_I}\le e^{-c'Rm}.                    \tag{3}
\]
Thus the two signs after multiplication by the lift signs have nearly equal total weight on average.
The estimates concern individual fibers and leave open the comparison of the two full exterior norms in [C2874](Yin_C_A2874_v1.md#finite-selections) across all injective signed tests.

## Argument

### Agreement and cancellation

Cauchy–Binet gives \(\sum_I\pi(I)=1\) and the signed sum
\[
                    d_I=\sum_{J\mapsto I}\det L_{I,J}\ s_J .
\]
A lift uses one output assigned to each input in \(I\), so the coefficient here is a sign and \(J\) can be used for at most one \(I\).
Thus \(a_I\ge |d_I|\), and
\[
        1/c_I\le q_I\le1,\qquad
        \sum_I a_I^2 q_I\le\sum_J |s_J|^2=\det(S^*S).
\]
This proves (1).
The tree proof of [C2875](Yin_C_A2875_v1.md#a-tree-operator) applies separately in every type, giving the signed inverses and the lower bound on \(T\).
In particular \(\det(S^*S)\ge(29-2\sqrt{31})^{2m}\).

### A word with controlled outer coefficients

Set
\[
         t=R/2,\qquad \delta=e^{-R/2},\qquad
         \gamma=\frac{\sin\delta}{128}\,31^{-(R-1)/2}.
\]
We construct \(Q\) satisfying the support and norm bounds and the following additional conditions.
Here \(Q(g)\) is its coefficient at \(g\) and \(|g|\) the reduced length.
\[
 \begin{split}
 &Q(g)_{ii}\ne0 && (|g|\le R,\ 1\le i\le k),\\
 &|Q(g)_{ij}|\ge\gamma/2 && (|g|=R,\ 1\le i,j\le k),\\
 &|Q(g)_{ij}|\le 2\gamma && (R-2\le |g|\le R,\ 1\le i,j\le k).         \tag{4}
 \end{split}
\]

First allow ordinary real orthogonal matrices between translations.
Use four blocks of 32 slots each.
The diagonal matrix \(P\) shifts by the individual letters in each of the first two blocks and by the identity in the last two.
There is an ordinary skew orthogonal matrix \(B\) of size 32 with all off-diagonal entries of absolute value \(1/\sqrt{31}\).
Indeed start from the zero matrix of size one.
From a skew matrix \(A\) of size \(l\) with off-diagonal signs and \(A^2=-(l-1)I\), form
\[
              \begin{pmatrix} A&I+A\\ -I+A&-A\end{pmatrix}.
\]
It is skew, has off-diagonal signs and squares to \(-(2l-1)I\).
Iterate and divide at size 32 by \(\sqrt{31}\).

Let \(K\) be skew orthogonal, acting by \(B\) on the first block, by
\(\left(\begin{smallmatrix}0&I\\-I&0\end{smallmatrix}\right)\) on the second and third together and by \(B\) on the fourth.
Take an ordinary orthogonal \(H\) of size 128 with all entries of magnitude \(1/\sqrt{128}\), from the seventh tensor power of \(\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)/\sqrt2\).
Use \(C\) equal to the identity outside the first block, with entries \(C_{s,h}=B_{s,h^{-1}}\) in that block.
Put
\[
       W=(PC)^{t-1}PH,\qquad
       Q_0=W^*\exp(\delta K)W=\cos\delta\, I+\sin\delta\, W^* K W .
\]
Then \(\|Q_0-I\|\le\delta\).

In the first block the letter sequences in a coefficient of \(W^*KW\) yield labels
\[
                     s_1^{-1}\cdots s_t^{-1}h_t\cdots h_1 .
\]
For a nonzero term there is no immediate reversal within either half by the choice of \(C\).
At the middle \(s_t\ne h_t\) by the zero diagonal of \(B\).
Thus each nonzero term has length \(R\), and each reduced word of that length has exactly one such pair of sequences.
The two outer entries of \(H\) contribute a factor of magnitude \(1/128\), and the \(R-1\) inner entries have magnitude \(1/\sqrt{31}\) each.
The other blocks contribute only to lengths at most \(t\), because \(K\) pairs every path in the second block with an idle path.
For \(t>2\) this gives absolute coefficient \(\gamma\) on the entire sphere of radius \(R\) for each pair of types and zero at radii \(R-1,R-2\).

Now allow independent perturbations of the \(t\) ordinary factors in \(W\) and of the skew matrix in the exponential, retaining the form \(W^*\exp(\delta K)W\).
We no longer require \(K\) to be orthogonal.
The diagonal nonvanishing conditions in (4) are dense in these parameters with the original component of each orthogonal factor.
Indeed for each nontrivial word of length at most \(R\) use the [two-path construction of C2875](Yin_C_A2875_v1.md#a-word-close-to-the-identity-with-prescribed-nonvanishing).
There are at least two slots for each prescribed shift, including idle moves.
Send the input type to the normalized sum of two distinct initial slots, and follow the two paths with permutations until they give labels \(v,u\) with \(v^{-1}u\) the prescribed word.
The unused directions permit either determinant at each step.
A skew entry joining the final two slots gives a nonzero first derivative in that entry at zero, since the word differs from its inverse.
Thus the real analytic coefficient does not vanish identically on this connected parameter space, and the identity coefficient can already be made one.
All finitely many conditions hold together after an arbitrarily small perturbation.
Finally use the [ordinary rotation approximation of C2870 v2](Yin_C_A2870_v2.md#realizing-plane-rotations-with-the-fixed-four-coordinate-operation) and signs to approximate every ordinary orthogonal factor, including the exponential, by allowed words.
Use the exact adjoint for the left copy of the walk.
The propagation radius stays at most \(R\).
The perturbation and approximation can keep the norm distance from \(Q_0\) below \(\gamma/2\) and retain nonvanishing, since each coefficient error is bounded by the norm error.
This proves (4).

### Rows available to every signed inverse

Fix any \(E,L\).
Use the tree with \(g\) adjacent to \(sg\) for \(s\in\mathcal S\), and take the hull of the labels in \(E\).
Since (4) includes full diagonal support on every radius through \(R\), the [branching argument of C2875](Yin_C_A2875_v1.md#many-choices-forced-by-every-signed-inverse) applies with the new \(k\).
Here are the counts and the resulting uniform row estimates.

For \(i=(a,g)\in E\) the row \(L_{i,:}\) at outputs of type \(a\), extended by zero, satisfies \(29 f-\mathrm{Adj}\,f=\mathbf1_{\{g\}}\) on the radius \(R\) ball about \(g\), by the left inverse condition.
Since the values are signs or zero, some neighbor of \(g\) is nonzero and every nonzero position at distances one through \(R\) has at least 28 nonzero successors away from \(g\).
There are at least 28 nonzero positions at distance two.
At most \(m/26\) vertices have degree at least 28 in the hull, by summing degrees minus two and counting its leaves.
Each such vertex is used at most \(k\) times among the rows, by the condition on columns of \(L\).
Since \(k/(28\cdot26)<1/2\), more than half of \(E\) have a nonzero position \(v\) at distance two outside the hull or with hull degree below 28.

Choose a subset \(G_0\) of those sites with centers at pairwise distances greater than four and \(|G_0|\ge\eta m\), where \(\eta=1/(2k|B_4|)\) for a radius four ball \(B_4\).
Greedy selection suffices.
At each such \(v\) take a nonzero successor away from the hull and continue branching.
For each \(i\in G_0\) this gives a list of
\[
                            b=28^{R-2}
\]
distinct output rows \(j\) assigned to \(i\) at distance \(R+1\) from \(g\).
All paths from their labels to centers in \(E\) pass through \(v\).
Any center \(g'\) whose column contributes to such a row is therefore at distance at most two from \(v\), since the propagation is at most \(R+1\) and \(j\) is at distance \(R-1\) from \(v\).
In particular \(g'\) is within four of \(g\) and at least \(R-1\) from the label of \(j\).

Only the unique inward neighbor contributes to \(S_{j,i}\), so \(|S_{j,i}|\ge\gamma/2\).
Every entry of that row has magnitude at most \(122\gamma\) since only coefficients at lengths at least \(R-2\) can occur, with total multiplier at most 61.
For each \(i\in G_0\) choose a row \(j_i\) from its list independently and uniformly.
Make \(V\) of the shape of \(D\) with row \(S_{j_i,:}/S_{j_i,i}\) at \(i\) and zeros elsewhere.
Each column of \(V\) has norm at most
\(C_0=244\sqrt{k|B_4|}\), independent of \(R\).
The columns of \(V\) indexed by \(G_0\) are the corresponding coordinate vectors by separation.
Thus the corresponding columns of \(D-V\) have norm at most \(2\delta\).

### Keeping the sizes in the polynomial estimate

For each \(I\) form
\[
     P_I(z)=\det(D-V+zV)_{I,:},\qquad h=\lceil |G_0|/2\rceil .
\]
Let \(x_I\) be the expectation of the sum of coefficients of degrees below \(h\) and let \(y_I\) be the expectation of the sum of the others.
Then \(d_I=x_I+y_I\).
With a numerical \(C_1\) independent of all choices,
\[
       \|x\|_2\le C_1^m\delta^{\eta m/2},\qquad
       |y_I|\le 4^m \left(\frac{2}{b\gamma}\right)^h a_I              \tag{5}
\]
for all sufficiently large \(R\).

Indeed expand the low terms in columns.
Each term uses fewer than \(h\) columns from \(V\), so at least \(\eta m/2\) columns have norms at most \(2\delta\).
The others have norms at most \(1+C_0\).
By Cauchy–Binet and Hadamard this bounds the Euclidean norm of its vector of minors by the product of those bounds.
There are at most \(2^m\) terms, giving the first inequality even before expectation.

For the other terms write \(D+(z-1)V\) and expand in rows.
Replacing a set \(F\subset I\cap G_0\) of \(l\) rows contributes the determinant after replacement times \((z-1)^l\).
In degrees at least \(h\) this contributes nothing unless \(l\ge h\), and the sum of the absolute binomial coefficients is at most \(2^l\).
Use \(LS=D\) to expand each unreplaced row in the output rows assigned to it.
Each replacement gives just the row assigned by the random choice, with multiplier of absolute value at most \(2/\gamma\).
In the resulting sum a given nonzero lift \(J\mapsto I\) occurs at most once, because each output is assigned to a unique input when used.
Its occurrence requires all \(l\) random choices on \(F\) to match, with probability at most \(b^{-l}\).
The expected absolute determinant for this replacement is therefore at most
\((2/(b\gamma))^l a_I\).
Since
\[
           \lim_{R\to\infty}R^{-1}\log(b\gamma)
                        =\log 28-\tfrac12\log31-\tfrac12>0 ,
\]
summing over at most \(2^m\) sets \(F\) gives the second inequality in (5).

Finally \(q_I\le1\) and \(\sum_I q_I a_I^2\le\det(S^*S)\le61^{2m}\) by (1) and the norm bound.
Hence
\[
           \sqrt{M_*}\le C_1^m\delta^{\eta m/2}
                         +244^m\left(\frac{2}{b\gamma}\right)^h .
\]
Both terms decay exponentially in \(Rm\) for large \(R\), proving (2).
For the list assertion apply Cauchy–Schwarz in each fiber and then under \(\pi\), giving the bound
\(e^{cRm/4}\sqrt{M_*}\).
For (3) use (5) after multiplication by \(|d_I|/a_I\), which is at most one.
The Euclidean norm over \(I\) of \((|d_I|^2/a_I)_I\) is at most
\[
                  C_1^m\delta^{\eta m/2}+4^m(2/(b\gamma))^h
\]
since \(\|d\|_2=1\).
Pair with \((|d_I|)_I\) to obtain the asserted mean cancellation.

## Current assessment

[Selected decision](#decision-reviewed-weighted-lifts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T05:29 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The estimate by magnitude-weighted lift collisions, its failure for every selection and inverse at one gapped input, and the list and cancellation bounds. |
| argument | [Argument](#argument) | An orthogonal word with controlled outer coefficients, a uniform row estimate, and a determinant expansion retaining the sizes in every fiber. |
| dependency | [C2875](Yin_C_A2875_v1.md#decision-reviewed-lift-counts) | The signed inverse, tree recurrence, nonvanishing perturbation and branching count with the new number of types. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Approximation of ordinary orthogonal matrices by actual words. |
| support | [C2874](Yin_C_A2874_v1.md#decision-reviewed-copied-index) | The comparison across injective signed tests. |

### Decision reviewed-weighted-lifts

| Field | Value |
| --- | --- |
| date | 2027-01-01T05:33 |
| status | proved |
| reason | For true signed inverses on the full restriction, the outer coefficients and the polynomial expansion control the sizes uniformly in the selected columns. Even the probability of agreement under magnitude weights can lose an unbounded amount per column. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The estimate by magnitude-weighted lift collisions, its failure for every selection and inverse at one gapped input, and the list and cancellation bounds. |
| argument | [Argument](#argument) | An orthogonal word with controlled outer coefficients, a uniform row estimate, and a determinant expansion retaining the sizes in every fiber. |
| dependency | [C2875](Yin_C_A2875_v1.md#decision-reviewed-lift-counts) | The signed inverse, tree recurrence, nonvanishing perturbation and branching count with the new number of types. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Approximation of ordinary orthogonal matrices by actual words. |
| support | [C2874](Yin_C_A2874_v1.md#decision-reviewed-copied-index) | The comparison across injective signed tests. |
| review | [R2868](../audits/reviews/Yin_R_A2868_v1.md#finding) | Full statement and proof, including the list and cancellation estimates and the order of all selections. |
