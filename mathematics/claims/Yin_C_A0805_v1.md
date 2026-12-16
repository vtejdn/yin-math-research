---
author: Yin
---

# Distant cosets, matching moments and determinant loss

A fixed rational expression may be close in rank to an operator supported on a single coset.
For [A0006](../tasks/Yin_T_A0006_v2.md#contract) one can use the word distance to that coset alone.
There is no need to choose a second field or an action on a matrix space as in [C798](Yin_C_A0798_v1.md#statement).
The loss here is logarithmic in the distance, and the construction preserves torsion-freeness.

A strategic investigation for Yin on 16 December 2026 UTC suggested comparing two copies of the expression agreeing on the subgroup and testing the first word that reaches the coset.
We use two conjugate copies inside a group with abelian normal subgroup.
Adding a single infinite cyclic coordinate to a marked letter preserves all short relations while changing a kernel dimension.

## Statement

Fix a scalar rational regular expression \(P\) in a finite list of group letters, built from rational numbers using sums, products, adjoints and relative inverses on supports.
Let \(s\) be a list of elements of a discrete group \(J\), \(H\le J\), \(w\in J\).
Use left convolution and write \(U_H\) for the algebra affiliated with the group von Neumann algebra of \(H\), included in \(U_J\).
Ranks and nullities use the group trace summed on matrix diagonals.
Assume there is \(D\in U_H\) with
\[
      \delta=\operatorname{rk}D>0,\qquad
      \operatorname{rk}\big(P(s)-wD\big)\le\delta/16 .               \tag{1}
\]
Let \(L\) be the least length of a word in \(s^{\pm1}\) belonging to \(wH\), provisionally \(+\infty\) if none exists.
Neither an expression for \(D\) nor generation of \(J\) by \(s\) is required.

There is a fixed square integral word matrix \(Y\) depending only on \(P\), of size \(q\), with the following conclusions.

1. The distance \(L\) is finite.
   There are two markings \(S_0,S_1\) of finitely generated groups, torsion-free if \(J\) is torsion-free, which satisfy exactly the same relations of length less than \(L\), with
   \[
                 \nu(Y(S_0))-\nu(Y(S_1))\ \ge\ 3\delta/4.           \tag{2}
   \]
   In particular if \(\delta\) stays bounded below and \(L\) tends to infinity for a sequence of data, there is a nullity jump for a fixed integral matrix on a sequence converging in the space of marked groups, in the same class.

2. Write \(b_T(u)\) for the trace of the positive singular values in \((0,u]\), excluding the kernel.
   With constants \(C_P,C_P'>0\) independent of the data, for \(L\ge C_P\),
   \[
         b_{Y(S_1)}\left(\frac{C_P\log(4q/\delta)}{L}\right)
                       \ge \delta/2,\qquad
         \mathcal P(Y(S_1))\le C_P'-\tfrac{\delta}{2}\log(1+L).     \tag{3}
   \]
   Here \(\mathcal P\) is the unnormalized logarithmic determinant omitting zero.
   The second estimate holds also for smaller \(L\), with a suitable \(C_P'\).

3. Thus unbounded \(\delta\log(1+L)\) for a fixed \(P\) refutes a fixed-template lower bound, and gives **one injective integral Gram matrix with logarithmic determinant \(-\infty\)** over a finitely generated group.
   For torsion-free input groups the fixed-template conclusion holds within the torsion-free class.
   The individual conclusion also holds in that class if [complex strong Atiyah for torsion-free groups](../tasks/Yin_T_A0001_v1.md#contract) fails.

For fixed \(P,s\), the [distances are bounded](#fixed-input-letters) even with the subgroup and coefficient varying.
No family with unbounded \(\delta\log(1+L)\) is assumed to exist.

## Argument

### Markings with the same short relations

Write \(X=J/H\) for the set of left cosets, \(o=H\), \(v=wH\).
Use the group
\[
          \mathcal G=(\mathbb Z^{(X)}\rtimes J)\times\langle t\rangle ,
              \qquad \langle t\rangle\cong\mathbb Z
\]
where \(J\) permutes the basis of the direct sum by left translation.
Denote its basis elements in multiplicative notation by \(a_x\).
In particular \(g a_x g^{-1}=a_{gx}\).
An element of finite order has finite-order projection to \(J\), so if \(J\) is torsion-free then so is \(\mathcal G\).
Take
\[
                 S_i=(s,a_o,a_v t^i),\qquad i=0,1,
\]
each regarded as a marking of the subgroup it generates.

In a word of length \(n<L\), a use of either added letter or its inverse contributes a signed unit to the coordinate \(p o\) or \(p v\), respectively, for a prefix \(p\) read in \(J\) after deleting all added letters.
The two sets of coordinates encountered are disjoint.
Otherwise \(pH=p'wH\) and \((p')^{-1}p\) is represented by the segment between the two prefixes or its inverse, of length at most \(n\), and lies in \(wH\).
Thus if the word is trivial at \(S_0\), the exponent sum of the last letter is zero by summing its coordinates.
It is trivial at \(S_1\).
The converse follows by forgetting \(t\).
This calculation also works for every finite \(n\) if \(L=\infty\).

### The rank difference

For a formal pair of extra letters \(a,b\), consider
\[
                         F=P(s)a-bP(s).
\]
Since \(a_o\) commutes with \(H\), it commutes with \(U_H\) by spectral calculus on affiliated operators.
Thus
\[
                 wD a_o=a_v wD,\qquad
          wD a_o-a_v t^i wD=(1-t^i)a_v wD.                        \tag{4}
\]
For \(i=0\) the last operator has rank zero and for \(i=1\) it has rank \(\delta\).
Indeed \(1-t\) is an affiliated unit, since the regular bilateral shift and its adjoint have no nonzero fixed vector on any infinite cyclic orbit.
Replacing \(wD\) by \(P(s)\) costs at most \(\delta/8\) in rank by (1) and the [rank inequalities of C417](Yin_C_A0417_v1.md#operations-and-limits).
Consequently \(\operatorname{rk}F(S_1)-\operatorname{rk}F(S_0)\ge3\delta/4\).

Use the [graph equations of C516, (3)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) for \(P(s)\) with scalar input and output.
Take two copies, give them inputs \(a x,x\), and impose the equation \(y_1-b y_2=0\) on their outputs.
Include the common variable \(x\) and the input equations explicitly.
Clear rational denominators and pad with zero rows or columns to a square matrix \(Y\), using one fixed formal matrix for all evaluations.
Before padding the projection of the affiliated kernel onto \(x\) has image exactly \(\ker F\).
Every \(x\) in this kernel has both lifts by the graph equations.
When \(x=0\) both outputs must be zero and the two remaining homogeneous auxiliary systems are independent of the added letters.
The dimensions of those kernels are the same at both markings, since the original letters are identical inside \(\mathcal G\).
Hence the difference of the two nullities is exactly the opposite of the difference of the two ranks of \(F\).
This uses additivity on projecting a kernel onto a coordinate, equivalently the equality of initial and final support traces for the coordinate map restricted to the kernel.
The dimensions agree in each marked subgroup and the ambient group by decomposition into right cosets, also for the graph equations.
This proves (2).
If \(L=\infty\) the two marked groups are isomorphic with their markings, contradicting (2).

For the jump assertion take a subsequence on which the truth of each word relation stabilizes for \(S_0\), by diagonal extraction on the countable set of words.
It stabilizes to the same truth value for \(S_1\).
The eventual relators form a normal subgroup in the free group and give a common limiting marking.
Torsion-freeness passes to this limit by the implication \(g^n=1\Rightarrow g=1\) for each fixed word and \(n\ge1\).
The two sequences of nullities cannot both converge to the nullity at that marking by (2).

### From moments to small singular values

Let \(r\ge1\) bound the lengths of words in \(Y\), and \(B>1\) bound its operator norm at every marking, using the coefficient sum.
Write \(Y_i=Y(S_i)\).
For \(L\ge8r\) take \(m=\lfloor (L-1)/(4r)\rfloor\).
For every polynomial \(p\) of degree at most \(2m\) we have
\[
                    \operatorname{tr}p(Y_0^*Y_0)
                        =\operatorname{tr}p(Y_1^*Y_1)             \tag{5}
\]
because all the words used have length at most \(4rm<L\).

Use the [Chebyshev calculation of C349](Yin_C_A0349_v1.md#the-size-of-a-positive-regular-gap).
For \(0<u<B\) put
\[
      p(t)=\left(
       \frac{T_m((B^2+u^2-2t)/(B^2-u^2))}
            {T_m((B^2+u^2)/(B^2-u^2))}\right)^2 .
\]
Here \(T_m(\cos x)=\cos(mx)\).
Then \(p(0)=1\), \(0\le p\le1\) on \([0,B^2]\), and
\[
        \max_{[u^2,B^2]} p\le4\left(\frac{B-u}{B+u}\right)^{2m}
                                \le 4\exp(-4mu/B).
\]
Indeed on \([1,\infty)\) the identity
\(2T_m((x+x^{-1})/2)=x^m+x^{-m}\) for \(x\ge1\) gives monotonicity and the denominator estimate with \(x=(B+u)/(B-u)\).
Thus (5) and (2) imply
\[
           3\delta/4\le b_{Y_1}(u)+4q\exp(-4mu/B).
\]
Choose \(u=C_P\log(4q/\delta)/L\) with \(C_P\) large enough to make the second term at most \(\delta/4\), using \(m\ge L/(8r)\) for integral \(L\ge8r\).
If \(u\ge B\) the tail conclusion is immediate from (2) and the norm bound.
This proves the first estimate of (3).

The positive logarithmic integral is at most \(q\log B\).
The negative part, with positive sign, is at least \((\delta/2)\log(1/u)\), an inequality valid also when \(u>1\).
The term \(\delta\log\log(4q/\delta)\) is bounded on \(0<\delta\le1\).
Absorbing it and the bounded changes for \(L<C_P\) into the constant proves (3).

### Consequences for the individual determinant

When \(\delta\log(1+L)\) is unbounded, (3) gives a sequence with unbounded negative logarithmic integrals for the fixed integral matrix \(Y\).
The [combination of templates in C448, (7)](Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) gives one divergent integral in the torsion-free class if strong Atiyah fails there.
In the general class it applies unconditionally with the half-trace projection of the order-two group, as explained in [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero).
The same section of C461 passes from individual failure to an injective integral Gram matrix in the chosen class.
None of these operations requires the original groups to be finitely generated beyond the finitely generated marked subgroups already used.

### Fixed input letters

For fixed \(P,s\), the admissible distances are bounded even if \(H,w,D\) vary.
Here is a direct argument that does not require any determinant hypothesis.
Put \(p=\operatorname{rk}P(s)>0\), so \(16p/17\le\delta\le16p/15\).
Truncate \(P(s)\) at a sufficiently large upper singular value, obtaining \(P_0\) with discarded rank less than \(p/32\).
It belongs to the group von Neumann algebra of \(\langle s\rangle\) by evaluation there.
Choose \(c>0\) so that \(P_0\) has singular mass at least \(7p/8\) in \([c,\infty)\).
Consider
\[
                      F_{\pm}'=P_0 a_o\pm a_v P_0 .
\]
By (4) and the truncation error, \(\operatorname{rk}F_-'\le\delta/8+p/16<p/4\).
But \(F_+'-F_-'=2a_v P_0\).
Intersecting the spectral subspace just chosen with \(\ker F_-'\) gives dimension greater than \(5p/8\) on which \(F_+'\) is bounded below by \(2c\).
Hence \(F_+'\) has singular mass at least \(5p/8\) in \((c,\infty)\), by intersection with the complementary spectral subspace if this were false.

For a bounded \(X\) use the test
\[
            \tau\left(X^*X(c^2+X^*X)^{-1}\right).
\]
It is at most \(p/4\) on \(F_-'\) and at least \(5p/16\) on \(F_+'\).
Its change under \(X\mapsto Y\) is at most \(\|X-Y\|_2/c\) with the normalized trace.
Indeed for the self-adjoint dilation
\(M_X=\left(\begin{smallmatrix}0&X\\X^*&0\end{smallmatrix}\right)\)
the test equals one minus \(c\) times the imaginary part of the normalized trace of \((M_X-ic)^{-1}\), by polar decomposition.
Use the resolvent identity, the bound \(1/c\) on both resolvents, and \(\|M_X-M_Y\|_2=\|X-Y\|_2\) with these normalized traces.

Approximate \(P_0\) in trace \(L^2\) by one finite group sum on \(\langle s\rangle\), with error less than \(pc/128\), by truncating its square-summable coefficient vector.
Replacing \(P_0\) in both expressions preserves a strict difference of test values, uniformly in the coset.
The resulting operators have a common fixed norm bound.
On the corresponding bounded interval of squared singular values the function \(x/(c^2+x)\) can be uniformly approximated by a polynomial, for example using a geometric series for the reciprocal after rescaling the denominator.
Choose the error small enough to preserve the strict difference.
For \(L\) larger than the word lengths in this last polynomial test the two traces must agree.
Indeed each word returning to the identity has exponent sum zero in \(a_v\) in the formal list \((s,a_o,a_v)\), by the disjoint-coordinate argument, so the sign changes cancel.
This proves the fixed-input assertion.

## Current assessment

[Selected decision](#decision-reviewed-distant-cosets)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T16:25 |
| status | open |
| reason | The two markings, comparison of moments, passage to determinant loss and fixed-input bound await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The finite distance, matching relations, jump, tail, template loss and individual consequences with their torsion hypotheses. |
| argument | [Argument](#argument) | The two markings and kernel graph, spectral estimates, combination of witnesses and the bound for a fixed input list. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank inequalities for affiliated maps and their products. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Fixed finite graph equations for every regular expression over the rational group ring. |
| dependency | [C448](Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) | The combination of unbounded negative logarithmic integrals under the half-trace hypothesis. |
| dependency | [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) | General class combination with the order-two projection and the individual injective Gram consequence in both classes. |
| support | [C349](Yin_C_A0349_v1.md#the-size-of-a-positive-regular-gap) | Chebyshev residual estimate verified directly here. |
| support | [C798](Yin_C_A0798_v1.md#decision-reviewed-binary-coset) | Comparison of two copies agreeing on the subgroup, with a different growth condition here. |

### Decision reviewed-distant-cosets

| Field | Value |
| --- | --- |
| date | 2026-12-16T16:35 |
| status | proved |
| reason | Disjoint coordinates on short words preserve the marked relations. The input constraint cancels the auxiliary nullities, and the difference forces small positive spectrum by polynomial comparison. The individual conclusion respects the hypothesis on the chosen class. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The finite distance, matching relations, jump, tail, template loss and individual consequences with their torsion hypotheses. |
| argument | [Argument](#argument) | The two markings and kernel graph, spectral estimates, combination of witnesses and the bound for a fixed input list. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank inequalities for affiliated maps and their products. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Fixed finite graph equations for every regular expression over the rational group ring. |
| dependency | [C448](Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) | The combination of unbounded negative logarithmic integrals under the half-trace hypothesis. |
| dependency | [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) | General class combination with the order-two projection and the individual injective Gram consequence in both classes. |
| support | [C349](Yin_C_A0349_v1.md#the-size-of-a-positive-regular-gap) | Chebyshev residual estimate verified directly here. |
| support | [C798](Yin_C_A0798_v1.md#decision-reviewed-binary-coset) | Comparison of two copies agreeing on the subgroup, with a different growth condition here. |
| review | [R757](../audits/reviews/Yin_R_A0757_v1.md#finding) | The two markings, rank jump and determinant estimates, the conditional individual consequences and the fixed-input obstruction. |
