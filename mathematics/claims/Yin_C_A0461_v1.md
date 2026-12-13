---
author: Yin
---

# Injective determinant obstructions and uniform rates from individual nullity computations

The delegated strategy agent developed these arguments for Yin on 13 December 2026 UTC for [complex strong Atiyah](Yin_C_A0447_v1.md#statement) and [deletion of the local test](../tasks/Yin_T_A0003_v3.md#contract).
The [finite-pattern alternative](Yin_C_A0447_v1.md#statement) remains possible.
Here a jump anywhere in the class suffices for the determinant obstruction once there is a projection of trace \(1/2\).
A separate construction puts matrices of all sizes into a single spectral sample.

## Statement

Use the canonical group trace with the unnormalized matrix trace, left convolution, and the [kernel-removed convention](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) for determinant class.
All group rings below concern discrete groups.
The groups for the computability statements are finitely generated with a finite marking.
An algorithm in the word problem uses the set of words equal to the identity as oracle.
A real value is given by approximations to any requested positive rational error.
The matrix templates use words in a fixed finite list of formal generators.
A jump means failure of convergence to the nullity of the limiting marking.

* For the class allowing torsion, and also for the torsion-free class **if complex strong Atiyah fails**, the [first assertion](#any-jump-and-an-injective-matrix-of-determinant-zero) turns any jump in the class into (1), including an injective integral Gram matrix of determinant zero.
* For **either class without a failure or jump assumption**, determinant class for every injective integral Gram matrix throughout the class implies determinant class for every integral matrix throughout it.
  The converse follows by inclusion.
  This assertion need not preserve the original group.
* With the same class choices as in (1), the [uniform computation assertion](#from-individual-computability-to-uniform-spectral-bounds) gives (3) for integral matrices of all sizes from the individual computability hypothesis, and conversely.
  It includes the specified extensions for fixed complex letters, distinguishing moment rates from value computations.

## Argument

### Any jump and an injective matrix of determinant zero

Take either all finitely generated torsion-free groups **assuming failure of complex strong Atiyah**, or all finitely generated groups with torsion allowed and no additional assumption.
Suppose one fixed complex word matrix has a nullity jump in a marked limit in the chosen class.
For a bounded matrix \(T\) write \(b_T(u)=\operatorname{tr}\mathbf1_{(0,u]}(|T|)\).
There are a fixed positive integral Gram matrix template \(T\) and a fixed \(\varepsilon>0\) such that for every oracle \(X\ge_T0'\) and every \(X\)-computable sequence of rational \(0<u_j\le1\) there is a marked group \(J\) in the same class satisfying
\[
  B_J\equiv_T X,\qquad
  \nu_J(T)=0,\qquad b_{T(J)}(u_j)\ge \varepsilon\,2^{-j-2}
                                      \quad(j\ge0),                 \tag{1}
\]
where \(B_J\) is its word problem and \(\nu\) is the unnormalized nullity.
In particular \(X=0'\) and \(u_j=2^{-4^j}\) give one injective positive integral matrix of Fuglede–Kadison determinant zero.
Compared with [C448, (3)](Yin_C_A0448_v1.md#statement), no hypothesis of integrality for finitely presented torsion-free groups is needed once a jump is given.

Both classes have a finitely generated group \(P\) of word problem decidable in \(0'\) with a projection \(p\) of trace \(1/2\) in the division closure of \(\mathbb QP\).
In the torsion-free case this follows from [C414, (4)](Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections) and the failure assumption.
In the class allowing torsion take the averaging projection of the group of order two.
We use [C448, (1)](Yin_C_A0448_v1.md#the-interval-operator-with-no-free-boundary-variables) with this \(P,p\).
The same construction works for the class allowing torsion.
Indeed the two lists in the HNN construction in [C447](Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances) are free by projection to the two free generators regardless of the initial group.
The retractions onto the cyclic factors and the neighbor lists, the membership tests and the normal forms there are unchanged.
The tree argument controlling torsion can simply be omitted.
The independent lamp trace, the interval calculation, Schur inequality and final adjustment of word degree in C448 require only the projection, the word algorithms and the indicated embeddings.

By [C449](Yin_C_A0449_v1.md#statement), passage to products with the limit group and infinite cyclic groups gives a fixed integral matrix with a jump in the same class.
Take its Gram matrix \(Y\) to make it square of size \(N\).
Upper semicontinuity of nullity gives, after passing to a subsequence \(R_a\rightarrow R\), a dyadic number \(0<d<N\) and a rational \(\varepsilon>0\) such that
\[
                       \nu_{R_a}(Y)<d,\qquad \nu_R(Y)>d+2\varepsilon.
\]
Only these finite parameters and the matrix need to be fixed.
There is no oracle requirement on this jump or on its limit group.

On a fixed finite direct power of \(P\), products of copies of \(p,1-p\) on different factors give a partition into \(2^b\) equal-trace projections for any \(b\).
Choose \(b\) with \(2^bd\) integral and use diagonal blocks of sums of these projections to get a projection of size \(N\) and trace \(d\).
Its nullity is \(N-d\).
By the [Schur realization in C248 v2, (7)](Yin_C_A0248_v2.md#integer-matrices-and-countable-simultaneous-choices) and clearing denominators obtain a fixed square integral matrix \(Z\) of this nullity.

For a variable marking \(S\) take the independent product with that power of \(P\) and form \(Y(S)\oplus Z\).
Append \(N\) rows, one at a time, of the type in [C248 v2, (8)](Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar), always taking a new free cyclic factor.
That formula for the drop of nullity uses only the trivial-edge two-row identity and the infinite cyclic generator, so applies with torsion as well.
Call the resulting rectangular integral matrix \(W(S)\).
Its nullity is \(\max(0,\nu_S(Y)-d)\).
For \(0<v\le1\), intersect the sum of the singular subspace of \(Y(S)\) for \([0,v]\) and the kernel of \(Z\) with all \(N\) added row kernels.
The dimension loss is at most \(N\), and the norm of \(W(S)\) restricted to this intersection is at most \(v\).
Consequently when \(\nu_S(Y)<d\), the fixed square template \(A=W^*W\) is injective there and satisfies
\[
       b_{A(S)}(v)\ \ge\ b_{A(S)}(v^2)=b_{W(S)}(v)
                  \ \ge\ \operatorname{tr}\mathbf1_{[0,v]}(|Y(S)|)-d. \tag{2}
\]
Here \(A(S)\) denotes evaluation on the enlarged marking.
The last inequality uses the [spectral dimension comparison of C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold).

Apply the construction of C448, (1) to the template \(A\), fixing its resulting \(T\) and integer scale \(c\ge1\) **before** the sequence of markings is chosen.
Given \(u_j\), put \(v_j=u_j/c\) and take a fixed integer \(D>1\) above the uniform squared norm bound of \(Y\).
Choose \(k_j\) computably in \(X\) with \(N(1-v_j^2/D)^{k_j}<\varepsilon\).
Use the moments \(h_k(S)=\operatorname{tr}\big((I-Y(S)^*Y(S)/D)^k\big)\).
There is a marking \(S_j\) satisfying
\[
                    h_{k_j}(S_j)>d+2\varepsilon,\qquad
                    h_m(S_j)<d\ \text{for some }m.
\]
Indeed the first inequality persists on late \(R_a\) by finite word tests, and their limit moments in \(m\) give the second inequality individually.
To choose \(S_j\), search over \(m\) and the finitely many word patterns for each pair of tests.
The oracle \(0'\) decides consistency in the class and gives a path in any nonempty class by [C447](Yin_C_A0447_v1.md#word-tests-and-traces), omitting the torsion-free axiom in the unrestricted case.
This gives word problems uniformly decidable in \(X\), also for the enlarged markings by the fixed product and free product normal forms.

The second inequality gives injectivity of \(A(S_j)\).
The contribution to \(h_{k_j}\) from singular values greater than \(v_j\) is below \(\varepsilon\), so (2) gives \(b_{A(S_j)}(v_j)\ge\varepsilon\).
The \(j\)-th summand of C448, (1) gives (1) at \(u_j=cv_j\), and the nullity sum vanishes.
For the indicated sequence \(2^{-4^j}\), the integral of \(-\log t\) on \((0,1]\) against the singular-value measure is at least \(\varepsilon 2^{-j-2}4^j\log 2\) for every \(j\), hence infinite.
The positive logarithm is bounded on the spectrum.

The same method gives a separate reduction without any jump or failure assumption.
For either class, including the torsion-free one without any failure assumption, positivity of the determinant of **every injective positive integral Gram matrix** implies finiteness of the punctured logarithmic integral of **every integral matrix**.
To see this, for an individual integral matrix replace \(d\) above by its actual nullity in \([0,N]\), where \(N\) is its input size.
Here \(Y\) can be the original rectangular integral matrix since only its input size enters the added row argument.
For integral \(d\) use a diagonal zero and identity supplement of nullity \(N-d\).
For nonintegral \(d\) in the torsion-free case the matrix itself witnesses failure of strong Atiyah, so [C248 v2](Yin_C_A0248_v2.md#statement) supplies the required supplement.
In the case allowing torsion, [C248 v2, (5)–(7)](Yin_C_A0248_v2.md#a-finite-system-with-two-endpoint-conditions) gives that range directly by using for \(S\) a sum of independent copies of the order-two averaging projection.
Its kernel probability is \(2^{-b}\) for \(b\) copies, and the intervals \([4\cdot 2^{-b},5\cdot 2^{-b}]\) and their integer multiples cover every positive target as in that proof.
Take \(b\ge1\) sufficiently large for the target.
In this exact matching case \(W\) is still injective and (2) still holds, since the total nullity before adjoining rows is exactly \(N\).
The right side now equals \(b_Y(v)\).
Integrate against \(dv/v\) on \((0,1]\) as in [C448, (7)](Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds).
The supplement can change the word problem degree in this last assertion.
No inference from determinants strictly between zero and one to a jump or to a divergent individual integral is justified by these arguments.

### From individual computability to uniform spectral bounds

Use the same two choices of class as in (1), keeping the torsion-free failure assumption for the first class.
Let \(\mathsf C\) mean that each positive integral Gram matrix on each marked group in the class has nullity computable in that group's word problem, in the individual sense of [C447](Yin_C_A0447_v1.md#statement).
This is equivalent to the following uniform assertion.

For each oracle \(X\) and each sequence of markings of one length whose word problems are uniformly decidable in \(X\), there is an \(X\)-computable function \(b(A,k)\) of the entire finite integral word matrix \(A\) and precision \(k\) such that throughout the marked closure of the sequence,
\[
  0\le \operatorname{tr}\big((I-A^*A/D_A)^{b(A,k)}\big)-\nu(A)\le 2^{-k}. \tag{3}
\]
Here \(D_A\) is one plus the square of the formal coefficient sum in absolute value.
The algorithm may depend on the sequence.
In particular on the whole marked space of a given length one can take a \(0'\)-computable function, since the finite consistent patterns with one realization per pattern admit a \(0'\)-computable dense list by the word tests used above.
The converse follows by applying (3) to a constant sequence and evaluating the finitely many word tests.

In the forward direction the same conclusion holds for matrix entries polynomial over the integers in any **fixed finite tuple** of \(X\)-computable complex constants, using an \(X\)-computable strict integer squared norm bound from the formal coefficients.
Even for a tuple not computable in \(X\), \(\mathsf C\) gives a single \(X\)-algorithm for all the nullities on the sequence itself as functions of the index and formal polynomial matrix.
That last assertion concerns values only and allows finite data depending on the tuple.
It supplies neither a name for the tuple nor a convergence rate at uncomputable coefficients.

### A single sample containing all matrix sizes

First assume a group \(P\) with the half-trace projection used above has word problem computable in an oracle \(B\).
Suppose \(B\) uniformly decides the marked word problems of a sequence.
The [countable embedding of C414](Yin_C_A0414_v1.md#the-common-ambient-group) with trivial central subgroup, applied to the restricted direct sum of this sequence, gives a finitely generated group \(H\) in the class of word problem decidable in \(B\).
The markings embed by computable words, and the same proof with torsion omits just the tree fixed-point assertion.
All nullities are preserved on the original subgroups by decomposition into right cosets.

Fix a finite alphabet of coefficients in \(\mathbb CH\) consisting of zero, the two signs, the generators and inverses, and a fixed finite list of complex scalars.
Use a list \(a_1,\ldots,a_{2^l}\) with repetitions to fill out its size.
Every finite matrix with entries in the ring they generate has an effective realization with the same nullity by a rectangular matrix with one listed letter per entry.
For each signed monomial applied to an input, first copy that input to a fresh variable and then impose equations \(w=a_j v\) with fresh outputs for successive multiplications in the required order.
For each row set the sum of its distinct final variables to zero.
Empty rows impose no condition.
The resulting kernel is the graph of bounded coordinate calculations over the original kernel and has the same dimension by the coordinate inverse.
This procedure uses the formal expressions and requires no equality test on complex numbers.

Take the group
\[
  J=H\times
    \big((P^{(\mathbb Z)}\times P^{(\mathbb Z)}
                    \times (P^l)^{(\mathbb Z^2)})\rtimes\mathbb Z^2\big),
\]
where the two shifts act separately on the first two lamp lines and jointly by translation on the plane.
It is finitely generated, has word problem decidable in \(B\) by finite support, and retains torsion-freeness in the first class by projection to the shifts.
The independent translates of the projection give bits \(c_i,d_j\) on the two lines and independent uniform letter indices \(a(i,j)\) on the plane.
The index chooses a coefficient \(A_{ij}=a_{a(i,j)}\).
The [independent lamp trace argument](Yin_C_A0248_v2.md#a-finite-system-with-two-endpoint-conditions) applies verbatim by independence on the different factors and zero trace for nonzero net shift.
The trace is the expected diagonal trace at the origin.

Use two variables \(u_{ij},v_{ij}\) at each site, with three equations
\[
 \begin{split}
 d_j(u_{i,j+1}-u_{ij})&=0,\\
 v_{ij}-c_{i-1}v_{i-1,j}-A_{ij}u_{ij}&=0,\\
                      (1-c_i)v_{ij}&=0 .
 \end{split}                                                       \tag{4}
\]
These are one fixed matrix over the division closure, since the finite label indicators are products of lamp projections and complements and the neighbors are read by shifts.
Zero bits cut the horizontal and vertical lines into almost surely finite intervals.
On a rectangle of width \(n\), height \(m\), the \(u\)'s are constant down each column.
The \(v\)'s accumulate the row sums from the left and must vanish at the right boundary.
Hence the block kernel is exactly the graph over the kernel of its \(m\)-by-\(n\) letter matrix, with bounded maps in both directions for each fixed rectangle.

A particular lower left corner, size and ordered index pattern \(\omega\) have probability \(w_{mn}=2^{-n-m-2-lmn}\).
Summing over the \(mn\) possible positions of the origin gives the unnormalized block nullity once, by stationarity as in the interval calculation.
The operators split as orthogonal blocks, so their kernel projections split as well and the resulting trace is
\[
                  \sum_{m,n\ge1} w_{mn}
                         \sum_{\omega}\nu(A_\omega).                \tag{5}
\]
The inner sum runs over all \(2^{lmn}\) index patterns, keeping repetitions.
The computable tail bound is obtained by replacing every nullity by \(n\), leaving the convergent sum of \(n2^{-n-m-2}\).
A Schur realization as in [C248 v2, (7)](Yin_C_A0248_v2.md#integer-matrices-and-countable-simultaneous-choices) makes (5) one complex group-ring nullity.
For integral alphabet data it becomes one positive integral Gram nullity.
For complex data [C449, (2)](Yin_C_A0449_v1.md#statement) and \(\mathsf C\) give its \(B\)-computability, since the necessary direct powers and cyclic extensions of \(J\) stay in the class with word problems decidable in \(B\).

For \(B\)-computable letters all summands have uniform upper approximations from the trace moments.
From (5) subtract the sum with one index pattern omitted, using upper approximations and the geometric tail, then divide by its known positive weight.
This gives lower approximations uniformly in the chosen pattern.
Thus \(\mathsf C\) gives a single \(B\)-algorithm for the nullities of all the indicated matrices on the sequence.

For a fixed arbitrary complex tuple \(z\), uniform upper approximations are still available.
Put \(k_B\) equal to the field of \(B\)-computable complex numbers.
Consider the common zero set \(V\) of the polynomials over \(k_B\) vanishing at \(z\).
The ideal has finitely many generators by the [polynomial basis theorem](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs).
Fix algorithms for these finitely many coefficients, making \(V\) effectively closed in \(B\).
Fix a \(B\)-computable sequence Zariski dense in \(V\) by the [finite charts of C446](Yin_C_A0446_v1.md#an-algebraic-set-given-by-its-open-complement).
Each matrix rank sublevel at a rational threshold in the variables \(z\) is algebraic and effectively closed in \(B\) by [C446, (3)](Yin_C_A0446_v1.md#all-ranks-on-fixed-supports) and polynomial substitution.
Such a sublevel is defined over \(k_B\).
Indeed if nonempty it has a Zariski dense set of \(k_B\)-points by the same chart argument.
In each degree, vanishing on those points is a system of linear equations over \(k_B\) of finite column size, hence equivalent to a finite subsystem with solution space spanned over \(\mathbb C\) by vectors over \(k_B\).
Thus every sublevel containing \(z\) contains \(V\).
The rank at \(z\) is consequently the maximum over \(V\) and the supremum along its fixed dense sequence.
The ordinary lower moment approximations to those ranks give a uniform lower approximation to rank at \(z\), as needed for (5).
Only the chart data for \(V\) enter the algorithm, regardless of the number of matrices.

### A simultaneous choice of possible slow samples

Here is the basis argument used to pass from values on a list to (3).
Every nonempty effectively closed subset relative to \(X\) of binary sequence space has a member \(Z\) such that every total function computable in \(B=X\oplus Z\) is bounded pointwise by an \(X\)-computable function.
For attribution see the hyperimmune-free basis theorem of Jockusch and Soare as stated in [Hirschfeldt, Slicing the Truth, Theorem 3.13, p. 31](https://www.math.uchicago.edu/~drh/Papers/Papers/rm.pdf#page=31).
The attribution uses the [statement and definition in the author manuscript](../literature/pdf/Hir14--author.pdf#page=31), without a review of the original proof.
Its subtitle and pagination differ from those of the published book.
For the required relative form, start with the given class and consider each oracle program in turn.
If for some input a member makes the program diverge, restrict to this nonempty closed subclass, still effectively closed relative to \(X\) with the finitely many past choices as constants.
Otherwise on each input the halting cylinders cover the current class.
A finite such cover together with finitely many enumerated complement cylinders covers binary sequence space by compactness, and a finite cover is decidable by subdivision.
Search in \(X\) for one and use the largest output as a bound.
The nested nonempty classes have a common member and every total program there has the required bound.

Fix the sequence and the tuple of \(X\)-computable coefficients for (3).
Enumerate \(X\)-programs with inputs \((e,A,k)\), where \(A\) is any formal matrix in the fixed syntax.
Introduce a marked group coordinate \(S_{e,A,k}\) for each triple, always required to lie in the chosen class.
If program \(e\) on this triple returns an index \(b\), search among the given sequence and over \(m\) for a strict witness
\[
                           h_b(S)-h_m(S)>2^{-k},                   \tag{6}
\]
using that matrix and its norm bound.
Here the moments start at zero.
These searches are effective in \(X\) by strict comparisons.
On a first success require \(S_{e,A,k}\) to equal the indicated marking.
All these constraints together define a nonempty effectively closed class relative to \(X\).
Indeed one only enumerates forbidden bits on each success, and without success that coordinate is unrestricted within the class of groups.

In the torsion-free case adjoin one more coordinate from a fixed nonempty successful class in [C414, (3)](Yin_C_A0414_v1.md#the-spectral-tests).
Its existence follows from failure of strong Atiyah, and its finite index is fixed without any search for success.
Apply the preceding basis argument to all coordinates together.
The selected sequence has word problems uniformly decidable in \(B\).
The extra coordinate has a nullity \(\alpha\in[1/2,65/128]\) computable in \(B\) by \(\mathsf C\).
The selected-case construction in [C414, (4)–(5)](Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections) now gives the required \(P,p\) with word problem decidable in \(B\).
Indeed after choosing the coordinate, the only extra numerical input there is an approximation algorithm for \(\alpha\), used to select the overlapping expansion.
In the class with torsion use the order-two seed directly.

By (5) the nullities at the selected coordinates are uniformly computable in \(B\).
Find in \(B\) an index for each triple where the moment error on that coordinate is strictly below \(2^{-k}\).
Take an \(X\)-computable pointwise majorant of this total function, with index \(e_0\).
Use the majorant on \((e_0,A,k)\) as \(b(A,k)\).
A success in (6) would have put a witness at this very coordinate, contradicting monotonicity and the majorant.
Hence throughout the given sequence \(h_{b(A,k)}-h_m\le2^{-k}\) for every \(m\).
Each inequality passes to the marked closure by continuity of the two finite moments.
Letting \(m\) tend to infinity proves (3).

### Limits of the obstruction

For the uniform value assertion on the original sequence with arbitrary fixed complex letters, apply the same basis argument just to the extra seed coordinate and use (5) with the resulting \(B\), taking \(B=X\) in the class allowing torsion.
To obtain an algorithm in \(X\) itself, fix the charts for \(V\) above using \(k_X\) and the original sequence, so the upper approximations to every nullity are already uniform in \(X\).
The \(B\)-algorithm can supply an index where these upper approximations err by less than any requested positive tolerance.
Use a decreasing upper approximation and take an \(X\)-computable majorant of this index function as before.
This proves the claimed \(X\)-computability of the values.
A rate for the moments themselves is only asserted in (3) at computable coefficients.

The question of a failure of (3) arose from [C447](Yin_C_A0447_v1.md#continuity-when-projections-can-be-recovered), where uniform convergence is obtained separately for each fixed matrix.
On 13 December 2026 UTC the delegated strategy agent compared the local proofs and searched public literature on marked group rank approximation, determinant class, sequential computability, effective moduli and the hyperimmune-free basis theorem.
The inspected basis statement supplies attribution for the direct proof above.
The bounded search did not supply a marked jump or a failure of the uniform rate for an actual class of the required markings.
In particular varying the support and coefficients of examples with small determinants as in [C434](Yin_C_A0434_v1.md#statement) does not by itself contradict (3).
A sequence with no such rate would obstruct \(\mathsf C\) even if every fixed nullity function were continuous.
In the torsion-free branch under failure of strong Atiyah this would exclude complete deletion by [C446](Yin_C_A0446_v1.md#statement).

## Assessment history

### Decision uniform-nullities

| Field | Value |
| --- | --- |
| date | 2026-12-13T08:34 |
| status | open |
| reason | The jump implication, determinant-class comparison, oracle uniformity and coefficient assertions await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both classes, jump and injective determinant implications, unconditional comparison for the full class, and uniform rates and values with each coefficient hypothesis. |
| argument | [Proof](#argument) | Whole argument including (1)–(6), torsion alternative, exact supplement, changing groups, rectangular samples, arbitrary fixed letters, the relative basis argument and diagonalization. |
| dependency | [Determinant convention](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Exclusion of zero from the singular value integral. |
| dependency | [Embedding and rational seed](Yin_C_A0414_v1.md#the-common-ambient-group) | Embedding a countable group with word oracle, including the version ignoring torsion control. |
| dependency | [Spectral tests](Yin_C_A0414_v1.md#the-spectral-tests) | Nonempty effectively closed seed class and the given interval. |
| dependency | [Half projection](Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections) | The construction at an oracle deciding the selected word problem and computing the selected nullity. |
| dependency | [Rank jumps](Yin_C_A0447_v1.md#word-tests-and-traces) | Effective closed sets of markings, paths, consistency and moment tests. |
| dependency | [Prescribed distances](Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances) | Retractions and word algorithms in the torsion variant of the interval construction. |
| dependency | [Interval operator](Yin_C_A0448_v1.md#the-interval-operator-with-no-free-boundary-variables) | Construction (1) including positivity, uniform scale, word problem degree adjustment and the altered group class. |
| dependency | [Spectral estimate](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Variational inequality for the subspace below a singular value threshold. |
| dependency | [Punctured integral](Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) | Integration by the small positive spectral mass. |
| dependency | [Integral realization](Yin_C_A0248_v2.md#statement) | Full range of nullities under failure, in the torsion-free case. |
| dependency | [Lamps](Yin_C_A0248_v2.md#a-finite-system-with-two-endpoint-conditions) | Independent translates and trace formula, and the unrestricted construction of supplementary nullities. |
| dependency | [Schur realization](Yin_C_A0248_v2.md#integer-matrices-and-countable-simultaneous-choices) | Formula (7), interval coverage by block sums, preservation of nullity and clearing integer denominators. |
| dependency | [Free rows](Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) | Formula (8) for dropping one unit of nullity, including the case allowing torsion. |
| dependency | [Coefficient reduction](Yin_C_A0449_v1.md#statement) | An integral jump in the respective class and computation of one complex nullity using a Gram nullity. |
| dependency | [Polynomial basis theorem](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Finite generation over the field of complex numbers computable relative to the given oracle. |
| dependency | [Charts and rank sets](Yin_C_A0446_v1.md#an-algebraic-set-given-by-its-open-complement) | Dense computable points, also in the rank sublevels of (3) there. |
| dependency | [Deletion and computation](Yin_C_A0446_v1.md#statement) | Implication for complete deletion on torsion-free groups. |
| support | [Hyperimmune-free basis theorem](../literature/pdf/Hir14--author.pdf#page=31) | Hirschfeldt's author manuscript, p. 31, Theorem 3.13 for attribution, with the relative assertion proved here. |
| support | [Small determinants](Yin_C_A0434_v1.md#statement) | Distinguishing small values with changing supports from failure of a uniform rate. |
| support | [Earlier conditional obstruction](Yin_C_A0448_v1.md#statement) | Earlier hypothesis on finitely presented torsion-free groups. |
| support | [Earlier continuity](Yin_C_A0447_v1.md#continuity-when-projections-can-be-recovered) | Comparison to earlier rates at separate matrices. |

### Decision reviewed-uniform-nullities

| Field | Value |
| --- | --- |
| date | 2026-12-13T08:42 |
| status | proved |
| reason | The independent review verifies both supplements, the case allowing torsion, the rectangular trace formula, the oracle and coefficient quantifiers and all spectral assertions. The determinant-class comparison is unconditional within each whole class. In the torsion-free case the jump implication and the forward uniformity proof use the stated failure assumption. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both classes, jump and injective determinant implications, unconditional comparison for the full class, and uniform rates and values with each coefficient hypothesis. |
| argument | [Proof](#argument) | Whole argument including (1)–(6), torsion alternative, exact supplement, changing groups, rectangular samples, arbitrary fixed letters, the relative basis argument and diagonalization. |
| dependency | [Determinant convention](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Exclusion of zero from the singular value integral. |
| dependency | [Embedding and rational seed](Yin_C_A0414_v1.md#the-common-ambient-group) | Embedding a countable group with word oracle, including the version ignoring torsion control. |
| dependency | [Spectral tests](Yin_C_A0414_v1.md#the-spectral-tests) | Nonempty effectively closed seed class and the given interval. |
| dependency | [Half projection](Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections) | The construction at an oracle deciding the selected word problem and computing the selected nullity. |
| dependency | [Rank jumps](Yin_C_A0447_v1.md#word-tests-and-traces) | Effective closed sets of markings, paths, consistency and moment tests. |
| dependency | [Prescribed distances](Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances) | Retractions and word algorithms in the torsion variant of the interval construction. |
| dependency | [Interval operator](Yin_C_A0448_v1.md#the-interval-operator-with-no-free-boundary-variables) | Construction (1) including positivity, uniform scale, word problem degree adjustment and the altered group class. |
| dependency | [Spectral estimate](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Variational inequality for the subspace below a singular value threshold. |
| dependency | [Punctured integral](Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) | Integration by the small positive spectral mass. |
| dependency | [Integral realization](Yin_C_A0248_v2.md#statement) | Full range of nullities under failure, in the torsion-free case. |
| dependency | [Lamps](Yin_C_A0248_v2.md#a-finite-system-with-two-endpoint-conditions) | Independent translates and trace formula, and the unrestricted construction of supplementary nullities. |
| dependency | [Schur realization](Yin_C_A0248_v2.md#integer-matrices-and-countable-simultaneous-choices) | Formula (7), interval coverage by block sums, preservation of nullity and clearing integer denominators. |
| dependency | [Free rows](Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) | Formula (8) for dropping one unit of nullity, including the case allowing torsion. |
| dependency | [Coefficient reduction](Yin_C_A0449_v1.md#statement) | An integral jump in the respective class and computation of one complex nullity using a Gram nullity. |
| dependency | [Polynomial basis theorem](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Finite generation over the field of complex numbers computable relative to the given oracle. |
| dependency | [Charts and rank sets](Yin_C_A0446_v1.md#an-algebraic-set-given-by-its-open-complement) | Dense computable points, also in the rank sublevels of (3) there. |
| dependency | [Deletion and computation](Yin_C_A0446_v1.md#statement) | Implication for complete deletion on torsion-free groups. |
| support | [Hyperimmune-free basis theorem](../literature/pdf/Hir14--author.pdf#page=31) | Hirschfeldt's author manuscript, p. 31, Theorem 3.13 for attribution, with the relative assertion proved here. |
| support | [Small determinants](Yin_C_A0434_v1.md#statement) | Distinguishing small values with changing supports from failure of a uniform rate. |
| support | [Earlier conditional obstruction](Yin_C_A0448_v1.md#statement) | Earlier hypothesis on finitely presented torsion-free groups. |
| support | [Earlier continuity](Yin_C_A0447_v1.md#continuity-when-projections-can-be-recovered) | Comparison to earlier rates at separate matrices. |
| dependency | [Two-row identity](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Formula (4) over the trivial edge also for vertex groups with torsion. |
| dependency | [Rank sets](Yin_C_A0446_v1.md#all-ranks-on-fixed-supports) | Algebraic rank sublevels, effective closedness and lower approximations under polynomial substitution. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0403_v1.md#uniform-nullities) | All assertions, proof and inputs, including the two coefficient regimes, conditional use of a half projection and limits of the method. |

## Current assessment

[Selected decision](#decision-reviewed-uniform-nullities)
