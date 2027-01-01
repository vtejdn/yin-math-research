---
author: Yin
---

# From a conjugate sum in complex K-theory to an integral skew-adjoint gap

For Yin on 1 January 2027 UTC along [S117](../strategies/Yin_S_A0117.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), agent-S identified the realification condition for a complex structure on an odd free module.
I tested whether the complex class alone suffices when the group may change.
The gap is the necessary condition of [C2890](Yin_C_A2890_v1.md#statement) for realizing the specified real predecessor.

## Statement

### Classes and conjugation

**Definition.**
For a separable unital real \(C^*\)-algebra \(A\) write \(B=A_{\mathbb C}\) for its complexification and \(b\mapsto\bar b\) for the conjugation fixing \(A\).
Use \(KO_0(A)\) and \(K_0(B)\) for the Grothendieck groups of finite projective right modules, represented by matrix projections.
Addition is block sum, with differences allowed, and the unit denotes the class of the rank-one free module.
Conjugation on complex classes acts entrywise on the projections.
Write \(c\) for complexification and \(r\) for realification, the latter induced by
\[
           a+ib\ \longmapsto\
                  \begin{pmatrix}a&-b\\ b&a\end{pmatrix}
                    \quad(a,b\in A)
\]
followed by matrix stability.
This is the convention of [Sch04, Definitions 3.7 and 3.8, p. 340](../literature/pdf/Sch04.pdf#page=8).
Use spatial tensor products, over the reals for two real algebras.

Consider the following equations, in the respective groups.
\[
 \begin{array}{ll}
 [1_A]=r(x) &\text{in }KO_0(A),\\
 [1_B]=x+\bar x &\text{in }K_0(B),
 \end{array}
 \qquad x\in K_0(B).                                                  \tag{1}
\]
Each equation is an existence condition with its own choice of \(x\).
We call the second expression a conjugate sum.

### The two tests

1. The real equation in (1) is equivalent to each of the following assertions.
   * In some **odd** size \(m\), \(M_m(A)\) contains a skew-adjoint unitary.
   * The scalar \(-1\) represents zero in \(KO_1(A)\), using stable components of the real invertibles.

   The real equation implies the complex equation.
2. If the complex equation holds for each of \(A_1,A_2\), the real equation holds for \(A_1\otimes A_2\).
   In particular the complex equation for \(A\) suffices on the tensor square.
   If \([1_B]\in 2K_0(B)\), the real equation holds on the fourth tensor power of \(A\).

### Group consequence

For a countable discrete group \(\Delta\) take \(A=C_r^*(\Delta;\mathbb R)\), so \(B=C_r^*(\Delta)\) and conjugation acts on coefficients.
If the complex equation holds there, the group
\[
                       H=(\Delta\times\Delta)*\mathbb Z
\]
admits a scalar
\[
               b\in\mathbb Z H,\qquad b^*=-b,\qquad b^*b\ge c_0 I
                            \quad\text{for some }c_0>0                 \tag{2}
\]
in its regular representation.
For divisibility by two alone replace \(\Delta\times\Delta\) by \(\Delta^4\).
Conversely (2) implies both equations on the original group carrying \(b\), for countable groups.

Hence **existence on the class of torsion-free groups** of the complex equation and existence of (2) are equivalent.
One may restrict either existence question to finitely generated torsion-free groups.
The real predecessor in [C2890](Yin_C_A2890_v1.md#the-two-pairs-used-at-the-top-scale) would force both equations already on each countable target there with its norm hypothesis.
We do not infer existence of the predecessor from either equation.

## Argument

### Passing to an odd free module

For a real skew-adjoint unitary \(J\) in odd size \(m\) the realification of the complex projection \((I_m+iJ)/2\) is the range projection of the isometric column
\[
                         2^{-1/2}\binom{I_m}{J}.
\]
Thus \(m[1_A]\) and \(2[1_A]=r([1_B])\) are in the image of \(r\), which gives the unit since \(m\) is odd.

Conversely, write \([1_A]=r([P]-[Q])\) using finite projective complex modules.
The defining equivalence for a Grothendieck group gives an isomorphism
\[
             A\oplus Q_{\mathbb R}\oplus L
                       \ \simeq\ P_{\mathbb R}\oplus L
\]
for a finite projective real module \(L\).
Add a complement of \(L\) in an even free module to both sides, then add the realification of a complement of \(Q\) in a finite complex free module.
The left side becomes free of odd size.
On the right use multiplication by \(i\) on the realified summands and the rotation through \(\pi/2\) on each remaining pair.
Using projection realizations for each module, polar decomposition of the isomorphism in the corresponding matrix corners makes it isometric.
Transport now gives the skew-adjoint unitary in the claimed size.
This uses no cancellation of projective modules.

Complexifying the underlying real module gives the original complex module and its conjugate, by diagonalizing the scalar rotation matrix.
Thus \(c(r(x))=x+\bar x\), giving the implication to the complex equation.

### The exact sequence

I use [Sch04, Theorem 2.1, p. 335](../literature/pdf/Sch04.pdf#page=3) in the [checked arXiv v3](../audits/literature/Sch04/readme.md#exact-sequence-for-the-real-unit-class).
All the algebras in this argument are separable unital real \(C^*\)-algebras, in particular \(\sigma\)-unital.
I accept the sequence with its natural operations at statement level, without a new proof audit.
Here are the parts needed, with negative degrees in operator \(K\)-theory and \(\eta\) denoting multiplication by the generator in \(KO_1(\mathbb R)\).
\[
 \begin{split}
 K_0(B)&\xrightarrow{r}KO_0(A)\xrightarrow{\eta}KO_1(A),\\
 KO_{j-1}(A)&\xrightarrow{\eta}KO_j(A)\xrightarrow{c}K_j(B),
                   \qquad j=0,-1,\qquad \eta^3=0 .                   \tag{3}
 \end{split}
\]
The first line uses inverse complex Bott periodicity on \(K_2(B)\) before forgetting the complex structure.
The image \(\eta[1_A]\) is the class of the scalar \(-1\), by the unit inclusion from \(\mathbb R\), where the negative determinant component represents the nontrivial class.
Exactness proves the equivalence with vanishing in \(KO_1\).
We use (3) integrally, since inverting two would lose this test.

### One more factor suffices

Let \(x_i+\bar x_i=[1_{B_i}]\), where \(B_i=(A_i)_{\mathbb C}\), and put \(d_i=[1_{A_i}]-r(x_i)\).
We have
\[
             c(d_i)=0,\qquad d_i=\eta y_i,\qquad y_i\in KO_{-1}(A_i)
\]
by (3).
Write \(A'=A_1\otimes A_2\), with complexification \(B'=B_1\otimes B_2\).
Use the external product \(\boxtimes\) on degree zero given by tensoring projections and extending bilinearly.
Then
\[
         [1_{A'}]-d_1\boxtimes d_2
           = r(x_1)\boxtimes [1_{A_2}]+d_1\boxtimes r(x_2)
                         \ \in\ rK_0(B') .                            \tag{4}
\]
Indeed \(z\boxtimes r(x)=r(c(z)\boxtimes x)\), and similarly in reverse order, directly by the two by two matrix for realification with the other projection real.
In particular the second summand in (4) vanishes.

For clarity, fix a real matrix projection \(p\) over \(A_1\).
On \(KO_j(A_2)\) use the map to \(KO_j(A')\) induced by \(a\mapsto p\otimes a\) followed by matrix stability.
This is natural for \(\eta\) and for complexification, the latter with the complex map from \(c(p)\).
For a difference \(d\) of classes take the difference of these maps, written \(m_d\).
It depends only on \(d\) in all degrees used here.
Indeed block sums give sums, zero blocks give zero and isomorphic projected modules are represented by projections unitarily conjugate after adding zeros.
For a partial isometry \(v\) with \(v^*v=p,\ vv^*=q\) in a common matrix size, the unitary
\[
                    \begin{pmatrix}v&1-q\\1-p&-v^*\end{pmatrix}
\]
conjugates \(p\oplus0\) to \(q\oplus0\).
After adjoining a further block one may connect any conjugating unitary paired with its adjoint to the identity by scalar two by two rotations.
Indeed rotate the second factor in \(\operatorname{diag}(V,1)\operatorname{diag}(1,V^*)\) through a quarter turn by conjugation.
This gives homotopic stabilized maps and hence equal maps on \(K\)-theory.
The same reasoning applies to complex projections.

At degree zero \(m_{d_1}(d_2)=d_1\boxtimes d_2\).
At degree minus one, complexification of \(m_{d_1}(y_2)\) is zero since \(c(d_1)=0\).
The second line of (3) for \(A'\) gives \(m_{d_1}(y_2)=\eta z\) for some \(z\in KO_{-2}(A')\).
Consequently
\[
          \eta(d_1\boxtimes d_2)
              =\eta m_{d_1}(\eta y_2)
              =\eta^2 m_{d_1}(y_2)
              =\eta^3 z=0 .
\]
Combining (4) and the first line of (3) proves the real equation for \(A'\).
No vanishing of \(d_1\boxtimes d_2\) itself is needed.

Finally let \([1_B]=2x\).
The difference \(x-\bar x\) is killed by two, hence \((x-\bar x)\boxtimes[1_B]=0\).
Thus the class \(x\boxtimes[1_B]\) and its conjugate sum to \([1_{B\otimes B}]\).
Apply the result just proved with two copies of \(A\otimes A\).

### Return to group rings

The regular representations on a product act on the Hilbert space tensor product, so the real reduced algebra of \(\Delta\times\Delta\) is the spatial tensor square of the real reduced algebra of \(\Delta\).
A countable group makes this algebra separable.
We now have a real skew-adjoint unitary in odd matrix size over the square, or over the fourth power under the stated divisibility condition.
Apply [C2890](Yin_C_A2890_v1.md#reduction-in-odd-sizes) on that group, adjoining one free cyclic factor, to obtain (2).
Conversely \(b(b^*b)^{-1/2}\) in (2) is a real skew-adjoint unitary of size one since \(b\) is normal and invertible.
This gives both equations.
The assertion about the predecessor uses the size-fifteen unitary in C2890 on each indicated countable target before any free extension.

Direct powers and free products here preserve torsion-freeness, the latter by cyclic reduction of free product words.
For any group carrying (2), its finitely generated subgroup on the support of \(b\) has the same gap by right cosets.
Even if the complex equation is initially given in a nonseparable reduced group algebra, it holds on a countable subgroup.
Indeed it is witnessed by finitely many projections and a stable module isomorphism, which may be represented by a partial isometry after adjoining a common projection and padding by zeros.
Take the subgroup generated by the supports of finite group-ring approximations converging in norm to their finitely many entries.
Inclusion preserves the reduced norm and the conjugation, so the witnesses are still present there.
The countable case now gives a gap and then both equations on a finitely generated group.
This proves the assertion about the two existence questions.

### Scope

I compared the real assembly calculation in [C1165](Yin_C_A1165_v1.md#statement) with the exact sequence in Sch04 and searched for realification, conjugate sums, tensor powers and nilpotence in real operator \(K\)-theory after checking the public ACME directory.
The argument needs no assembly hypothesis.
A conjugate sum for the unit forces the trace of the chosen virtual class to be \(1/2\) by the canonical trace on a group algebra, since the trace on a projection agrees with that on its conjugate.
An equality of traces alone does not supply the required equality of classes.
No torsion-free example of either equation or of (2) is asserted here.
Nor does the construction turn a gap into the exact finite square root needed for the A0006 counterexample route.

## Current assessment

[Selected decision](#decision-reviewed-conjugate-sum)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T11:41 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two unit equations, passage to a tensor product and the existence equivalence for torsion-free groups allowing the group to change. |
| argument | [Argument](#argument) | Stable modules, the integral real-complex sequence, multiplication by the class of a projection and passage to the direct powers and free extension. |
| dependency | [Sch04](../audits/literature/Sch04/readme.md#exact-sequence-for-the-real-unit-class) | Theorem 2.1 and Definitions 3.7 and 3.8, integral exactness, natural multiplication by the real generator and its cube. |
| dependency | [C2890](Yin_C_A2890_v1.md#decision-reviewed-odd-reduction) | Odd-size reduction to a scalar with integral coefficients and the necessary condition on images of the predecessor. |
| support | [C1165](Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Comparison with a real assembly argument in a different setting. |

### Decision reviewed-conjugate-sum

| Field | Value |
| --- | --- |
| date | 2027-01-01T11:47 |
| status | proved |
| reason | The review checks the unit test and the tensor argument in all required degrees. I also matched the local Sch04 PDF byte for byte to the arXiv v3 original. The existence equivalence permits changing groups and gives no torsion-free example. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two unit equations, passage to a tensor product and the existence equivalence for torsion-free groups allowing the group to change. |
| argument | [Argument](#argument) | Stable modules, the integral real-complex sequence, multiplication by the class of a projection and passage to the direct powers and free extension. |
| dependency | [Sch04](../audits/literature/Sch04/readme.md#exact-sequence-for-the-real-unit-class) | Theorem 2.1 and Definitions 3.7 and 3.8, integral exactness, natural multiplication by the real generator and its cube. |
| dependency | [C2890](Yin_C_A2890_v1.md#decision-reviewed-odd-reduction) | Odd-size reduction to a scalar with integral coefficients and the necessary condition on images of the predecessor. |
| support | [C1165](Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Comparison with a real assembly argument in a different setting. |
| review | [R2899](../audits/reviews/Yin_R_A2899_v1.md#finding) | Independent review of both equations, the tensor product criterion, the changes of group and the cited exact sequence. |
