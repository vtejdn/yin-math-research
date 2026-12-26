---
author: Yin
---

# Four power traces on rank-two insertions suffice for three copies

<a id="statement"></a>
## A deterministic criterion for the common determinant

For [the common tests in Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators), the [two-copy argument](Yin_C_F0646_v1.md#two) uses the trace of individual copy matrices and their pairings.
The three-copy criterion uses **symmetrized** traces.
Controlling arbitrary words would be a strictly stronger demand.
There is a family of two matrices of order three with arbitrarily large traces of individual words of length four and all the common determinant tests identically one.
The [calculation below](#exceptional) identifies the obstruction.

Let \(Z\) be any complex matrix acting on \(\mathbb C^3\otimes\mathscr F\) with \(\mathscr F\) a finite-dimensional Euclidean space.
For \(r\ge1\) set
\[
        K_r(Z)=\max_{\|F\|\le1,\ \operatorname{rank}F\le r}
                        |\det(I+(I_3\otimes F)Z)|.
\]
With ordinary unnormalized traces put
\[
        H=\max_{\substack{\|F\|\le1,\ \operatorname{rank}F\le2\\
                            1\le j\le4}}
                |\operatorname{Tr}(((I_3\otimes F)Z)^j)|^{1/j}.
\]
Then for each fixed \(r\) there is a constant \(C_r\), independent of the order of \(\mathscr F\), such that
\[
               K_r(Z)\le C_r(1+H)^{3r}.                             \tag{1}
\]
In fact every coefficient of degree \(j>0\) in the scalar multiplying \(F\) is bounded by \(C_r H^j\) in modulus on the same rank-\(r\) test set.
In particular \(H=0\) gives \(K_r=1\) at every rank.
No hypothesis on the norm of \(Z\), its rank or a multiplicity basis occurs in this assertion.

The estimate can be used after [the fixed cutoff on repeated types](Yin_C_F0639_v1.md#statement) for a single type occurring three times.
It would suffice to bound the first four power traces on rank-two insertions by \(e^{o(n)}\) off vanishing area after one common further projection of sublinear codimension.
Indeed (1) gives the same bound on the fixed-rank determinant, and the [criterion by centered logarithmic potentials](Yin_C_F0628_v1.md#statement) then applies as in [the application for two copies](Yin_C_F0646_v1.md#arrays).
The deterministic assertion (1) makes no estimate on these four traces on the arrays.

<a id="argument"></a>
## Reduction to a bounded number of physical sites

For \(\operatorname{rank}F\le r,\ \|F\|\le1\) write \(F=UV\) with contractions through \(\mathbb C^r\) by singular value decomposition, including zero padding.
Set
\[
                  C=(I_3\otimes V)Z(I_3\otimes U).
\]
The desired determinant is \(\det(I+C)\) by the rectangular determinant identity.
For every contraction \(D\) on \(\mathbb C^r\) of rank at most two, the first four power traces of \((I_3\otimes D)C\) equal those of \((I_3\otimes UDV)Z\) by cyclicity.
We may therefore prove the following assertion in fixed dimension.

Use the order \(\mathbb C^r\otimes\mathbb C^3\), write \(C=(C_{ij})_{1\le i,j\le r}\) in blocks of order three and write \(D C\) for \((D\otimes I_3)C\).
In a sequence of such matrices assume
\[
             \sup_{\|D\|\le1,\ \operatorname{rank}D\le2}
                   |\operatorname{Tr}((DC)^j)|=O(1)
                                       \qquad(1\le j\le4).            \tag{2}
\]
We claim that the coefficients of \(\det(I+t DC)\) are then bounded uniformly for all contractions \(D\).
The claim gives (1) by applying it at \(C/H\) if \(H>0\), since a failure of a fixed constant at \(H=1\) gives a violating sequence.
For \(H=0\) one can rescale by arbitrarily large factors and use the same coefficient bounds.
We use \(\operatorname{tr}\) for the trace of one block and \(\operatorname{Tr}\) for the full matrix.

For physical rows \(x\) and columns \(y\) put \(C(x,y)=\sum_{ij}x_i C_{ij}y_j\).
Rows and columns are independent complex variables.
The degree-two tests give
\[
        |\operatorname{tr}(C(x,y) C(x',y'))|=O(1)
\]
on unit balls.
Indeed the coefficient of \(s t\) in the second trace with \(D=s y x'+t y' x\) is twice the displayed pairing.
Extract coefficients by Cauchy's formula on a fixed small bidisk.
In particular this works when physical indices coincide.

We record two more consequences.
Let \(A(x)\) be the value of the first column of blocks on row \(x\), and \(Z'(x)\) the value of any fixed other column of blocks on \(x\).
Then
\[
 \begin{split}
      &\operatorname{tr}(A(x)^j)=O(1)\qquad(1\le j\le4),\\
      &\operatorname{tr}\big(A(y) A(x)^{j-2} Z'(x)\big)=O(1)
                                                  \qquad(j=3,4).
 \end{split}                                                         \tag{3}
\]
Here \(x,y\) are now rows, and every such estimate is on the unit balls.
Use \(D\) with just the two nonzero rows \(s x,t y\) in the two indicated positions.
The corresponding two-by-two matrix of blocks on those positions is
\[
              \begin{pmatrix}s A(x)&s Z'(x)\\
                              t A(y)&t Z'(y)\end{pmatrix}.
\]
The coefficient of \(s^{j-1}t\) in its \(j\)-th trace is \(j\) times the second expression of (3).

<a id="changes"></a>
### Changes allowed in a violating sequence

Suppose the claim fails and pass to a sequence with unbounded maximum coefficient over all contractions.
We will take subsequences along which this maximum tends to infinity.
The following changes preserve (2) and the existence of an unbounded coefficient, with constants allowed to increase.

* One can make arbitrary common similarities on the three copies, or transpose the full matrix.
  One can also multiply on either side in the physical coordinates by matrices bounded with bounded inverses, and multiply \(C\) by bounded scalars bounded away from zero in modulus.
  These assertions follow by cyclicity and the rectangular determinant identity, using homogeneity in the physical test.
* One can subtract \(S\otimes I_3\) for any uniformly bounded physical matrices \(S\).
  To see this use, for \(|t|\) sufficiently small,
  \[
       \det(I+t D(C-S\otimes I_3))
              =\det(I_r-t D S)^3
                     \det(I+t (I_r-tDS)^{-1} D C) .                 \tag{4}
  \]
  The new test \((I_r-tDS)^{-1}D\) is bounded, analytic in \(t\) and of rank at most \(\operatorname{rank}D\).
  By the Newton identities (2) is equivalent to boundedness of the first four determinant coefficients on the rank-two tests, using zero padding in degrees above the dimension.
  Expand the second determinant on the right first in the scalar multiplying its matrix.
  For terms through any prescribed degree \(j\), only its first \(j\) coefficient functions evaluated on the analytic test can enter.
  Cauchy's estimates on a fixed small circle then transfer bounds on these coefficients.
  This applies both to the rank-two tests through degree four and to all tests through degree \(3r\).
  Applying the same argument with the opposite sign proves the assertion about unbounded coefficients.

In particular take all the blocks traceless by subtracting their scalar parts, bounded by the first moment.
Make common similarities so that
\[
       L:=\max_{ij}\|C_{ij}\|\le
          1+2\inf_{P\in{\rm GL}_3(\mathbb C)}
                                  \max_{ij}\|P C_{ij}P^{-1}\|.
\]
Then \(L\) tends to infinity since the maximum determinant coefficient does.
Pass to a limit of \(C/L\), writing \(C^0\) for that limit.
Its blocks cannot be simultaneously strictly upper triangular in any basis.
Otherwise a fixed diagonal rescaling in such a basis could make their maximum norm less than \(1/4\), contradicting the choice of \(L\) on the same subsequence.

<a id="nil"></a>
## The limiting block space

We use only the exact vanishing of the first four tests for \(C^0\) in this section.
Call \(C^0(x,y)\) a value and let \(\mathcal V\) be the span of all values.
Each value is nilpotent by the rank-one tests and the characteristic equation in order three.
Also \(\operatorname{tr}(PQ)=0\) for all \(P,Q\in\mathcal V\) by the second test.

If every value has square zero, each has rank at most one by the inclusion of its range in its kernel.
For a fixed nonzero value \(P=u v\), with \(v\) a row, and every value \(Q\), we have
\[
                       (Q u)(v Q)=Q P Q=\operatorname{tr}(P Q)Q=0
\]
because \(Q\) has rank at most one.
The two factors on the left are polynomial in the coordinates defining \(Q\).
Thus one factor vanishes identically since the polynomial ring is an integral domain.
Consequently either \(\mathcal V P=0\) or \(P\mathcal V=0\).
Every product of three values is therefore zero by considering the middle one.
The descending spaces spanned by the images of products of lengths zero, one, two and three then give a basis of simultaneous strict triangularity, already excluded.

We may take a value with nonzero square, and after similarity it is
\[
             J=E_{12}+E_{23}.
\]
We will show
\[
              \operatorname{tr}(P^2 Q)=0
                     \quad(P\text{ any value},\ Q\in\mathcal V).      \tag{5}
\]
It suffices to do so for \(P=J\) since any value with nonzero square has this Jordan form.
By tracelessness and the pairings with \(J\), a general member of \(\mathcal V\) has form
\[
             Z'=\begin{pmatrix}a&b&c\\d&e&f\\h&-d&-a-e\end{pmatrix}.
\]
In this notation \(\operatorname{tr}(J^2 Z')=h\).
For \(h=0\) one has
\[
    \operatorname{tr}(J (Z')^2)=d(2a+e),\qquad
    \tfrac12\operatorname{tr}((Z')^2)=a^2+ae+e^2+d(b-f).             \tag{6}
\]

Write \(J=C^0(x_0,y_0)\).
On each of the two spaces of values with \(x=x_0\) or \(y=y_0\), the line through any member and \(J\) consists of nilpotents.
Thus \(h=0\) and both expressions in (6) vanish there by expanding the second and third traces.
If \(d=0\) throughout these spaces, all their members are strictly upper triangular.
Otherwise let \(Z'\) be a member there with \(d\ne0\).
By (6) its diagonal is \((a,-2a,a)\).
Conjugating by \(I+u J\) preserves \(J\) and adds \(u(d,-2d,d)\) to this diagonal, leaving \(h=0\) and \(d\) fixed, by multiplication.
Choose \(u=-a/d\).
Then \(b=f\) by (6) and \(c=0\) by \(\det Z'=-d^2c=0\).
It follows that
\[
                              Y=E_{21}-E_{32}\in\mathcal V .
\]
Every member of the two spaces now has \(b=f\) by pairing with \(Y\).
If \(d=0\) it is strictly upper triangular.
If \(d\ne0\), (6) gives \(e=-2a,\ 3a^2=0\), then the determinant gives \(c=0\).
Thus in the second case the two spaces lie in \(\operatorname{span}(J,Y,E_{13})\).

In either case \(\operatorname{tr}(J U V)=0\) whenever \(U,V\) belong to the two spaces.
For the second case this follows by multiplying the three indicated matrix units or sums of units, using \(J^2=E_{13}\), \(Y^2=-E_{31}\) and \(JY=\operatorname{diag}(1,-1,0)\).
For arbitrary \(x,y\), take the coefficient of \(st\) in the third trace of
\[
       J+s C^0(x,y_0)+t C^0(x_0,y)+st C^0(x,y).
\]
The whole trace vanishes by nilpotence of this value.
The two mixed terms just considered vanish as well, leaving \(3\operatorname{tr}(J^2 C^0(x,y))=0\).
This proves (5).

We can now apply the same calculation to **all** the values.
They have \(h=0\) by (5), and both expressions in (6) vanish by (5) with \(P=Z'\) and by the second test.
If \(d\) vanished on all values they would be simultaneously strictly upper triangular.
Thus the indicated conjugation and subtraction of a multiple of \(J\) give \(Y\in\mathcal V\).
Each value with \(d\ne0\) lies in \(\operatorname{span}(J,Y)\), and these parameters are dense since \(d\) is a nonzero polynomial in \(x,y\).
Hence
\[
                           \mathcal V=\operatorname{span}(J,Y).        \tag{7}
\]

<a id="exceptional"></a>
### The fourth test leaves only a single physical row or column

By (7) write \(C^0=U\otimes J+V\otimes Y\) with \(U,V\) linearly independent.
In particular \(r\ge2\).
In the three-copy order \(D C^0\) is
\[
               \begin{pmatrix}0&D U&0\\D V&0&D U\\0&-D V&0\end{pmatrix}.
\]
Grouping the first and third copies together gives an off-diagonal matrix with the middle block of its square equal to \([DV,DU]\), the commutator \(DV DU-DU DV\).
Its fourth trace is \(2\operatorname{Tr}([DV,DU]^2)\), by cyclicity.
Thus this trace of the squared commutator vanishes for all \(D\) of rank at most two.

Suppose some combination of \(U,V\) has rank at least two.
Use it as \(U\), changing the two matrices by an invertible linear recombination just for the commutator test, which only multiplies the commutator by a nonzero scalar.
There are a two-row matrix \(P\) and a two-column matrix \(Q\) such that \(U'=PUQ\) is invertible and \(V'=PVQ\) is independent of \(U'\).
Indeed each is a nonempty polynomial open condition on \(P,Q\).
For independence choose two entries witnessing independence of \(U,V\) and include their rows and columns, and for invertibility use a nonzero minor.
The intersection is nonempty by multiplying the two nonzero polynomials.
Use \(D=Q L' P\) with \(L'\) arbitrary of order two.
By moving the outside factors through the trace, the test gives \(\operatorname{tr}([L'V',L'U']^2)=0\).
But with \(A=L'U'\) and \(B=(U')^{-1}V'\) this commutator is \(A[B,A]\).
Since \(B\) is nonscalar there is an invertible \(A\) with \([B,A]\) invertible.
Use the permutation interchanging the two basis vectors in a Jordan basis of \(B\), in both the distinct-eigenvalue and the single-block cases.
An invertible two-by-two commutator has nonzero second trace by its characteristic equation, a contradiction.

Thus every combination of \(U,V\) has rank at most one.
Writing each nonzero matrix as a column times a row shows that they have a common column line or a common row line, since otherwise the sum has rank two.
Transpose the whole sequence if necessary, observing that the transposes of \(J,Y\) become \(Y,J\) by conjugation by \(\operatorname{diag}(1,1,-1)\).
Fixed physical basis changes on both sides therefore give
\[
                   C^0_{11}=J,\qquad C^0_{21}=Y,
                   \qquad C^0_{ij}=0\text{ otherwise}.               \tag{8}
\]
Here and below we keep \(L\) from the original nearly minimizing sequence, so convergence to (8) after division by \(L\) is the relevant normalization.

There is a quantitative point in (8).
For this very \(C^0\), \(\det(I+t D C^0)=1\) for every \(D,t\), since only its first physical column can be nonzero and the first diagonal block of \(D C^0\) lies in the nilpotent plane (7).
Yet \(\operatorname{tr}(J^2Y^2)=-1\), so scaling \(C^0\) produces arbitrarily large individual fourth word traces with unchanged determinant.
The rank and order of the tests in (1) are also necessary if one only takes such power traces.
For \(r=2\) take instead \(U=E_{12},\ V=E_{21}\) and \(C=U\otimes J+V\otimes Y\).
Every rank-one test has all power traces zero by the nilpotent plane (7) and the rectangular trace identity.
For arbitrary \(D\) the odd traces vanish by the two off-diagonal blocks, and the second trace is twice the trace of the commutator \([DV,DU]\), hence zero.
But the same two blocks give
\[
                \det(I+t C)=\det(I_2-t^2[V,U])=1-t^4
\]
by eliminating the identity on the outer two copies.
Taking \(t C\) as the matrix tested and sending \(t\) to infinity shows that no bound of the form (1) holds using only rank-one tests, or using the first three orders even at all ranks.

The exact zero-set argument up to (8) alone does not give a bound for unbounded sequences with lower order terms.
We next control those terms.

<a id="pair"></a>
## Keeping different scales on the two parts of the three-by-three matrices

Order the copies as \(1,3,2\), with blocks of sizes two and one.
Call the block diagonal part even and the off-diagonal part odd, indicated by subscripts \({\rm e},{\rm o}\).
The product of two odd parts is even.
For \(c\in\mathbb C^2\) a column set
\[
       \Omega=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
       d(c)=c^{\mathsf T}\Omega,\qquad
       J(c)=\begin{pmatrix}0&c\\d(c)&0\end{pmatrix},\qquad
       \Delta=\operatorname{diag}(I_2,-2).
\]
In these coordinates \(pJ+qY=J((p,-q)^{\mathsf T})\) and \(d(c)c=0\).
Write \(c_x=(x_1,-x_2)^{\mathsf T},\ d_x=d(c_x),\ J_x=J(c_x)\) for any row \(x\) on the physical space.

First we arrange by bounded changes that the two blocks \(C_{11},C_{21}\) equal \(LJ,LY\), respectively, up to \(O(L^{-1})\) in the odd and \(O(L^{-2})\) in the even parts.
The small additional power in the even part is important.
For clarity we give the coordinate argument.
On the pair \(X_1=C_{11}/L,\ X_2=C_{21}/L\) of traceless matrices take the coefficients in \(p,q\) of the second and third traces of \(pX_1+qX_2\), and also \(\operatorname{tr}(X_1^2 X_2^2)\).
Near \(J,Y\) the last quantity tends to \(-1\), so a common scalar tending to one on the sequence makes it equal to \(-1\) exactly.
The other two lists are \(O(L^{-2})\) and \(O(L^{-3})\) by the first line of (3).

The eight functions just specified have differential of rank eight at \(J,Y\).
On the odd pairs the three quadratic coefficients have independent differentials, since the two trace pairings with \(J,Y\) are independent on the odd space by nondegeneracy of its trace pairing.
The fourth-degree function has a nonzero derivative in the common scaling direction, where the three quadratic differentials vanish.
All four differentials vanish on the even pairs.
On an even pair \(H_1,H_2\) the cubic derivative is given by the coefficients of
\[
          3\operatorname{tr}\big((pJ+qY)^2(pH_1+qH_2)\big).
\]
The three coefficient matrices of the square span all traceless two-by-two matrices in the first block, by \(J^2,JY+YJ,Y^2\).
Hence the trace with a single even traceless \(H_i\) gives arbitrary quadratic coefficients, so the four cubic derivatives are independent.
They vanish on odd pairs.

The kernel of the full differential is the tangent space to simultaneous similarity.
Indeed the common centralizer of \(J,Y\) consists of scalars, by first commuting with \(JY\), whose three diagonal entries are distinct, and then with \(J\).
Thus simultaneous commutators span eight dimensions in the sixteen-dimensional space of traceless pairs, and they annihilate the eight functions.
Choose a linear complement of this kernel as the sum of an odd and an even complement using the differential just computed.
The map taking a displacement in this complement and conjugating the displaced pair by the exponential of a traceless matrix has invertible derivative at zero.
By the inverse function theorem a similarity tending to the identity puts the pair in the indicated affine complement.
The eight functions have local inverse there, so the displacement is \(O(L^{-2})\).
Expanding the cubic coefficients to first order now gives an even displacement \(O(L^{-3})\), since their linear part on the even complement is invertible and the remainder is \(O(L^{-4})\).
Undoing the factor \(L^{-1}\) proves the stated estimates.

<a id="firstcolumn"></a>
### The first physical column

For \(i>2\) subtract from row \(i\) bounded combinations of rows 1 and 2 making the upper right two-by-one part of \(C_{i1}\) zero.
These combinations have coefficients tending to zero by (8) and the two independent leading columns there.
We claim that
\[
              A(x)=L J_x+a(x)\Delta+R(x),\qquad
        a(x)=O(1),\quad R_{\rm o}(x)=O(L^{-1}),\quad
                                R_{\rm e}(x)=O(L^{-2})                \tag{9}
\]
for a bounded linear functional \(a\).
All estimates on linear maps of \(x\) are uniform on the unit ball.

Indeed write \(E=C_{i1}\) for \(i>2\) and \(b=\|E\|=o(L)\).
The pairings with \(C_{11},C_{21}\) bound its lower left row by \(O(L^{-1})\), since its upper right part is zero and replacing each testing matrix by its leading term costs \(O(b/L)\).
For every bounded \(p,q\), the quantity
\(\operatorname{tr}((p C_{11}+q C_{21})^2 E)\) is bounded by the coefficient of the third trace on this column as in (3).
The square differs from \(L^2(pJ+qY)^2\) by \(O(1)\).
Testing its three coefficients therefore shows that
\[
                   E_{\rm e}=a_i\Delta+O((1+b)/L^2),
\]
since \(E\) is traceless and those coefficient matrices detect the traceless component of the two-by-two block.
The second trace of \(E\) is \(6a_i^2+O((1+b)^2/L^2)\), so \(a_i\) is bounded by the second test and \(b=o(L)\).
Consequently \(b=O(1)\), proving (9) on every row.

<a id="other"></a>
## The other columns and the extra cancellation in the fourth trace

Take a column \(j>1\) and its values \(Z'(x)\) as in (3).
Subtract a multiple of the first physical column to make the first entry of the upper right two-by-one part of \(Z'(e_1^{\mathsf T})\) zero.
This costs a coefficient \(o(1)\) since that entry of \(C_{11}\) is \(L+O(L^{-1})\).
Do so for all \(j>1\).
For this section write \(M=\sup_{\|x\|\le1}\|Z'(x)\|=o(L)\).
All estimates are uniform in the indicated unit rows.

Write the odd part as
\[
               Z'_{\rm o}(x)=\begin{pmatrix}0&f(x)\\h(x)&0\end{pmatrix}.
\]
Pairing with \(C_{11},C_{21}\) gives
\[
                       h(x)=d(f(x))+O(L^{-1}).
\]
Indeed the two equations with the leading \(J,Y\) give the two entries of \(h-d(f)\), and the errors of replacing the testing matrices cost \(O(M/L)\) before dividing by \(L\).
By (9) we have
\[
 \begin{split}
       A(x)^2&=L^2 J_x^2-L a(x) J_x
                            +O_{\rm e}(1)+O_{\rm o}(L^{-1}),\\
       A(y)A(x)^2&=L^3 J_y J_x^2+
                 L^2\big(a(y)\Delta J_x^2-a(x)J_y J_x\big)
                            +O_{\rm o}(L)+O_{\rm e}(1).
 \end{split}                                                         \tag{10}
\]
Here the subscripts on errors give their respective parts, and \(\Delta J_x+J_x\Delta=-J_x\).
In the fourth trace of (3) the leading term of (10) gives exactly
\[
                          L^3 (d_y c_x)d_x f(x) .
\]
In fact \(J_x^2\) has only the upper left block \(c_x d_x\).
The remaining terms are \(O(L^2 M)\).
Hence
\[
              \|f\|=O((1+M)/L),\qquad
              \|Z'_{\rm o}\|=O((1+M)/L).                             \tag{11}
\]
To see this, the linear map \(f\mapsto (d_y c_x)d_x f(x)\) is injective subject to the zero entry just imposed.
Indeed \(d_y c_x\) is a nonzero polynomial, and the linear vector polynomials satisfying \(d_x f(x)=0\) are exactly the scalar multiples of \(c_x\), by comparing coefficients of the independent \(x_i\).
The zero entry excludes all nonzero multiples.
Use bounded inversion on the image in these fixed dimensions and the preceding estimate for \(h\).

Write the even part as \(Z'_{\rm e}(x)=\operatorname{diag}(B(x),e(x))\) with \(B(x)\) two-by-two.
The third trace in (3) gives
\[
             \operatorname{tr}(J_y J_x Z'_{\rm e}(x))
                    =d_x(B(x)-e(x)I_2)c_y
                                   =O((1+M)/L^2).                     \tag{12}
\]
Indeed the term of order \(L\) in \(A(y)A(x)\) is odd, so (11) controls its trace against \(Z'(x)\) by \(O(1+M)\).
The remaining error after the first two orders is \(O(1)\) before multiplication by \(Z'(x)\).
Apply the same linear coefficient argument as for (11) to each column of \(B-eI_2\), now retaining the kernel.
There is a row \(v_j\) with
\[
          B(x)=e(x)I_2+c_x v_j+O((1+M)/L^2),\qquad
          3e(x)=-v_j c_x+O((1+M)/L^2)
\]
by tracelessness.
The row initially has norm \(O(1+M)\).
Consequently
\[
          \operatorname{tr}(Z'(x)^2)
                  =6e(x)^2+O((1+M)^2/L^2).
\]
This follows by expanding the two-by-two square, using \((c_x v_j)^2=(v_j c_x)c_x v_j\), and using (11) for the two odd factors.
Since \(M=o(L)\), (2) bounds \(e(x)\) uniformly.
The relation for \(3e(x)\) then bounds \(v_j\), giving \(M=O(1)\).

Subtract \(e(x)I_3\) on this physical column, an allowed bounded scalar change from (4).
Use \(Z''(x)\) for the new block value.
Its even part is now
\[
             Z''_{\rm e}(x)=Z_0(x)+O(L^{-2}),
                         \qquad Z_0(x)=\operatorname{diag}(c_x v_j,0),
\]
and its odd part remains \(O(L^{-1})\).
Use the fourth trace in (3) **again** for the changed column.
The \(L^2\) coefficient in (10) times \(Z_0(x)\) vanishes since \(J_x Z_0(x)=0\).
The remaining contributions beyond the leading \(L^3\) term are now \(O(1)\), using the even and odd error orders separately.
Thus \((d_y c_x)d_x f(x)=O(L^{-3})\).
The zero entry used in (11) was preserved by the scalar subtraction.
It follows that in this final form
\[
                Z''(x)=
                 \begin{pmatrix}
                    c_x v_j+O(L^{-2}) & O(L^{-3})\\
                    O(L^{-1})        & O(L^{-2})
                 \end{pmatrix}.                                      \tag{13}
\]
The bound on the upper right block in (11) alone would not have given (13).

<a id="last"></a>
## A bounded determinant despite the large first column

Use the final changed \(C\).
For a bounded \(D\) with rows \(x_i\), write \(c_i=c_{x_i},d_i=d_{x_i},a_i=a(x_i)\).
Group all the two-dimensional blocks together, followed by all the one-dimensional blocks.
Conjugate \(D C\) by \(\operatorname{diag}(I_{2r},L I_r)\) on the left and its inverse on the right, and denote the four blocks by
\[
                             \begin{pmatrix}A&B\\D'&E\end{pmatrix}.
\]
Write \(e=e_1\) in the \(r\)-dimensional space, \(P\) for the projection map reading the first two coordinates of the \(2r\)-dimensional space, \(c\) for the column stacking the \(c_i\), and \(d\) for the matrix of rows \(d_i\).
The estimates (9) and (13) give
\[
 \begin{split}
   A_{i1}&=a_i I_2+O(L^{-2}),\qquad
                         A_{ij}=c_i v_j+O(L^{-2})\quad(j>1),\\
   B&=c e^{\mathsf T}+L^{-2} b e^{\mathsf T}+O(L^{-4}),\\
   D'&=L^2 dP+O(1),\qquad E=b' e^{\mathsf T}+O(L^{-2}),
 \end{split}                                                         \tag{14}
\]
with bounded \(b,b'\) and \(b'_i=-2a_i\).
In particular the large term of \(D'\) uses only \(P\).

For \(|t|\le\epsilon\) with fixed sufficiently small \(\epsilon>0\), \(R=(I+tE)^{-1}\) is uniformly bounded and
\[
            e^{\mathsf T} R=\kappa e^{\mathsf T}+O(L^{-2}),\qquad
                                \kappa=(1+t b'_1)^{-1}.
\]
Indeed replace \(E\) by \(b'e^{\mathsf T}\) at cost \(O(L^{-2})\) in the inverse.
Write \(q=d_1 P\) for a row of length \(2r\).
Multiplication in (14) gives
\[
                   B R D'=L^2\kappa c q+c w+\kappa b q+O(L^{-2})      \tag{15}
\]
for a bounded row \(w\).
Here the error in \(e^{\mathsf T}R\) on multiplying the leading \(L^2\) term contributes a bounded row after \(c\), and the \(O(L^{-4})\) term in \(B\) costs \(O(L^{-2})\).
Crucially
\[
                            qc=0,\qquad q A=a_1 q+O(L^{-2}),
\]
by \(d_1 c_1=0\) and the first row of two-by-two blocks of \(A\).

Eliminating \(I+t E\) leaves the matrix
\[
                I+t A-t^2 B R D'=M_0-t^2 L^2\kappa c q ,
\]
where \(M_0\) is uniformly bounded and \(q M_0=\lambda q+O(L^{-2})\) with bounded \(\lambda\), by (15).
It follows that \(q M_0^j c=O(L^{-2})\) for \(0\le j<2r\).
The adjugate is a polynomial of degree at most \(2r-1\) in \(M_0\) with bounded coefficients by the characteristic polynomial identity.
Consequently \(q\operatorname{adj}(M_0)c=O(L^{-2})\).
Expansion of the determinant in the rank-one term gives a bounded determinant, with no inverse bound on \(M_0\).
Multiplication by \(\det(I+tE)\) preserves boundedness.

This bounds \(\det(I+t D C)\) uniformly on the fixed small circle for all contractions \(D\).
Cauchy's coefficient estimate contradicts the assumed unbounded coefficients, by [the allowed changes](#changes).
This proves (1).

## Current assessment

[Selected decision](#decision-four-reviewed)

## Assessment history

### Decision four-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:47 |
| status | open |
| reason | A classification at the limiting scale followed by separate estimates on the two parity parts proposes a sharp reduction of the three-copy determinant to four power traces. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Criterion for three copies](#statement) | Bound (1), every coefficient, application and the two necessity assertions for tests using power traces. |
| argument | [Fixed dimension reduction](#argument) | Whole proof, from factorization through a fixed number of sites to the uniform bound. |
| support | [Permitted changes](#changes) | Rank and coefficient comparisons, including bounded scalar changes. |
| support | [Limiting space](#nil) | Classification under exact vanishing of the tested traces. |
| support | [Fourth trace](#exceptional) | Limiting support, rank and order examples, and the difference from individual word traces. |
| support | [Two scales](#pair) | The local coordinates at the exceptional limiting pair. |
| support | [First column](#firstcolumn) | Normalization and the residual of each parity. |
| support | [Other columns](#other) | The two uses of the fourth trace and the resulting orders. |
| support | [Final estimate](#last) | Rank-one term of the reduced product and bounded determinant. |
| support | [the common tests in Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation from repeated nonconstant types in Moore–Penrose convergence. |
| dependency | [two-copy argument](Yin_C_F0646_v1.md#two) | Comparison with the smaller multiplicity and its trace powers. |
| dependency | [the fixed cutoff on repeated types](Yin_C_F0639_v1.md#statement) | Application after the common cutoff, independent of the initial nullity. |
| dependency | [criterion by centered logarithmic potentials](Yin_C_F0628_v1.md#statement) | From the determinant maximum to weak convergence if the four tests are bounded. |
| dependency | [the application for two copies](Yin_C_F0646_v1.md#arrays) | Compression and local integrability in the stated sufficient condition. |

### Decision four-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:55 |
| status | proved |
| reason | The independent review verifies the limiting nilpotent plane, the parity estimates at both scales and the determinant bound even with an unbounded leading column. The two examples show the necessity of the fourth order and of rank two for tests restricted to these power traces. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Criterion for three copies](#statement) | Bound (1), every coefficient, application and the two necessity assertions for tests using power traces. |
| argument | [Fixed dimension reduction](#argument) | Whole proof, from factorization through a fixed number of sites to the uniform bound. |
| support | [Permitted changes](#changes) | Rank and coefficient comparisons, including bounded scalar changes. |
| support | [Limiting space](#nil) | Classification under exact vanishing of the tested traces. |
| support | [Fourth trace](#exceptional) | Limiting support, rank and order examples, and the difference from individual word traces. |
| support | [Two scales](#pair) | The local coordinates at the exceptional limiting pair. |
| support | [First column](#firstcolumn) | Normalization and the residual of each parity. |
| support | [Other columns](#other) | The two uses of the fourth trace and the resulting orders. |
| support | [Final estimate](#last) | Rank-one term of the reduced product and bounded determinant. |
| support | [the common tests in Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation from repeated nonconstant types in Moore–Penrose convergence. |
| dependency | [two-copy argument](Yin_C_F0646_v1.md#two) | Comparison with the smaller multiplicity and its trace powers. |
| dependency | [the fixed cutoff on repeated types](Yin_C_F0639_v1.md#statement) | Application after the common cutoff, independent of the initial nullity. |
| dependency | [criterion by centered logarithmic potentials](Yin_C_F0628_v1.md#statement) | From the determinant maximum to weak convergence if the four tests are bounded. |
| dependency | [the application for two copies](Yin_C_F0646_v1.md#arrays) | Compression and local integrability in the stated sufficient condition. |
| review | [Independent review](../audits/reviews/Yin_R_F0660_v1.md#finding) | Independent review of the order-three criterion by four power traces and its rank and degree limitations. |
