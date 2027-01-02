---
author: Yin
---

# Two valid row selections for one scalar input with a fixed spectral gap

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#next-discriminating-step-and-decision-conditions), I examined on 2 January 2027 UTC a converse to the use of [C2989](Yin_C_A2989_v1.md#a-single-matrix-of-differences).
The logarithm on its right can depend strongly on the selection.
This occurs with automorphisms of orders three and two and a scalar input whose own relative cost tends to zero.

## Statement

### Two arrays in one action

Use the summed regular trace for \(\mathcal P\).
For each torsion-free group \(B\) and integer \(r\ge1\) one can fix a torsion-free group \(G_r(B)\) containing \(B\times\langle t\rangle\), where \(t\) generates an extra infinite cyclic group, and one scalar \(A_r\in\mathbb Z G_r(B)\).
Finite generation and finite presentation of \(B\) are preserved.
Given any injective \(r\)-square
\[
             Z=(z_{ji}-1)_{1\le j,i\le r},\qquad
                             z_{ji}\in B\times\langle t\rangle ,
\]
including entries zero, one can choose an action \(\Gamma=\langle a,b\rangle\) with \(a\) of order three and \(b\) of order two and the following properties.

* For \(X=A_r A_r^*\), \(K\) the finite-orbit subgroup and \(Y=E_K X\),
  \[
       \|A_r\|_{\ell^1}=3r,\qquad
       r^2 I\le X\le 9r^2 I,\qquad Y=(4r^2+r)I .
  \]
  Thus (1) of C2987 holds at \(d=\log9\).
  In fact \(\mathcal P_{G_r(B)}(A_r)=\log(2r)\) and the [loss of C2989](Yin_C_A2989_v1.md#normalizing-using-only-the-actual-orbit) is \(\log(1+1/(4r))\).
* There are \(m=r+1\) occupied right cosets with coefficient tuple orbit of size \(b_0=12r\).
  In this same action two choices of \(r\) extensions from the identity row both satisfy [C2988's first case](Yin_C_A2988_v1.md#short-words-fixing-a-prescribed-finite-state), including a strict rank increase at every step.
  Their respective reduced squares are exactly
  \[
                              Z,\qquad (t-1)I_r .                     \tag{1}
  \]
  Their logarithms are \(\mathcal P_{B\times\langle t\rangle}(Z)\) and zero respectively.

### Exact encoding and quantifiers

Every injective \(n\)-square \(T\) over \(\mathbb Z B\) of coefficient sum \(c\) can be encoded in the first array of (1) with
\[
       r=n+2c,\qquad \|Z\|_{\ell^1}\le12c,\qquad
                \mathcal P_{B\times\langle t\rangle}(Z)
                                       =\mathcal P_B(T) .            \tag{2}
\]
The equality includes negative infinity.
Consider the tests on **every** first array of (1) in these constructions, allowing \(B\) to vary through torsion-free groups.

1. Finiteness of each such logarithm is equivalent to individual finiteness in the torsion-free Task, including singular matrices.
   The same equivalence holds with \(B\) and the Task groups both restricted to finitely presented torsion-free groups.
2. Uniform finite lower bounds on these logarithms at every bounded \(r\) are equivalent to the complexity-controlled lower bounds on arbitrary torsion-free groups.
   It even suffices for the uniform question to fix \(B=U\), one finitely presented torsion-free group containing all finitely presented torsion-free groups as in [C1397](Yin_C_A1397_v1.md#statement).
   If a bound \(-F(r)\) holds at each size on this fixed choice, one may take
   \[
                   -\max_{1\le j\le n+2c}F(j)                        \tag{3}
   \]
   for every \(n\)-square integral input of coefficient sum at most \(c\) on every torsion-free group, with \(F\ge0\).
   The transfer preserves explicit bounds.

For fixed \(B,r\), the action can vary with \(Z\), but both arrays for a given \(Z\) use the same action and the same input.
Thus a lower bound required of **all** selections, even with these restrictions, would solve the corresponding Task question.
This does not give the same obstruction to choosing **one** favorable selection.

## Argument

### Encoding by differences

Put \(v=t-1\).
Express \(T\) by its \(c\) signed occurrences of group elements, with repetitions according to the integral coefficients.
For the occurrence of \(+g\) at \((i,j)\) set
\[
                           p=gt,\qquad q=g ,
\]
and interchange \(p,q\) for the occurrence of \(-g\).
Then \((p-1)-(q-1)\) is precisely the signed occurrence times \(v\).

Use two additional coordinates for each occurrence.
Let \(S\) be block diagonal with one block
\(\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)\) per occurrence.
Define \(U_1\) of size \(n\) by \(2c\) and \(V_1\) of size \(2c\) by \(n\) as follows.
On the two columns of the occurrence, \(U_1\) has entries \(p-1,q-1\) in row \(i\) and zeros elsewhere.
On its two rows \(V_1\) has entries \(0,1\) in column \(j\) and zeros elsewhere.
Use
\[
                 Z=\begin{pmatrix}0&U_1\\v V_1&v S\end{pmatrix}.
\]
Each entry has the required form with \(z=e\) for zero.
There are at most six nonzero entries per occurrence, counting the two in \(U_1\), one in \(vV_1\) and three in \(vS\).

Right multiplication by the lower block shear with off-diagonal \(-S^{-1}V_1\) gives
\[
     \begin{pmatrix}Tv&U_1\\0&vS\end{pmatrix}
       =
        \begin{pmatrix}I&0\\0&vS\end{pmatrix}
        \begin{pmatrix}I&U_1\\0&I\end{pmatrix}
        \begin{pmatrix}Tv&0\\0&I\end{pmatrix}.
\]
Indeed \(S^{-1}V_1\) on the two rows contributes \((-1,1)^{\mathsf T}\), so \(-U_1 S^{-1}V_1=Tv\).
The difference \(v\) is injective with logarithm zero by [C2988's circle calculation](Yin_C_A2988_v1.md#the-last-assertions).
All these square factors are injective.
Each shear has logarithm zero by [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero), since a sign conjugation takes it to its inverse.
The scalar matrix \(S\) has determinant one.
Multiplicativity for the bounded factors including the case of infinite loss as in [C2988 (1)](Yin_C_A2988_v1.md#removing-a-row-and-a-column) proves (2).

### Two permutations with group labels

Take a cycle with \(4r\) vertices in cyclic order.
Add a matching of \(2r\) edges joining consecutive vertices in pairs, using new edges even when the cycle already has the same endpoints.
Let \(\Omega\) be the \(12r\) half-edges of the resulting cubic multigraph, and fix \(o\in\Omega\).
Let \(\alpha\) cycle the three half-edges at each vertex and \(\beta\) interchange the two half-edges of each edge.
The rotations and the swaps along cycle edges alone connect all half-edges, since one can reach every half-edge at a given vertex by forward rotations.
We will use \(\alpha=a^{-1},\ \beta=b^{-1}\).

Let \(G_r(B)\) be the free product of \(B\times\langle t\rangle\) with the free group on
\[
           y_v,\ u_{vi}\qquad(v\in\Omega,\ 1\le i\le r),
\]
with one \(y_v\) per half-edge and \(r\) letters \(u_{vi}\) there.
It is torsion-free since a cyclically reduced word of free product length at least two has powers of unbounded length and each factor is torsion-free.
Taking the indicated direct product and then adjoining finitely many free letters preserves finite generation and finite presentation when present.

Fix the first factor pointwise under both automorphisms.
On \(y_v\) use the indicated permutations of the index \(v\).
Let \(\alpha\) also permute the first indices of the \(u_{vi}\) without changing \(i\).
Orient the matching edges arbitrarily and number them \(1,\ldots,2r\).
Assign to them rows of labels
\[
     z'_{ji}=z_{ji}\quad(1\le j\le r),\qquad
     z'_{r+j,i}=
     \begin{cases}
       t & i=j,\\
       e & i\ne j
     \end{cases}
                                \quad(1\le j\le r).
\]
On a matching edge \(j\) oriented from half-edge \(v\) to half-edge \(v'\) define
\[
        \beta(u_{vi})=z'_{ji} u_{v'i},\qquad
        \beta(u_{v'i})=(z'_{ji})^{-1} u_{vi}.
\]
On cycle edges just swap the first indices.
The free product definition gives endomorphisms, and \(\alpha^3=\beta^2=1\) on every generator, so they are automorphisms.
The orders are exact on the \(y_v\).

For every \(v\) choose a word \(p_v\) from \(o\) to \(v\) and a word \(q_v\) back to \(o\) using only forward rotations and cycle-edge swaps, with \(p_o=q_o=e\).
Shortest paths with those allowed moves have length at most \(12r-1\).
The words describe the motions of the \(y\)-indices and of the \(u\)-indices starting at the indicated half-edge, so no matching label is introduced along either chosen path.
For matching edge \(j\) put \(h_j=q_{v'}\beta p_v\).
Then
\[
                h_j y_o=y_o,\qquad h_j u_{oi}=z'_{ji}u_{oi}.
\]
These are inverse words of length at most \(24r-1\).
The last \(r\) returns move one root letter at a time by \(t\), and their powers move it by the corresponding powers of \(t\).

### The scalar input and the two selections

Put
\[
                  A_r=2r y_o+\sum_{i=1}^r u_{oi}^{-1}.
\]
This choice is independent of \(Z\).
Use \(g_1=e,\ g_{i+1}=u_{oi}^{-1}\).
The marker \(y_o\) has finite orbit.
The right \(K\)-cosets of the selected \(g_i\) are distinct.
Indeed each nonidentity ratio from this list has infinite orbit by using powers of the return moving just one of its nontrivial letters.
Explicitly the ratio \(u_{oi}^{-1}u_{oj}\) for \(i\ne j\) has images \(u_{oi}^{-1}t^{-n}u_{oj}\) under the \(n\)-th powers of the return assigned to \(i\).
Likewise the ratios involving \(e\) give distinct images.
The coefficients in the coset presentation are \(2r y_o\) and \(r\) identity coefficients.
Their tuple orbit has size \(12r\), since the index set is transitive and the \(y_v\) are distinct.
Its stabilizer is exactly the stabilizer of \(y_o\).

Use either the first \(r\) or the last \(r\) matching returns, in each case after the empty word.
They are left extensions of the empty word and lie in that stabilizer with the required length bound.
They can even be used in the generating list of [C2988](Yin_C_A2988_v1.md#generating-the-stabilizer-by-short-returns), using the chosen paths of length at most \(b_0-1\).
The ratios in its first row are \(x_{i+1}=u_{oi}\), and
\[
                  (h_j x_{i+1})x_{i+1}^{-1}=z'_{ji}.
\]
Consequently the two reduced arrays are exactly (1).
By the elimination in C2988 each full stack has rank \(r+1\), since the prescribed \(Z\) and the other square are injective.
Each prefix therefore has rank equal to its row count, since adding a row can increase rank by at most one.
The subgroup trace on each array agrees with its ambient trace by right coset decomposition.
This proves every selection assertion.

### The logarithm of the input

The norm of the sum after the first term of \(A_r\) is at most \(r\).
The first term is a scalar times a unitary, so testing \(A_r^*\) gives the two bounds on \(X\).
The lower bounds for \(aX,bX\) then give the quadratic inequality with \(e^d=9\).
Distinct cosets give \(E_K X=(4r^2+r)I\) by [C2987](Yin_C_A2987_v1.md#filling-the-common-kernel).

Write \(A_r=2r y_o(I+V)\).
Every term of \(V\) has degree one for the homomorphism to \(\mathbb Z\) sending \(y_o\) to \(-1\) and everything else among the free generators and the first factor to zero.
Thus \(\tau_G(V^n)=0\) for \(n\ge1\), and \(\|V\|\le1/2\).
For \(F_s=I+sV,\ 0\le s\le1\), apply the [trace power series argument in C1192](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) to \(F_s^*F_s\), whose spectrum lies in \([1/4,9/4]\).
Cyclicity and the norm-convergent inverse series give
\[
             \frac{d}{ds}\tau_G\log(F_s^*F_s)
                         =2\operatorname{Re}\tau_G(F_s^{-1}V)=0 .
\]
This proves the stated logarithm.
Subtracting \(2\log(2r)\) from \(\log(4r^2+r)\) gives the claimed relative cost.

### Individual and uniform tests

The necessity in each test follows from \(B\times\langle t\rangle\) being torsion-free and \(\|Z\|_{\ell^1}\le2r^2\) for an arbitrary array of this form.
If each first array has finite logarithm, (2) gives individual finiteness for every injective integral square on every allowed \(B\).
Use [C1397, part 1](Yin_C_A1397_v1.md#statement) with the normal subgroup of order one to include singular matrices, using its finitely presented version only when the class is restricted accordingly.

For the uniform assertion, even testing on \(U\) gives finite lower bounds on all injective integral squares of bounded size and coefficient sum there, by (2).
It follows that the [finitely presented rank assertion A0004](../tasks/Yin_T_A0004_v1.md#original-question) holds.
Otherwise [C1396](Yin_C_A1396_v1.md#statement) with normal subgroup of order one gives an injective divergent integral square on a finitely presented torsion-free group, hence also on \(U\) by subgroup inclusion.
Now apply [C1397, part 3, (2)](Yin_C_A1397_v1.md#statement) to compare the infimum over arbitrary torsion-free groups to that over injective squares on \(U\) at the same bounds.
This gives (3) for \(n,c\ge1\) and the zero input is immediate.
There is no use of a one-group individual test for all torsion-free groups.

The construction uses only the quadratic inequality on the scalar input.
It supplies no nontrivial exact scaled Gram identity.

## Current assessment

[Selected decision](#decision-reviewed-two-selections)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T00:31 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two row selections with prescribed and zero logarithms for the same scalar input under periods three and two, and equivalence of testing all first selections to the torsion-free questions at the respective scopes. |
| argument | [Argument](#argument) | Two coordinates per signed occurrence, inverse words along a cubic multigraph, prescribed returns at the root, and the injective reductions with the precise scope of finite presentation. |
| dependency | [C2988](Yin_C_A2988_v1.md#decision-reviewed-orbit-rows) | Allowed short returns, rank increments, elimination and the logarithm of a cyclic difference. |
| support | [C2989](Yin_C_A2989_v1.md#decision-reviewed-row-loss) | Definition of the summed relative loss and the row test. |
| dependency | [C2987](Yin_C_A2987_v1.md#decision-reviewed-orbit-loss) | The Gram and coset conventions and the restriction to the diagonal. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Elementary shears in the logarithmic ring. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Trace derivative along positive invertibles. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Injective reduction on the appropriate class and the equality of uniform infima under A0004. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Injective divergent example in the finitely presented case of failure of A0004. |
| support | [A0004](../tasks/Yin_T_A0004_v1.md#original-question) | The rank hypothesis restricted to finitely presented torsion-free groups. |

### Decision reviewed-two-selections

| Field | Value |
| --- | --- |
| date | 2027-01-02T00:36 |
| status | proved |
| reason | The signed occurrences give an exact encoding by differences. The cycle and matching give two valid full-rank selections in one action. Testing the whole first family recovers both original torsion-free questions, using the fixed universal group only at the justified uniform scope. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two row selections with prescribed and zero logarithms for the same scalar input under periods three and two, and equivalence of testing all first selections to the torsion-free questions at the respective scopes. |
| argument | [Argument](#argument) | Two coordinates per signed occurrence, inverse words along a cubic multigraph, prescribed returns at the root, and the injective reductions with the precise scope of finite presentation. |
| dependency | [C2988](Yin_C_A2988_v1.md#decision-reviewed-orbit-rows) | Allowed short returns, rank increments, elimination and the logarithm of a cyclic difference. |
| support | [C2989](Yin_C_A2989_v1.md#decision-reviewed-row-loss) | Definition of the summed relative loss and the row test. |
| dependency | [C2987](Yin_C_A2987_v1.md#decision-reviewed-orbit-loss) | The Gram and coset conventions and the restriction to the diagonal. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Elementary shears in the logarithmic ring. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Trace derivative along positive invertibles. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Injective reduction on the appropriate class and the equality of uniform infima under A0004. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Injective divergent example in the finitely presented case of failure of A0004. |
| support | [A0004](../tasks/Yin_T_A0004_v1.md#original-question) | The rank hypothesis restricted to finitely presented torsion-free groups. |
| review | [R2984](../audits/reviews/Yin_R_A2984_v1.md#finding) | Independent review of the entire encoding, both automorphisms, ranks and logarithms, the fixed-input quantifiers, and the scopes of the reductions through C1396 and C1397. |

The constructed scalar tests satisfy the quadratic inequality.
The last sentence of the argument makes no assertion excluding unrestricted rectangular product factors.
