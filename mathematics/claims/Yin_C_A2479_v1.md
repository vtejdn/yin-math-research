---
author: Yin
---

# Exponential recovery of rank-field scalars on commuting copies

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for Yin on the coefficient questions of torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract).
[C1025](Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group) recovers the least rank field in a free extension, exactly by finite regular expressions.
Here I use only commuting copies and allow a rank error.
The error can be exponentially small in the number of copies, even with no assumptions on conjugacy classes, torsion or ranks.

## Statement

Take a nonempty set of discrete groups and write \(\mathcal D\) for its finite nonempty direct products with repetitions allowed.
Let \(H\) be the restricted direct sum of countably many copies of each group in the set.
Use the regular rank \(r\) of left convolution with group trace summed on matrix diagonals.
For a conjugation-stable subfield \(L\subseteq\mathbb C\), use \(R_L(J)\) for the actual star-regular closure of \(LJ\) in the affiliated algebra, and \(E_L(J)\) for its closure in the rank distance \(r(X-Y)\).

Write \(F\) for the least simultaneous field of definition of all the rank sublevels of polynomial matrices over \(\mathbb QJ\) on \(J\in\mathcal D\), as in [C2478 (1)](Yin_C_A2478_v1.md#rank-over-the-common-field).
Then
\[
             \boxed{\quad E_L(H)\cap\mathbb C=LF,\qquad
                          E_L(H)\cap\mathbb CH=(LF)H.\quad}           \tag{1}
\]
The following conditions on \(\alpha\in\mathbb C\) are equivalent.

1. \(\alpha\in LF\).
2. On some \(J\in\mathcal D\) a pencil over \(LJ\) has \(\{\alpha\}\) as a rank sublevel.
3. For some \(J\in\mathcal D\) and \(V\in M_n(R_L(J))\), \(n\ge1\),
   \[
                               r(V-\alpha I)<n/2 .                  \tag{2}
   \]
4. For some \(J\in\mathcal D\) there are \(c,C>0\) and single entries \(v_d\in R_L(J^d)\) satisfying
   \[
                          r(v_d-\alpha)\le C e^{-cd}\qquad(d\ge1).  \tag{3}
   \]

If a witness in condition 3 is given, \(J\) may be kept in condition 4 and the constants there can depend just on \(n\) and \(r(V-\alpha I)/n\).
The entries in (3) agree **exactly** with the scalar on a module of dimension at least \(1-Ce^{-cd}\).
There is no bound here on the size of their regular expressions or on the norms of the errors.
Neither membership in a finite regular closure nor a division closure is claimed in (1).

## Argument

### Operations on the modules

Use right affiliated columns and the [module conventions of C453](Yin_C_A0453_v1.md#conventions-on-modules-and-traces).
Images, kernels, finite intersections and sums of projection modules are projection modules.
The projections of all these constructions from regular matrices are themselves over the regular closure by the [matrix and relative inverse identities of JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions).
Use a stack for intersections of kernels and a row of projections for sums of images.
We use dimensions divided by the matrix size when referring to *fractions* of one square input.
Separate copies in direct products use the product trace.
In particular for a projection in each of \(a\) separate copies, the commuting tests on their tensor product have the probabilities of independent Bernoulli variables with the individual trace fractions.
Indeed the simultaneous projections for all outcomes are tensor products of projections or their complements.

### Recovering one entry from a large matrix

First suppose \(Y\in M_N(R_L(B))\) for a discrete group \(B\) and
\[
                         r(Y-\alpha I)=N\delta .
\]
For every integer \(h\ge1\) there is a single entry \(v\in R_L(B^h)\) with
\[
                         r(v-\alpha)\le h\delta+N\delta^h .           \tag{4}
\]
In this step take copies \(Y_i\) on separate group coordinates but the **same** \(N\) matrix indices, allowing conjugation of each by a signed permutation matrix.
Write \(p_i\) for the projection onto the image of \(Y_i-\alpha I\).
One can arrange
\[
                        \mathrm t(p_1\wedge\cdots\wedge p_h)
                                  \le N\delta^h .
\]
Indeed for the previous meet \(p\), the new intersection has trace at most \(\mathrm t(p p_i p)\).
Average this last trace over the conjugations of the new matrix.
Averaging signs kills off-diagonal entries and averaging permutations puts the mean of diagonal entries at every position.
The trace on the new group coordinate gives \(\delta I\), independently of the preceding coordinates.
Thus some choice gives at most \(\delta\,\mathrm t(p)\) at each step.
The choice may depend on \(\alpha\), but the selected matrices have entries in the stated ring.

Let \(Q\) project onto the common solution module for \(Y_1 u=Y_i u\) for all \(i\).
This system uses no scalar \(\alpha\).
It contains the intersection of the kernels of the errors, so \(\mathrm t(Q)\ge N(1-h\delta)\).
Also \((Y_1-\alpha I)Q\) has image in the intersection just bounded.
Choose a diagonal index \(j\) with \(\mathrm t(Q_{jj})\ge1-h\delta\).
The support of this positive contraction has trace at least as large.
Set
\[
                            v=(Y_1 Q)_{jj}\,(Q_{jj})^\dagger ,
\]
using the relative inverse.
The missing support costs at most \(h\delta\) and the compressed error has rank at most \(N\delta^h\).
This proves (4).

### Amplifying a strict majority

Suppose now that (2) holds and set \(\rho=r(V-\alpha I)/n<1/2\).
Use \(l\) odd tensor copies with **separate** matrix indices, giving operators \(V_i\) of size \(N=n^l\) over \(R_L(J^l)\).
For each subset \(I\) of size \((l+1)/2\) take the projection \(P_I\) onto the inputs on which the \(V_i\), \(i\in I\), give identical outputs.
Choose any \(i(I)\in I\).
Form block rows and a square output
\[
             P=[P_I]_I,\qquad D=[V_{i(I)}P_I]_I,\qquad Y=D P^\dagger .
\]
The missing fraction of the image of \(P\) is at most
\[
                a_l=\Pr\{\operatorname{Bin}(l,\rho)\ge(l+1)/2\}.
\]
Indeed whenever the errors vanish in a strict majority of coordinates their common kernel there lies in the sum of the \(P_I\) modules.
The input kernel tests for the separate errors commute.
On the output side the image of each \((V_{i(I)}-\alpha I)P_I\) lies in the intersection of the error images for \(i\in I\).
These individual error image tests also commute across the copies, and the sum of those intersections has fraction \(a_l\).
Therefore
\[
                r(Y-\alpha I)/N \le 2a_l,\qquad
                a_l\le (2\sqrt{\rho(1-\rho)})^l .
\]
For the last inequality bound each probability of a particular majority pattern by \((\rho(1-\rho))^{l/2}\) and sum over at most \(2^l\) patterns.

If \(\rho=0\) take a diagonal entry of \(V\).
Otherwise put \(b=2\sqrt{\rho(1-\rho)}<1\) and choose a fixed \(h\) with \(nb^h<1\).
Then (4) gives an error at most \(2hb^l+2^h(nb^h)^l\) on \(J^{hl}\).
For arbitrary \(d\) take the largest odd \(l\) with \(hl\le d\), using the inclusion into \(J^d\), and use zero for \(d<h\).
This proves condition 4 from condition 3 with the stated dependence.

### Reading coefficients of a finite sublevel

We next construct witnesses for (2) for the generators of \(F\).
Take a rational square pencil \(A-zB\) of size \(n\) on \(J\in\mathcal D\) and a nonempty finite sublevel
\[
             Z=\{z:r(A-zB)\le t\},\qquad t<\sup_z r(A-zB),
             \qquad m=|Z| .
\]
Choose a rational \(a\) with \(r(A-aB)>t\).
Use [C2476 on a singular pencil](Yin_C_A2476_v1.md#a-singular-pencil) with this same \(a\) at all points of \(Z\), taking
\[
              A_0=A-aB,\qquad T=A_0^\dagger B A_0^\dagger A_0 .
\]
Its eigenvalues include \((\lambda-a)^{-1}\) for every \(\lambda\in Z\).
Apply the [atomic quotient of C2478 (4)](Yin_C_A2478_v1.md#an-operator-covered-in-dimension-by-its-eigenspaces) to \(T\).
Use \(S\) of size \(b=n^2\) over \(R_{\mathbb Q}(J^2)\), now extended by zero off the quotient projection.
Its eigenspaces exhaust the full module in dimension, including that extra zero space.
Give each eigenvalue \(u\) the weight \(\nu(S-uI)/b\), using kernel dimension \(\nu\).
These weights sum to one.

Take \(m\) separate copies \(S_i\) on separate matrix indices.
Use the probability distribution on tuples \(u\) given by the products of these weights.
A tuple space is the tensor product of its eigenspaces.
Its fraction is the corresponding product by the trace convention.
Call a tuple admissible if all its coordinates are distinct and nonzero.
For such tuples set \(z_i(u)=a+1/u_i\).
Call it correct if its \(z_i(u)\) enumerate \(Z\).
Correct tuples have total fraction \(p>0\).

Let \(Q\) project onto the image of
\[
                          \prod_i S_i\prod_{i<j}(S_i-S_j).
\]
Its module contains the admissible tuple spaces, and they exhaust it in dimension.
Indeed the operator is invertible there on each finite sum and kills the inadmissible spaces, with the dimension outside any sufficiently large finite sum arbitrarily small.
There is no orthogonality assumption on different eigenspaces.
The module of \(Q\) is invariant under the \(S_i\) by commutation, and each \(Q S_i Q\) is invertible in this corner of the affiliated algebra.
Its image contains all admissible tuple spaces, giving full rank in the corner.
Thus the relative inverses give commuting inverses on \(Q\).
For a particular coefficient \(\alpha\) of the monic polynomial of \(Z\), take the corresponding coefficient \(X\) of
\[
           \prod_{i=1}^m\big(sQ-aQ-(Q S_i Q)^\dagger\big)
\]
in the corner, with indeterminate \(s\).
It acts as \(\alpha\) on every correct tuple space.

We need to select the correct tuples with little error using rational operations.
For \(z\in\mathbb C\) put \(f(z)=\nu(A-zB)/n\).
There is a threshold \(\theta\) and a gap \(\eta>0\) such that
\[
       f(z)\ge\theta+\eta\quad (z\in Z),\qquad
       f(z)\le\theta-\eta\quad (z\notin Z).
\]
In fact by [C488 (2)](Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops) only finitely many ranks lie below the midpoint of \(t\) and the supremum, counting the parameters realizing them.
Choose a cut strictly between the largest rank in \(Z\) and the infimum of ranks off \(Z\), then convert to the nullity fraction.

For each \(i\) take \(l\) new independent group and matrix coordinates, denoting their copies of \(A,B\) by \(A_{ij},B_{ij}\), \(1\le j\le l\).
Keep the same letters for amplified \(S_i,Q,X\).
On \(Q\) impose the kernel tests
\[
                      \big(S_i(A_{ij}-a B_{ij})-B_{ij}\big)v=0 .      \tag{5}
\]
For each \(i\) take the sum of the intersections of the kernel modules over subsets of at least \(\lceil l\theta\rceil\) of its \(l\) tests.
Intersect the resulting \(m\) modules and let \(P_l\) be the projection onto the result.
All these operations are over the rational regular closure.
Only the integer sizes of subsets enter the construction.

On an admissible tuple space the tests for \(i\) are the kernels of \(A_{ij}-z_i(u)B_{ij}\), since \(u_i\ne0\).
The fraction retained there is
\[
                     \prod_{i=1}^m
              \Pr\{\operatorname{Bin}(l,f(z_i(u)))\ge\lceil l\theta\rceil\}.
                                                                        \tag{6}
\]
To justify the computation for nonorthogonal spaces, first restrict all constructions to a finite direct sum of tuple spaces inside \(Q\).
On this sum the equations act separately and the sums and intersections are componentwise.
Within each component the tests are on independent coordinates, giving (6).
Passing back to all of \(Q\) changes each kernel dimension by at most the missing dimension since the restricted kernel is its intersection with the restricted domain.
For the sums and intersections the losses are at most the sum of the individual losses by dimension additivity.
For the fixed finite number of tests and operations at each \(l\) these losses tend to zero.
Thus the restricted solutions exhaust the result in dimension, also for the rank estimate after applying \(X-\alpha I\).

For correct tuples (6) tends uniformly to one.
For any other admissible tuple at least one \(z_i(u)\) is outside \(Z\), and (6) tends uniformly to zero.
Indeed the variance of a fraction of \(l\) Bernoulli successes is at most \(1/(4l)\), giving an error at most \(1/(4l\eta^2)\) for any one decision by the squared deviation bound.
Hence, with \(N_l=b^m n^{ml}\),
\[
             \frac{\mathrm t(P_l)}{N_l}\longrightarrow p,\qquad
             \frac{r((X-\alpha I)P_l)}{N_l}\longrightarrow0.          \tag{7}
\]
The second statement uses the scalar action on the correct spaces.

Take a fixed integer \(q\) with \((1-p)^q<1/4\).
Use \(q\) separate tensor copies of the entire construction at this \(l\), indexed by \(s\), and take
\[
           V=\sum_{s=1}^q X^{(s)} P_l^{(s)}
                              \prod_{j<s}(1-P_l^{(j)}).
\]
The input projections in this sum are disjoint, missing a fraction \((1-\mathrm t(P_l)/N_l)^q\).
On their sum the rank error fraction is at most \(q\,r((X-\alpha I)P_l)/N_l\) by subadditivity.
By (7) the total error fraction is less than \(1/2\) for large \(l\).
This gives condition 3 over \(\mathbb Q\) on a finite power of \(J\).

### The field and finite supports

Condition 4 puts \(\alpha\) in \(E_L(H)\) by subgroup inclusion.
The scalars satisfying condition 4 form a field.
For two approximants put the two groups in separate coordinates and use the same exponent \(d\).
Under sums and products the error ranks add as upper bounds by expansion of the difference and the rank inequalities for products.
For a nonzero scalar the relative inverse of its approximant \(V\) also works, since with \(e=r(V-\alpha)\) one has
\[
  \alpha(V^\dagger-\alpha^{-1})=
                 V^\dagger(\alpha-V)+(V^\dagger V-1),\qquad
  r(1-V^\dagger V)\le e .
\]
This at most doubles the rank error.
The field contains \(L\) by constant expressions, and contains the generating coefficients of \(F\) by (7) and the amplification from condition 3.
Thus \(1\Rightarrow4\), and \((LF)H\subseteq E_L(H)\) by finite sums and products.

Given an element \(W=\sum_g c_g g\in E_L(H)\cap\mathbb CH\), take arbitrarily close approximants \(V\in R_L(H)\).
Each belongs to a finite product of the summands in \(H\), enlarging that product to contain the support of \(W\).
Indeed the regular closure consists of finite expressions, and the subgroup inclusions preserve the affiliated operations and ranks.
The rank of \(V-\sum_g z_g g\) is the rank of a polynomial matrix over that product with coefficients in \(L\), up to a constant by the [graph argument of C2478](Yin_C_A2478_v1.md#which-scalars-can-occur).
The same equations work over \(L\) by conjugation stability and use no adjoints of the variables \(z_g\).
By the field of definition in C2478, for every \(\sigma\in\operatorname{Aut}(\mathbb C/LF)\) we have
\[
                       r(V-\sigma W)=r(V-W).
\]
Thus \(r(W-\sigma W)=0\), so the coefficients of \(W\) all lie in \(LF\) by linear independence of group elements and the [fixed-field argument](Yin_C_A2478_v1.md#descent-from-arbitrary-complex-tuples).
This proves (1), and gives \(4\Rightarrow1\).

Condition 4 implies condition 3 with a single entry for large \(d\), changing the group to that power.
In condition 3 distinct eigenvalues have independent kernels on each finite list.
Consequently \(\alpha\) is the only \(z\) with \(r(V-zI)\le r(V-\alpha I)\).
The same graph argument and one-variable linearization give condition 2.
Conversely a singleton sublevel in condition 2 is defined over \(LF\) by C2478, so its unique point belongs to \(LF\).
This closes the equivalences.

## Current assessment

[Selected decision](#decision-reviewed-commuting-recovery)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T23:15 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Scalars and finite group supports in the rank closure on the restricted direct sum, with equivalent tests and exponential recovery. |
| argument | [Argument](#argument) | Signed permutation averaging, independent kernel and range tests, selection of a finite sublevel, and the coefficient field. |
| dependency | [C453](Yin_C_A0453_v1.md#conventions-on-modules-and-traces) | Projection modules, dimension, tensor operations and passage to larger tracial algebras. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Actual star-regular closure, matrix regularity and relative inverses. |
| dependency | [C2476](Yin_C_A2476_v1.md#a-singular-pencil) | One affiliated matrix with the required eigenvalues for a finite rank sublevel. |
| dependency | [C2478](Yin_C_A2478_v1.md#decision-reviewed-product-field) | Atomic kernel quotient, rank field on finite products, graph equations, linearization and fixed fields. |
| dependency | [C488](Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops) | The strict gap between the finite sublevel and its complement. |
| support | [C1025](Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group) | Comparison with scalar recovery in a free extension. |

### Decision reviewed-commuting-recovery

| Field | Value |
| --- | --- |
| date | 2026-12-29T23:18 |
| status | proved |
| reason | R2451 verifies selection on the tuple spaces, the two majority estimates and the signed permutation argument removing the matrix indices. These give the exponential rate for a single entry and both rank closure equalities. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Scalars and finite group supports in the rank closure on the restricted direct sum, with equivalent tests and exponential recovery. |
| argument | [Argument](#argument) | Signed permutation averaging, independent kernel and range tests, selection of a finite sublevel, and the coefficient field. |
| dependency | [C453](Yin_C_A0453_v1.md#conventions-on-modules-and-traces) | Projection modules, dimension, tensor operations and passage to larger tracial algebras. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Actual star-regular closure, matrix regularity and relative inverses. |
| dependency | [C2476](Yin_C_A2476_v1.md#a-singular-pencil) | One affiliated matrix with the required eigenvalues for a finite rank sublevel. |
| dependency | [C2478](Yin_C_A2478_v1.md#decision-reviewed-product-field) | Atomic kernel quotient, rank field on finite products, graph equations, linearization and fixed fields. |
| dependency | [C488](Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops) | The strict gap between the finite sublevel and its complement. |
| support | [C1025](Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group) | Comparison with scalar recovery in a free extension. |
| review | [R2451](../audits/reviews/Yin_R_A2451_v1.md#finding) | Independent verification of the full statement and proof, including the scope of the cited inputs. |
