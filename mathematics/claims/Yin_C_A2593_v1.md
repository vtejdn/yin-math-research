---
author: Yin
---

# Lower bounds for rational observations with a prescribed conditional mean

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) for Yin.
The starting test of a delegated strategy researcher used the mean of two observations, giving an injective system after taking copies.
With further input blocks there can be a large common kernel.
Here the prescribed mean only needs to exclude that kernel from the coordinates of the original input.
No independence of the actual groups in the calculation is needed.

## Statement

Use countable subgroups \(G,K\) of a countable group \(L\) with \(H=G\cap K\).
Use the notation of [C2591](Yin_C_A2591_v1.md#statement) for the group von Neumann algebras \(M\), left regular convolution, subgroup expectations, summed matrix trace \(\mathrm t\), positive singular counts \(b_T\) and clipped negative logarithms \(J_h\).
Use rational coefficients over \(\mathbb Q\).
A bounded rational observation is a bounded final value of a matrix expression in group labels using rational scalars, adjoints, arithmetic, blocks and actual affiliated inverses, with no bound required on the intermediate operations.

Take such an \(m\)-by-\(b\) observation \(Q\) over \(K\), \(1\le k\le b\), and write
\[
      J_0=[I_k\ \ 0],\qquad W=E_H(Q^*Q),\qquad U=s(W),
             \qquad J=*_{H,\,1\le i\le b+1}K_i .
\]
Take a bounded rational \(p\)-by-\(b\) matrix \(A\) over \(H\), an arbitrary bounded matrix \(B_0\) over \(K\) of size \(l\)-by-\(m\), and a bounded \(l\)-by-\(p\) matrix \(C\) over \(H\).
Test the equality
\[
                          E_H(B_0 Q)=C(DJ_0+A) .                     \tag{1}
\]
Here \(D\) is the fixed part of the mean to be recovered.
Consider two settings.

* **An odd modulus power.**
  Suppose \(p=k\), \(u\in H\) has infinite order, \(g=u+u^{-1}\), \(r\) is a positive odd integer and \(D=|g|^r I_k\).
  Assume integer ranks over \(\mathbb Q J\).
  Set \(e=0\).
* **A general fixed matrix.**
  Suppose \(K\) is locally indicable, \(\Delta\le H\) is a fixed subgroup and \(D\in M_{p,k}(M_\Delta)\) is fixed.
  Take the projection \(e\) onto the rational columns of [C2592](Yin_C_A2592_v1.md#the-subspace-where-the-values-are-rational), so that over the rational division ring of \(\Delta\) its image consists exactly of those \(x\) with \(Dx\) rational there.
  For a scalar outside that division ring one has \(e=0\), and the same is true for that scalar times \(I_k\).

If (1) holds and \(C\) is injective, then
\[
                       (I-U)J_0^*(I-e)=0 .                           \tag{2}
\]
This holds also with the following simultaneous relaxations, uniform for fixed formulas for \(A,Q\) and fixed \(r\) or \((\Delta,D)\).
Allow
\[
       \mathrm t\mathbf1_{[0,\nu)}(|C|)\le\alpha,\qquad
                  \|E_H(B_0 Q)-C(DJ_0+A)\|_2\le\delta               \tag{3}
\]
for fixed \(\nu>0\) and sufficiently small \(\delta>0\).

* In the first setting take any fixed \(0\le\alpha<1/2\), assuming in addition the integral determinant sign over \(J\).
  A uniform finite lower bound on the integral logarithms at the bounded sizes and costs in the proof suffices instead.
* In the second setting some fixed \(\alpha>0\) suffices and there is no further assumption.

All constants are independent of \(B_0\) and the upper operator norms.
Only the indicated mean is tested in (1) or (3).

### Consequences on the original input

In either setting suppose (2) holds.
Let \(F\) have size \(b\)-by-\(k\) over the affiliated algebra of \(G\) and satisfy \(J_0F=I_k\).
Take any projection \(P\le I-e\) over \(G\).
There is a positive integral Gram matrix \(B\) over \(J\), depending only on \(Q\) and the copies, and \(d\ge1\) integral as in C2591, such that
\[
      \|QFP\|_2^2\le s^2\mathrm t(P)\quad\Longrightarrow\quad
      \mathrm t(P)\le2 b_B(2(b+1)d^2 s^2)\qquad (s>0).                \tag{4}
\]
The right side omits zero even when \(B\) has a kernel.
For bounded \(F\), put \(Z^2=E_G(F^*Q^*Q F)\) with \(Z\ge0\), and \(Z_0=|Z(I-e)|\).
Then
\[
 \begin{split}
     \pi_{\ker Z_0}&=e,\qquad
       b_{Z_0}(s)\le b_W(s^2),\qquad
       b_Z(s)\le\mathrm t(e)+ b_W(s^2),\\
                 J_h(Z_0)&\le\tfrac12 J_{2h}(W).
 \end{split}                                                          \tag{5}
\]
In particular when \(e=0\) this gives an injective \(Z\).

With the determinant sign on \(J\) in the first setting, or always in the second, \(J_\infty(W)\) has a uniform finite bound for a fixed \(Q\) formula.
Consequently any collection as in (4) with \(s=e^{-t}\) has
\[
               \mathrm t(P_t)=O(1/t),\qquad
               \int_0^\infty \mathrm t(P_t)\,dt\le C_Q              \tag{6}
\]
for measurable traces in the integral assertion and a fixed realization of \(Q\).
The pointwise estimate is uniform even under varying realizations.
The constant in (6) may depend on the formula for \(Q\), with no dependence on \(F\).
This concerns subspaces chosen over \(G\), even if the lift \(QF\) takes values outside \(G\).

## Argument

### Testing the common kernel

Put \(P_*=I-U\).
We have \(Q P_*=0\) and \(P_*\) is over \(H\).
By [C2591 (3)](Yin_C_A2591_v1.md#passing-to-one-integral-matrix) its entries are bounded rational expressions over \(J\), with finitely many formula choices.
This uses the integer ranks in the first setting.
For the second setting the ranks are automatic, and C2591 gives a regular expression already over \(H\).
By bimodularity of expectation, (1) and injectivity give
\[
                              (D J_0+A)P_*=0 .                       \tag{7}
\]
Under (3), writing \(T=\mathbf1_{[\nu,\infty)}(|C|)\), we have instead
\[
            \mathrm t(I-T)\le\alpha,\qquad
                     \|T(DJ_0+A)P_*\|_2\le\delta/\nu .              \tag{8}
\]
Indeed multiplying the mean difference on the right by a projection does not increase its trace square norm, and \(C^*C\ge\nu^2 T\).
In both tests it is enough to prove \((I-e)J_0P_*=0\), by adjunction.

### The two arcs

Suppose \(J_0P_*\ne0\) in the first setting.
Take a nonzero scalar entry \(x\) of \(J_0P_*\), in row \(i\) and column \(j\), with \(y\) the corresponding entry of \(AP_*\).
Both are rational over \(J\).
The two scalar expressions
\[
                             z_\pm=y\pm g^r x
\]
cannot both vanish, since \(g^r\) has zero kernel by the circle law.
Choose a nonzero one.
It has dense range and is injective by the integer rank calculation of C2591.
On left multiplication by the spectral projection for the corresponding positive or negative arc of \(g\), this expression agrees with the \((i,j)\) entry of \((DJ_0+A)P_*\).
The projection has trace \(1/2\).
This contradicts (7), since left multiplication by a nonzero projection cannot annihilate a dense range.

Under (8) meet \(T\) with the projection onto that arc in just coordinate \(i\) in the \(k\)-row space.
The result, viewed as a scalar projection \(q\) in this coordinate, has trace at least \(\theta=1/2-\alpha>0\) by the dimension inequality for a meet.
Its action on column \(j\) gives
\[
                            \|q z_\pm\|_2\le\delta/\nu .
\]
Thus at least \(\theta/2\) of the spectral mass of \(|z_\pm^*|\) lies through \(\sqrt{2/\theta}\,\delta/\nu\).
Indeed the trace weight of \(q\) above this threshold is at most \(\theta/2\) by pairing with \(z_\pm z_\pm^*\), and there is no zero mass.
Apply the integral linearization and graph comparison in [C2591 (7)](Yin_C_A2591_v1.md#a-finite-number-of-copies) to \(z_\pm^*\).
It gives an injective integral Gram matrix of bounded order and coefficient cost with at least this mass through \(C_1\delta^2/\nu^2\), using \(\theta\) in the constant.
The order, coefficient cost and denominator bound are uniform by the finite list of expressions and the fixed \(r\).
This contradicts the assumed logarithmic lower bound for sufficiently small \(\delta\), since the integral of the positive logarithm is uniformly bounded.
This proves (2) in the first setting.

The threshold on the exceptional dimension in this argument cannot be increased to \(1/2\) in general.
Use \(G=K=H=L\) infinite cyclic, \(k=b=m=l=1\), \(A=-g^r\), \(Q=0\), \(B_0=1\) and \(C\) the positive arc projection.
Then (1) holds, and (3) holds for \(\nu=1\), \(\alpha=1/2\) and zero error.
But \(U=0\).
Here \(J=H\) has integer ranks and the sign by [C1436](Yin_C_A1436_v1.md#statement) for the trivial normal subgroup and [C2535](Yin_C_A2535_v1.md#conclusions) for the sofic cyclic group.

### A fixed operator on the subgroup

In the second setting let \(x\) be any column of \(J_0P_*\) and \(y\) the corresponding column of \(AP_*\).
These have regular expressions on \(H\) chosen from finitely many formulas.
Indeed [C1596](Yin_C_A1596_v1.md#statement) computes \(U\) there using words in the evaluated group labels whose values belong to \(H\).
The finite branching can be absorbed in the list of formulas, using these words as arbitrary marks in \(H\).

Equation (7) gives \((I-e)x=0\) by [C2592 (1)](Yin_C_A2592_v1.md#the-subspace-where-the-values-are-rational) for \(\Delta\le H\).
For (8) suppose \((I-e)x\ne0\).
Use the normalized column
\[
                        Z'=(Dx+y)(1+x^*x+y^*y)^{-1}.
\]
It has norm at most \(\|D\|+1\), by the singular values of the normalized stack of \(x,y\).
Its trace square norm is at least \(\gamma>0\) by C2592 (2), uniformly for the finite list.
On the other hand
\[
       \|Z'\|_2^2=\|T Z'\|_2^2+\|(I-T) Z'\|_2^2
             \le(\delta/\nu)^2+\alpha(\|D\|+1)^2 .
\]
Here the normalizer on the right is a contraction.
First choose \(\alpha>0\) small and then \(\delta>0\) small to give the contradiction.
This proves (2).

### Testing input projections

Equation (2) means that \(U\) dominates the projection \(J_0^*(I-e)J_0\).
Hence for \(P\le I-e\), projection of \(UFP\) onto these coordinates recovers \(P\).
This gives \(|UFP|\ge P\), also for affiliated \(F\) since the equality holds on the operator domain and the retained coordinate is bounded.
Apply [C2591 (4)](Yin_C_A2591_v1.md#passing-to-one-integral-matrix) to obtain (4).
The comparison there uses only the \(Q\) formula for the matrix and clearing factor.

For bounded \(F\), on \(I-e\) the operator \(UF\) is bounded below by one and \(Z=|W^{1/2}UF|\).
The kernel of \(Z_0\) is exactly \(e\) since the range of \(UF\) lies in \(U\).
The image under \(UF\) of the positive spectral subspace of \(Z_0\) through \(s\) lies in \(U\) and there \(W^{1/2}\) has norm at most \(s\) on its unit vectors.
This gives \(b_{Z_0}(s)\le b_W(s^2)\) by polar decomposition and the spectral dimension comparison.
For \(Z\), intersect its positive spectral space through \(s\) with \(I-e\), losing at most \(\mathrm t(e)\), and argue in exactly that image.
Integration proves the last assertion of (5).

Under the hypotheses for (6), the conclusion on \(J_\infty(W)\) follows from C2591.
Use its direct bound
\[
                         \mathrm t(P_t)\le2 b_W(2e^{-2t}).
\]
Since \(b_W(e^{-v})\) is decreasing in \(v\), the pointwise estimate follows by integrating up to \(2t-\log2\) for large \(t\).
Integrating the displayed inequality over \(t>0\) costs at most \(b\log2+J_\infty(W)\).
This proves (6).

### Examples and scope

With \(Q=[R\ \ V]\) and \(E_H R=(E_H V)D\), take \(B_0=I\), \(C=E_H V\) injective and \(A=[0\ \ I]\).
When \(e=0\), (2) first kills the upper part of \(P_*\), then (7) kills its lower part.
Thus \(U=I\) and the matrix of (4) is injective.
This recovers the delegated test with arbitrary original \(F=(I,F_1)^{\mathsf T}\), written in block notation.

In contrast take \(K=\langle u\rangle\times\langle v\rangle\cong\mathbb Z^2\), \(G=H=\langle u\rangle\), \(L=K\).
Let \(R\) be the rational expression with mean \(D=|g|^r\) from [C2571 (9)](Yin_C_A2571_v1.md#a-positive-expectation-of-a-unitary), using \(W\) there before averaging and multiplying by \(g^{r-1}\).
For \(Q=[R\ \ I\ \ I]\) in scalar blocks take \(B_0=C=1\) and \(A=[0\ \ I\ \ I]\).
There is a common kernel containing \((0,1,-1)^{\mathsf T}\).
The second setting still gives the uniform conclusions on the original input with arbitrary other coordinates.
Here no change of the order of the two group actions or freeness of the actual coupling was used.

I used the copy and support comparisons cited in C2591, the [public discovery check](Yin_C_A2516_v1.md#argument) and the actual mean construction in C2571.
The count and integral bounds concern the retained coordinates in (2) on original inputs.
No lower bound for all input projections over \(L\) follows from them.

## Current assessment

[Selected decision](#decision-reviewed-conditional-means)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T18:58 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exclusion of a common kernel on given rows, uniformity for small errors and a small exceptional dimension, original input estimates and the endpoint example. |
| argument | [Argument](#argument) | The two arc test, a uniform graph gap, removing the common kernel before measuring the lift and comparison with one integral Gram matrix. |
| dependency | [C2591](Yin_C_A2591_v1.md#decision-reviewed-auxiliary-cost) | Finite copies, rationality of the support, graph comparison and trace estimates. |
| dependency | [C2592](Yin_C_A2592_v1.md#decision-reviewed-formula-gap) | Rational domain and its uniform separation for a fixed matrix over the given subgroup. |
| dependency | [C1596](Yin_C_A1596_v1.md#decision-reviewed-finite-support-formulas) | Formula for the support on the actual intersection in the locally indicable case. |
| dependency | [C2571](Yin_C_A2571_v1.md#decision-reviewed-single-modulus) | The rational mean realizing the odd modulus powers in the example. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Integral ranks for the infinite cyclic group. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Determinant sign for the infinite cyclic group. |

### Decision reviewed-conditional-means

| Field | Value |
| --- | --- |
| date | 2026-12-30T19:04 |
| status | proved |
| reason | R2572 verifies the fixed subgroup gap, the two arc argument with its sharp exceptional dimension, and the estimates after removing the shared kernel. The pointwise assertion is uniform while the integral uses the same W throughout. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exclusion of a common kernel on given rows, uniformity for small errors and a small exceptional dimension, original input estimates and the endpoint example. |
| argument | [Argument](#argument) | The two arc test, a uniform graph gap, removing the common kernel before measuring the lift and comparison with one integral Gram matrix. |
| dependency | [C2591](Yin_C_A2591_v1.md#decision-reviewed-auxiliary-cost) | Finite copies, rationality of the support, graph comparison and trace estimates. |
| dependency | [C2592](Yin_C_A2592_v1.md#decision-reviewed-formula-gap) | Rational domain and its uniform separation for a fixed matrix over the given subgroup. |
| dependency | [C1596](Yin_C_A1596_v1.md#decision-reviewed-finite-support-formulas) | Formula for the support on the actual intersection in the locally indicable case. |
| dependency | [C2571](Yin_C_A2571_v1.md#decision-reviewed-single-modulus) | The rational mean realizing the odd modulus powers in the example. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Integral ranks for the infinite cyclic group. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Determinant sign for the infinite cyclic group. |
| review | [R2572](../audits/reviews/Yin_R_A2572_v1.md#finding) | Independent review of the full statement and argument, all direct applications, the example and the limits on the input spaces. |
