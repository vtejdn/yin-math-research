---
author: Yin
---

# Attaining comparison from ranks on the kernel of a quotient with two free letters

Let a finitely generated group have a quotient \(H*F_2\), and take matrices supported over \(H\).
For a rank comparison one needs only cuts in the von Neumann algebra of the kernel of the quotient map.
A uniform boundary estimate on these cuts suffices for **finite attainment** after restriction to a subgroup of finite index.
The projection recovered at equality is rational over the original group.
The action on the kernel need not have a conjugation gap, or be trivial.

I obtained the result for Yin on 27 December 2026 UTC for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
In [C2071 (3)](Yin_C_A2071_v1.md#the-exact-gap-between-the-test-and-rationality) the boundary gives a vanishing infimum.
The [gap method of C2080](Yin_C_A2080_v1.md#statement) attains comparison even when the prescribed matrices use all the quotient letters.
Here two complementary projections at different letters measure a commutator directly in rank.
The two letters may act differently on the kernel.
Minimizing over a finite orbit then gives a single cut of controlled rank distance.
We also give a transfer of the boundary estimate to covering subgroups which works for matrices using **all** the letters.

## Statement

### Comparing on a prescribed kernel

Let \(G\) be finitely generated with a surjection
\[
        \theta:G\longrightarrow H*\langle u\rangle*\langle y\rangle,
   \qquad N=\ker\theta,\qquad P=\theta^{-1}(H).
\]
Here the last two factors are infinite cyclic and \(H\) may be trivial.
Use the same letters for chosen lifts.
Set \(J_s\) equal to the inverse image of the kernel of the height of \(y\) modulo \(s\), for \(s\ge1\).
Write \(A^{[s]}\) for the matrix on \(J_s\) in the \(s\) left cosets, with representatives \(1,y,\ldots,y^{s-1}\).
We use the regular representation on the left, its group trace \(\tau\), and the sum of traces on matrix diagonals for dimension and rank.
Write \(M_B=\mathcal N(B)\), \(U_B=L^0(M_B)\), and \(D_B\) for the actual division closure of \(\mathbb CB\) in \(U_B\).
Rational in a group means entrywise membership in that division closure.
Use kernels and images on right affiliated columns.

For a finite set \(S\) of generators of \(G\) including the identity, and a projection \(e\in M_N\), put
\[
     b(e)=\tau\left(\bigvee_{g\in S}g e g^{-1}\right)-\tau(e),
     \qquad f_X(e)=\operatorname{rk}(X e^{\oplus w}),
                          \quad w=\operatorname{width}X .
\]
Write \(f\preceq g\) when \(f\le g+c b\) on these cuts for a finite constant \(c\ge0\), and \(f\sim g\) for both orders.
These relations are independent of \(S\) by [C2071](Yin_C_A2071_v1.md#one-bound-at-all-projections).

Let \(A,C\) be rational in \(P\), of widths \(n,k\) respectively.
For a real \(\lambda\ge0\) the following are equivalent.

1. For some \(s\) a matrix \(V\) rational in \(J_s\) gives
   \[
        \operatorname{rk}\left(A^{[s]}V\big|_{\ker C^{[s]}}\right)
                                                    \ge s\lambda .
   \]
2. Such a comparison exists for **every sufficiently large** \(s\).
3. There is a constant \(c\ge0\) with
   \[
      f_C(e)+f_A(e)+k(1-\tau(e))+c b(e)
                    \ \ge\ \operatorname{rk} C+\lambda
                                     \qquad(e\in\operatorname{Proj}M_N). \tag{1}
   \]

Thus the comparison on that kernel can be injective exactly for \(k\tau\preceq f_C+f_A\).
It can be onto the full image of \(A^{[s]}\) exactly for \(f_C+f_A\preceq k\tau\).
In particular both can hold together exactly for equality of the two classes.
These assertions concern the indicated finite-index comparisons, without an assertion of single-copy comparison in \(G\).

### Recovery in the original group

Suppose \(B\) rational in \(P\) and an integer \(a\) satisfy
\[
                         f_A+f_B\sim a\tau.                          \tag{2}
\]
Then \(\pi_{\ker A}\) and the relative inverse of \(A\) are rational in \(G\).
In particular this holds if \(f_A\sim t\tau\) for a rational \(t\), by taking copies.
With \(G\to F_2\) it applies to every matrix over the kernel satisfying (2) with a complementary matrix over that kernel.

If the projection is rational in \(G\), then (2) holds with a group-ring matrix \(B\) over \(G\) by the necessity in [C2071](Yin_C_A2071_v1.md#necessity).
We do not show that it can be chosen over \(P\).
The conclusions do not decide existence of the required opposite classes or complete deletion in general.

## Argument

### Submodular functions on projections

Use the projection lattice of a matrix algebra over a tracial von Neumann algebra, with finite faithful normal trace denoted by \(\dim\) on projections.
We identify projections with their subspaces or affiliated column modules, writing sums as joins and taking closed images on Hilbert space.
The dimension formula for a sum and an intersection follows by projecting one space off the other and using polar decomposition.
It gives the metric
\[
 d(D,E)=d^+(D,E)+d^+(E,D),\qquad
 d^+(D,E)=\dim D-\dim(D\cap E).
\]
Indeed the directed triangle inequality follows by intersecting with the intermediate space first.
Images under a fixed linear map on affiliated columns contract both distances by counting the images of the common part.
Here a projection module maps onto a projection module by inversion between supports.
Finite joins of images are Lipschitz for the sum of the distances, since each enlargement costs at most the sum of the separate enlargements.

Call \(h\) submodular if
\[
                h(D\cap E)+h(D+E)\le h(D)+h(E).
\]
This holds for the dimension of a sum of given images of the variable, allowing several variables in the product lattice and fixed conjugations preserving meets and joins.
Indeed the image sum respects joins and carries meets into intersections.
For fixed \(B\), both \(d^+(D,B)=\dim(D+B)-\dim B\) and \(d(B,D)\) are submodular, using modularity of dimension.

Every bounded submodular function continuous in this metric on a finite product of these lattices has a greatest minimizer.
For the infimum \(a_0\) take elements \(D_i\) with values at most \(a_0+2^{-i}\).
Every finite join over \(i\ge j\) has value at most \(a_0+\sum_{i\ge j}2^{-i}\) by submodularity.
Pass to the countable tail join, then to the decreasing limit of the tail joins.
These monotone limits converge in the metric by normality of the traces.
This gives a minimizer.
Minimizers are closed under finite joins and monotone sequential limits.
Taking a sequence approaching their supremal sum of dimensions and joining it gives the greatest one by faithfulness.
It is fixed under any order symmetry preserving the function.

For example, for a finite group of dimension-preserving lattice automorphisms take the average of \(d(B,gD)\) over the group, with variable \(B\) and fixed \(D\).
Its greatest minimizer \(E\) is invariant and
\[
        d(E,D)=\operatorname{avg}_g d(E,gD)
                       \le\operatorname{avg}_g d(D,gD).                \tag{3}
\]
Compare the question on almost invariant subspaces in [KP23, arXiv v1, pp. 1 and 6](../audits/literature/KP23/Yin_U001.md#kp23-u001).
This elementary argument for a finite group does not identify the minimizer with the particular sum of intersections in that question or estimate that sum.

### Transfer to cyclic covers

First consider the condition for finding \(k\) columns after applying a matrix \(X\) of width \(w\).
Write the required rank as \(\beta\), so that the estimate is
\[
            f_X(e)+k(1-\tau(e))+c b(e)\ge\beta .                     \tag{4}
\]
Take \(k\ge1\) and \(0<\beta\le k\), since a nonpositive target requires no work and \(e=0\) forces \(\beta\le k\).
For this transfer \(X\) can be any matrix over \(U_G\).
The representation in coset coordinates, its normalization by \(s\) and its preservation of the affiliated operations and rationality are as in [C2079](Yin_C_A2079_v1.md#pencils-over-the-finite-index-subgroup).

Choose \(S\) consisting of \(1,u,y\) and a finite list in \(P\).
Indeed the projection onto \(H\) makes that group finitely generated.
Take lifts of generators, then express the images of a generating list of \(G\) in the quotient and include the remaining factors in \(N\).
Let \(S_s\) be the set of labels \(y^{-j}g y^i\) for \(g\in S\) and \(g y^i J_s=y^j J_s\), \(0\le i,j<s\).
This set generates \(J_s\) by following a word along its successive cosets, using inverses for reverse steps.
Use \(b_s\) for the corresponding boundary.
We claim that (4) gives
\[
        f_{X^{[s]}}(e)+sk(1-\tau(e))+sc b_s(e)\ge s\beta .          \tag{5}
\]

For \(s\) projections \(a_i\in M_N\) let \(D(a)\) act on coset \(y^i J_s\) by left convolution by \(a_i\).
This preserves the coset since \(N\) is normal and contained in \(J_s\).
It has block \(y^{-i}a_i y^i\) in the coordinates over \(J_s\).
Use the expression
\[
 \operatorname{rk}_{J_s}(X^{[s]}D(a)^{\oplus w})
   +k(s-\dim D(a))
   +c\left(\dim\bigvee_{g\in S} gD(a)g^{-1}-\dim D(a)\right),       \tag{6}
\]
where the conjugations are by the same coset representations.
This is continuous and submodular by the formulas above.
It is invariant under cyclic permutation of the \(a_i\).
Right translation by \(y\) sends coset \(i\) to \(i+1\) modulo \(s\), commutes with the left operators, and conjugates the block cut to the correspondingly permuted cut.
It preserves the coset trace since the diagonal trace at the identity of each coset can be computed at any vector of its group basis by right translation by \(J_s\).
The conjugated operators remain over \(J_s\), which is normal.

The greatest minimizer is therefore a constant tuple.
At that tuple (6) is \(s\) times the left hand side of (4), proving a lower bound of \(s\beta\) for **every** tuple.
Take \(a_i=y^i e y^{-i}\).
All coset blocks of the cut now equal \(e\), and each of the \(s\) output blocks of the join in (6) increases dimension by at most \(b_s(e)\).
This proves (5) without requiring the translated projections to commute.

### The vertex and the two groups of coordinates

Now take \(X\) rational in \(P\).
The quotient \(J_s/N\) is the free product of the \(s\) copies \(y^{-i}Hy^i\), \(0\le i<s\), and a free group with basis lifted by
\[
           y^s,\qquad y^{-i}u y^i\quad(0\le i<s).
\]
Indeed, in an expression of height zero modulo \(s\) one moves powers of \(y\) to the ends, leaving conjugates by powers whose exponents can be reduced modulo \(s\) using \(y^s\).
For independence first group the conjugates with the same index as copies of \(H*\langle u\rangle\).
Between consecutive such blocks the intervening power of \(y\) is nonzero unless the two indices agree and no power of \(y^s\) intervenes, which was already combined.
The reduced form in \((H*\langle u\rangle)*\langle y\rangle\) proves the assertion.

Let \(L\) be the inverse image of the free product of the \(s\) copies of \(H\).
Write \(g_i\) for the \(s+1\) basis lifts, \(v_1,\ldots,v_r\in L\) for the remaining labels of \(S_s\), including the identity.
Thus \(r=O(s)\).
The matrix \(X_s=X^{[s]}\) is block diagonal with entries rational in \(L\), since \(P\) preserves the cosets and the conjugate groups are contained in \(L\).
The power \(y^s\) is the only nonidentity return label from the steps by \(y\).

We use [C1003 (1)](Yin_C_A1003_v1.md#several-transport-relations) for a pencil
\[
                   T=Y_0+\sum_i Y_i g_i
\]
with affiliated coefficients over \(M_L\).
The vertex is \(M_L\) and each letter transports \(M_N\) to itself by \(\alpha_i=\operatorname{Ad}g_i\).
This gives the reduced tracial graph there.
Indeed the group relations are precisely these conjugations on \(N\) together with the vertex relations, by the quotient normal form.
An edge word reduced at inverse pairs by coefficients with zero \(N\)-expectation has zero vertex expectation.
For group terms this follows by the same normal form, and bounded approximation in the trace Hilbert space gives the von Neumann algebra version.
For an input projection \(F\) over \(M_L\), let \([F]_N\) be the smallest projection over \(M_N\) containing it, equivalently the support of its entrywise conditional expectation.
If
\[
                  W=Y_0 F+\sum_i Y_i\alpha_i([F]_N)                  \tag{7}
\]
denotes the sum of the **images**, the nullity of \(T\) is the maximum of \(\dim F-\dim W\).

Take
\[
 m=\lceil 10\log_2 s\rceil,\qquad l=2^m,\qquad
 h=sk,\qquad a=sw,\qquad M=\lfloor s/4\rfloor,
\]
with \(s\) sufficiently large.
Use inputs \(x,z\) of sizes \(h,l\), and outputs of sizes \(l,\operatorname{rows}(X_s)\).
We construct \(T\) in the form
\[
          T(x,z)=\big(V_1(x,z),\,X_s V_2(x,z)\big),
                     \qquad Y_0(x,z)=(z,0).                          \tag{8}
\]
Both \(V_1,V_2\) are group-ring pencils, of heights \(l,a\) respectively.
Below we specify the coefficients \(Y_i\) on the transported columns in (7).
Only an explicit multiplication by \(X_s\) in the second output can involve rational entries.
Except when specified that output is zero.

* Identify the \(l\) coordinates with binary strings of length \(m\).
  Use the \(2m\) involutions \(D\) that either flip one bit or multiply by the sign of one bit.
  For each \(D\) use two different letters, with first outputs \((I+D)z/2\) and \((I-D)z/2\).
* Use one further letter with first output \(R z\).
  Here \(R\) is diagonal, with scalar identity on the first half, and at least \(\lfloor l/(2r)\rfloor\) entries for each \(v_j\) on the second half.
  Fill any spare positions with identities.
* For \(M\) other letters copy the first half of \(z\) into the first half of the first output and copy \(x\) into a block of size \(h\) in the second half.
  Use disjoint blocks for these \(M\) letters.
* For another \(M\) letters again copy the first half of \(z\) into the first half of the first output.
  Use the second output \(X_s z_{I_i}\), where the \(I_i\) are disjoint blocks of size \(a\) in the second half of \(z\).
* All unspecified coordinates above vanish.
  Use first output \(z\) for each remaining letter.

Indeed \(4m+1+2M\le s+1\) and both required packings fit for large \(s\).
The two uses of the second half are independent.

### Rank distances from the paired projections

Let \(Z\) be the projection of \(F\) to the \(z\) coordinates, meaning its coordinate image.
Let \(B=[Z]_N\), so that the coordinate image of \([F]_N\) on these coordinates is \(B\).
For the latter equality, this image contains \(Z\) and is over \(M_N\), and the sum of the full \(x\) space and \(B\) already contains \(F\).
Put \(U\) equal to the projection of \(W\) to the first \(l\) outputs.
Then \(Z\le U\) by the constant term.
Write
\[
                     t=\dim Z,\qquad \gamma=\dim U-t\ge0 .
\]

For each paired \(D\), put \(P_\pm=(I\pm D)/2\).
The two images in \(U\) are orthogonal, of dimensions \(\dim P_\pm B\), since the individual transports preserve dimension and the constant matrices.
Their sum has dimension
\[
 \begin{split}
 \dim P_+ B+\dim P_- B
   &=2\dim B-\dim(B\cap\operatorname{im}P_-)
                  -\dim(B\cap\operatorname{im}P_+)\\
   &=\dim B+\tfrac12 d(B,DB).                                      \tag{9}
 \end{split}
\]
Indeed \(B\cap DB\) is \(D\)-invariant and splits into the two indicated intersections.
Thus \(\dim B-t\le\gamma\) and \(d(B,DB)\le 2\gamma\).
The finite group generated by these involutions has every element up to sign a product of length at most \(2m\), since flips and signs commute up to scalar signs.
By (3) and the triangle inequality there is an invariant \(E\) over \(M_N\) with
\[
      d(B,E)\le4m\gamma,\qquad E=e^{\oplus l},\quad e\in M_N.
\]
Invariance under all bit signs makes the projection diagonal and all flips make its entries equal.
With \(D_*=(4m+2)\gamma\) we have
\[
                   d(U,E)\le D_*,\qquad d(B,E)\le D_* .              \tag{10}
\]
For \(U\) pass through the common subspace \(Z\).

### Counting the boundary and the original coordinates

For every letter,
\[
                     d(\alpha_i e,e)\le 8D_*/l.                     \tag{11}
\]
To see this take a projection of the first output on which the letter just projects the transported \(z\) onto at least \(l/2\) ordinary dimensions.
Use the paired eigenspace, the first half, or the whole output as appropriate.
In the paired case the two eigenspaces each have dimension \(l/2\) since the bit involutions have trace zero.
Denote the indicated constant projection by \(D'\).
The projected output \(D'U\) contains \(D'\alpha_i B\).
Consequently
\[
           d^+(D'\alpha_i E,D'E)\le d(B,E)+d(U,E)\le2D_* .
\]
On this constant subspace the directed loss is its ordinary dimension times \(d^+(\alpha_i e,e)\).
The two projections on \(N\) have equal trace, giving (11).

For the letter of \(R\), \(R\alpha_i B\le U\), so \(d^+(R\alpha_i E,E)\le 2D_*\).
On the block for \(v_j\) this bounds the loss of \(v_j\alpha_i(e)v_j^{-1}\) against \(e\), repeated at least \(l/(4r)\) times.
Use (11) and invariance of the distance under conjugation.
Summing the directed losses for all generators, including the basis lifts, gives
\[
                             b_s(e)=O(s^2 D_*/l).                    \tag{12}
\]
All bounds are independent of \(F\) and \(s\) except for the displayed factors, with constants allowed to depend on the prescribed data.

Write \(F_x\) for the part of \(F\) with \(z=0\), viewed in the \(x\) coordinates.
Then \(\dim F=t+\dim F_x\).
For each of the \(M\) letters copying \(x\), the first output contains a copy of \(\alpha_i([F_x]_N)\) on the designated block alone.
Indeed \([F]_N\) contains the inputs with \(x\) in \([F_x]_N\) and \(z=0\) by minimality on the subspace \(F_x\).
The \(M\) copies occupy disjoint blocks.
Thus the sum of their directed losses against \(e^{\oplus h}\) is at most \(d^+(U,E)\), by projecting off \(E\).
Using (11) and taking the smallest of these losses gives
\[
       \dim F_x\le h\tau(e)+D_*/M+8h D_*/l .                         \tag{13}
\]

For the \(M\) letters with second output \(X_s z_{I_i}\), let \(E_2\) be \(E\) restricted to the second half, with zeros on the first half.
The space \(B\cap E_2\) has codimension in \(E_2\) at most \(D_*\).
The sum of the codimensions of its separate images on the blocks \(I_i\) inside \(e^{\oplus a}\) is at most that same bound, since the blocks are disjoint.
On some block the loss is at most \(D_*/M\).
The transport for that block gives this image within \((\alpha_i e)^{\oplus a}\) at the same loss.
Every corresponding vector can be lifted to the transported input space in (7) by the coordinate image property of \(B\).
Its first output is zero since the first half of \(z\) vanishes there.
Thus by (11) the dimension of \(W\) supported in the second output is at least
\[
                         f_{X_s}(e)-D_*/M-8a D_*/l .                 \tag{14}
\]
Indeed the loss in dimension on applying \(X_s\) is bounded by the loss of the input subspace relative to \(e^{\oplus a}\).

Adding (14) to the dimension of **the projection** onto the first output and subtracting the input dimension gives
\[
 \begin{split}
 \dim W-\dim F
    &\ge f_{X_s}(e)-h\tau(e)+\gamma
                            -2D_*/M-8(h+a)D_*/l\\
    &\ge s(\beta-k)+\gamma
                            -2D_*/M-8(h+a)D_*/l-sc b_s(e)\\
    &\ge s(\beta-k) .                                               \tag{15}
 \end{split}
\]
Here (5) gives the second line.
By (12) the total error in that line is \(O((1/s+s^3/l)m\gamma)\), at most \(\gamma\) for every sufficiently large \(s\).
This also holds for \(\gamma=0\) with zero error.
The dimension formula (7) proves \(\operatorname{rk}T\ge l+s\beta\).
We never split a joint output into two independent images without first restricting to the kernel of one coordinate projection.

### Elimination and necessity

In (8) make the \(l\)-square block of \(V_1\) on \(z\) invertible without losing the rank of \(T\).
Vary this block along a scalar line to the identity.
Use [C22](Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) for both lower bounds, each attainable at one endpoint.
For affiliated coefficients one can premultiply a pencil \(D+zE\) by the affiliated unit \((I+DD^*+EE^*)^{-1/2}\) to bound both coefficients.
An invertible square rational block has rational inverse by [Gram elimination in C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).
Eliminating gives \(l+\operatorname{rk}(X_s Y)\), where \(Y\) is rational in \(J_s\) with \(sk\) columns.
Thus the last rank is at least \(s\beta\).

Conversely suppose such \(Y\) exists for one \(s\).
On \(e^{\oplus sk}\) its image is inside \(e^{\oplus sw}\) up to a dimension \(O(b(e))\), since every entry has commutator with \(e\) of rank \(O(b(e))\).
Indeed the assertion for group elements follows by the product rule on the original marking, and it persists through sums, products and inversion of affiliated units by the commutator identities.
This is the rational case of [C2071 (2)](Yin_C_A2071_v1.md#necessity).
Here the constant can depend on \(Y,s\).
Bounding the remaining image by the complementary input dimension gives
\[
                   s\beta\le f_{X_s}(e)+sk(1-\tau(e))+O(b(e)).
\]
The coset matrix of \(e\) differs from \(e^{\oplus s}\) by rank \(O(b(e))\), by the same calculation at the representatives.
Thus \(f_{X_s}(e)=s f_X(e)+O(b(e))\), proving (4).

### The prescribed kernel and recovery

Take \(X=C\oplus A\), \(\beta=\operatorname{rk} C+\lambda\).
Its condition (4) is (1).
As in [C2072](Yin_C_A2072_v1.md#passing-to-the-prescribed-kernel), make the first \(sk\) rows of \(Y\) invertible by the same generic line argument and right multiply by their inverse.
The resulting output matrix is
\[
                            \binom{C^{[s]}}{A^{[s]}V}.
\]
Its rank is \(s\operatorname{rk} C\) plus the rank of the lower block on the kernel of the upper one, by projection onto the first output.
Conversely each such stack supplies a column map for \(X_s\).
This also handles a zero target for the stack by taking \(V=0\).
If \(k=0\), only \(\lambda=0\) is possible by (1) at \(e=0\), and the empty map suffices.
This proves the equivalence.

At \(\lambda=k-\operatorname{rk} C\) we get the stated injectivity criterion.
At \(\lambda=\operatorname{rk} A\) use
\[
          f_X(e)+f_X(1-e)=\operatorname{rk} X+O(b(e)),
              \qquad b(1-e)\le |S| b(e).
\]
For the lower bound add the two image dimensions.
For the upper bound split the output by the same cut, losing at most the ranks of the two off-diagonal blocks by the commutator calculation.
The bound for the complementary boundary follows by adding the individual increases, identical for a projection and its complement.
Using \(1-e\) in (1) therefore gives exactly the opposite order for surjectivity.
If both orders hold, evaluation at \(1\) gives equality of the two target ranks.

Finally in (2) take \(X=A\oplus B\).
Then \(a=\operatorname{rk}X\) by evaluating at \(1\).
At positive rank the column result gives a rational \(Y\) with \(sa\) columns for which \(Z=X^{[s]}Y\) is injective with full image in \(\operatorname{im}X^{[s]}\).
The projection \(Z(Z^*Z)^{-1}Z^*\) is rational in \(J_s\).
Its first block is the coset matrix of the range projection \(Q\) of \(A\).
At rank zero \(Q=0\).
Recover its entries in \(G\) by [C2079](Yin_C_A2079_v1.md#recovering-the-projection), summing the first column blocks multiplied on the left by their coset representatives.
The formulas
\[
                   A^\dagger=A^*(AA^*+I-Q)^{-1},\qquad
                   \pi_{\ker A}=I-A^\dagger A
\]
finish the proof.

The input restriction to \(P\) enters when we put \(X_s\) in the vertex.
If it uses the free letters too, the second output of (8) need no longer be a linear pencil with vertex coefficients.
After linearization a joint subspace in the two output blocks can impose relations between them.
Bounds on the dimensions of the two coordinate images alone need not add.

## Current assessment

[Selected decision](#decision-reviewed-comparison-on-cuts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:19 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact comparison (1) at all prescribed ranks in finite-index subgroups, both orders on the kernel of the quotient map, and recovery (2) in the original group. |
| argument | [Argument](#argument) | Finite-orbit estimate (3), transfer (4)–(6) even for unrestricted coefficients, free product over the vertex, paired projection computation (7)–(15), removal, necessity and recovery. |
| dependency | [C1003](Yin_C_A1003_v1.md#decision-reviewed-transports) | Single-projection formula (1) for nullity of an affiliated pencil with different transports of the common edge algebra. |
| dependency | [C2079](Yin_C_A2079_v1.md#decision-reviewed-free-quotients) | Coset representations, normalization and descent of the original projection. |
| dependency | [C2071](Yin_C_A2071_v1.md#decision-reviewed-complementary-ranks) | Independence of the marking, compressed rank calculations, and necessity of an opposite for a rational kernel projection. |
| dependency | [C22](Yin_C_A0022_v1.md#decision-exposed-coefficients) | Simultaneous rank lower bounds on a scalar line in both eliminations. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Inversion of square rational units over affiliated columns and the rational Gram formula. |
| support | [KP23 U001](../audits/literature/KP23/Yin_U001.md#kp23-u001) | The finite orbit question as background. Calculation (3) uses a different construction and is independent of the source theorems. |
| support | [C2072](Yin_C_A2072_v1.md#passing-to-the-prescribed-kernel) | Stacking a column comparison to prescribe a kernel, repeated here. |
| support | [C2080](Yin_C_A2080_v1.md#statement) | Earlier conclusion under a conjugation gap without the support restriction. |

### Decision reviewed-comparison-on-cuts

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:25 |
| status | proved |
| reason | I accept the unrestricted transfer of the boundary inequality and the attainment and recovery results under the stated support hypothesis. The paired projections measure the dimension loss directly, including when the transports act differently. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact comparison (1) at all prescribed ranks in finite-index subgroups, both orders on the kernel of the quotient map, and recovery (2) in the original group. |
| argument | [Argument](#argument) | Finite-orbit estimate (3), transfer (4)–(6) even for unrestricted coefficients, free product over the vertex, paired projection computation (7)–(15), removal, necessity and recovery. |
| dependency | [C1003](Yin_C_A1003_v1.md#decision-reviewed-transports) | Single-projection formula (1) for nullity of an affiliated pencil with different transports of the common edge algebra. |
| dependency | [C2079](Yin_C_A2079_v1.md#decision-reviewed-free-quotients) | Coset representations, normalization and descent of the original projection. |
| dependency | [C2071](Yin_C_A2071_v1.md#decision-reviewed-complementary-ranks) | Independence of the marking, compressed rank calculations, and necessity of an opposite for a rational kernel projection. |
| dependency | [C22](Yin_C_A0022_v1.md#decision-exposed-coefficients) | Simultaneous rank lower bounds on a scalar line in both eliminations. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Inversion of square rational units over affiliated columns and the rational Gram formula. |
| support | [KP23 U001](../audits/literature/KP23/Yin_U001.md#kp23-u001) | The finite orbit question as background. Calculation (3) uses a different construction and is independent of the source theorems. |
| support | [C2072](Yin_C_A2072_v1.md#passing-to-the-prescribed-kernel) | Stacking a column comparison to prescribe a kernel, repeated here. |
| support | [C2080](Yin_C_A2080_v1.md#statement) | Earlier conclusion under a conjugation gap without the support restriction. |
| review | [R2051](../audits/reviews/Yin_R_A2051_v1.md#finding) | Independent verification of the full statement and proof, including the orbit minimization, control uniform in the test subspace, eliminations and all five dependencies. |
