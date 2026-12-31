---
author: Yin
---

# Two different divisibility tests for invariant convolution rings

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), [C2655](Yin_C_A2655_v1.md#statement) pairs the primitive contributions of order two by a swap.
We distinguish integrality of all the Taylor coefficients from rationality of the entire function at each site count as defined in [C2668](Yin_C_A2668_v1.md#trace-polynomials-and-rationality).
One condition tests orders of elements, the other orders of subgroups.

## Statement

Let \(J\) be any discrete group and \(A\) a finite group of order \(L\ge1\).
Put
\[
             \Delta=*_{i\in A} J_i,\qquad
             G=\Delta\times\mathbb Z^A,\qquad
             \mathcal R_D=(DG)^A ,
\]
where \(A\) permutes the copies of \(J\) and the standard coordinates of the abelian factor by its left regular action.
Use any unital subring \(D\) of a commutative rational algebra, with \(A\) acting trivially on the coefficients.
For a square matrix \(H\) over this invariant ring use the functions
\[
      R_m(z)=\exp\left(-\sum_{n\ge m} b_{m,n} z^n/n\right)
\]
of C2668, counting distinct sites including the matrix indices in closed walks of length \(n\), with left convolution and summed regular trace on \(G\).

1. All \(R_m\) belong to \(1+zD[[z]]\) for every \(D\) and every such matrix if and only if every finite **element order** in \(J\) divides \(L\).
   Necessity uses only \(D=\mathbb Z\) and scalar inputs.
2. With \(d_m(J)\) the least common multiple of the orders of finite subgroups of \(J\) whose orders divide \(m\), put
   \[
                         e_m=\frac{d_m(J)}{\gcd(d_m(J),L)} .          \tag{1}
   \]
   Then \(R_m^{e_m}\) is a quotient of polynomials over \(D\) with constant terms one.
   This is the least positive exponent for rationality even over \(\mathbb C\) when testing only positive boundedly invertible integral Gram matrices from the invariant ring.
   Consequently all \(R_m\) are rational on the entire invariant ring for every order and choice of coefficients if and only if every finite **subgroup order** in \(J\) divides \(L\).
3. More explicitly, given \(F\le J\) of finite order \(h\ge2\) dividing \(m\), take \(r=m/h\), with \(\mathbf J_r\) the all-ones matrix.
   Write \(F_i\le J_i\) for its copies.
   The positive boundedly invertible integral matrix
   \[
           V=I_r+\mathbf J_r Y,\qquad
                       Y=\sum_{i\in A}\sum_{g\in F_i}g                \tag{2}
   \]
   gives \(R_m\) for \(H=V^2\) of order \(L/h\) at a positive point specified below.
   Order here is the ordinary order of the rational power \(R_m^{e_m}\) divided by \(e_m\).

All assertions include arbitrary independent coefficient variables on the \(A\)-orbits of labels and matrix positions, where each matrix position is fixed by \(A\).

## Argument

### Finite subgroups and the combined action

In \(G\rtimes A\), division by the abelian coordinate group gives
\[
                          \Delta\rtimes A\simeq J*A.                \tag{3}
\]
Indeed the copies of \(J\) are the conjugates of the identity copy by the individual elements of \(A\), and these identifications give mutually inverse maps by the free product presentation.
Every finite subgroup of \(G\rtimes A\) injects into (3), since the removed subgroup is torsion-free.
In \(J*A\) every finite subgroup is conjugate into a factor, by the action on the free product tree without inversions.
This follows also by taking the finite subtree spanned by an orbit and successively removing its leaves, with no possible edge inversion at the last step.
See the [tree presentation in C399 v3](Yin_C_A0399_v3.md#classes-and-tree-actions).
The projection of (3) to \(A\) is trivial on a conjugate of \(J\) and injective on a conjugate of \(A\).
It follows that any finite subgroup of \(G\rtimes A\) meeting \(G\) nontrivially is contained in \(G\) and isomorphic to a subgroup of \(J\).

Let \(G\) act by \(g:x\mapsto xg^{-1}\) and \(A\) by the automorphisms above, each fixing matrix indices.
Together they act as \(G\rtimes A\).
The stabilizer of a nonempty finite set \(S\) of sites in the combined group is finite, since its intersection with \(G\) acts freely on points of \(S\) and its quotient by that intersection is finite.
Its projection to \(A\) is exactly the stabilizer of the translation class \([S]\).
Whenever \(G_S\ne1\), this projection is trivial.
Thus the orbit of \([S]\) under \(A\) has size \(L\).

### Taylor coefficients

Use the [primitive cycle calculation in C2652](Yin_C_A2652_v1.md#primitive-words-and-finite-orders).
The alphabet uses the matrix position and the group label for each step, with its given scalar weight.
For a primitive cyclic list of length \(l\) closing in the matrix indices, let \(w\) be the product of weights and \(h\) the order of its group product.
An infinite order gives no contribution.
For \(h<\infty\), the closing repetitions have multiplicities \(hj\) for \(j\ge1\).
All visit the same set of sites as the first closing repetition up to translation and choice of starting point.
Changing the cyclic representative merely reroots this closed walk before moving the initial group coordinate to the identity.
There are \(l\) distinct rotations by minimality of the period.
The entire factor
\[
                             (1-w^h z^{lh})^{1/h}
\]
therefore belongs to the calculation at one \(m\).
The action of \(A\) preserves the site count and weight.

Suppose \(h>1\).
No nonidentity \(\alpha\in A\) fixes this primitive cyclic class.
If it fixes the list pointwise, all labels fixed by it lie in the torsion-free abelian coordinate group, since the free product syllable indices are moved by \(\alpha\).
This cannot give product of order \(h\).
If it acts by a nonzero rotation, take a power \(\beta\) of \(\alpha\) giving the least positive rotation in the cyclic subgroup of rotations generated by that action.
This rotation has some order \(s>1\) and the list consists of \(s\) successive translates by \(\beta\) of its first block, using the inverse power if needed for direction.
Then \(\beta^s\) fixes the list pointwise, forcing \(\beta^s=1\) by the preceding case.
For the product \(g\) of the labels of the first block, the product of the full list is \((g\beta)^s\) in \(G\rtimes A\).
The finite cyclic group generated by \(g\beta\) would meet \(G\) nontrivially and project nontrivially to \(A\), contrary to (3).

Thus these factors of order \(h>1\) occur in groups of \(L\) identical factors.
Each such \(h\) occurs in \(J\) by (3), so \(h\mid L\) gives the claimed Taylor integrality by multiplication, with finitely many contributions in each degree.
Conversely take an element of \(J\) of order \(h>1\) and sum its \(L\) copies.
Closed positive words of length \(h\) are just the \(L\) pure repetitions, by free product normal form.
Each visits exactly \(h\) sites, giving coefficient \(-L/h\) in \(R_h\).
This proves necessity.

### Rationality and the exact exponent

In [C2668 (1)](Yin_C_A2668_v1.md#trace-polynomials-and-rationality) the section determinants agree under the combined action.
Whenever the order \(h=|G_S|\) exceeds one, the full orbit of \([S]\) contributes the inner quotient to the power \(L/h\).
Since \(h\) occurs in \(J\) and divides \(m\), multiplying by \(e_m\) clears the denominator.
Indeed \(e_m\) is the smallest positive integer with \(d_m(J)\mid L e_m\).
Trivial stabilizers require no clearing.

To prove sharpness take (2).
Each subgroup sum is \(h\) times a projection and \(\mathbf J_r\) is positive, so \(V\ge I_r\).
For \(L=1\) the component calculation of C2668 applies unchanged.
For \(L>1\), write \(V^2=I_r+\mathbf J_r(2Y+rY^2)\).
The coefficients of \(2Y+rY^2\) are
\[
 \begin{array}{c|l}
        a=2L+r(L^2+L(h-1)) & \text{at the identity},\\
        b=2+r(2L+h-2)       & \text{at nonidentity elements of the }F_i,\\
        r                   & \text{at products of two nonidentity elements in different listed factors}.
 \end{array}
\]
All others vanish.
This follows by squaring the subgroup sums and using uniqueness of the reduced two-syllable words.
In particular \(a>b>r\).

Among sections on at most \(m\) sites the largest possible eigenvalue is
\[
                          \lambda=1+ra+(m-r)b .                       \tag{4}
\]
Indeed each row sees at most \(r\) sites at the same group coordinate and every other coefficient in the second summand is at most \(b\).
For a smaller section the row sum bound is strictly smaller than (4).
Equality in the eigenvalue bound on a section of size \(m\) forces connectedness, since every proper component has strictly smaller bound.
Every row sum must then equal \(\lambda\), by taking absolute values in a top eigenvector at a largest coordinate and propagating equality to every neighbor.
This requires all \(r\) sites at each represented group element and all other coefficients equal to \(b\).
Translate one group coordinate to the identity.
All others are in the same \(F_i\), since a difference between two nonidentity elements of different factors has reduced length two.
There are precisely \(h\) coordinates, hence they form that entire \(F_i\).

Conversely every such section has constant row sum \(\lambda\) and strictly positive entries, so equality holds with a simple eigenvalue, by the same maximal-coordinate argument.
There are \(L\) different translation classes of these sections, each with stabilizer of order \(h\).
Indeed a right translate of a subgroup containing the identity as one of its translated points is the subgroup itself.
Thus at \(z=1/\lambda\) only these full sets contribute to the order in (1) of C2668.
For \(L=1\) the same value of (4) is \((m+1)^2\).
The order is \(L/h\) in both cases.
If any positive exponent \(e\) makes the functions rational, then \(h\mid L e\), by comparing ordinary orders after passing to a common power.
Using every eligible \(h\) proves (1) and the assertions about all \(m\).

## Current assessment

[Selected decision](#decision-reviewed-orbit-orders)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T04:23 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Taylor integrality detected by element orders, rationality denominators detected by subgroup orders, independent coefficient variables and detecting positive Gram matrices. |
| argument | [Argument](#argument) | Finite-subgroup intersection in the combined action, free action on primitive classes, exact orbit powers and a maximal section eigenvalue. |
| dependency | [C2668](Yin_C_A2668_v1.md#decision-reviewed-site-denominators) | Formal determinant grouped by visited sets, the product over sections, the finite component test. |
| dependency | [C2652](Yin_C_A2652_v1.md#decision-reviewed-hermitian-criterion) | Primitive cyclic lists, finite orders and formal powers in the determinant. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Tree action and vertex stabilizers for a free product. |
| support | [C2655](Yin_C_A2655_v1.md#decision-reviewed-swap-ring) | Two-factor version of the primitive swap obstruction. |

### Decision reviewed-orbit-orders

| Field | Value |
| --- | --- |
| date | 2026-12-31T04:30 |
| status | proved |
| reason | The primitive classes have full orbits when their products have nontrivial finite order. The exact powers for sections are attained at the simple top eigenvalues, with every smaller section excluded. The isolated review checked both converses on the stated matrix classes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Taylor integrality detected by element orders, rationality denominators detected by subgroup orders, independent coefficient variables and detecting positive Gram matrices. |
| argument | [Argument](#argument) | Finite-subgroup intersection in the combined action, free action on primitive classes, exact orbit powers and a maximal section eigenvalue. |
| dependency | [C2668](Yin_C_A2668_v1.md#decision-reviewed-site-denominators) | Formal determinant grouped by visited sets, the product over sections, the finite component test. |
| dependency | [C2652](Yin_C_A2652_v1.md#decision-reviewed-hermitian-criterion) | Primitive cyclic lists, finite orders and formal powers in the determinant. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Tree action and vertex stabilizers for a free product. |
| support | [C2655](Yin_C_A2655_v1.md#decision-reviewed-swap-ring) | Two-factor version of the primitive swap obstruction. |
| review | [R2651](../audits/reviews/Yin_R_A2651_v1.md#finding) | Independent review of both divisibility criteria, the least power and the Gram witnesses, including the comparison and dependency scopes. |
