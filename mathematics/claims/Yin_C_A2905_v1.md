---
author: Yin
---

# What the two remaining length-six relations force at radius nine

I tested the exceptional words of [C2904](Yin_C_A2904_v1.md#statement) for Yin on 1 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The group defined by either word alone violates the required positivity.
A quotient satisfying it must impose another short relation even when positivity is assumed without injectivity.
The calculation uses the signs of the original adjacency and exact integer tests in [J21](../computations/programs/Yin_J_A0021/readme.md).

## Statement

Let \(\Gamma_i\) be the group on \(a,b\) with the single indicated relation, with the subscript matching the rank in the normal forms below.
\[
          \Gamma_2:\ a^2 b^2=ba,\qquad
          \Gamma_3:\ a^2 b a=b^2 .
\]
Use the generating set \(a,b\) and their inverses for word length.
Let \(B_j,S_j\) be the closed ball and sphere of radius \(j\) in the indicated \(\Gamma_i\).
Consider a surjective homomorphism \(\pi:\Gamma_i\to K\) onto any discrete group.
Use the regular convolution and either choice of \(\epsilon=1,-1\) in
\[
                        A=\epsilon(a+a^{-1}-b-b^{-1}).
\]
Use \(\bar A\) for the corresponding operator on \(K\).
If \(3-\bar A\ge0\), then the following hold.

1. Some element of \(B_{18}\setminus\{1\}\) lies in \(\ker\pi\).
   In particular neither \(\Gamma_i\) itself has the required positivity.
2. Suppose \(\pi\) kills no nonidentity element of length at most seventeen.
   The number of points of \(S_9\) identified with at least one other point of \(S_9\) is at least \(48\) for \(i=2\) and \(255\) for \(i=3\).
   Each fiber on this sphere has at most four points.
   Hence the number of nonsingleton fibers is at least \(12\) or \(64\), respectively.
   The corresponding comparisons of paths in a fiber have length exactly eighteen in \(\Gamma_i\).

The length test is relative to the given one-relator group, so consequences already holding in that group do not count.
The fibers need not give different conjugacy classes of kernel elements.
For torsion-free \(K\) this supplies further necessary conditions on both remaining possibilities in C2904.
The logarithmic bound for general quotients is not proved here.

## Argument

### The two normal forms

In each case use \(t=a,\ b=xt^h\), with \(h=-1\) for the first group and \(h=3\) for the second.
Put \(x_j=t^j x t^{-j}\).
In the first case
\[
    a^2b^2=x_2 x_1,\qquad ba=x_0,
\]
while in the second
\[
    a^2 b a=x_2 t^6,\qquad b^2=x_0 x_3 t^6 .
\]
Consequently the respective groups are the semidirect products of the free groups on \(x,y\) and \(x,y,z\) with the infinite cyclic group on \(t\), using conjugation by \(t\) given by
\[
\begin{array}{c|c|c}
 i & \phi\text{ on the ordered generators} & \phi^{-1}\text{ on them}\\ \hline
 2 & y,\ xy^{-1} & yx,\ x\\
 3 & y,\ z,\ x^{-1}z & yz^{-1},\ x,\ y .
\end{array}
\]
Indeed substitution in both orders gives the identity, so these are automorphisms.
The assignments for \(a,b\) in the semidirect products satisfy the original equations.
Conversely in the original groups take \(x=bt^{-h},\ y=x_1\) and also \(z=x_2\) in the second case.
These elements obey the displayed conjugation rules, the last image following respectively from \(x_2=x_0 x_1^{-1}\) and \(x_3=x_0^{-1} x_2\).
They therefore give homomorphisms back, and the two compositions fix the generators.
This proves uniqueness of \(w t^j\) with freely reduced \(w\).
Both groups are torsion-free since the image of a torsion element in the cyclic quotient is trivial and the free kernel has no torsion.

We compute with right steps on basis labels.
Inversion of the labels conjugates left shifts to the inverse right steps and preserves this signed adjacency.
In the form \(w t^j\), right multiplication by \(a^{\pm1}\) changes the height by \(\pm1\), while \(b\) and \(b^{-1}\) give respectively
\[
              w\phi^j(x)t^{j+h},\qquad
              w\phi^{j-h}(x^{-1})t^{j-h}.
\]
For the second calculation represent the same site as \(t^j w'\).
The changes to its word for steps \(a,a^{-1},b,b^{-1}\) are respectively
\[
               \phi^{-1}(w'),\quad \phi(w'),\quad
               \phi^{-h}(w'x),\quad\phi^h(w')x^{-1},
\]
with the same height increments.

### The two spectral endpoints

Both signs yield a lower bound \(-2\sqrt3\) for \(A\) and for \(\bar A\), without an assumption on positivity.
In fact write the six letters of the relation in order as operators \(U_1,\ldots,U_6\), using the given signed shifts.
Each generator occurs three times and their signs are opposite, so \(U_1\cdots U_6=-I\).
For a vector \(\xi\), put \(v_0=\xi,\ v_j=U_1\cdots U_j\xi\).
Then \(v_6=-v_0\), and
\[
 \sum_{j=1}^6\|v_j-v_{j-1}\|^2
       \ \ge\ (2-\sqrt3)\sum_{j=0}^5\|v_j\|^2
       \ =\ 6(2-\sqrt3)\|\xi\|^2 .
\]
Indeed the cyclic shift on six entries with one negative wrap has the six orthogonal scalar eigenvectors \((1,\zeta,\ldots,\zeta^5)\) with \(\zeta^6=-1\), up to reversing the direction of the shift.
The least \(|1-\zeta|^2\) is \(2-\sqrt3\).
Expanding the vector tuple in this scalar basis proves the inequality.
The left side is \(3\langle \xi,(4-A)\xi\rangle\) in \(\Gamma_i\), since earlier unitary factors cancel and inverse letters give the same displacement norm.
This gives the upper bound \(2\sqrt3\), and switching both signs gives the lower bound.
The calculation is unchanged on a quotient.

As \(97^2-12\cdot28^2=1\), positivity at the proposed upper endpoint three now implies
\[
                 291I-13\bar A-28\bar A^2
                  =(3I-\bar A)(97I+28\bar A)\ \ge0 .                 \tag{1}
\]
Here the factors are commuting nonnegative functions of the same selfadjoint operator.

### Integer witnesses

Here is the finite calculation, including the rule producing the test vectors.
Use \(\epsilon=1\) first.
Enumerate in breadth-first order, with steps \(a,a^{-1},b,b^{-1}\), using the first normal form and assigning a single index to each distinct reduced pair.
The levels through radius eight need all four neighbors, which gives the ball through radius nine.
In both cases the sizes of these balls, starting at zero, are
\[
                        1,5,17,47,119,287,677,1577,3653,8435 .
\]
Let \(R\) denote restriction to \(B_8\), extending its vectors by zero when applying \(A\).
Start with \(x=100000\,\delta_1\).
At rounds \(j'=0,\ldots,249\) form \(y=Ax\).
Use \(z=28y\), except at \(j'\ge160\) on \(S_9\), where
\[
                 z_j=28y_j-49(y_j-\max(-1800,\min(1800,y_j))) .
\]
Set
\[
       u=56x+13R y+R A z,\qquad
       x_j^{\rm new}=
          \left\lfloor\frac{100000 u_j+\lfloor u_e/2\rfloor}{u_e}\right\rfloor,
\]
where \(e\) is the identity.
Each center \(u_e\) is positive in this calculation.
Only \(R A z\) is needed, so no adjacency list outside \(B_8\) is required.
The modifications to the outer sphere in this recursion help distribute the weights in the last test.
There is no convergence requirement.

Use \(f\) equal to the final vector and now \(g=Af\) without any modification.
Write
\[
          \Delta=13\langle f,g\rangle+28\|g\|^2-291\|f\|^2,
\]
and \(W_j\) for the sum of the \(j\) largest values of \(|g_u|^2\) at \(u\in S_9\).
The exact results of [words.py](../computations/programs/Yin_J_A0021/words.py) are

| Free rank | \(\|f\|^2\) | \(\langle f,g\rangle\) | \(\|g\|^2\) | \(\Delta\) |
| --- | ---: | ---: | ---: | ---: |
| 2 | 109610320976 | 327788294512 | 987291545960 | 8807711520 |
| 3 | 111729994580 | 334212791824 | 1007093532836 | 29956790340 |

| Free rank | \(k\) | \(28W_{k-1}\) | \(28W_k\) |
| --- | ---: | ---: | ---: |
| 2 | 48 | 8717330720 | 8876734608 |
| 3 | 255 | 29900077088 | 29976677136 |

In particular \(28W_{k-1}<\Delta\) in each row.
For \(\epsilon=-1\) multiply the input by \((-1)^j\) at height \(j\).
Every step changes height by an odd number, so the output changes by exactly the same rule and the tables persist.
This is used on \(\Gamma_i\) only.
In [verify.py](../computations/programs/Yin_J_A0021/verify.py) the second normal form agrees on all edges out of the inner ball and has pairwise distinct values on all 8435 indices.
For the same witness the check sums the signed contributions arriving at each endpoint, verifies both signs and sums \((3f_u-g_u)(97 f_u+28g_u)\) over the whole ball, obtaining \(-\Delta\).
[J21](../computations/programs/Yin_J_A0021/readme.md#reproduction) gives the commands and the exact arithmetic scope.

### What a quotient must identify

For a finite vector \(w\) let \(\pi_*w\) have coordinates obtained by summing \(w\) over the fibers of \(\pi\).
It intertwines the signed adjacencies because each step translates entire fibers bijectively.
There is no boundedness assertion for \(\pi_*\) on all of \(\ell^2\).
Testing (1) on \(\bar f=\pi_*f\) with \(\bar g=\pi_*g=\bar A\bar f\) yields
\[
             13\langle\bar f,\bar g\rangle
                +28\|\bar g\|^2-291\|\bar f\|^2\le0 .                 \tag{2}
\]
If the map were injective on \(B_9\), the left side would be \(\Delta>0\).
Thus two distinct elements of \(B_9\) have the same image, and their quotient is a new kernel element of length at most eighteen.

Suppose now no such nonidentity kernel element has length at most seventeen.
All sites of \(B_8\) are distinct in the quotient and disjoint there from the images of \(S_9\).
It follows that \(\|\bar f\|^2=\|f\|^2\) and \(\langle\bar f,\bar g\rangle=\langle f,g\rangle\).
The only possible decrease of \(\|g\|^2\) comes from the sites \(U\subset S_9\) in nonsingleton fibers.
The decrease is at most \(\sum_{u\in U}|g_u|^2\), since the new squared moduli are nonnegative.
By (2) we must have
\[
                      \Delta\le28\sum_{u\in U}|g_u|^2 .
\]
The second table forces \(|U|\ge k\).
Two different sites in one fiber cannot have geodesic words starting with the same letter, since cancelling that letter gives a nonidentity element of the kernel of length at most sixteen.
There are only four possible first letters.
This gives the fiber size and count bounds, and the length of the comparison of any two such sites must be eighteen.

### Comparison and limits

I checked [C2877](Yin_C_A2877_v1.md#two-pairs-without-a-relation-through-length-five) on signed returns, [C1773](Yin_C_A1773_v1.md#simultaneous-tests-on-identities) on lists of identities and [C1858](Yin_C_A1858_v1.md#a-finite-list-of-relations) on the different quotient from a common square and cube.
The one-relator forms here make the finite comparisons possible without a general word problem algorithm.
The proof gives a necessary pattern of additional equalities in an actual quotient.
It does not classify the possible quotients or assume that a height character of the one-relator group descends to them.

## Current assessment

[Selected decision](#decision-reviewed-radius-nine)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T10:43 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both one-relator groups, the support radius of the new relation and the necessary numbers of identifications under the absence of earlier ones. |
| argument | [Argument](#argument) | Free-by-cyclic forms, spectral endpoints, the exact integer test and the estimates on nonsingleton fibers of any quotient. |
| dependency | [J21](../computations/programs/Yin_J_A0021/readme.md#results-and-limits) | The two exact integer vectors, both signs, inner and outer ball checks, quadratic deficits and the sorted boundary weights. |
| support | [C2904](Yin_C_A2904_v1.md#decision-reviewed-opposite-triangles) | The two exceptional relations and their sign convention. |
| support | [C2877](Yin_C_A2877_v1.md#decision-reviewed-negative-returns) | Comparison with signed short return inequalities. |
| support | [C1773](Yin_C_A1773_v1.md#decision-reviewed-short-relations) | Comparison with word lists for another graph. |
| support | [C1858](Yin_C_A1858_v1.md#decision-reviewed-central-words) | Comparison with relations in a central quotient. |

### Decision reviewed-radius-nine

| Field | Value |
| --- | --- |
| date | 2027-01-01T10:48 |
| status | proved |
| reason | The review checks both normal forms, the negative six-step product and the exact computations, including a separate integer recomputation. The necessary additional relation and the affected sphere sizes hold for either sign. No logarithmic bound on a general quotient is inferred. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both one-relator groups, the support radius of the new relation and the necessary numbers of identifications under the absence of earlier ones. |
| argument | [Argument](#argument) | Free-by-cyclic forms, spectral endpoints, the exact integer test and the estimates on nonsingleton fibers of any quotient. |
| dependency | [J21](../computations/programs/Yin_J_A0021/readme.md#results-and-limits) | The two exact integer vectors, both signs, inner and outer ball checks, quadratic deficits and the sorted boundary weights. |
| support | [C2904](Yin_C_A2904_v1.md#decision-reviewed-opposite-triangles) | The two exceptional relations and their sign convention. |
| support | [C2877](Yin_C_A2877_v1.md#decision-reviewed-negative-returns) | Comparison with signed short return inequalities. |
| support | [C1773](Yin_C_A1773_v1.md#decision-reviewed-short-relations) | Comparison with word lists for another graph. |
| support | [C1858](Yin_C_A1858_v1.md#decision-reviewed-central-words) | Comparison with relations in a central quotient. |
| review | [R2895](../audits/reviews/Yin_R_A2895_v1.md#finding) | Independent review of both assertions and the proof, with reruns of J21 and a separate calculation of the balls and witnesses. |
