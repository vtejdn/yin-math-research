---
author: Yin
---

# An analytic curve of divergence for an affine group matrix

On 29 December 2026 UTC I obtained this boundary example for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) and under [A0002](../tasks/Yin_T_A0002_v2.md#contract) on [S10](../strategies/Yin_S_A0010.md#route).
The coefficients are real.
The same matrix will give a finite omitted-zero logarithm at every real algebraic pair in the indicated strip.
The construction records successive polynomial approximations to one analytic function on disjoint projections.

## Statement

Let
\[
 N_n=n(n+1)/2,\qquad K_n=N_n-n,\qquad
 \lambda_j=2^{-2^j},\qquad c_n=\lambda_{N_n},\qquad
 \Phi(h)=\sum_{n\ge0}c_n h^n,\qquad
 s_n(h)=\sum_{i<n}c_i h^i,                                           \tag{1}
\]
with indices starting at zero.
There are a finitely generated amenable group \(J\) and three fixed square matrices \(B_0,B_1,B_2\) of the same size over \(\mathbb ZJ\) such that, for all \(0<h<1,\ v\in\mathbb R\),
\[
 \boxed{\quad \mathcal P_J(B_0+hB_1+vB_2)=-\infty
                      \quad\Longleftrightarrow\quad v=\Phi(h).\quad}  \tag{2}
\]
Here \(\mathcal P\) uses the left regular trace summed on the diagonal and integrates the logarithm of the singular value omitting zero.
The matrices on this curve have maximal rank in the family.
More precisely, there is a constant \(r\) such that the rank throughout the strip is
\[
                    r-\sum_{\{n:v=s_n(h)\}}2^{-8-N_n}.             \tag{3}
\]
The entire function \(\Phi\) is transcendental over \(\mathbb C(h)\).
Its value at every real algebraic \(0<h<1\) is transcendental.

One can use a group with torsion unconditionally.
If A0002 fails one can use a torsion-free amenable group.
Thus a statement excluding (2) for torsion-free amenable groups with **real** coefficients would imply A0002.
This leaves the torsion-free integral questions open.

We also give the following expression used to build the matrix.
Write \(R_{\mathbb Q}(J)\) for the actual star-regular closure of \(\mathbb QJ\) in the affiliated algebra, using relative inverses.
On two independent systems of markers of C2202 there are disjoint projections
\[
         P_n=F_n E_{K_n},\quad \tau(P_n)=2^{-8-N_n},\qquad
                            P=\sum_{n\ge0}P_n
\]
such that \(P\in R_{\mathbb Q}(J)\) and
\[
                 \sum_{n\ge0} s_n(h)P_n                              \tag{4}
\]
has one fixed expression using arithmetic, constants in \(R_{\mathbb Q}(J)\), the real \(h\) and one inverse \( (1-hL)^{-1}\) with a fixed contraction \(L\in R_{\mathbb Q}(J)\).
This part only requires a finitely generated lamp group with a projection of trace \(1/2\) over its rational regular closure.
It also works in the enlarged permutation actions described below.

## Argument

### Testing a length against a threshold

Use three ingredients of [C2202](Yin_C_A2202_v1.md#decision-reviewed-amenable-periods) and [C2296](Yin_C_A2296_v1.md#decision-reviewed-dyadic-recursion).
We give the details needed for the choice of group and the extra actions.

Use the lamp group of order two and its averaging projection, or under failure of A0002 the torsion-free amenable lamp group with a rational regular half projection used in C2202.
For (4) alone the lamp group can be any as specified there.
Take the restricted sum of copies indexed by the sites of C2202, acted on by its lifted group of shifts.
On the corner \(C\) of the two spare sites, of trace \(1/4\), the bits at levels \(i\) are the events that the first disagreement of two independent streams is of the designated type.
They are independent fair bits for the normalized corner trace and belong to the rational regular closure by C2202 (3).
The shift \(A\) carries level \(i\) to \(i-1\).
We include also the permutation of the two streams of level zero, which flips its bit and fixes the other bits.

Take two such systems on disjoint sites.
The first can be a separate direct factor.
Write \(a_i\) and \(b_i\) for the respective bits, \(a=a_0\), and use units of the respective corners in complements of bits.
Set
\[
 F_n=a_0(1-a_1)\cdots(1-a_n)a_{n+1},\qquad
 E_j=b_0(1-b_1)\cdots(1-b_j)b_{j+1}.
\]
Thus \(\tau(F_n)=2^{-n-4}\) and \(\tau(E_j)=2^{-j-4}\).
Each list partitions its marker, by which we mean the bit at level zero.
In particular \(P_n\) has the stated trace.
We also use
\[
       D_m=\sum_{j\ge m}E_j=b_0(1-b_1)\cdots(1-b_m)
\]
including \(D_0=b_0\).
For the second system the letter \(t\) of C2202 satisfies \(t^{2^i}b_i t^{-2^i}=1-b_i\) within its corner, for \(i\ge0\), and all translates by \(t\) of these events commute.
Thus the first positive return of \(D_m\) under \(t^2\) has length \(2^m\).
Indeed the event repeats after that time, and every smaller positive step \(l\) flips the prescribed bit at the exponent of two in \(2l\).
The same reasoning gives first return \(2^{j+2}\) for \(E_j\) under \(t\).

The permutation construction allows any fixed finite number of systems, finite permutations of the stream indices preserving position, and the original transpositions of individual sites with the spare sites.
For systems to be joined, start with the product of the original solvable groups on stream indices, acting separately on the disjoint sets of indices.
Use the semidirect product with the group of finitely supported permutations of the union of index sets as normal subgroup.
Include the shift of stream position commuting with the index actions, using a common position shift within a joined family.
Then include the finitely supported permutations of individual sites as a second normal group, as in C2296.
Take the subgroup generated by the indicated finite list and lift by integral edge counts as in C2202.
The flip of one pair acts at every position, so it only requires the first permutation group.
The two permutation groups are locally finite, and the edge count kernel is abelian.
The shifts are therefore amenable and the lift is torsion-free.
The semidirect product with the lamps is finitely generated, since there are finitely many site orbits.
It is amenable for amenable lamps and torsion-free for torsion-free lamps.
For recursively presented lamps the result is recursively presented, since the finite permutation data and site action are computable by the coset calculation of C2202, and one can enumerate the translated relations between lamps at equal and distinct sites.
Separate systems need not be joined.
We require only the actions on the bits and the independent trace there, without assuming that lifts of commuting permutations commute.

Adjoin independent array groups as in [C2197 (5)](Yin_C_A2197_v1.md#two-independent-readings).
They are finitely generated, torsion-free and solvable.
Use the decidable predicates below, so they also have decidable word problem by their explicit multiplication.
For every such fixed predicate \(H\) of two nonnegative indices this gives the projection
\[
                         \sum_{H(n,j)} F_n E_j
\]
in the rational regular closure.
Indeed the next marker from \(F_n\) carries a shift letter of an independent array to power \(n+1\), by inserting that letter in the return and composing with the adjoint of the unweighted return.
Remove one copy of the letter.
The same calculation on \(E_j\) gives a power \(j\) in the other coordinate.
The commutator of C2202 (4) then gives the identity or one fixed infinite cyclic element according to the test.
Taking the support of the difference from the identity on the two marker corners gives the claimed projection.
This argument uses the two partitions of bits and the actions of their own shifts on them, which are unchanged in the enlarged actions.

Apply this to \(j=K_n\) to obtain \(P\), and to \(j\ge N_i\) with first index \(i\) to obtain
\[
                              Q=\sum_i F_i D_{N_i}.
\]

### The partial sums

Read the next return to \(Q\) under \(t^2\), first without a weight, then with weight \(1/2\) per step.
For clarity, for a unitary \(V\), projection \(q\) and scalar \(s\) the expression for a return is
\[
                 H_s=q(1-sV(1-q))^\dagger s V q .                  \tag{5}
\]
On a piece of \(q\) with first positive return \(m\), with the intervening translates orthogonal to \(q\), it acts by \(s^m V^m\) for \(0<s\le1\).
In fact the finite geometric sum up to that stop gives a solution of the equation before the last projection.
For \(s=1\) every vector in the kernel of \(1-V(1-q)\) is killed by \(q\) by equality of norms, so the projected solution is independent of the choice of inverse on the range.
For \(s<1\) the inverse is bounded.
The same formula holds on reducing sectors with separate scalar weights.
Since \(t\) fixes \(F_i\), here each \(F_iD_{N_i}\) returns to itself after \(2^{N_i}\) steps.
Consequently \(H_1^*H_{1/2}=\sum_i c_i F_iD_{N_i}\).
Conjugate by the flip of the first marker to get
\[
       D=\sum_i c_i G_iD_{N_i},\qquad
           G_i=(1-a_0)(1-a_1)\cdots(1-a_i)a_{i+1}.
\]
Thus \(D\) acts at an unmarked position and uses the number \(i\) of further unmarked positions before the next marker.

Use \(A\) of the first system in its corner.
With relative inverses or ordinary affiliated inverses there, set
\[
 R=(1-A(1-a))^{-1}A a,\qquad
 W=aR,\qquad Z_h=(1-h A^{-1}(1-a))^{-1} A^{-1}a .
\]
The first inverse exists since every position reaches a marker almost surely.
Indeed finite geometric sums solve on the cylinders of prescribed distance, giving full range support and hence invertibility in the affiliated ring.
Here and below inverses on a corner can also be taken by adjoining identity on its complement.
Starting on \(F_n\), \(R\) visits positions \(1,\ldots,n+1\) with weight one and \(W\) goes to the last of these.
The visited projections \(A^r F_n A^{-r}\), \(1\le r\le n+1\), are disjoint over all such \(n,r\), since the strictly preceding and the next weakly following marker specify the interval and position.
Hence on any one of them \(R^*\) takes the position back to its start by \(A^{-r}\).
This is an affiliated identity, verified by multiplying the row on each of the initial projections whose sum is \(a\).

Now \(Z_h W\) visits positions \(n,n-1,\ldots,0\) with weights \(1,h,\ldots,h^n\).
The position zero is killed by \(D\).
At position \(1\le r\le n\) the first system is in \(G_{n-r}\).
The second system still lies in \(E_{K_n}\) for an input in \(P_n\).
For \(n\ge1\) we have \(K_n=N_{n-1}\), so all the tests \(K_n\ge N_{n-r}\) succeed.
The contribution after applying \(R^*\) is \(c_{n-r} h^{n-r}\) on \(P_n\).
We obtain
\[
                    P R^* D Z_h W P=\sum_n s_n(h)P_n,               \tag{6}
\]
including the empty sum when \(n=0\).
The operator on the right is bounded.
This proves (4).

### Passing to an affine group matrix

Use the amenable choices of lamps now.
Consider
\[
              M=1-P+vP-P R^* D Z_h W P .
\]
It acts by one off \(P\), and on \(P_n\) by \(v-s_n(h)\).
If \(v\ne\Phi(h)\) then these numbers tend to a nonzero number.
The omitted-zero logarithm is finite.
For \(v=\Phi(h)\) all differences are positive and
\[
             c_n h^n\le\Phi(h)-s_n(h)\le c_n h^n/(1-h).
\]
Since \(\tau(P_n)=2^{-8-N_n}\) and \(-\log c_n=2^{N_n}\log 2\), the logarithm is then \(-\infty\).

We explain why one affine group matrix retains this dichotomy even when the fixed rational operations include singular relative inverses.
Write \(\mathcal L\) for the ring of affiliated matrices with integrable positive logarithm of the singular value, allowing kernels.
For closure under sums, work where both summands are bounded by \(e^t\) by intersecting the two spectral cuts.
For products intersect the cut for the right factor with the inverse image of the cut for the left factor, losing at most the sum of the two discarded dimensions by the rank bound on the projected image.
These give bounds \(2e^t,e^{2t}\) on the respective subspaces for \(t\ge0\), hence upper bounds for the singular tails by the sums of the two original tails at \(e^t\).
Integrating in \(t\) gives the ring property, also for blocks by zero padding.
All fixed matrices \(T\) over \(R_{\mathbb Q}(J)\) can be written
\[
       T=D_0 L_0^\dagger C_0,\qquad
       \operatorname{im} C_0\subseteq\operatorname{im} L_0,\qquad
                       D_0\ker L_0=0                               \tag{7}
\]
on affiliated columns for fixed integral matrices.
Indeed by [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) use equations \(L_0 z=C_0 x\) for the graph, with input \(x\), auxiliary and output coordinates in \(z\), and output \(D_0z\) a coordinate selection.
The graph induction there uses only the given entries, adjoints, signs and identities as coefficients.
Clear denominators in the equations.
Existence and uniqueness of the output give the two conditions.
Pad \(L_0\) by zero rows or columns to make it square and pad the other maps accordingly.
By the amenable determinant bound as in [C2294](Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights), \(L_0\) has finite omitted-zero logarithm, so \(L_0^\dagger\) and \(T\) belong to \(\mathcal L\).

Use one variable and equation per operation in the formula for \(M\), with initial variable the input and final row the output.
First use the fixed rational regular matrices as coefficients and make the intermediate products successive applications.
Addition is by a sum equation, and for the one varying inverse introduce the equation with coefficient \(1-hL\), \(L=A^{-1}(1-a)\) on the first corner.
Its inverse is bounded for \(0<h<1\).
The intermediate block is triangular with diagonal identities and that coefficient.
It and its inverse are over \(\mathcal L\).
Elimination by invertible matrices over this ring leaves identities and \(M\).

For each application of a fixed rational regular coefficient to a variable \(x\), insert the equation in (7) with a fresh \(z\) and use \(D_0z\) for the application.
Use separate variables for scalar multiplications, so these replacements keep the system affine in \(h,v\).
Column elimination by the change \(z=z'+L_0^\dagger C_0 x\) gives the uncoupled equation \(L_0 z'=0\).
Row elimination removes \(D_0 z'\) from every use by \(D_0=D_0 L_0^\dagger L_0\).
These operations and their inverses are over \(\mathcal L\).
In particular they add the fixed block \(L_0\) to the eliminated form, allowing its zero singular values.
The resulting square system before elimination is an affine group matrix, with fixed rational denominators cleared by a constant multiplier.

Invertible multipliers over \(\mathcal L\) whose inverses are over that ring have both logarithmic parts integrable.
By [C1192 (3)](Yin_C_A1192_v1.md#a-bound-for-changing-coordinates) they change the decreasing rearrangement of the singular logarithm with zero on the kernel by an integrable difference.
They preserve rank as well.
Hence the affine matrix has exactly the divergence set of \(M\), and its rank is that of \(M\) plus a constant.
This proves (2) and (3).
At a point on the curve the rank is also maximal over all parameter values, since the rank cannot exceed the sum of the fixed auxiliary ranks and one even before inverting \(1-hL\).
Indeed the eliminations for (7) apply everywhere and the remaining system has size equal to the intermediate block size plus one.

### Algebraic parameters

The series (1) has infinite radius of convergence.
An algebraic identity for \(\Phi\) would give at most polynomial growth on the positive ray by the polynomial root bound, dividing by the leading coefficient beyond its last real zero.
This contradicts positivity of every coefficient.

For the last assertion suppose \(h,v=\Phi(h)\) both algebraic, \(0<h<1\).
Over a number field containing both represent \(B_0+hB_1+vB_2\) by multiplication matrices in a rational basis.
Clear a nonzero integer denominator.
The resulting integral matrix is, up to invertible constant changes and this scalar, a direct sum over the embeddings, including the original matrix.
This is the same scalar restriction as in [C2294](Yin_C_A2294_v1.md#removing-the-coefficient-restrictions), using distinct conjugates of a primitive element.
All summands are bounded, so the original divergence would give divergence for the integral matrix by C1192 (3).
The amenable determinant bound excludes this.

## Current assessment

[Selected decision](#decision-reviewed-analytic-curve)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T09:30 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Affine determinant locus, rank, transcendence, group choices and the fixed expression for the partial sums. |
| argument | [Argument](#argument) | Marker tests, two directions of each return, linearization and the algebraic parameter exclusion. |
| dependency | [C2202](Yin_C_A2202_v1.md#decision-reviewed-amenable-periods) | Half projection under failure, shifts, bits, edge count lift and variable powers. |
| dependency | [C2296](Yin_C_A2296_v1.md#decision-reviewed-dyadic-recursion) | Enlarged permutation action and rational regular flips. |
| dependency | [C2197](Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | The independent group for coding a prescribed predicate. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Finite graph systems over the given coefficient ring. |
| dependency | [C2294](Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights) | Amenable determinant bound and restriction of algebraic scalars. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Integrable change of logarithmic quantiles under elimination. |

### Decision reviewed-analytic-curve

| Field | Value |
| --- | --- |
| date | 2026-12-29T09:33 |
| status | proved |
| reason | The weighted return to a threshold gives the coefficients, and passage through a marked interval gives each partial sum. The two eliminations in (7) keep the singular fixed blocks separate with integrable changes of logarithmic quantiles. I agree with R2266 on the exact locus, the rank ceiling and the algebraic exclusion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Affine determinant locus, rank, transcendence, group choices and the fixed expression for the partial sums. |
| argument | [Argument](#argument) | Marker tests, two directions of each return, linearization and the algebraic parameter exclusion. |
| dependency | [C2202](Yin_C_A2202_v1.md#decision-reviewed-amenable-periods) | Half projection under failure, shifts, bits, edge count lift and variable powers. |
| dependency | [C2296](Yin_C_A2296_v1.md#decision-reviewed-dyadic-recursion) | Enlarged permutation action and rational regular flips. |
| dependency | [C2197](Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | The independent group for coding a prescribed predicate. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Finite graph systems over the given coefficient ring. |
| dependency | [C2294](Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights) | Amenable determinant bound and restriction of algebraic scalars. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Integrable change of logarithmic quantiles under elimination. |
| review | [R2266](../audits/reviews/Yin_R_A2266_v1.md#finding) | Independent inspection of the construction and the complete proof with the declared inputs at their uses. |
