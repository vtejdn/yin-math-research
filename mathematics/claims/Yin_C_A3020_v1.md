---
author: Yin
---

# All nonpositive upper semicomputable logarithms on one conjugation orbit

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I studied on 2 January 2027 UTC which values remain possible when every finite test can be computed.
[C1235](Yin_C_A1235_v1.md#binary-digits-of-a-determinant) supplies an interval of nonnegative logarithms and every computably enumerable Turing degree on a solvable group.
[C3018](Yin_C_A3018_v1.md#a-single-orbit) allows an enumerable set of positions to have infinite loss.
Here arbitrarily large **finite** losses with effective values allow an exact prescription, including an infinite loss as a limit.

## Statement

### Values and groups

Use left convolution of square matrices over integral group rings and the log integral \(\mathcal P\) over strictly positive singular values in the regular trace summed on matrix diagonals.
In particular \(\mathcal P(0)=0\).

**Definition.**
An upper semicomputable value in \([-\infty,\infty)\) is a limit of a computable nonincreasing sequence of rational numbers.
For a family of such values uniformity means the approximations are computable jointly in the index and the stage.
Use nondecreasing rational approximations for lower semicomputability, with \(+\infty\) allowed.

The range of \(\mathcal P\) over the integral matrices on finitely generated groups with decidable word problem is exactly the set of upper semicomputable values in \([-\infty,\infty)\).
The same range is already obtained on **one finitely presented group with decidable word problem**, on injective scalar squares \(u^*u\) with \(u\) in its integral group ring.
Equivalently the range of the determinants themselves is all nonnegative finite upper semicomputable numbers.

### A fixed template and effective indices

There is one finitely generated group \(J\) with decidable word problem and with all torsion of order dividing two.
There are fixed \(s,x\in J\) generating a free group of rank two.
Write \(x_e=s^e x s^{-e}\) for \(e=0,1,\ldots\).
There are fixed integral templates on this group giving three families of injective evaluations \(F_e\).

* \(W_e=u_e^*u_e\) is a scalar square with \(u_e\) a fixed word polynomial in \(x_e\) and fixed labels.
* \(Z_e=D x_e-A\) is a scalar with fixed positive integer \(D\) and fixed integral \(A\), with \(x_e\) outside the support of \(A\).
* \(M_e=M_*-e_i x_e e_j^*\) has \((M_*)_{ij}=0\) and at most three signed terms per row and per column, counting multiplicity.

In each case \(\mathcal P(F_0)>0\).
For each of the three families, **every** upper semicomputable value in \([-\infty,0]\) occurs at some \(e\ge1\).
Given a program for the decreasing approximation one can compute such an index without knowing whether the value is finite.
The index may be required to exceed any given integer.
In particular this realizes every uniform sequence of these values on a computable increasing subsequence, separately for each family.
The absolute coefficient sums are bounded throughout each entire orbit.

For each family the set of \(e\) giving a finite logarithm is \(\Sigma^0_2\)-complete under computable many-one reductions.
This means it can be written \(\{e:\exists n\,\forall t\,R(e,n,t)\}\) with a decidable predicate, and every set of this form reduces to it by a total computable map.
There is also a computable subsequence with finite computable logarithms tending to minus infinity and with some positive inverse moment of \(|F_e|\) at each index, without requiring the same exponent.

The three families embed simultaneously into either of the following finitely presented groups.

1. One can retain the restriction on torsion orders.
2. One can require decidability of the word problem in the whole ambient group.

No simultaneous assertion about these two ambient properties is required.
The construction uses involutions and does not settle the torsion-free questions.

### Convergence and the observed integers

For any prescribed computable integer function \(l(e)\ge e\) on positive indices, the construction can satisfy the following assertions too.
In each family, through length \(l(e)\) all identity tests in the fixed template labels and its variable agree at \(e\) and at zero.
This list uses \(x_e\) as one label and does not include \(x,s\) as additional fixed labels.
For the scalar squares one has, with the scalar group trace \(\tau\),
\[
                  |\tau f(W_e)-\tau f(W_0)|\le 2^{-l(e)}
                      \qquad (|f|\le1,\ f\text{ Borel}).             \tag{1}
\]
For each family, using common parameters for the [integer observations of C3015](Yin_C_A3015_v1.md#a-single-positive-integer), all \(M_{N,q}(F_e;m)\) are computable and agree with those at zero through \(N=l(e)\) for all \(q\ge2\) and every permitted \(m\).
For the positive scalars, at all lengths,
\[
           |R_{N,q}(W_e;m)-R_{N,q}(W_0;m)|
                       \le 2^{1-l(e)}\sqrt{N/m}.                      \tag{2}
\]

## Argument

### Approximation from above and a supply of finite losses

For the necessity use [C466 (2)](Yin_C_A0466_v1.md#a-rational-logarithm-approximation).
For \(B\) take an integer \(M\ge1\) at least the square of its coefficient sum in absolute value.
On \([0,M]\) the rational polynomials of that calculation decrease to the logarithm with value zero assigned at zero.
Their summed traces on \(B^*B\), divided by two, give the desired decreasing rational approximations by monotone convergence after subtracting from the first polynomial.
Each is computable by the word problem.
This also gives the uniform statement on any computable list of inputs, with no hypothesis on their kernels.

Use [C3019 (2)](Yin_C_A3019_v1.md#a-computable-correction) to fix a template \(Y\) and a sequence of marked groups \(Q_i\), \(i\ge0\), with uniformly decidable word problems.
Write \(Y_i=Y(Q_i)\) and \(b_i=\mathcal P(Y_i)\).
The \(b_i\) are finite uniformly computable reals tending to minus infinity.
Every \(Y_i\) is injective and has some positive inverse moment.
The groups have only torsion of order dividing two.
Pass to the subgroup generated by each marking.
Put \(a_i=b_0-b_i\), so \(a_0=0\) and the computable sequence \(a_i\) is unbounded above.

### Allocating the terms of a series

Let \(r_e\), \(e\ge1\), run through a uniform list of all lower semicomputable values in \([0,\infty]\).
Use as stage \(t\) approximation \(r_{e,t}\) the maximum of zero and the rational outputs of program \(e\) through \(t\) steps, ignoring invalid outputs.
Take an ordinary program encoding including arbitrary unused padding, so an enumerating program can effectively be given an arbitrarily large index.
Reserve index zero for \(r_0=0\).

For any computable lower cutoff \(h(e)\ge0\) there is a computable table \(i(e,n)\) for \(e,n\ge0\), zero in row zero and at \(n\le h(e)\), with
\[
                        \sum_{n\ge0}2^{-n-2}a_{i(e,n)}=r_e .         \tag{3}
\]
Every allocated summand is nonnegative.
To construct a row, start with sum \(S=0\).
At stage \(t\) estimate \(u=r_{e,t}-S\) to absolute error \(2^{-t-4}\).
If the estimate is at most twice this tolerance do nothing.
Otherwise \(u>0\).
Search by simultaneous approximation for \(i\) and \(n\) with \(n\) larger than \(h(e),t\) and every previously selected position, such that
\[
                       u/4<2^{-n-2}a_i<3u/4.
\]
There is always such a pair, since \(a_i\) can be arbitrarily large and halving a value just reaching or exceeding the upper endpoint keeps it above the lower endpoint.
Use strict tests in a dovetailed search over the pairs.
Assign \(i\) at this \(n\) and add the indicated term to \(S\).
No later stage can change this assignment.
All unassigned positions use zero.
The entry at \(n\) is computable by processing through stage \(n\), regardless of future program outputs.
The sum never exceeds the current approximation.
If its limit were finite and strictly less than \(r_e\), the gaps would eventually be bounded below by a positive constant.
Every such sufficiently late stage would then add a fixed positive minimum amount, a contradiction.

We shall include an additional row for each positive integer \(j\) with **only one** nonzero assignment, beyond the cutoff, of weight times \(a_i\) greater than \(j\).
Use for instance the even positive indices for these rows and the odd indices for the universal program list, relabeling \(r_e\) at the extra rows by the actual sums.
This is computable by strict search, with the same uniform lower approximation property.
Hereafter (3) uses this combined table.
The cutoffs will be specified after fixing the templates, which do not depend on the entries of the table.

### Putting the table on conjugates

For each marked group use the [pair presentation of C447](Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances).
The two generators of \(V(Q)\) recover the marking of \(Q\) by words depending only on the list length.
There is a retraction onto either of the two infinite cyclic groups killing the other generator.
The word algorithm is uniform in that for \(Q\).
As in [C1114](Yin_C_A1114_v1.md#groups-and-word-problems), these arguments still work with torsion.
Each torsion element is conjugate into a vertex group in a free product, amalgam or HNN extension, by the [normal form and tree argument of C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words).

Use the two lists \(X_p,Y'_q\) for \(p,q\in\mathbb Z^2\) of the [two-coordinate construction of C2174](Yin_C_A2174_v1.md#two-decisions-at-one-interval-length).
At a pair with \(p-q=(e,-n)\), \(e,n\ge0\), use \(V(Q_{i(e,n)})\).
Use \(V(Q_0)\) at all other differences.
There are no other relations.
For any finite sublists the successive amalgams in C2174 give the presentation on just those sublists with the specified pair groups embedded.
The inclusions under enlarging the sublists are injective, since adjoining a vertex amalgamates the incident groups along its cyclic group and then joins the old diagram along a free retract on its neighbors.
Membership and rewriting at each join use the retractions and the word algorithms on the factors.
Thus also in the union each finite diagram embeds with its own word test.
Adjoin the two commuting shifts \(s,v\) of the indices in the positive coordinate directions.
Write \(x=X_{(0,0)},\ y=Y'_{(0,0)}\).
This gives a finitely generated group with decidable word problem by collecting the shifts, and all torsion orders divide two.
At
\[
                        x_e=s^e x s^{-e},\qquad y_n=v^n y v^{-n}
\]
the pair gives the designated copy of \(Q_{i(e,n)}\).

The pair \(s,x\) is free since the elements \(X_{(j,0)}\) form a free list shifted by \(s\).
There is a retraction onto this free pair, sending \(X_{(j,k)}\) to \(s^j x s^{-j}\) and killing \(v\) and every \(Y'_q\).
Adjoin a stable letter \(d\) fixing \(s\) and inverting \(x\) on this subgroup.
This is an HNN extension with both associated subgroups the free retract, so membership, rewriting and the word problem are decidable by the same normal form.
It still has only torsion of order dividing two and now \(d x_e d^{-1}=x_e^{-1}\).
Also the retraction followed by counting \(x\) modulo two extends with \(d\) killed.
It takes each \(x_e\) to the nonidentity while killing \(y,v,d\).

### The exact average

Evaluate \(Y\) on the recovered words at \(x_e,y_n\), and linearize by the [multiplication equations of C447](Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances).
With one variable for each successive multiplication, use the forward letter on the new variable to implement an inverse.
The additional triangular block has signed group elements on its diagonal.
Up to row permutations this yields fixed integral matrices \(A_0,A_1,A_2\) of size \(p\) with
\[
               B_{en}=A_0+x_e A_1+y_n A_2,\qquad
               \mathcal P(B_{en})=b_{i(e,n)} .
\]
Indeed the Schur complement has the original log by subgroup inclusion.
The pivots and block shears have log zero by [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
All these matrices are injective.

Take the product with \(C_2\wr\mathbb Z\), using restricted lamps with fair bit projection \((1+g)/2\) at the origin.
Use [C448 (6)](Yin_C_A0448_v1.md#the-interval-operator-with-no-free-boundary-variables) with this projection as in [C1114 (7)](Yin_C_A1114_v1.md#one-group-and-all-scales).
For the bit \(\sigma_k\) at edge \(k\) of the line, the square operator \(U_e\) has outputs
\[
\begin{split}
   &\sigma_k(\xi_{k+1}-v\xi_k)
              +(1-\sigma_k)((A_0+x_e A_1)\xi_k+A_2\eta_k),\\
   &\sigma_k(\eta_{k+1}-v\eta_k)
              +(1-\sigma_k)(\eta_{k+1}-y\xi_{k+1}).
\end{split}
\]
These are rational group-ring equations of size \(2p\), with denominator two.
All intervals of edges with bit one are finite almost surely.
At an interval with \(n\) such edges and \(n+1\) vertices use the rightmost \(\xi\) as input.
Solve for the earlier \(\xi\)'s backwards with pivots \(-v\), then solve for the first \(\eta\) by the left boundary condition and all the remaining \(\eta\)'s forwards with identity pivots.
The remaining right boundary row is \(B_{en}\) since the last \(\eta\) is \(v^n y v^{-n}\) times the last \(\xi\).
This includes \(n=0\).
Thus the interval block has zero kernel and log \(b_{i(e,n)}\).

The summed law for \(|U_e|\) is the sum of those interval laws with weights \(2^{-n-2}\), since each possible position of the origin in such an interval has that probability.
This counts the full interval trace once, without an extra length factor, by the independent lamp representation in C448.
The norms are bounded by the fixed expression, so positive log parts are summable since \(\sum_n (n+1)2^{-n-2}=1\).
Integrate the negative parts by nonnegative summation.
This proves injectivity and gives
\[
                     \mathcal P(U_e)=b_0/2-r_e .
\]
For a fixed even positive integer \(L\) sufficiently large put \(V_e=L U_e\), so
\[
                    \mathcal P(V_e)=b-r_e,\qquad
                    b=2p\log L+b_0/2>0 .                             \tag{4}
\]
One finds \(L\) effectively since \(b_0\) is computable.

On any row with only finitely many assignments the interval endpoint matrices \(B_{en}\) have just finitely many singular laws, since their marked pair groups are fixed for each \(i\).
Each has an inverse satisfying [C3019 (3)](Yin_C_A3019_v1.md#bounds-for-the-inverses-of-the-fixed-expressions), by the bounded linearization and the finite-input assertion there.
For clarity this implies a positive inverse moment even **after** the interval average.
On an interval, the preceding solve writes its inverse as
\[
                          F_n+G_n B_{en}^{-1} H_n .
\]
Here \(F_n\) solves the propagation and left boundary with the last input zero.
The column \(G_n\) propagates the last input, and \(H_n\) subtracts the contribution of the particular solution from the right boundary data.
Each bounded map has norm at most \(C(n+1)\), since each propagated component adds at most \(2(n+1)\) unitary translates of components of the given errors, with the fixed boundary coefficients in the last step.
This bound follows also by Cauchy–Schwarz on the sum of components and then summing their squared output norms.
If \(R\ge2C(n+1)\), cutting \(B_{en}^{-1}\) at \(R/(2C^2(n+1)^2)\) leaves interval inverse norm at most \(R\) on the inverse image under \(H_n\) of the retained subspace.
The codimension is at most the discarded trace.
For smaller \(R\) use the total trace \(2p(n+1)\).
Together these bounds give \(C'(n+1)^{2a+2} R^{-a}\) for the trace above \(R\ge1\), where \(a>0\) is a common exponent for the finite list and constants may depend on the row.
Indeed when the endpoint cutoff is below one use its total trace \(p\).
The exponential weights give the required power bound on the averaged inverse law.

### Three fixed families

Use the [character matrix units of C3017](Yin_C_A3017_v1.md#common-operations) for \(2p\) coordinates and a fixed power of two \(D_0>2p\).
In a new independent factor write \(f=\Phi(I_{2p})\) and put
\[
                  u_e=D_0(1-f+\Phi(V_e)),\qquad W_e=u_e^*u_e.
\]
This is an integral construction with injective output and
\[
                 \mathcal P(W_e)=2\log D_0+\frac{2}{D_0}(b-r_e).
\]
On the complementary projection \(u_e\) is a fixed scalar.
On the other projection the law scales by \(1/D_0\) in trace.
The positive inverse moment property when asserted passes to the square by halving the exponent.

Use [C3017 (1)–(3)](Yin_C_A3017_v1.md#two-forms-of-a-single-term) on \(V_e\) with \(x_e\) the variable and \(d\) the reversing element, using separate new factors.
These give \(M_e,Z_e\), preserving existence of an inverse moment.
The map counting \(x\) modulo two kills all the fixed labels, extending trivially on the lamp factor, so the scalar term is disjoint from the fixed support.
Take the direct product with all these auxiliary groups to obtain \(J\).
The word algorithms, finite generation and torsion assertion pass to the product.
Each family now has
\[
                 \mathcal P(F_e)=b_F-c_F r_e                         \tag{5}
\]
with positive computable \(b_F\) and positive rational \(c_F\), known from (4) and the formulas above.
This proves the assertion about the extra rows, by \(r_{2j}>j\).

For a target \(p_*\le0\) specified from above, the required value \((b_F-p_*)/c_F\) is lower semicomputable uniformly in the program.
Take running maxima with zero of rational lower bounds using the decreasing approximations and successively accurate lower bounds for \(b_F\).
The program list yields the required indices including arbitrarily large ones.
For the complexity assertion, as in the [program reductions of C2174](Yin_C_A2174_v1.md#the-two-recognition-obstructions), finiteness of an upper semicomputable log is a \(\Sigma^0_2\) condition since all its approximations must exceed some common negative integer.
Conversely for any predicate \(\exists n\,\forall t\,R(j,n,t)\) as in the statement, at stage \(s\) take the least \(n\le s\) passing the tests through \(s\), or \(s+1\) if there is none.
These values are nondecreasing and bounded exactly when the predicate holds.
Enumerate them as approximations to \(r_e\) with \(j\) in the program.
This gives a computable many-one reduction by (5).

### Two ambient choices and the full range

The group \(J\) is recursively presented by enumerating the trivial words using its word algorithm.
For the first ambient choice apply [Chiodo, Theorem 2.2, p. 3](../literature/pdf/Chi14--arxiv-v4.pdf#page=3) at the [scope used in C1114](Yin_C_A1114_v1.md#spectral-type-and-presentation).
For the second use [Wagner, Theorem A (1), (5), p. 1](../literature/pdf/Wag24--arxiv-v2.pdf#page=1).
I checked the latter theorem in the 4 March 2026 preprint, with the [inspection scope recorded here](../audits/literature/Wag24/readme.md#yin), and accept the statement without a proof audit.
Finite generation and a recursive presentation give the embedding, and decidability in \(J\) gives decidability in this ambient group.
Both choices preserve the entire measured families by right coset decomposition.
For either one the images of the fixed finite lists of generators can be represented by fixed words, so computing an index and the corresponding input needs no uniform algorithm for producing embeddings.

For any upper semicomputable \(p_*\) with an arbitrary finite upper bound, take a positive integer \(k'\) with \(2\log k'\) greater than that bound.
Use \(W_e\) at target \(p_*-2\log k'\) and multiply \(u_e\) by \(k'\).
This gives an injective scalar square with exactly the desired logarithm, including at minus infinity.
Conversely all integral matrices on the second ambient group fall under the approximation argument.
Exponentiation takes decreasing approximations to decreasing computable real bounds, which can be replaced by rational upper bounds with decreasing errors and running minima.
For a nonnegative upper semicomputable target determinant take decreasing positive rational upper approximations tending to it, adding \(2^{-n}\) at stage \(n\) if necessary, and apply the same procedure to their logarithms.
At determinant zero these converge to minus infinity.

### Making all short tests agree

In testing the templates, use the displayed moving conjugate as one label.
In the part built from the table they use only \(x_e,y,v,d\), with \(d\) used for the scalar with one varying term.
Write \(w\ge1\) for an upper bound on the formal lengths of their monomials in these and the independent labels.
Choose an integer \(m_e\ge 8w l(e)\).
Before adding \(d\), any word in \(x_e,y,v\) of length at most \(m_e\) can be tested using only the two lists with coordinates
\[
                       (e,k),\ (0,k'),\qquad |k|,|k'|\le m_e ,
\]
respectively.
Indeed collect all powers of \(v\) and use the finite diagram on just those vertices.
The relevant differences have second component of absolute value at most \(2m_e\).
When \(h(e)\ge 2m_e\) the marked pair groups in that entire diagram are those of row zero.
Thus the word tests agree.

To reduce pinches involving \(d\) use the retraction onto \(\langle s,x\rangle\) described above.
For an intervening word in \(x_e,y,v\) its retraction is the word obtained by retaining just the \(x_e^{\pm1}\) letters.
Equality to it can be checked in the same finite diagram, since appending the inverse of that retraction adds no shifts.
If equality holds replace the pinch by the inverted power of \(x_e\), with no increase of length.
The normal form therefore gives the same answer in the two rows.
The independent factors do not affect this argument.
This proves the asserted agreement of the identity tests.
The bound \((4N-2)w\) for the words in the needed odd moments at \(N\ge1\), as in [C3018](Yin_C_A3018_v1.md#agreement-and-precision), now gives agreement of the integers.
Their computability has the same proof since the word algorithm is available and the additional tests in the marker groups involve only infinite cyclic subgroups.

For the comparison of the scalar squares, all interval blocks through \(n=h(e)\) have identical laws to the corresponding blocks at zero.
To see this also for the propagation terms, write the input at position \(l\) of an interval, \(0\le l\le n\), by the common change of coordinates \((\xi_l,\eta_l)=v^{l-n}(\xi_l',\eta_l')\).
Multiply each propagation row by the inverse of its next-site multiplier and the left boundary row by \(v^n\).
The resulting rows are successive differences and the two boundary rows with labels \(y_n,x_e\).
Their law depends only on the designated marked pair.
Each whole block has mass \(2p(n+1)\).
Consequently the difference against any test bounded by one on the singular values of \(U_e,U_0\) is at most
\[
                            4p\sum_{n>h(e)}(n+1)2^{-n-2}.
\]
Enlarge \(h(e)\) computably so this is at most \(2^{-l(e)}\), using the geometric tail.
The first choice of templates is unaffected, since all the data up to the input of the interval construction came from the fixed sequence, and the empty row has no nonzero assignments.
Passing to the scalar square by dilation, the independent character projection and squaring gives (1).
The [two-eigenvalue estimate of C3018](Yin_C_A3018_v1.md#agreement-and-precision) uses a test bounded by \(2\sqrt{N/m}\) on this scalar, proving (2).

## Current assessment

[Selected decision](#decision-reviewed-value-range)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T04:22 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact value classification with decidable word problem, universal nonpositive logarithms and the complexity of finiteness on three fixed families. Arbitrarily long prescribed agreement of identity and coefficient tests. |
| argument | [Argument](#argument) | Effective allocation of finite losses to indices of a geometric series, the two-coordinate amalgams, exact interval determinant, shared group label and two alternative finite presentations. |
| dependency | [C3019](Yin_C_A3019_v1.md#statement) | The fixed template with unbounded computable finite losses, some positive inverse moment at each marking, and the power tail estimates for sums and products. |
| dependency | [C466](Yin_C_A0466_v1.md#decision-reviewed-finite-tests) | Rational decreasing approximations to the logarithm with zero omitted. |
| dependency | [C3017](Yin_C_A3017_v1.md#decision-reviewed-moving-term) | Finite character matrix units, two single-term constructions, log constants and preservation of inverse moments. |
| dependency | [C2174](Yin_C_A2174_v1.md#decision-reviewed-injectivity-orbit) | Two-coordinate diagram with prescribed pair embeddings and the program index construction. |
| dependency | [C447](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | The pair presentation and its uniform normal form, the cyclic retractions and the fixed words. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | The tree argument for torsion in amalgams and HNN extensions, and the cited normal forms. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | The square system on finite intervals, its boundary conditions and the summed regular trace. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Use of the actual order-two lamp and normal form algorithms without requiring torsion-freeness. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | The ordinary logarithm on injective systems and elementary shears. |
| dependency | [C3018](Yin_C_A3018_v1.md#decision-reviewed-prescribed-divergence) | The word count for odd moments and the two-eigenvalue bound for the scalar observations. |
| dependency | [C3015](Yin_C_A3015_v1.md#decision-reviewed-single-coordinate) | Logarithmic test, observation formula and conditional expectation. |
| dependency | [Chi14](../audits/literature/Chi14/readme.md#yin) | Theorem 2.2, embedding a recursive presentation with preservation of torsion orders. |
| dependency | [Wag24](../audits/literature/Wag24/readme.md#yin) | Theorem A (1), (5) for a finitely generated recursively presented group with decidable word problem. |
| support | [C1235](Yin_C_A1235_v1.md#decision-reviewed-coded-periods) | Earlier interval of nonnegative logarithms and binary prescriptions. |

### Decision reviewed-value-range

| Field | Value |
| --- | --- |
| date | 2027-01-02T04:30 |
| status | proved |
| reason | Upper approximation uses uniform access to word tests on lists, as in R3014. This holds both for the fixed groups and for the uniform input sequence of C3019. The computable allocation, interval identity and three template formulas give every stated value and the two distinct ambient conclusions with their exact hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact value classification with decidable word problem, universal nonpositive logarithms and the complexity of finiteness on three fixed families. Arbitrarily long prescribed agreement of identity and coefficient tests. |
| argument | [Argument](#argument) | Effective allocation of finite losses to indices of a geometric series, the two-coordinate amalgams, exact interval determinant, shared group label and two alternative finite presentations. |
| dependency | [C3019](Yin_C_A3019_v1.md#decision-reviewed-log-correction) | The fixed template with unbounded computable finite losses, some positive inverse moment at each marking, and the power tail estimates for sums and products. |
| dependency | [C466](Yin_C_A0466_v1.md#decision-reviewed-finite-tests) | Rational decreasing approximations to the logarithm with zero omitted. |
| dependency | [C3017](Yin_C_A3017_v1.md#decision-reviewed-moving-term) | Finite character matrix units, two single-term constructions, log constants and preservation of inverse moments. |
| dependency | [C2174](Yin_C_A2174_v1.md#decision-reviewed-injectivity-orbit) | Two-coordinate diagram with prescribed pair embeddings and the program index construction. |
| dependency | [C447](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | The pair presentation and its uniform normal form, the cyclic retractions and the fixed words. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | The tree argument for torsion in amalgams and HNN extensions, and the cited normal forms. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | The square system on finite intervals, its boundary conditions and the summed regular trace. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Use of the actual order-two lamp and normal form algorithms without requiring torsion-freeness. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | The ordinary logarithm on injective systems and elementary shears. |
| dependency | [C3018](Yin_C_A3018_v1.md#decision-reviewed-prescribed-divergence) | The word count for odd moments and the two-eigenvalue bound for the scalar observations. |
| dependency | [C3015](Yin_C_A3015_v1.md#decision-reviewed-single-coordinate) | Logarithmic test, observation formula and conditional expectation. |
| dependency | [Chi14](../audits/literature/Chi14/readme.md#yin) | Theorem 2.2, embedding a recursive presentation with preservation of torsion orders. |
| dependency | [Wag24](../audits/literature/Wag24/readme.md#yin) | Theorem A (1), (5) for a finitely generated recursively presented group with decidable word problem. |
| support | [C1235](Yin_C_A1235_v1.md#decision-reviewed-coded-periods) | Earlier interval of nonnegative logarithms and binary prescriptions. |
| review | [R3014](../audits/reviews/Yin_R_A3014_v1.md#finding) | Independent review of the classification, effectiveness, convergence and embeddings. The uniformity observation in the proof is used with a uniform word algorithm. |
