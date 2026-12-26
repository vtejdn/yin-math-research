---
author: Yin
---

# Rational spectral growth with unrestricted commuting diagonals

For the [diagonal question in F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg), the strict upper entries carry second moments and the normalized diagonals need only satisfy (D-trunc).
We study the [rational realizations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) motivated by [disk error moments](../tasks/Yin_T_F0012_v4.md#axis-c-modes) and allow arbitrary commuting Hermitian parts in the [bounded input test](Yin_C_F0593_v1.md#statement).
The main issue is a deterministic tail comparison at the least spectral exponent.
Preserving the actions of commuting parts on many vectors may require quadratically many sites, as shown by [a grid](#obstruction).
We replace one large eigenvalue of a perturbation at a time and attach a bounded number of auxiliary sites to control the denominator in polynomial interpolation.

<a id="statement"></a>
<a id="test"></a>
## The finite test

Use the [affine realization](Yin_C_F0591_v2.md#statement) \(R=D-CQ^{-1}B\) with \(g\) selfadjoint letters, output order \(m\), denominator order \(h\ge1\) and an exact Hermitian tuple in at least one finite size.
Thus an exact Hermitian tuple \(X\) satisfies \(\det Q(X)\ne0\).
One may represent an absent denominator by the scalar identity with zero ports.
Fix a size \(p\) admitting such a tuple, and use the constant \(K\) of that result.
Put \(\|Y\|=\max_j\|Y_j\|\) in operator norm.
The main case is \(\mathcal A=\mathbb R^g\).
More generally fix any semialgebraic \(\mathcal A\subseteq\mathbb R^g\) containing zero.
Let \(A\) range over commuting Hermitian tuples having all joint eigenvalues in \(\mathcal A\).
We may take every \(A_j\) diagonal by simultaneous unitary conjugation.
Define
\[
 F(T)=\sup\big(\{1\}\cup\{\rho(R(X)):\ X=A+Y\ \text{exact},\
                   Y_j=Y_j^*,\ \|Y\|<T\}\big),\qquad T>0 .
\]
There is no norm bound on \(A\).

The supremum is unchanged by restricting to sizes at most
\[
       e_0^2+K e_0+p,\qquad e_0=(2g+1)(m+h).
\]
Consequently either \(F(T)=\infty\) for some finite \(T\), already along a sequence at one fixed size, or \(F(T)\) is finite for every \(T>0\) and there is a least exponent \(\gamma\ge0\) with
\[
                 \rho(R(A+Y))\le C(1+\|Y\|)^\gamma                    \tag{1}
\]
on the full indicated domain.
Here and in estimates \(C\ge1\) denotes a scalar constant, distinct from the affine port \(C(X)\).
In the second case the exponent is rational and attained, and \(F(T)\) is comparable to \(T^\gamma\) on \(T\ge1\).
The alternative and exponent have finite real polynomial tests.

In the second case, for constants \(C_1,C_2>0\) depending only on the realization and \(\mathcal A\), every exact \(X=A+Y\) satisfies
\[
   \sum_{\lambda\in\operatorname{spec}R(X)}
       \log^+\frac{|\lambda|}{C_1 u^\gamma}
         \le C_2\sum_{j,l}\log^+\frac{s_l(Y_j)}u,\qquad u\ge1.         \tag{2}
\]
Count eigenvalues with algebraic multiplicity and singular values with multiplicity.
Use \(\log^+0=0\).
The cost in (2) is independent of the commuting part and of the inverse denominator norm.

For comparison, in the unrestricted case \(\mathcal A=\mathbb R^g\) a matrix polynomial in its [everywhere exact realization](Yin_C_F0394_v1.md#planar) satisfies (1) exactly when its finite characteristic polynomial is independent of the inputs in every size.
Indeed, along any rank-one Hermitian increment in a single letter, take that increment as the commuting part and the original tuple as \(Y\).
At fixed size the characteristic coefficients, being polynomials in the real increment parameter, are bounded by (1) and therefore constant.
Spectral decomposition of each input connects any tuple to zero by such increments.
Conversely, an input-independent characteristic polynomial only gives the eigenvalues at the zero tuple, repeated over the sites.
This agrees with the [invariant direction test](Yin_C_F0575_v1.md#weak).

<a id="argument"></a>
<a id="weighted"></a>
## Preserving actions on the same vectors

Given a subspace \(U\ne0\) of the physical space, set
\[
             E=U+\sum_j(A_j U+Y_j U),\qquad e=\dim E .
\]
At each site \(a\) let \(v_a\) be the coordinate row on \(E\) in an orthonormal basis.
The matrices \(v_a^*v_a\) sum to \(I_e\) and belong to the \(e^2\)-dimensional real space of Hermitian matrices.
Select at most \(e^2\) sites and positive weights \(w_a\) so that \(\sum_a w_a v_a^*v_a=I_e\).
This is the finite counting measure case of [Bayer and Teichmann, Corollary 2, p. 3](../literature/pdf/BT06--author.pdf#page=3), with the real coordinates of \(v_a^*v_a\) as integrands.
We checked this statement on the indicated page and give the finite argument directly.
Indeed, start with all weights one and, whenever more than \(e^2\) remain, subtract a real linear dependence from the weights.
Choose the sign so that some coefficient is positive and the multiplier to be the smallest ratio of a current weight to its positive coefficient.
This keeps every weight nonnegative and eliminates at least one.

The rows \(w_a^{1/2}v_a\) give an isometry \(J\) of \(E\) into the selected \(s\le e^2\) sites.
Let \(A'_j\) have the original diagonal values at those sites.
Then \(A'_j Ju=JA_j u\) for \(u\in U\).
Write \(\pi_E\) for projection onto \(E\).
The Hermitian matrices \(Y'_j=J(\pi_E Y_j|_E)J^*\) have norm at most \(\|Y_j\|\) and satisfy \(Y'_j Ju=JY_j u\) on \(U\).

For exactness use the [completion argument](Yin_C_F0591_v2.md#completion) on \(X,U,E\).
It supplies an exact Hermitian tuple of dimension \(d\le Ke\) with the prescribed actions on \(U\).
Append copies of an exact tuple of size \(p\) until the dimension \(d'\) is at least \(s\), so \(d'\le Ke+e^2+p\).
Extend \(J,A',Y'\) by zero in the added coordinates of the selected site space.
Choose a unitary onto this space of dimension \(d'\) agreeing with \(J\) on the original copy of \(E\).
The conjugated exact tuple and \(A'+Y'\) now agree on \(JU\).
The real line segment joining them keeps those actions, and the denominator determinant on that segment is a polynomial nonzero at the exact endpoint.
Thus one can choose an exact tuple \(A'+Y'+Z\) with Hermitian \(Z\), \(Z_j JU=0\) and \(\|Z\|<\eta\) for any \(\eta>0\).
The perturbation is made about the indicated diagonal values, which may be arbitrarily large.

For a nonzero eigenvector \(v\) of \(R(X)\) at \(\lambda\), take \(U\) spanned by the components of \(v\) and \(Q(X)^{-1}B(X)v\).
The two [affine equations](Yin_C_F0591_v2.md#growth) use only the actions on \(U\).
They persist after applying \(J\) to their components, so that the new output has eigenvalue \(\lambda\).
Here \(e\le e_0\), and choosing \(\eta<T-\|Y\|\) proves the size restriction.
At each of these finitely many sizes the constraints are the semialgebraic test on the joint entries of \(A\), the open norm test on \(Y\), the nonzero determinant and the affine eigenvector equations.
The [real elimination and monomial comparison](Yin_C_F0591_v2.md#growth) therefore apply to the finite-valued graph, without compactness of the diagonal parameter set.
In the infinite case the tuples themselves need not have a bounded subsequence.

<a id="responses"></a>
## Comparing inverse blocks at two scales

Write \(Q(X)=Q_0\otimes I+\sum_j Q_j\otimes X_j\).
A direct interpolation of numerator and denominator separately can lose arbitrarily large factors even when (1) holds.
For example \(R=(I+x_1 x_2^2 x_1)^{-1}\) is a contraction at every Hermitian tuple since \(x_1 x_2^2 x_1=(x_2 x_1)^*(x_2 x_1)\).
One obtains an affine realization by placing the [word-chain realization](Yin_C_F0394_v1.md#planar) of \(I+x_1 x_2^2 x_1\) in the denominator and selecting its inverse block.
At the scalar pair \((M,0)\), changing the second letter to \(t\) gives the characteristic factor \(1-z/(1+M^2t^2)\).
The reduced denominator normalized at zero is arbitrarily large at \(t=1\) while the perturbation from the commuting pair stays bounded.
The following comparison avoids such a loss.

Fix a color \(j\) for the next argument.
At \(T>0\) let \(\mathcal K_j(T)\subset M_h(\mathbb C)\) be the set of matrices
\[
        M_j(X,v)=Q_j (I_h\otimes v^*)Q(X)^{-1}(I_h\otimes v)
\]
for the same exact tuples as in \(F(T)\) and all physical unit vectors \(v\).
These sets can be unbounded even for fixed \(T\).
They are convex over the reals.
Indeed take direct sums of the tuples and use the direct sum of the vectors multiplied by square roots of the convex weights.
The joint values of the commuting part stay in \(\mathcal A\).

Every such matrix occurs at a size bounded solely in terms of the realization.
Take \(U\) spanned by \(v\) and all physical components of \(Q(X)^{-1}(e_a\otimes v)\), \(1\le a\le h\), for the channel basis \(e_a\).
Then \(\dim U\le1+h^2\).
Use the [weighted compression](#weighted) with \(\eta<T-\|Y\|\).
The new denominator applied to the embedded solutions gives the embedded sources, by the prescribed actions.
It is invertible, so uniqueness and the isometry of \(J\) give the same \(M_j\) with vector \(Jv\).
In particular all these sets have the common size bound
\[
                 N=e_1^2+K e_1+p,\qquad e_1=(2g+1)(1+h^2).
\]
Their graphs in \(T\) are semialgebraic by [real elimination](../audits/literature/Cos00/readme.md#ordered-real-field), using the affine inverse equations and the finite bound.

We need a uniform consequence of finite dimensionality.
There are \(u_0\ge1\) and constants \(C_3,\beta\ge0\) such that whenever \(T\ge u\ge u_0\), every \(M\in\mathcal K_j(T)\) has a representation
\[
       M=c_+ M_+-c_- M_-,\qquad M_\pm\in\mathcal K_j(u),\qquad
       c_\pm\ge0,\quad c_++c_-\le C_3(T/u)^\beta .                    \tag{3}
\]
The constants can be common to all colors.

To prove this view the matrix space as a finite-dimensional real Euclidean space.
For large \(u\) the sets are nonempty.
Their real linear spans increase and eventually equal one subspace \(S\).
If \(S=\{0\}\), (3) is immediate.
Within \(S\) the subspaces of vectors whose real inner products with the whole set are bounded in absolute value decrease and eventually equal one subspace \(V\).
Both assertions follow by finite dimensionality and nesting.
Let \(\pi\) be the orthogonal projection of \(S\) onto \(V\).
The projected sets are bounded at each fixed large \(u\), by testing a basis of \(V\).
They span \(V\).

If \(d=\dim V>0\), in an orthonormal basis of \(V\) take
\[
 D_*(u)=\sup\big\{|\det(\pi M_1,\ldots,\pi M_d)|:
                              M_i\in\mathcal K_j(u)\big\}.
\]
It is nondecreasing, positive, finite and semialgebraic on a final interval.
The [monomial comparison](Yin_C_F0591_v2.md#growth) applies to \(D_*\) after a fixed rescaling to be at least one.
Thus \(D_*(u)\) lies between two positive multiples of \(u^\beta\) there for some \(\beta\ge0\).
Choose \(M_i\in\mathcal K_j(u)\) giving a determinant at least \(D_*(u)/2\) in modulus.
For \(M\in\mathcal K_j(T)\), Cramer's rule writes \(\pi M=\sum_i b_i\pi M_i\) with
\[
              |b_i|\le2D_*(T)/D_*(u)\le C_4(T/u)^\beta .
\]
When \(d=0\) use the empty sum and \(\beta=0\).

It remains to represent \(W=M-\sum_i b_i M_i\in S\ominus V\) with bounded coefficient cost, no matter how large \(W\) is.
Put \(B_u=\operatorname{conv}(\mathcal K_j(u)\cup(-\mathcal K_j(u)))\).
It contains a neighborhood of zero in \(S\), since it contains the convex hull of a basis and its negatives.
Its closure contains \(S\ominus V\).
Otherwise a separating real linear functional on \(S\) would be bounded above on \(B_u\), hence bounded in absolute value there by symmetry, and strictly larger at some point in \(S\ominus V\).
Its representing vector would belong to \(V\), so its value there would be zero, impossible since \(0\in B_u\).
In particular choose \(b\in B_u\) so close to \(W\) that \(W-b\in B_u\).
Thus \(W\in 2B_u\).
Combining this with the \(b_i\) and grouping positive and negative terms by convexity of \(\mathcal K_j(u)\) proves (3).
No uniform radius for the neighborhood inside \(B_u\) is required.

<a id="step"></a>
## Replacing one large eigenvalue of the perturbation

Fix \(u\ge u_0\) and a real \(a\) with \(|a|>u\).
Take any current exact tuple \(X=A+Y\) with \(\|Y\|<3|a|\), a physical unit vector \(v\) and a color \(j\).
The intended application has \(Y_j v=av\).
Write
\[
       f_X(z)=\det(I-zR(X)),\qquad
       L_z(X)=\begin{pmatrix}I-zD(X)&-zC(X)\\ B(X)&Q(X)\end{pmatrix}.
\]
The [Schur identity](Yin_C_F0591_v2.md#ratio) gives \(f_X(z)=\det L_z(X)/\det Q(X)\).

We will attach an exact auxiliary tuple \(Z'=Z+dP_w\) of size at most \(N\).
Here \(Z\) belongs to the class defining \(F(u)\), \(P_w\) has \(ww^*\) in color \(j\) and zeros elsewhere for a unit vector \(w\), and \(|d|\le u/2\).
For \(s=t-a\) with \(|t|\le u\), let \(X(s)\) be the direct sum \(X\oplus Z'\) with changes only in color \(j\).
Change its main block by \(s vv^*\) and insert an upper off-diagonal block \(\sqrt{sd}\,v w^*\) and its adjoint.
We choose \(sd\ge0\), and the coupling has norm at most \(u\).
Allow also \(s=0\), giving \(X(0)=X\oplus Z'\).
For all \(z\) we will have
\[
 |f_X(z) f_{Z'}(z)|
      \le C_5 (|a|/u)^{C_6}
           \sup_{\substack{|t|\le u\\ X(t-a)\ {\rm exact}}}
                            |f_{X(t-a)}(z)| .                         \tag{4}
\]
The constants are independent of \(X,v,a,u\) and the site dimension.

Indeed write \(M=M_j(X,v)\) as in (3) at \(T=3|a|\).
Put \(\sigma=-\operatorname{sign}(a)\), so \(s\) has sign \(\sigma\) on the replacement interval.
Let \(b=u^2/(4|a|)\).
For
\[
                     G(x,y)=\det(I_h+xM_++yM_-)
\]
choose \((x,y)\in(\sigma[0,b])^2\) maximizing \(|G|\) there.
The maximum is at least one.
Set \(d=x+y\).
When \(d\ne0\), use convexity and the size bound to choose \(Z,w\) with
\[
                       d M_j(Z,w)=xM_++yM_- .
\]
When \(d=0\), both \(x,y\) are zero and any such pair \(Z,w\) at scale \(u\) suffices.
We have \(|d|\le2b\le u/2\) and \(|s|\le2|a|\), as needed for the couplings.

Relative to \(X\oplus Z\) the entire change is a single Hermitian increment of rank at most one in color \(j\).
Its matrix is \(\sigma rr^*\) with
\[
                 r=\sqrt{|s|}v\ \oplus\ \sigma\sqrt{|d|}w .
\]
The sign on the second summand makes the upper block \(+\sqrt{sd}\,v w^*\) also when both parameters are negative.
The [rank determinant identity](Yin_C_F0591_v2.md#ratio) and block diagonal inverse give
\[
 \begin{split}
   q(s)&=\frac{\det Q(X(s))}{\det Q(X)\det Q(Z)}\\
       &=\det\big(I_h+\sigma Q_j(I_h\otimes r^*)Q(X\oplus Z)^{-1}
                                                  (I_h\otimes r)\big)\\
       &=\det(I_h+sM+d M_j(Z,w))\\
       &=G(x+s c_+,y-s c_-) .
 \end{split}                                                         \tag{5}
\]
In particular \(q(0)=G(x,y)\ne0\), so \(Z'\) is exact.
Interpolate \(G\) separately in its two variables on \(h+1\) equally spaced nodes of \(\sigma[0,b]\).
The sum of absolute Lagrange weights in each variable at a point of modulus at most \(b+2|a|(c_++c_-)\) is at most \(C_h(1+2|a|(c_++c_-)/b)^h\), by the product formula for the weights.
By maximality at \((x,y)\) and (3), this gives
\[
           |q(t-a)|\le C_7(|a|/u)^{C_8}|q(0)|\qquad(|t|\le u),        \tag{6}
\]
since \(|a|/b=4(|a|/u)^2\).
This is why the auxiliary tuple is chosen using the inverse block.

For fixed \(z\), \(\det L_z(X(s))\) is a polynomial in \(s\) of degree at most \(m+h\) on these parameters, despite the square root in the coupling.
When \(L_z(X)\) and \(L_z(Z)\) are invertible, the same determinant identity as in (5) gives this assertion with their inverse blocks and the letter coefficient of \(L_z\).
This holds for all but finitely many \(z\), by exactness at \(z=0\).
For fixed nodes, the interpolation identity at any of the stated parameters, including \(s=0\), extends to the remaining \(z\) by polynomial dependence on \(z\).

Choose \(m+h+1\) real nodes \(t\in[-u,u]\) with pairwise spacing at least \(u/(m+h+1)\), avoiding the finitely many roots of \(q(t-a)\).
Such nodes exist by small perturbations of points with strictly larger spacing.
Interpolation at \(t=a\) has sum of absolute weights at most \(C_9(|a|/u)^{m+h}\).
Apply it to the numerator, divide by the absolute denominator at \(s=0\) and use (6) at the nodes.
This proves (4), with the supremum there replaceable by the maximum over the chosen nodes.

<a id="comparison"></a>
## Comparing two bounded perturbations

Suppose (1) holds.
Let \(X_0=A+Y^0\) and \(X_1=A+Y^1\) be exact with the same commuting part and \(\|Y^i\|\le3u\), \(u\ge u_0\).
Set \(\ell=\sum_j\operatorname{rank}(Y^1_j-Y^0_j)\) and \(R_u=C(4u)^\gamma\).
Then
\[
           |f_{X_1}(z)|\le e^{2\pi(m+2h)\ell}|f_{X_0}(z)|
                       \qquad(|z|\le (4R_u)^{-1}).                   \tag{7}
\]
To adapt the [argument bound for polynomials](Yin_C_F0588_v1.md#strip), take the segment \(X_t=(1-t)X_0+tX_1\).
The numerator \(\det L_z(X_t)\) and denominator \(\det Q(X_t)\) have degrees in \(t\) at most \((m+h)\ell\) and \(h\ell\), respectively.
Indeed a determinant under a rank-\(a\) linear increment has degree at most \(a\), since terms using more than \(a\) increment columns vanish.
There are only finitely many nonexact real \(t\in[0,1]\).

For all exact \(t\) on this segment and \(|z|\le (2R_u)^{-1}\), each characteristic factor has modulus in \([1/2,3/2]\) by (1).
Consequently every real denominator root on the segment cancels with at least its full multiplicity in the numerator, for each such \(z\).
The required derivatives vanish identically as polynomials in \(z\), since they vanish on this disk.
After cancellation the quotient \(H(t,z)\) is smooth in real \(t\) and holomorphic in \(z\), and is nonzero throughout this product by the same lower bound and continuity.
We have \(H(t,0)=1\).
On the disk let
\[
                    g(z)=\int_0^1\frac{\partial_t H(t,z)}{H(t,z)}\,dt.
\]
Then \(g(0)=0\), \(g\) is holomorphic in the interior, and \(\exp(g(z))=f_{X_1}(z)/f_{X_0}(z)\).
Each linear factor in \(t\) of the reduced numerator and denominator changes argument by at most \(\pi\) along the segment, since its values follow a line segment missing zero.
Hence \(|\operatorname{Im} g|\le b=\pi(m+2h)\ell\).
If \(b>0\), apply Schwarz's lemma to \((W-b)/(W+b)\) with \(W=b+\mathrm i g\), whose real part is nonnegative.
On the half disk this gives \(|g|\le2b\).
For \(b=0\) the tuples coincide.
This proves (7).

<a id="iteration"></a>
## Summing the cost of the replacements

At the original exact \(X=A+Y\), list all signed eigenvalues \(a_1,\ldots,a_k\) of the \(Y_j\) with \(|a_i|>u\), in decreasing order of modulus.
Take the corresponding unit vectors \(v_i\) orthonormal within each color \(j_i\).
Replace the \(a_i\)'s in the main space by one fixed tuple of values in \((-u,u)^k\) making the result \(X^0\) exact.
This is possible since the determinant polynomial in these values is nonzero at the original \(a_i\)'s.
Fix \(|z|=(4R_u)^{-1}\).
We will compare with \(X^0\) at this \(z\).

Apply (4) successively in the listed order, extending each original \(v_i\) by zero in all appended sites.
It is the same main vector throughout, since in its color all previous changes and couplings involve orthogonal main vectors.
At each step choose an exact node attaining the maximum over the interpolation nodes.
The current space consists of the main space and all earlier auxiliary blocks.
Each step adds a new auxiliary block, changes just its designated coefficient in the main space and couples that main direction to the new block in the indicated color.
No earlier auxiliary block is modified.
The common commuting part is enlarged by direct sums.
Each auxiliary block has perturbation norm at most \(3u/2\) by construction.
In each color the row of coupling blocks has norm at most \(u\).
Indeed its product with its adjoint is the sum of \(|s_i d_i|v_i v_i^*\) over the processed indices of that color, with mutually orthogonal ranges and \(|s_i d_i|\le u^2\).
The selfadjoint matrix of these couplings and their adjoints has the same norm.
Before step \(i\) the main perturbation norm is at most \(|a_i|\).
The total perturbation norm is therefore at most
\[
                      \max(|a_i|,3u/2)+u<3|a_i|.
\]
This verifies the hypothesis of (4) at every step.
At the final tuple \(\widehat X\) it is at most \(5u/2\).

Let \(Z'_i\) be the actual exact auxiliary tuples chosen along this sequence.
Multiplication of (4) gives
\[
      |f_X(z)|\prod_i|f_{Z'_i}(z)|
          \le C_5^k\prod_i (|a_i|/u)^{C_6}|f_{\widehat X}(z)|.
\]
Compare \(\widehat X\) with \(X^0\oplus\bigoplus_i Z'_i\).
The two tuples have the same commuting part.
In each color their difference is supported on the sum of the corresponding main directions and the associated auxiliary directions, so the sum of ranks is at most \(2k\).
Both perturbation norms are below \(3u\).
Apply (7) and cancel the auxiliary factors, which are nonzero by (1).
We obtain
\[
           \log|f_X(z)|\le\log|f_{X^0}(z)|
                         +C_{10}k+C_6\sum_i\log(|a_i|/u).             \tag{8}
\]
When \(k=0\), take \(X^0=X\).
The auxiliary choices and the enlarged tuple can depend on \(z\).
The bound in (8) involves only the original tuple and the fixed comparison \(X^0\).

The [circular mean formula](Yin_C_F0591_v2.md#iteration) gives
\[
       \sum_\lambda\log^+\frac{|\lambda|}{4C(4u)^\gamma}
                     \le C_{10}k+C_6\sum_i\log(|a_i|/u),
\]
since every factor of \(f_{X^0}\) has mean logarithm zero, and roots on the circle in the left determinant are allowed.
For any \(v\ge1\) use \(u=2u_0v\).
Each listed \(|a_i|\) contributes at least \(\log 2\) to \(\log^+(|a_i|/v)\) in addition to \(\log(|a_i|/u)\).
This proves (2) for all thresholds \(v\ge1\).

<a id="obstruction"></a>
## Why preserving every action cannot always use linearly many sites

Even arbitrary new joint values of two commuting diagonals cannot in general reduce the dimension cost of [preserving actions](#weighted) to linear growth.
On an \(r\)-by-\(r\) grid let \(u_i\) and \(v_j\) be the normalized indicator vectors of row \(i\) and column \(j\), with \(\langle u_i,v_j\rangle=1/r\).
They span a space \(U\) of dimension \(2r-1\), since a function constant on rows and on columns is constant.
Use the diagonal pair taking values \((Mi,Mj)\) at \((i,j)\).
Require the new physical space to contain an isometric image of \(U\), identifying these vectors with their images.
Suppose commuting Hermitian \(A'_1,A'_2\) and Hermitian \(Y'_1,Y'_2\) with \(\|Y'_l\|\le T\) preserve just
\[
             (A'_1+Y'_1)u_i=Mi u_i,\qquad
             (A'_2+Y'_2)v_j=Mj v_j.
\]
Let \(P_i\) be the spectral projection of \(A'_1\) on \([Mi-M/3,Mi+M/3]\), and \(Q_j\) that of \(A'_2\) on the analogous interval about \(Mj\).
Then \(\|(I-P_i)u_i\|,\|(I-Q_j)v_j\|\le3T/M\) by the spectral theorem.
For \(M>6Tr\) the inner product of \(P_i u_i\) and \(Q_j v_j\) is nonzero at every pair.
Hence \(P_i Q_j\ne0\) for every pair.
These are mutually orthogonal projections because the two families commute and each family has disjoint intervals.
The space therefore has dimension at least \(r^2\).
This rules out a general linear dimension bound for that action requirement even with a fixed positive tolerance on the perturbations.
It does not exclude a smaller construction for the particular inverse systems, or a method preserving only their determinant ratios.
The [single replacement](#step) uses a fixed-size inverse block and avoids this requirement.

## Current assessment

[Selected decision](#decision-commuting-reviewed)

## Assessment history

### Decision commuting-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:40 |
| status | open |
| reason | The replacement uses two low-scale inverse blocks and a rank-one perturbation on an enlarged space. The finite criterion and the uniform spectral tail assertion await independent verification. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Finite criterion](#statement) | All commuting parts in a fixed semialgebraic set containing zero, bounded-size test, least exponent, uniform spectral tails and polynomial comparison. |
| argument | [Compression](#argument) | Whole proof, starting with preservation of vector actions and exactness. |
| support | [Two scales](#responses) | Convexity, finite representation of inverse blocks, bounded functionals and cost of two responses. |
| support | [Single replacement](#step) | Choice of the auxiliary, signs, rank-one determinant identity and numerator interpolation. |
| support | [Bounded comparison](#comparison) | Real cancellations, argument estimate and holomorphic logarithm. |
| support | [All replacements](#iteration) | Orthogonal couplings, control at every step, exactness and cancellation of all auxiliary factors. |
| support | [Dimension example](#obstruction) | Quadratic dimension necessary when preserving all vector actions with bounded perturbation. |
| support | [diagonal question in F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Diagonal hypotheses motivating the unrestricted set. |
| support | [rational realizations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Realization in selfadjoint letters. |
| support | [disk error moments](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Ordinary moments as motivation only. |
| dependency | [bounded input test](Yin_C_F0593_v1.md#statement) | Earlier bounded-input comparison. |
| dependency | [affine realization](Yin_C_F0591_v2.md#statement) | Affine realization, size constant and nonempty exact domain. |
| dependency | [word-chain realization](Yin_C_F0394_v1.md#planar) | Word chains for the example and matrix polynomials. |
| dependency | [invariant direction test](Yin_C_F0575_v1.md#weak) | Determinant invariance comparison. |
| dependency | [Bayer and Teichmann, Corollary 2, p. 3](../literature/pdf/BT06--author.pdf#page=3) | Finite counting measure case, with direct proof of the required bound. |
| dependency | [completion argument](Yin_C_F0591_v2.md#completion) | Exact completion for prescribed actions on a subspace. |
| dependency | [monomial comparison](Yin_C_F0591_v2.md#growth) | Eigenvector equations and monomial comparison at infinity. |
| dependency | [real elimination](../audits/literature/Cos00/readme.md#ordered-real-field) | Semialgebraic description with parameters in the real field. |
| dependency | [rank determinant identity](Yin_C_F0591_v2.md#ratio) | Schur complement and determinant ratio for a finite-rank change. |
| dependency | [argument bound for polynomials](Yin_C_F0588_v1.md#strip) | Argument bound by the degrees in a real parameter. |
| dependency | [circular mean formula](Yin_C_F0591_v2.md#iteration) | Logarithmic circular average including zeros. |

### Decision commuting-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:51 |
| status | proved |
| reason | The independent review checks the uniform size bound, both parts of the inverse block comparison and the determinant argument for either sign of each large input. In particular successive substitutions need no division by a vanishing intermediate characteristic determinant. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Finite criterion](#statement) | All commuting parts in a fixed semialgebraic set containing zero, bounded-size test, least exponent, uniform spectral tails and polynomial comparison. |
| argument | [Compression](#argument) | Whole proof, starting with preservation of vector actions and exactness. |
| support | [Two scales](#responses) | Convexity, finite representation of inverse blocks, bounded functionals and cost of two responses. |
| support | [Single replacement](#step) | Choice of the auxiliary, signs, rank-one determinant identity and numerator interpolation. |
| support | [Bounded comparison](#comparison) | Real cancellations, argument estimate and holomorphic logarithm. |
| support | [All replacements](#iteration) | Orthogonal couplings, control at every step, exactness and cancellation of all auxiliary factors. |
| support | [Dimension example](#obstruction) | Quadratic dimension necessary when preserving all vector actions with bounded perturbation. |
| support | [diagonal question in F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Diagonal hypotheses motivating the unrestricted set. |
| support | [rational realizations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Realization in selfadjoint letters. |
| support | [disk error moments](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Ordinary moments as motivation only. |
| dependency | [bounded input test](Yin_C_F0593_v1.md#statement) | Earlier bounded-input comparison. |
| dependency | [affine realization](Yin_C_F0591_v2.md#statement) | Affine realization, size constant and nonempty exact domain. |
| dependency | [word-chain realization](Yin_C_F0394_v1.md#planar) | Word chains for the example and matrix polynomials. |
| dependency | [invariant direction test](Yin_C_F0575_v1.md#weak) | Determinant invariance comparison. |
| dependency | [Bayer and Teichmann, Corollary 2, p. 3](../literature/pdf/BT06--author.pdf#page=3) | Finite counting measure case, with direct proof of the required bound. |
| dependency | [completion argument](Yin_C_F0591_v2.md#completion) | Exact completion for prescribed actions on a subspace. |
| dependency | [monomial comparison](Yin_C_F0591_v2.md#growth) | Eigenvector equations and monomial comparison at infinity. |
| dependency | [real elimination](../audits/literature/Cos00/readme.md#ordered-real-field) | Semialgebraic description with parameters in the real field. |
| dependency | [rank determinant identity](Yin_C_F0591_v2.md#ratio) | Schur complement and determinant ratio for a finite-rank change. |
| dependency | [argument bound for polynomials](Yin_C_F0588_v1.md#strip) | Argument bound by the degrees in a real parameter. |
| dependency | [circular mean formula](Yin_C_F0591_v2.md#iteration) | Logarithmic circular average including zeros. |
| review | [Independent review](../audits/reviews/Yin_R_F0613_v1.md#finding) | Independent review of the commuting perturbation test, spectral tail estimate and grid obstruction. |
