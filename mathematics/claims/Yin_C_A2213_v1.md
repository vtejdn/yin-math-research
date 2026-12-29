---
author: Yin
---

# A single conjugation, the support on its centralizer and the regular closure

On 29 December 2026 UTC a delegated strategy researcher for Yin proposed using two successive supports to separate the complex regular closure in [C2203](Yin_C_A2203_v1.md#an-obstruction-on-a-fixed-finitely-presented-group).
I developed the argument for the centralizer of one element, including the overgroup test, trace degrees and logarithmic losses, on [S3](../strategies/Yin_S_A0003.md#route), [S13](../strategies/Yin_S_A0013.md#route) and [S10](../strategies/Yin_S_A0010.md#route).
In the finitely presented question both groups in the tensor test can now be fixed and finitely presented.
The choice of complex coefficients at the first support is important.
Restriction of scalars preserves the actual projection after a suitable embedding because it preserves all intersections with its rational approximations.

## Statement

### Scalar tests on one group

For a countable group \(J\) use the group von Neumann algebra \(M_J\), its affiliated ring \(U_J\), the actual \(*\)-regular closures \(R_{\mathbb Q}(J)\), \(R_J=R_{\mathbb C}(J)\) and the regular trace \(\tau\), summed over matrix diagonals.
Use \(s\) for the support of a positive operator and \(\mathbb E_H\) for trace-preserving expectation to a subgroup \(H\).
For a finitely generated group write \(W_J\) for its word problem in a finite marking.
Use one row of the following table.

| Assertion | Test bases \(J\) | Allowed overgroups \(H\ge J\) |
| --- | --- | --- |
| [A0004](../tasks/Yin_T_A0004_v2.md#contract) | Just the universal finitely presented torsion-free \(U\) of [C2174](Yin_C_A2174_v1.md#two-scopes) | Finitely generated recursively presented torsion-free |
| [A0001](../tasks/Yin_T_A0001_v1.md#contract), equivalently universal complete deletion in [A0003](../tasks/Yin_T_A0003_v3.md#contract) | Finitely generated torsion-free | Finitely generated torsion-free with \(W_H\le_T W_J\) |
| [A0002](../tasks/Yin_T_A0002_v2.md#contract) | Finitely generated torsion-free amenable | Finitely generated torsion-free amenable with \(W_H\le_T W_J\) |

Take a projection \(e\in R_{\mathbb Q}(J)\) and an infinite-order \(t\in J\) such that the projections \(e_n=t^n e t^{-n}\), \(n\in\mathbb Z\), commute pairwise.
Write
\[
  Q=\bigvee_{n\ge0}e_n,\qquad
  D=\mathbb E_{C_J(t)}e,\qquad
  B=\sum_{n\ge0}4^{-n} e_n ,
\]
where \(C_J(t)\) is the centralizer of \(t\).
Thus \(Q=s(B)\), and \(Q\) is the least \(t\)-invariant projection dominating \(e\), since \(tQt^{-1}\le Q\) with equal trace.

In each row the assertion on the left is equivalent to **each** of the following universal tests.

1. \(Q\) belongs to \(R_H\) for some allowed overgroup.
2. \(s(D)\) belongs to \(R_H\) for some allowed overgroup.
3. The equation \(4X-tXt^{-1}=4e\) has a solution \(X\in R_H\) for some allowed overgroup.

One may instead require \(H=J\).
One may also restrict all three tests to \(s(D)=Q\).
When the assertion fails there is one test with \(s(D)=Q\), with \(Q\notin R_H\) for **every** allowed overgroup, and with
\[
           \int_{(0,1]}|\log x|^\eta\,d\mu_Y(x)=\infty
                \quad(\eta>0,\ Y=D,\ B).                            \tag{1}
\]
Here \(\mu_Y\) is the positive operator's spectral distribution in \(\tau\).
In the first row the trace of this \(Q\) has degree \(0''\) or \(0'''\).
In the second row, putting \(X=W_J\), the degree is \(X'\) or \(X''\), and in the last row it is \(X'\).
We use arbitrarily accurate rational approximations to reals and the usual Turing jump.

### One central letter and two tensor tests

In the same scopes put \(G=J\times\langle z\rangle\) with \(z\) infinite cyclic.
Take all rectangular integral systems
\[
           L=A+E_{rs}z,\qquad A\text{ over }\mathbb ZJ,\quad A_{rs}=0,
\]
with at most three signed terms per row and per column, counting multiplicity.
Write
\[
    P=\pi_{\ker L},\qquad Z=\mathbb E_J P_{ss},\qquad Q_L=s(Z).
\]
Each assertion in the table is also equivalent to each of the following.

* For every such system, \(Q_L\in R_H\) for some allowed overgroup of \(J\).
* Multiplication \(R_G\otimes_{R_J}U_J\to U_G\) is injective on the indicated bases.

In the first test one can require \(H=G\).
In the second it suffices to test simple tensors.
These are algebraic tensor products.
Under failure the example in (1) gives a system with \(Q_L=Q\) and (1) also for \(Y=Z\).
In particular \(Z\notin R_H\) for every allowed overgroup.
For \(K=C_J(t)\), put \(C(K,J)=R_J\cap U_K\).
One has simultaneously
\[
 \begin{split}
  0&\ne e\otimes(1-Q)\in R_J\otimes_{C(K,J)}U_K,\\
  0&\ne s(P_{ss})\otimes(1-Q)\in R_G\otimes_{R_J}U_J .
 \end{split}                                                        \tag{2}
\]
Both products vanish.
All failures remain conditional.
The logarithms after taking expectations are not logarithms of integral matrices.

## Argument

### Recovering a rational projection after an embedding

We need the following consequence of [C1030](Yin_C_A1030_v1.md#restricting-scalars-before-specialization).
Let \(H\) be finitely generated.
Suppose \(q\in R_H\) is a projection and \(q_i\uparrow q\) strongly for projections \(q_i\in R_{\mathbb Q}(H)\).
Then for some finite \(a\ge0\),
\[
                q\in R_{\mathbb Q}((H*\mathbb Z)\times\mathbb Z^a) . \tag{3}
\]
The element here is the original projection under the subgroup inclusion.

Indeed by [C158 v2](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) present \(q U_H\) as the image on an output coordinate of a finite homogeneous linear system \(S\) over \(\mathbb CH\).
Use rational group-ring systems \(S_i\) for \(q_i U_H\).
For each \(i\) form a joint system with shared output and separate other variables.
Its output image represents \(q\wedge q_i\).
In each case the dimension of the output is a difference of two ranks, using the system and its restriction by a zero output equation as in [C837 (1)](Yin_C_A0837_v1.md#projecting-a-solution-space).

Take the field generated by the coefficients of \(S\) over the field \(F(H)\) of [C1025](Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group).
Let \(a\) be its transcendence degree and \(d\) its finite degree over the rational function field in a transcendence basis.
Use one basis for restriction of scalars of this degree and one common denominator for the \(S\) rows.
Apply the proof of C1030 to all the indicated systems.
The rational rows need no clearing and just give \(d\) copies, including the output identifications.
Before specialization the conjugates all have the same ranks by C1025.
After clearing denominators the ranks are maximal at the algebraically independent tuple and hence take those values almost everywhere on the torus, by the rank sublevels there.
This argument applies separately to every listed matrix with the same basis and clearing, with a common conull set by countability.
Thus substituting the commuting generators multiplies all output dimensions by \(d\), by the two rank computations for each system.
The coefficients obtained lie in \(R_{\mathbb Q}(J_*)\) for \(J_*=(H*\mathbb Z)\times\mathbb Z^a\), since \(F(H)\subseteq R_{\mathbb Q}(H*\mathbb Z)\) as in C1030.

Write \(D_*\) for the projection on the output of the transformed \(S\) in size \(d\).
It has entries in \(R_{\mathbb Q}(J_*)\) by matrix regularity and the coordinate support calculation in C158 v2.
The rational systems still represent \(I_d\otimes q_i\) by subgroup inclusion.
Consequently
\[
 \mathrm t(D_*)=d\tau(q),\qquad
 \mathrm t(D_*\wedge(I_d\otimes q_i))=d\tau(q_i).
\]
Faithfulness gives \(D_*\ge I_d\otimes q_i\) for every \(i\), and normality followed by equality of the traces gives \(D_*=I_d\otimes q\).
A diagonal entry proves (3).
No effectiveness of the increasing sequence is needed.

This enlargement preserves torsion-freeness by free product normal form and projection to the direct factors.
It preserves recursive presentability, and its word problem has the original degree by the same normal form.
In the first row, after (3) we can embed the entire enlargement in \(U\).
We allow this embedding to move the original \(U\), transporting all the earlier data at once.

### An upper bound for regular traces

For any finitely generated \(H\) with \(W_H\le_T Y\), the trace of each projection over \(R_H\) is computable in \(Y'\).
Indeed the finite-system presentation gives a difference of two complex group-ring ranks.
Each is lower semicomputable in \(Y\) by [C446 (2)](Yin_C_A0446_v1.md#statement), even with arbitrary complex coefficients.
Bisection with the jump computes each number separately.
For amenable \(H\) the trace is already computable in \(Y\) by [C2204](Yin_C_A2204_v1.md#support-arithmetic-and-a-pure-tensor), using finite systems and a Følner search.
All these statements are for each given matrix with its own algorithm.

### Invariant support in a marker stream

Use the bit streams of [C2205](Yin_C_A2205_v1.md#a-projection-in-the-base-with-new-trace).
A scalar rational regular projection of trace \(1/2\) on a group \(K_0\) gives independent bits in distinct lamps of \(K_0\wr\mathbb Z\).
For the shift \(t\), a cylinder \(H_k\) starting at the origin consists of a one, then \(k\) zeros, then a one.
These disjoint projections have traces \(2^{-k-2}\) and sum to the initial marker.
In another independent factor let \(f_\lambda\) be disjoint projections fixed by \(t\).
Consider
\[
       e=\sum_\lambda f_\lambda\sum_{k\in I_\lambda}H_k ,
       \qquad I_\lambda\subseteq\mathbb N_0 .
\]
This describes the actual operator, without yet asserting membership in a regular closure.
All translates by \(t\) commute.
In any ambient group containing these direct factors together, one has
\[
       D=\sum_\lambda f_\lambda \sum_{k\in I_\lambda}2^{-k-2},
       \qquad s(D)=Q=\sum_{\lambda:I_\lambda\ne\varnothing} f_\lambda .
                                                                         \tag{4}
\]
Indeed each nonidentity group label in the restricted lamp sum of this stream has nonempty finite support moved by the shift.
It cannot commute with \(t\), even after multiplication by a label in the independent factor.
So subgroup expectation onto the centralizer keeps exactly the trace in this stream, by Fourier coefficients.
The join formula follows because disjointly spaced translates of any one selected cylinder are independent events with positive probability.
This proves (4) also after any simultaneous embedding.

Suppose along a subsequence indexed by integers \(h\to\infty\) one has
\[
    \tau(f_{\lambda_h})\ge 2^{-2h-6},\qquad
    \varnothing\ne I_{\lambda_h}\subseteq [m_h,\infty),
    \qquad m_h\ge2^{h^2}.                                             \tag{5}
\]
Then (1) holds for \(D\) by (4), since its value on that projection is at most \(2^{-m_h-1}\).
Also the compression of \(B\) to \(f_{\lambda_h}\) has normalized trace at most \((4/3)2^{-m_h-1}\), by the shift invariance there.
The projection commutes with \(B\) and lies in its support.
At least half of this projection in trace is therefore at positive spectrum at most \(2^{-m_h+1}\).
For either operator the lower bound on the integral grows without bound, proving (1).

### Selecting the table before the first support

Suppose first that the assertion fails in one of the first two rows.
Use the rational regular half projection of [C2196](Yin_C_A2196_v1.md#fixed-algebraic-resources) on a finitely generated torsion-free \(K_0\), recursively presented in the first row.
Take three independent streams with cylinders \(F_l,E_j,H_k\) respectively, each constructed as above.
Use \(Y=0'\) in the first row, and in the second row fix any oracle \(Y\ge_T W_{K_0}\).

We describe which tables \(P(l,j,k)\) can be used to form
\[
           e=\sum_{P(l,j,k)}F_l E_j H_k \in R_{\mathbb Q}(J).          \tag{6}
\]
All indices here are nonnegative.
In the first row we can use **any table with computably enumerable complement**.
In the second row we can use any \(Y\)-decidable table and take \(W_J\equiv_T Y\).

In the first row take the pair construction of [C2174](Yin_C_A2174_v1.md#two-decisions-at-one-interval-length) with index sets \(\mathbb Z^3\) for the two lists.
At a pair of vertices of difference \((l,j,-k)\), prescribe one infinite cyclic mark if \(P(l,j,k)\) and the trivial mark otherwise, and use trivial marks for other differences.
The two-generator pair groups of that construction continue to have both cyclic retractions.
Thus the finite-list amalgams there embed every prescribed pair and give a torsion-free group, as does passage to the union and then the semidirect product by the three commuting shifts of the indices.
The group is generated by the shifts and the two origin vertices.
Its presentation is recursive by imposing the killing relation on enumeration of a false entry.
Use the vertices at \((l,j,0)\) and \((0,0,k)\).
Their fixed word gives the desired mark.
Take the direct product with the three wreath products and embed in \(U\).
These wreath products are recursively presented by listing the lamp relations and commutation of different sites.

For each of the three shifts of the indices the [weighted returns of C2196](Yin_C_A2196_v1.md#two-uses-of-the-next-marked-site) realize its powers \(l,j,k\) on the corresponding cylinders.
Explicitly for a stream shift \(S\), initial marker \(b\) and independent label \(u\), put \(W_u=b(1-Su(1-b))^{-1}Su b\).
Then \(W_1^* W_u u^{-1}\) acts by \(u^l\) when the next marker is at \(l+1\).
Extend these corner unitaries by the identity off the marker.
On the joint cylinders one can substitute them and their adjoints to realize the two vertices by conjugating the origin vertices.
All these operations respect the cylinder partitions.
Subtract one from the marked word, take its support on the right and cut by the three initial markers.
This yields (6) because the difference of an infinite-order group element and one has zero kernel in the regular representation.

In the second row use the direct product of the three streams with the solvable group of [C2197 (5)](Yin_C_A2197_v1.md#two-independent-readings) on three indices.
Prescribe its commutator to be \(d^{\mathbf1_P(l,j,k)}\) at these indices and encode \(Y\) on the unused slice \((-1,h,0)\), \(h\ge0\), with zero elsewhere.
The group law uses only finite lists and the table, and the commutators recover the slice since \(d\) has infinite order.
The other factors have word problem decidable in \(Y\) by their finite lamp descriptions.
This gives the required word problem degree.
Use the same variable powers in the commutator and take support after subtracting one as before.
This proves (6) and also works with only two streams, fixing one index at zero.

### Two successive supports

We give details of the table to keep control of both alternatives.
Use the jump \(Y'\) given by halting on the machine's own index with oracle \(Y\), and similarly \(Y''\).
For \(l=2h\), a valid \(j\) will encode a correct finite transcript witnessing \(h\in Y''\).
Include in it a halting computation relative to \(Y\) for every affirmative answer to a \(Y'\) query.
Check the transcript through the first halt.
For oracle \(Y=0'\) in the first row, include in each of these affirmative computations the first ordinary halting times justifying all its positive \(0'\) answers.
Correctness of such a computation is a predicate with enumerable complement, by finite checks and the finitely many nonhalting conditions as in [C2201](Yin_C_A2201_v1.md#choosing-the-periods-and-the-computations).
An incorrect negative \(Y'\) answer has a witness of this same type.
For general \(Y\) in the second row, validity of a proposed finite \(Y\)-computation is decidable in \(Y\).

Use a fixed computable pairing \(\langle h,c\rangle\) with computable inverse and value at least either argument.
For a transcript code \(c\) require
\[
         j=2^{(\langle h,c\rangle+3)^2}-2h .
\]
Thus \(j\ge2^{h^2}\), and possible values of \(l+j\) on even rows are distinct even integers with the pair recoverable.
For \(l=2h+1\) call only \(j=0\) eligible, valid just when \(h\notin Y'\).

Consequently invalidity of \((l,j)\) is of the form \(\exists k\,P(l,j,k)\) with precisely the permissions in (6).
In detail one can witness a syntax failure, an invalid affirmative computation or a correct computation contradicting a negative answer.
Invalidity of a claimed affirmative computation in the first row is enumerable, so use a finite stage of detection in the witness.
In the odd case \(j=0\) use the computation witnessing \(h\in Y'\).
The remaining correctness checks have enumerable complement in the first row and are decidable in \(Y\) in the second.
Encode the witness number \(r\) as \(k=2^{(l+1)^2}+r\) and declare smaller indices false.

Take (6) and first shift just the \(H_k\) stream.
By (4) its invariant support is
\[
                      Q_1=\sum_{(l,j)\ \mathrm{invalid}} F_l E_j .
\]
The odd rows \(l=2h+1,\ j=1\) give (5).
Moreover
\[
                \tau(Q_1)=\tfrac14-
                   \sum_{(l,j)\ \mathrm{valid}}2^{-l-j-4}.
\]
The subtracted number has degree \(Y'\).
Its odd digit positions \(2h+5\) give the complement of \(Y'\), and all even positions are computable in \(Y'\) by decoding and testing validity.
There are no carries, and the expansion cannot be dyadic since its digits compute a noncomputable set.
Thus arbitrary precision suffices for digit recovery by strict comparisons.

If \(Q_1\) fails to belong to \(R_H\) for every allowed overgroup we have the first alternative.
Otherwise use any such \(H\).
Finite subjoins of its selected cylinders give an increasing sequence as in (3).
Apply (3) and transport all data to a test base again.
In the first row embed the enlargement in \(U\).
In the second row take the enlargement itself, still of word problem degree \(Y\) since it contains the initial base.
The first two initial markers have product \(F E\), where \(F=\sum_l F_l,\ E=\sum_j E_j\).
It follows that
\[
             e'=FE-Q_1=\sum_{(l,j)\ \mathrm{valid}}F_l E_j
\]
is now a **rational regular** projection.
Shift the \(E_j\) stream.
The new invariant support in (4) is
\[
         Q_2=\sum_{h\in Y''}F_{2h}+\sum_{h\notin Y'}F_{2h+1}.
\]
It has trace of degree \(Y''\) by the same binary calculation.
Also (5) holds on the infinitely many even rows with \(h\in Y''\).
Every allowed overgroup of this test base has word problem computable in \(Y\), in the first row because the relators are enumerable.
The upper bound for regular traces therefore excludes \(Q_2\) from all their complex regular closures.
This proves the claimed alternatives.
The first and second supports need not come from the same system.

### The amenable case

If A0002 fails use the rational regular half projection on a finitely generated torsion-free amenable \(K_0\) from [C2205](Yin_C_A2205_v1.md#a-projection-in-the-base-with-new-trace).
Fix \(Y\ge_T W_{K_0}\) and use only \(F_l,E_j\) and the solvable array in (6).
The resulting \(J\) is still amenable and torsion-free by products and extensions, with \(W_J\equiv_T Y\).
Use the \(Y\)-decidable pairs where \(j=2^{(l+1)^2}+r\) and machine \(l\) with oracle \(Y\) halts first at step \(r\) on input \(l\).
Take the single support shifting the \(E_j\) stream.
Formula (4) gives \(Q=\sum_{l\in Y'} F_l\), with trace of degree \(Y'\) by the binary calculation and with (5) along this infinite set.
The amenable upper bound for regular traces rules out membership in every allowed overgroup.

### The equation and the central letter

In the affiliated ring of any overgroup the equation in test 3 has unique solution \(B\).
The norm-convergent series solves it.
The difference \(W\) of two solutions satisfies \(W=4^{-n}t^nWt^{-n}\), so for every \(a>0\) the trace above \(a\) of \(|W|\) equals its trace above \(4^n a\), tending to zero.
Thus \(W=0\).
If \(B\in R_H\), its support \(Q\) is in \(R_H\).
This explains failure of test 3 on the same examples.

Given the selected \(e,t\), present \(u\in e U_G\) by height-zero integral graph equations as in C158 v2, clearing rational denominators.
Add
\[
                        (2-tz)w=2u .
\]
On affiliated columns the image on the \(w\) coordinate is the image of \(V=(1-tz/2)^{-1}e\).
Multiplying the new row by \(-t^{-1}\) makes \(+z\) the only nonconstant height term.
Use a separate equal copy for the height-zero occurrence of \(w\).
Write coefficients as sums of signed words, form partial sums with fresh variables and use consecutive equal copies of every repeated input, one per use.
The resulting rows have at most three terms and each copy has at most two equality links and one other use.
Keep the variable carrying \(z\) as coordinate \(s\) and its term in a row \(r\) with no other occurrence of that variable.
These operations preserve the coordinate image and give the required \(L\).

The projection \(p=s(P_{ss})\) is the range projection of \(V\) by the coordinate computation in C158 v2.
In particular \(p\in R_{\mathbb Q}(G)\).
We have \(0\le P_{ss}\le p\), and [C2205 (7)](Yin_C_A2205_v1.md#taking-the-support-adds-another-jump) gives
\[
           \tfrac14 B\le\mathbb E_J p\le\tfrac94 B.
\]
Indeed \(V^*V\) lies between \((4/9)e\) and \(4e\), and \(\mathbb E_J(VV^*)=B\) by the central variable.
The two expectations of \(P_{ss}\) and \(p\) have the same support by faithfulness, since they have the same base projections annihilating them on both sides.
This proves \(Q_L=Q\).
As \(Z\le(9/4)B\) and both have support \(Q\), the same divergence follows for \(Z\).
In detail the low subspace in (5) for \(B\) has compressed \(Z\) at most \((9/4)2^{-m_h+1}\) there.
Its dimension is at most the dimension below twice this threshold on \(Q\) by intersection with the higher spectral subspace.
The lower bound for each positive logarithmic moment still tends to infinity.
Since a regular closure contains the support of each of its positive elements this also excludes \(Z\).

Apply [C2204 (3)](Yin_C_A2204_v1.md#support-arithmetic-and-a-pure-tensor) to \(e\) over \(K\le J\), using \(s(D)=Q\notin R_J\).
Apply it also to \(p\) over \(J\le G\), since \(G\) itself is an allowed overgroup and \(Q\notin R_G\).
It gives both nonzero tensors in (2), with the second still nonzero over the smaller ring \(R_J\) by the quotient map.
The products vanish by the least dominating projection property.

Finally suppose the corresponding assertion holds.
Then \(J\) has complex integer ranks, using [C2090](Yin_C_A2090_v1.md#statement) for complete deletion and [C2189](Yin_C_A2189_v1.md#the-scalar-case) in the amenable case.
Every scalar rational regular projection on \(J\) is zero or one by the finite-system dimension difference.
This proves the three scalar tests, with \(X=e\cdot4/3\) in test 3.
For the central product use [C2205](Yin_C_A2205_v1.md#when-ranks-on-the-base-are-integral) with infinite cyclic quotient.
The finite-window joins for any complex group-ring kernel projection stabilize by integer ranks on \(J\).
Hence taking the support after expectation gives projections over \(R_J\), also for a single coordinate by [C158 v2 (4)](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems).
The multiplication map is injective by [C158 v2 (1)](Yin_C_A0158_v2.md#statement).
This completes both directions in every row.

## Current assessment

[Selected decision](#decision-reviewed-centralizer-support)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T00:39 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Three scalar tests, persistence in overgroups, degrees, one sparse height entry, logarithmic losses and two tensor obstructions. |
| argument | [Argument](#argument) | Restriction of scalars for increasing projections, two supports on the first two classes, one on the amenable class, centralizers and the coordinate realization. |
| dependency | [C1030](Yin_C_A1030_v1.md#decision-reviewed-fixed-enlargement) | Restriction of scalars, specialization and enlargement by a free factor and commuting letters. |
| dependency | [C1025](Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Field of definition of rank sublevels and its rational regular realization. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Finite presentations of coordinate images, support after expectation and the multiplication criterion. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Dimension of the coordinate image including intersections. |
| dependency | [C446](Yin_C_A0446_v1.md#decision-reviewed-computable-traces) | Individual lower semicomputability of arbitrary complex group-ring ranks. |
| dependency | [C2204](Yin_C_A2204_v1.md#decision-reviewed-averaged-scalar) | Amenable trace computation and equivalence for a pure tensor over the intersection. |
| dependency | [C2205](Yin_C_A2205_v1.md#decision-reviewed-solvable-descent) | Marker streams, choice of amenable half projection, bounds on the geometric lift and positive cyclic case. |
| dependency | [C2196](Yin_C_A2196_v1.md#decision-reviewed-ineffective-decay) | Rational regular bit on a recursively presented group and variable powers on cylinders. |
| dependency | [C2174](Yin_C_A2174_v1.md#decision-reviewed-injectivity-orbit) | Universal group and construction with vertex pairs indexed by differences. |
| dependency | [C2197](Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | Three-index solvable array law. |
| dependency | [C2201](Yin_C_A2201_v1.md#decision-reviewed-central-windows) | Witnesses for halting relative to the ordinary halting set. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Universal complete deletion and integer rank. |
| dependency | [C2189](Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Integer rank from the amenable domain hypothesis. |
| support | [C2203](Yin_C_A2203_v1.md#decision-reviewed-window-cost) | The single central coordinate test and its earlier division closure obstruction. |

### Decision reviewed-centralizer-support

| Field | Value |
| --- | --- |
| date | 2026-12-29T00:47 |
| status | proved |
| reason | The simultaneous rank comparisons preserve the actual projection after restriction of scalars. Two successive supports separate the permitted complex regular closures. R2178 verifies the degree bounds and the coordinate and tensor tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Three scalar tests, persistence in overgroups, degrees, one sparse height entry, logarithmic losses and two tensor obstructions. |
| argument | [Argument](#argument) | Restriction of scalars for increasing projections, two supports on the first two classes, one on the amenable class, centralizers and the coordinate realization. |
| dependency | [C1030](Yin_C_A1030_v1.md#decision-reviewed-fixed-enlargement) | Restriction of scalars, specialization and enlargement by a free factor and commuting letters. |
| dependency | [C1025](Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Field of definition of rank sublevels and its rational regular realization. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Finite presentations of coordinate images, support after expectation and the multiplication criterion. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Dimension of the coordinate image including intersections. |
| dependency | [C446](Yin_C_A0446_v1.md#decision-reviewed-computable-traces) | Individual lower semicomputability of arbitrary complex group-ring ranks. |
| dependency | [C2204](Yin_C_A2204_v1.md#decision-reviewed-averaged-scalar) | Amenable trace computation and equivalence for a pure tensor over the intersection. |
| dependency | [C2205](Yin_C_A2205_v1.md#decision-reviewed-solvable-descent) | Marker streams, choice of amenable half projection, bounds on the geometric lift and positive cyclic case. |
| dependency | [C2196](Yin_C_A2196_v1.md#decision-reviewed-ineffective-decay) | Rational regular bit on a recursively presented group and variable powers on cylinders. |
| dependency | [C2174](Yin_C_A2174_v1.md#decision-reviewed-injectivity-orbit) | Universal group and construction with vertex pairs indexed by differences. |
| dependency | [C2197](Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | Three-index solvable array law. |
| dependency | [C2201](Yin_C_A2201_v1.md#decision-reviewed-central-windows) | Witnesses for halting relative to the ordinary halting set. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Universal complete deletion and integer rank. |
| dependency | [C2189](Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Integer rank from the amenable domain hypothesis. |
| support | [C2203](Yin_C_A2203_v1.md#decision-reviewed-window-cost) | The single central coordinate test and its earlier division closure obstruction. |
| review | [R2178](../audits/reviews/Yin_R_A2178_v1.md#finding) | Independent inspection of both directions, including the three overgroup restrictions, the logarithmic moments and both tensors. |
