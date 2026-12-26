---
author: Yin
---

# Spectral tails of Moore–Penrose outputs with a commuting part

The [commuting part estimate for exact evaluations](Yin_C_F0611_v1.md#statement) uses a determinant quotient.
At a singular denominator, the order of vanishing in a regularization parameter can be strictly lower at every interpolation node than at the point being estimated.
The [bounded comparison on all rank strata](Yin_C_F0615_v1.md#comparison) allows a change of rank at the end of the argument, but the interpolation itself needs a common coefficient.
The proof chooses an auxiliary tuple that already realizes the largest possible rank increase at the point where interpolation is to be evaluated.
Only finitely many coefficients of inverse blocks are needed to make this choice.

<a id="statement"></a>
## The estimate

Let \(D,C,B,Q\) be fixed complex affine blocks in \(g\ge1\) Hermitian letters, with \(D\) square of order \(m\ge1\), \(Q\) of size \(h_1\times h_2\) for \(h_1,h_2\ge1\), \(C\) of size \(m\times h_2\) and \(B\) of size \(h_1\times m\).
Write \(h=h_1+h_2\).
Evaluate the given realization at every finite tuple by
\[
                T(X)=D(X)-C(X)Q(X)^\dagger B(X),
                \qquad f_X(z)=\det(I-zT(X)).
\]
Here \({}^\dagger\) is the Moore–Penrose inverse, including on singular matrices.
Fix a semialgebraic set \(\mathcal A\subseteq\mathbb R^g\) containing zero, in particular allowing \(\mathcal A=\mathbb R^g\).
Throughout take \(A\) commuting Hermitian with joint values in \(\mathcal A\).
Let \(X=A+Y\) with \(Y\) any Hermitian tuple of the same size, and use \(\|Y\|=\max_j\|Y_j\|\) in operator norm.
Assume at all sizes and for every such decomposition
\[
                         \rho(T(X))\le C_0(1+\|Y\|)^\gamma             \tag{1}
\]
with \(C_0\ge1,\ \gamma\ge0\), including **all** ranks of \(Q(X)\).
Then there are constants \(C_1,C_2>0\), independent of the size and tuple, such that for every \(u\ge1\)
\[
     \sum_{\lambda\in\operatorname{spec}T(X)}
          \log^+\frac{|\lambda|}{C_1 u^\gamma}
        \le C_2\sum_{j,l}\log^+\frac{s_l(Y_j)}u.                       \tag{2}
\]
Use algebraic multiplicities on the left, singular values with multiplicity on the right, and \(\log^+0=0\).
In particular one can use the least exponent of the [commuting finite test](Yin_C_F0615_v1.md#statement).
This covers the [free injectivity hypothesis in F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators), although the proof requires only the finite evaluations.
It gives no weak convergence assertion on the singular sizes.

<a id="argument"></a>
## A coefficient identity at the actual rank

Use the rectangular version of the [enlarged affine denominator](Yin_C_F0394_v3.md#tikhonov) with scalar parameter \(w\) and its characteristic numerator
\[
   K_X(w)=
      \begin{pmatrix}wI&Q(X)^*\\ Q(X)&-I\end{pmatrix},
   \qquad
   L_{X,z}(w)=
      \begin{pmatrix}
             I-zD(X)&-zC(X)&0\\
             0&wI&Q(X)^*\\
             B(X)&Q(X)&-I
      \end{pmatrix}.
\]
Write \(q_X(w)=\det K_X(w)\), \(p_{X,z}(w)=\det L_{X,z}(w)\), and \(\nu(X)=\dim\ker Q(X)\).
At size \(n\), eliminating the last block gives
\[
               q_X(w)=(-1)^{h_1 n}\det(wI+Q(X)^*Q(X)).
\]
The order of vanishing at zero is exactly \(\nu(X)\).
For \(w>0\) put \(S_X(w)=(wI+Q(X)^*Q(X))^{-1}\).
Suppressing \(X\) on the right, direct multiplication gives
\[
             K_X(w)^{-1}
                 =\begin{pmatrix}
                     S & S Q^*\\
                     QS & Q S Q^*-I
                   \end{pmatrix}.
\]
The Schur complement of \(K_X(w)\) therefore gives
\[
        \frac{p_{X,z}(w)}{q_X(w)}
          =\det(I-zD+zC S Q^* B)\ \longrightarrow\ f_X(z)
                          \qquad(w\downarrow0).
\]
Indeed \(S Q^*\) acts in the singular bases of \(Q\) by \(s/(w+s^2)\), tending to \(1/s\) at \(s>0\) and zero at \(s=0\).
Consequently \(p_{X,z}\) vanishes to order at least \(\nu(X)\), and
\[
        [w^{\nu(X)}]p_{X,z}
                    =f_X(z)\,[w^{\nu(X)}]q_X.                         \tag{3}
\]
This includes \(f_X(z)=0\) and an identically zero numerator.
Only this fixed-tuple identity is used.
There is no uniform bound assumed on the spectra of the regularized outputs.

<a id="coefficients"></a>
## Comparing finite lists of inverse coefficients

Fix a color \(j\) and denote by \(E_j(v)\) the tuple with \(vv^*\) at that color and zero elsewhere.
Write \(Q_j\) for the coefficient of letter \(j\) in \(Q\).
The corresponding \(h\)-square coefficient of \(K_X(w)\) is \(K_j=\left(\begin{smallmatrix}0&Q_j^*\\Q_j&0\end{smallmatrix}\right)\), independent of \(w\).
For a physical unit vector \(v\) define the \(h\)-square matrix function
\[
          M_j(X,v;w)=K_j(I_{h}\otimes v^*)K_X(w)^{-1}
                                                  (I_{h}\otimes v).
\]
The entries have poles of order at most one at zero.
Indeed, with \(P=I-Q^\dagger Q\) the orthogonal projection onto \(\ker Q\), and \(H=(Q^*Q)^\dagger\),
\[
             S_X(w)=w^{-1}P+\sum_{l\ge0}(-w)^l H^{l+1} .
\]
The expansion follows by diagonalizing \(Q^*Q\) and is valid for sufficiently small nonzero \(w\) at this fixed \(X\).
Thus every coefficient of \(K_X(w)^{-1}\) is the value of a fixed expression using the operations in [the Moore–Penrose action lemma](Yin_C_F0615_v1.md#argument).

Write \(\mathcal K_j(t)\) for the set of coefficient lists
\[
             M=\big([w^l]M_j(X,v;w)\big)_{-1\le l\le h-1}
                 \qquad(X=A+Y,\ \|Y\|<t)
\]
over all sizes and unit vectors.
We also write \(M(w)=\sum_{l=-1}^{h-1} M_l w^l\) for the corresponding Laurent polynomial.
In a determinant of order \(h\) with entries having at most simple poles, these lists suffice for every coefficient of nonpositive degree.
In fact a term using any entry of degree at least \(h\) has total degree at least \(h-(h-1)>0\).

These are nested nonempty real convex sets in a fixed finite-dimensional space.
For convexity take direct sums of the tuples and the direct sum of the vectors multiplied by square roots of the weights.
The inverses at \(w>0\) act block diagonally, so the resulting coefficients are exactly the convex combination.
Moreover every list occurs at a size bounded by a fixed \(N\).
For each retained power and each of the \(h\) channel basis vectors \(e_b\), use the action lemma on
\[
                      ([w^l]K_X(w)^{-1})(e_b\otimes v).
\]
Take the span \(U\) of all the resulting site-vector lists together with \(v\).
The number of powers, number of vectors and expression costs depend only on the realization.
Use [weighted row selection](Yin_C_F0611_v1.md#weighted) on \(U+\sum_i(A_i U+Y_i U)\).
The selected commuting parts and transported compressions of the \(Y_i\) preserve these actions by the lemma, without any requirement to preserve the entire rank.
The common isometry preserves the pairings with \(v\), and the perturbation norm does not increase.
This proves the size bound.
The graphs in \(t\) are therefore semialgebraic by the [finite polynomial description of Moore–Penrose equations](Yin_C_F0615_v1.md#argument) and [real elimination](../audits/literature/Cos00/readme.md#ordered-real-field).

We can now apply exactly the [comparison of nested convex sets at two scales](Yin_C_F0611_v1.md#responses).
There are constants \(u_0\ge1,\ C_3,\beta\ge0\) such that, for \(t\ge u\ge u_0\), every \(M\in\mathcal K_j(t)\) has
\[
          M=c_+M_+-c_-M_-,\qquad M_\pm\in\mathcal K_j(u),\qquad
          c_\pm\ge0,\quad c_++c_-\le C_3(t/u)^\beta .                 \tag{4}
\]
That argument uses only finite dimensionality, nesting, real convexity, nonemptiness at large scales and semialgebraicity.
In particular it allows unbounded coefficient sets, by separating off the directions on which linear functionals are bounded.
The constants can be common to all colors.

<a id="gain"></a>
## Attaining the largest possible rank increase before interpolation

For the fixed color let
\[
        r_j=\max_{X,v,\lambda}
                     \big\{\nu(X)-\nu(X+\lambda E_j(v))\big\},
\]
over all finite Hermitian \(X\), unit vectors \(v\) and real \(\lambda\).
This maximum exists since the differences are integers bounded above by \(\operatorname{rank}(Q_j\otimes vv^*)=\operatorname{rank}Q_j\le h\) and zero is allowed.
In particular \(r_j\ge0\).
Choose one witness for each color and increase \(u_0\) so that its base tuple \(X\) has \(\|X\|<u_0\).
This is allowed since the commuting part can be zero.
Write \(M_\circ\in\mathcal K_j(u)\) for its coefficient list, available for all \(u\ge u_0\).
For this purpose we need only the base tuple at scale \(u\), with no restriction on the witnessing real change.

The [rectangular determinant identity](Yin_C_F0591_v2.md#ratio) gives for \(w>0\)
\[
     \frac{q_{X+\lambda E_j(v)}(w)}{q_X(w)}
                    =\det(I_{h}+\lambda M_j(X,v;w)).
\]
At the witness the left side has order \(-r_j\) at zero, so
\[
                  [w^{-r_j}]\det(I_{h}+x M_\circ(w))                 \tag{5}
\]
is a nonzero polynomial in \(x\).
This includes \(r_j=0\), when its value at zero is one.
The finite list suffices for (5) by the degree count above.

Take a real \(a\) with \(|a|>u\ge u_0\), a current tuple \(X=A+Y\) with \(\|Y\|<3|a|\), and a physical unit vector \(v\).
The application has \(Y_j v=av\).
Use (4) for its list \(M\) with \(t=3|a|\).
Define the three-variable polynomial of degree at most \(h\)
\[
       G(x,y,b)=[w^{-r_j}]
           \det(I_{h}+x M_+(w)+y M_-(w)+b M_\circ(w)).
\]
Its restriction to the third axis is the nonzero polynomial in (5).
Put \(\sigma=-\operatorname{sign}(a)\), \(\delta=u^2/(6|a|)\).
Choose \(x,y,b\) maximizing \(|G|\) on \((\sigma[0,\delta])^3\).
The maximum is strictly positive, since a nonzero polynomial cannot vanish on that whole cube.
Set \(d=x+y+b\).
By convexity and the size bound, choose \(Z=A_Z+Y_Z\) with \(A_Z\) commuting, \(\|Y_Z\|<u\) and size at most \(N\), and a physical unit vector \(v'\), so that the corresponding list \(M'\) satisfies
\[
                        dM'=xM_++yM_-+b M_\circ.                       \tag{6}
\]
For \(d\ne0\) use the weights \(x/d,y/d,b/d\).
For \(d=0\) all three coordinates vanish and any list at scale \(u\) suffices.

Set \(Z'=Z+dE_j(v')\).
For \(s=t-a\) with \(-u\le t\le u\), and also for \(s=0\), form \(X(s)\) from \(X\oplus Z'\) by changing the main block in color \(j\) by \(s vv^*\) and inserting the coupling \(\sqrt{sd}\,v(v')^*\) in its upper off-diagonal block and the adjoint below.
The other letters are unchanged.
Thus \(X(0)=X\oplus Z'\), \(|d|\le u/2\), \(sd\ge0\) and \(\sqrt{sd}\le u\).
Relative to \(X\oplus Z\) the entire change is \(\sigma E_j(e)\) with
\[
                         e=\sqrt{|s|}v\oplus\sigma\sqrt{|d|}v' .
\]
This increment has rank at most one, so even for nonunit \(e\),
\[
               \nu(X(s))\ge \nu(X)+\nu(Z)-r_j                        \tag{7}
\]
by normalizing \(e\) if nonzero.

Use the determinant identity on this direct sum and extract a Laurent coefficient.
The inverse of the base pencil is block diagonal, so for \(w>0\)
\[
 \frac{q_{X(s)}(w)}{q_X(w)q_Z(w)}
       =\det(I_{h}+sM_j(X,v;w)+d M_j(Z,v';w)).
\]
Consequently, by (4) and (6),
\[
 \begin{split}
  q(s)&=[w^{-r_j}]\frac{q_{X(s)}(w)}{q_X(w)q_Z(w)}\\
      &=[w^{-r_j}]\det(I_{h}+sM(w)+dM'(w))\\
      &=G(x+s c_+,y-s c_-,b).
 \end{split}                                                         \tag{8}
\]
In particular \(q(0)\ne0\).
By (7) the Laurent series on the first line has no term of degree below \(-r_j\).
Thus (7) is an equality at \(s=0\) and at every parameter where \(q(s)\ne0\).
In particular \(\nu(Z')=\nu(Z)-r_j\).
The chosen auxiliary tuple accounts for the full possible rank increase already at \(s=0\), irrespective of the kernel of \(Q(X)\).
This is the reason for the third axis in \(G\).

Interpolate \(G\) separately in the first two variables on \(h+1\) equally spaced nodes of \(\sigma[0,\delta]\), keeping \(b\) fixed.
The [product formula bound](Yin_C_F0611_v1.md#step) for the sum of absolute Lagrange weights in each variable is at most
\[
                  C_h\big(1+2|a|(c_++c_-)/\delta\big)^{h}
\]
at the arguments of (8), since \(|s|\le2|a|\).
Each interpolating value is bounded in modulus by \(|q(0)|\).
Using \(|a|/\delta=6(|a|/u)^2\) and (4) yields
\[
                  |q(t-a)|\le C_4(|a|/u)^{C_5}|q(0)|
                       \qquad(-u\le t\le u).                          \tag{9}
\]
No positive uniform lower bound on \(|q(0)|\) is needed.

<a id="interpolation"></a>
## Interpolating the numerator at the same order

For \(z\in\mathbb C\) put
\[
     p_z(s)=[w^{-r_j}]\frac{p_{X(s),z}(w)}{q_X(w)q_Z(w)} .
\]
Then for every allowed \(s\)
\[
                         p_z(s)=q(s) f_{X(s)}(z).                     \tag{10}
\]
In fact (7) and (3) make both coefficients zero when (7) is strict.
At equality divide the coefficient identity (3) for \(X(s)\) by the product of the two leading denominator coefficients at \(X,Z\).
This yields (10) also when the numerator coefficient at that order vanishes for the chosen \(z\).

For every fixed \(z\), \(p_z(s)\) is polynomial of degree at most \(m+h\) in \(s\) on the stated parameters.
To justify this, first fix \(w>0\).
For all but finitely many \(z\), \(L_{X,z}(w)\) and \(L_{Z,z}(w)\) are invertible, since they are invertible at \(z=0\).
Applying the same determinant identity to the numerator on the direct sum \(X\oplus Z\) gives \(p_{X(s),z}(w)\) as \(p_{X,z}(w)p_{Z,z}(w)\) times a determinant of order \(m+h\) affine in \(s,d\).
Indeed each term involving the main inverse has coefficient \(\sigma |s|=s\), each involving the auxiliary inverse has coefficient \(\sigma |d|=d\), and the cross blocks of the base inverse vanish.
The letter coefficient is fixed for this \(z\), since the adjoint pencil in \(L_{X,z}\) uses Hermitian letters.
Thus any interpolation identity of this degree on the indicated parameters holds for these \(z\).
It holds for every \(z\) by polynomial dependence, at each fixed \(w>0\).
Divide the identity by the common \(q_X(w)q_Z(w)\) and take the coefficient of degree \(-r_j\) at zero.
This is legitimate since the identity holds as an identity of rational functions in \(w\).
It gives the required interpolation for \(p_z\), without any invertibility requirement at \(w=0\).

Choose \(m+h+1\) real nodes \(t_i\in[-u,u]\) with pairwise spacing at least \(u/(m+h+1)\), avoiding the finitely many zeros of \(q(t_i-a)\).
There is room to perturb equally spaced nodes to do so, since \(q(0)\ne0\).
Interpolate \(p_z(t-a)\) at \(t=a\).
The sum of absolute weights is at most \(C_6(|a|/u)^{m+h}\), by the spacing bound and \(|t_i-a|\le2|a|\).
Using (10), (9) and the direct sum at \(s=0\) now gives
\[
         |f_X(z) f_{Z'}(z)|
            \le C_7(|a|/u)^{C_8}\max_i |f_{X(t_i-a)}(z)| .            \tag{11}
\]
This recovers the [single replacement inequality](Yin_C_F0611_v1.md#step) with the original Moore–Penrose convention at every point.

<a id="example"></a>
### A change of rank in one dimension

For \(\mathcal A=\mathbb R\) take \(Q=x\), \(D=B=1\) and \(C=x\).
Then \(T(X)=I-XX^\dagger\) is a projection and (1) holds with exponent zero.
At one site take \(X=0\), written as \(A=-a,\ Y=a\) with \(a>u\).
The characteristic factor is \(1-z\), whereas every scalar replacement \(X(s)=s=t-a\) with \(|t|\le u\) gives the constant one.
The ratio \(q_s(w)/q_0(w)=1+s^2/w\) has a pole at the nodes and none at the original point.
Indeed \(p_{s,z}(w)/q_0(w)=1+s^2/w-z\), so its constant coefficient at the nodes is \(1-z\) even though their Moore–Penrose characteristic factor is one.

Here \(r_j=1\).
Adjoin the one-site tuple \(Z=0\) and use any \(d<0\) with \(|d|\le u^2/(2a)\).
The enlarged input \(\left(\begin{smallmatrix}s&\sqrt{sd}\\\sqrt{sd}&d\end{smallmatrix}\right)\) has rank one throughout, including \(s=0\).
Its denominator ratio in (8) before coefficient extraction is \(1+(s+d)^2/w\), so the coefficient at degree \(-1\) is nonzero even at the original point.
This example exhibits the rank difficulty directly.

<a id="iteration"></a>
## Summing the changes

At the original tuple \(X=A+Y\) list the signed eigenvalues \(a_1,\ldots,a_k\) of all \(Y_j\) with \(|a_i|>u\), in decreasing order of modulus.
Take their unit eigenvectors orthonormal within each color.
Let \(X^0\) have these eigenvalues set to zero with the same commuting part.
Here \(u\ge u_0\).
Fix \(|z|=(2 C_0 (10u)^\gamma)^{-1}\).

Apply (11) in the listed order as in the [successive replacements](Yin_C_F0611_v1.md#iteration), choosing a maximizing node at each step.
In the original main block each step replaces only the coefficient \(a_i\) of its own spectral direction by a node in \([-u,u]\).
It also adjoins a new auxiliary tuple \(Z'_i\) and couples that main direction to the auxiliary direction in the same color.
Extend the original main eigenvectors by zero off the main space.
Within each color, all previous main changes and couplings involve orthogonal main vectors.
The auxiliary perturbations have norm at most \(3u/2\), and the commuting parts are enlarged by direct sums.
The row of coupling blocks in each color has norm at most \(u\), since its product with its adjoint is a sum of mutually orthogonal projections weighted by the squared coupling amplitudes, each at most \(u^2\).
The Hermitian matrix of this row and its adjoint has the same norm.
Before step \(i\) the total perturbation norm is thus at most \(\max(|a_i|,3u/2)+u<3|a_i|\).
This justifies the use of (4) and (11) throughout, including ties in the ordering.
At the final enlarged tuple \(\widehat X\) the perturbation norm is at most \(5u/2\).

Iterating (11) gives
\[
   |f_X(z)|\prod_i|f_{Z'_i}(z)|
     \le C_7^k\prod_i(|a_i|/u)^{C_8}|f_{\widehat X}(z)|.
\]
Compare \(\widehat X\) with \(X^0\oplus\bigoplus_i Z'_i\).
The commuting parts agree, both perturbation norms are at most \(3u\), and the sum of ranks of the letter differences is at most \(2k\), by the main and auxiliary direction of each step.
The [comparison on all rank strata, (9)](Yin_C_F0615_v1.md#comparison) applies with \(t=3u\) since \(1+9u\le10u\).
It bounds the final characteristic determinant by that of the comparison tuple in modulus times \(\exp(C_9 k)\).
Its proof applies at the exponent in (1), whether or not minimal.
The auxiliary factors are nonzero by (1), so cancellation gives
\[
           \log|f_X(z)|\le \log|f_{X^0}(z)|
                       +C_{10}k+C_8\sum_i\log(|a_i|/u).
\]
For \(k=0\) the two original tuples coincide.
Only the enlarged tuple, now absent from the estimate, required choices depending on \(z\).

Take the [circular logarithmic mean](Yin_C_F0591_v2.md#iteration).
The mean for \(X^0\) vanishes by (1), so
\[
        \sum_{\lambda\in\operatorname{spec}T(X)}
           \log^+\frac{|\lambda|}{2 C_0(10u)^\gamma}
           \le C_{10}k+C_8\sum_i\log(|a_i|/u).
\]
For any \(v\ge1\) use \(u=2u_0v\).
Each listed singular value \(|a_i|\) contributes \(\log(|a_i|/u)+\log(2u_0)\) to the right-hand sum of (2) at threshold \(v\).
This proves (2), for example with \(C_1=2C_0(20u_0)^\gamma\) and \(C_2\ge\max(C_8,C_{10}/\log 2)\).

## Current assessment

[Selected decision](#decision-replacement-reviewed)

## Assessment history

### Decision replacement-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:14 |
| status | open |
| reason | The rank witness fixes the common Laurent order in the proposed interpolation. Independent inspection of the full estimate is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Tail bound](#statement) | All ranks of a rectangular affine denominator and every stated decomposition with a commuting part. |
| argument | [Coefficient](#argument) | Whole proof, starting with the rectangular regularization at fixed input. |
| support | [Finite lists](#coefficients) | Convex comparison of finitely many Laurent coefficients. |
| support | [Rank increase](#gain) | Auxiliary witness and common order at all nodes used. |
| support | [Replacement](#interpolation) | Interpolation on the same rank and estimate (11). |
| support | [Scalar case](#example) | Failure of unmodified interpolation at a rank change. |
| support | [Summation](#iteration) | Successive orthogonal directions and cancellation of all auxiliary factors. |
| dependency | [commuting part estimate for exact evaluations](Yin_C_F0611_v1.md#statement) | Exact-domain precursor with the same perturbation norm. |
| dependency | [comparison on all rank strata, (9)](Yin_C_F0615_v1.md#comparison) | Bounded comparison when the denominator rank changes between endpoints. |
| dependency | [commuting finite test](Yin_C_F0615_v1.md#statement) | Least exponent for the all-rank radius test. |
| support | [free injectivity hypothesis in F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Question on pseudoinverse evaluation. |
| dependency | [enlarged affine denominator](Yin_C_F0394_v3.md#tikhonov) | Regularized inverse construction, used here with a rectangular denominator. |
| dependency | [finite polynomial description of Moore–Penrose equations](Yin_C_F0615_v1.md#argument) | Prescribed vector actions of the coefficients and polynomial equations on each rank. |
| dependency | [weighted row selection](Yin_C_F0611_v1.md#weighted) | Common isometry with the original joint values. |
| dependency | [real elimination](../audits/literature/Cos00/readme.md#ordered-real-field) | Definable graphs in the perturbation threshold. |
| dependency | [comparison of nested convex sets at two scales](Yin_C_F0611_v1.md#responses) | Uniform two-scale comparison including unbounded lists. |
| dependency | [rectangular determinant identity](Yin_C_F0591_v2.md#ratio) | Rank-one determinant ratios at positive regularization. |
| dependency | [single replacement inequality](Yin_C_F0611_v1.md#step) | Interpolation weights and the exact-domain replacement for comparison. |
| dependency | [successive replacements](Yin_C_F0611_v1.md#iteration) | Norm and rank accounting with successive direct sums. |
| dependency | [circular logarithmic mean](Yin_C_F0591_v2.md#iteration) | Mean logarithm of the characteristic factors on the comparison circle. |

### Decision replacement-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:21 |
| status | proved |
| reason | The independent review verifies the coefficient orders for a rectangular denominator, the maximal rank gain on an enlarged tuple, the interpolation and the final argument on bounded perturbations. No uniform inverse bound or continuity at a rank change is required. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Tail bound](#statement) | All ranks of a rectangular affine denominator and every stated decomposition with a commuting part. |
| argument | [Coefficient](#argument) | Whole proof, starting with the rectangular regularization at fixed input. |
| support | [Finite lists](#coefficients) | Convex comparison of finitely many Laurent coefficients. |
| support | [Rank increase](#gain) | Auxiliary witness and common order at all nodes used. |
| support | [Replacement](#interpolation) | Interpolation on the same rank and estimate (11). |
| support | [Scalar case](#example) | Failure of unmodified interpolation at a rank change. |
| support | [Summation](#iteration) | Successive orthogonal directions and cancellation of all auxiliary factors. |
| dependency | [commuting part estimate for exact evaluations](Yin_C_F0611_v1.md#statement) | Exact-domain precursor with the same perturbation norm. |
| dependency | [comparison on all rank strata, (9)](Yin_C_F0615_v1.md#comparison) | Bounded comparison when the denominator rank changes between endpoints. |
| dependency | [commuting finite test](Yin_C_F0615_v1.md#statement) | Least exponent for the all-rank radius test. |
| support | [free injectivity hypothesis in F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Question on pseudoinverse evaluation. |
| dependency | [enlarged affine denominator](Yin_C_F0394_v3.md#tikhonov) | Regularized inverse construction, used here with a rectangular denominator. |
| dependency | [finite polynomial description of Moore–Penrose equations](Yin_C_F0615_v1.md#argument) | Prescribed vector actions of the coefficients and polynomial equations on each rank. |
| dependency | [weighted row selection](Yin_C_F0611_v1.md#weighted) | Common isometry with the original joint values. |
| dependency | [real elimination](../audits/literature/Cos00/readme.md#ordered-real-field) | Definable graphs in the perturbation threshold. |
| dependency | [comparison of nested convex sets at two scales](Yin_C_F0611_v1.md#responses) | Uniform two-scale comparison including unbounded lists. |
| dependency | [rectangular determinant identity](Yin_C_F0591_v2.md#ratio) | Rank-one determinant ratios at positive regularization. |
| dependency | [single replacement inequality](Yin_C_F0611_v1.md#step) | Interpolation weights and the exact-domain replacement for comparison. |
| dependency | [successive replacements](Yin_C_F0611_v1.md#iteration) | Norm and rank accounting with successive direct sums. |
| dependency | [circular logarithmic mean](Yin_C_F0591_v2.md#iteration) | Mean logarithm of the characteristic factors on the comparison circle. |
| review | [Independent review](../audits/reviews/Yin_R_F0620_v1.md#finding) | Independent review of spectral tails for a rectangular Moore–Penrose realization under commuting perturbations. |
