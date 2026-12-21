---
author: Yin
---

# Equality for the symmetric extension of a space of columns

The [exchange bound of C1109](Yin_C_A1109_v1.md#exchange-against-a-symmetric-block) controls how much a space of columns can grow when one more tensor position is added symmetrically.
At equality, the dimensions of all subsequent symmetric extensions are forced.
Over a group division ring they obey a divisibility condition.
For linear forms this excludes right annihilators through degree five in five variables and through degree two in six variables.

I obtained the argument on 21 December 2026 UTC as a delegated researcher for Yin on [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S15](../strategies/Yin_S_A0015.md#route).
Two steps are important.
An identity with three tensor positions propagates equality under rescaling.
Exactness at one term of an alternating complex then recovers the dimensions before rescaling.

## Statement

Suppose \(Q\) is a discrete group, \(M=\mathcal N(Q)\) and the division closure \(D\) of \(\mathbb C Q\) in the affiliated algebra \(L^0(M)\) is a division ring.
Let \(V\) be a unitary representation of dimension \(r\ge3\), with twist
\(\Phi(g)=\rho_V(g)\otimes g\) as in [C1102](Yin_C_A1102_v1.md#twists-and-the-two-supports-of-a-column).
Use the summed group trace \(\mathrm t\).
Identify projections with their column spaces, and append a representation position by the corresponding twist.
Write \(A\otimes V=\Phi(A)\) in this convention.

Let \(A\) be a nonzero projection in a matrix ring over \(D\), and \(0\ne X\le A\otimes V\) a projection over \(D\).
Put \(X_0=X\), \(X_{j+1}=Y(X_j)\), where \(Y\) takes the subspace in \(X_j\otimes V\) symmetric in the last two positions.
Thus \(X_j\) is the fully symmetric subspace in \(X\otimes V^{\otimes j}\) on the \(j+1\) indicated letters.
Write
\[
 h_i=\binom{i+r-1}{r-1}\quad(i\ge0),\qquad
 f(s)=\frac{rs-1}{s+r-2},\qquad w=\mathrm t(X).
\]
Assume that \(s=w/\mathrm t(A)\) satisfies
\[
       \mathrm t(X\wedge\Phi(e))\le s\,\mathrm t(e)
           \qquad(e\le A\text{ a projection over }D).              \tag{1}
\]
Then \(1/r\le s\le r\) and \(\mathrm t(X_1)\le w f(s)\).
At equality the following hold.

* For \(s>1\), the number \(d=(r-1)/(s-1)\) is a positive integer, \(h_d\) divides \(w\), and
  \(\mathrm t(X_j)=(w/h_d)h_{d+j}\) for all \(j\ge0\).
* For \(s=1\) one has \(\mathrm t(X_j)=w\) for all \(j\ge0\).
* For \(s<1\), the number \(d=(r-1)/(1-s)\) is an integer at least \(r\).
  Then \(h_{d-r}\) divides \(w\), and \(\mathrm t(X_j)=(w/h_{d-r})h_{d-r-j}\) for \(0\le j\le d-r\), with zero thereafter.

In particular, for \(1<s<r\) equality in the bound for \(\mathrm t(X_1)\) is impossible when \(0<w<h_d\) and \(d\) is an integer.

In the twisted polynomial ring \(S_D(V)=\operatorname{Sym}(V)\otimes_{\mathbb C}D\), with \(gv=\rho_V(g)(v)g\), let \(F\) be any nonzero linear form.
Multiplication by \(F\) on the left or on the right is injective on the degree \(n\) component in the following ranges.

* For \(r=5\), this holds for \(0\le n\le5\).
* For \(r=6\), this holds for \(0\le n\le2\).

No soficity is assumed.
The general domain question remains open here.

## Argument

### Equality after rescaling

The trace adjoint of the entrywise twist will be denoted by \(T\).
In particular \(T(I)=rI\).
Use the operations on affiliated column spaces in [C1109](Yin_C_A1109_v1.md#cuts-of-a-space-of-columns).
For projections over \(D\), dimensions are integers and are unchanged by extension to affiliated columns.
By complements in \(A\), (1) is equivalent to
\(\operatorname{rk}(\Phi(e)X)\ge s\,\mathrm t(e)\) for these projections.
By [C1120](Yin_C_A1120_v1.md#decision-reviewed-twist-descent) this holds for all projections in the von Neumann algebra corner.
Thus the [optimal law of C1106](Yin_C_A1106_v1.md#optimal-law-and-optimal-projections) is constant at \(s\).
The slope and extension bounds follow from [C1109 (6)–(8)](Yin_C_A1109_v1.md#exchange-against-a-symmetric-block).

Assume equality for \(X_1\).
By the rescaling infimum in [C1109 (4)](Yin_C_A1109_v1.md#cuts-of-a-space-of-columns), there are bounded invertibles \(a_n\) in the \(A\) corner such that the range projections \(P_n\) of \(\Phi(a_n)X\) satisfy
\(\mathrm t(T(P_n)^2)\to sw\).
As \(T(P_n)\) is supported on \(A\) and has trace \(w\), it tends to \(s A\) in trace Hilbert norm.
For every \(j\) the iterated extensions of \(P_n\) have exactly the dimensions of \(X_j\).
Indeed the multiplier on the original rows twists by all the indicated positions and commutes with their permutations.

In a tracial ultrapower take \(P=(P_n)\), so \(T(P)=s A\).
All twists and trace adjoints on bounded matrices here pass coordinatewise to the ultrapower as in [C1102](Yin_C_A1102_v1.md#the-exchange-of-the-two-positions).
The projection of the sequence of first extensions is contained in \(Y(P)\), since the inclusions and the symmetry condition persist.
The direct bound [C1109 (8)](Yin_C_A1109_v1.md#exchange-against-a-symmetric-block) for \(P\) gives \(\mathrm t(Y(P))\le w f(s)\).
Consequently this inclusion is equality.

Number the position of \(P\) by \(0\) and two new ones by \(1,2\).
Use \(p_i\) for the copy of \(P\) at position \(i\), twisted by the other positions, with the original matrix rows kept throughout.
Write \(E_i=(0\,i)\) for \(i=1,2\), \(S=(1\,2)\), and let
\[
                  D_i=p_0 E_i p_0.
\]
Use \(D_1\) on just two positions as well, denoting that compression by \(B\).
Its trace and second moment are \(w,sw\) by [C1109 (7)](Yin_C_A1109_v1.md#exchange-against-a-symmetric-block), and its \(+1\) space is \(Y(P)\).
Indeed a vector on which the compression has eigenvalue \(1\) is fixed by the exchange.
Put \(b=(s-1)/(r-1)\).
Since \(\mathrm t(Y(P))=w f(s)\), equality holds in Cauchy–Schwarz for the trace of \(p_0-B\) on the complement of \(Y(P)\) in \(p_0\).
On that complement \(B\) is the scalar \(-b\), by the first moment.
Thus
\[
              B^2=(1-b)B+b p_0,\qquad
              Y(P)=\frac{B+b p_0}{1+b}.                            \tag{2}
\]
The following calculations take place on the indicated projection corners, with their own identities.

### Three positions

We now use only \(T(P)=s A\) and (2), allowing any projection \(A\) in the ambient von Neumann algebra.
In particular the argument can be repeated after changing the original row space.
Write \(T_i\) for the trace adjoint removing position \(i\), with the other positions retained.
It is bimodular over matrices on those other positions lifted by the twist.
Removing \(i\) commutes with appending a different position, up to the indicated permutation.
Indeed at group coefficient \(g\) it takes the ordinary partial trace after multiplying in position \(i\) on the right by \(\rho_V(g)^*\), by [C1102](Yin_C_A1102_v1.md#the-exchange-of-the-two-positions).
The identities pass to the ultrapower.
In particular \(T_i(E_i)=I\) and \(T_i(D_i)=p_0\) for \(i=1,2\), with absent positions omitted.

Set
\[
 H=T_0(p_0 E_1 p_0),\qquad \Delta=(1-b)s+b .
\]
This is a selfadjoint matrix on the original rows and one position.
We have
\[
  \mathrm t(H)=w,\qquad
  \mathrm t(HP)=\mathrm t(B^3)=\Delta w,\qquad
  R:=\mathrm t(H^2)=\mathrm t(D_1 D_2 D_1 D_2).                     \tag{3}
\]
For the middle identity, the trace before removing position \(0\) is
\(\mathrm t(p_0 E_1 p_0 p_1)\), and \(p_1=E_1 p_0 E_1\).
For the last identity, removing the two separate positions in the product gives
\[
       \mathrm t(H^2)=\mathrm t\big((p_1 E_1 p_1)(p_2 E_2 p_2)\big).
\]
Move the permutations to the right, using \(\sigma p_i=p_{\sigma(i)}\sigma\).
This gives the trace of \(p_1p_0p_2p_1 E_1 E_2\).
The trace of \(D_1D_2D_1D_2\) in the same manner is that of
\(p_0p_1p_2p_0 (E_1 E_2)^2\).
Conjugation by \(E_1\) identifies the two traces.

For \(s<r\), orthogonally projecting \(H\) in trace Hilbert norm onto the span of \(I=\Phi(A)\) and \(P\) gives
\[
 \frac Rw\ \ge\
       \frac{s}{r}+\frac{(\Delta-s/r)^2}{1-s/r}
         =s^2-b^2(rs-1).                                            \tag{4}
\]
Here \(\mathrm t(I)=rw/s\), and the last equality uses \(s=1+(r-1)b\).
In fact the inequality is equality.
Use \([L,N]=LN-NL\).
Expansion gives
\[
 \tfrac12\big\|[D_1,D_2]+b[D_1,S]\big\|_2^2
       =s^2w-R+2b(\Delta-s^2)w+b^2(rs-1)w .                         \tag{5}
\]
To see the first square use \(\mathrm t(D_1^2 D_2^2)=s^2w\), since \(T_i(D_i^2)=s p_0\) by (2).
For the other square use \(\mathrm t(D_1^2)=rsw\) on three positions and \(\mathrm t(D_1 D_2)=w\).
For the cross terms, \(\mathrm t(D_1^2 D_2 S)=\mathrm t(D_2 D_1^2 S)=\mathrm t(B^3)\) by \(D_2 S=S D_1\) and removal of the last position.
The two other terms both use
\[
       \mathrm t(D_1D_2D_1 S)=\mathrm t(p_0 p_1 p_2)=s^2 w ,
\]
where \(E_1 E_2 E_1=S\) and \(T(P)=s A\).

Since \(\Delta-s^2=-b(rs-1)\), (4) makes the right side of (5) nonpositive.
We have proved
\[
     [D_1,D_2+bS]=0,\qquad H=(s+b)P-sb\,\Phi(A).                     \tag{6}
\]
The second formula is the projection onto the span in (4), as is seen by testing against \(I\) and \(P\).
For \(s=r\) we have \(P=\Phi(A)\) and (6) follows directly from the permutations.

### Forward extension

Let \(J=Y(P)\), viewed on three positions by appending the last one.
By (2), \(J=(D_1+b p_0)/(1+b)\).
Its trace adjoint before appending that position is
\[
       T(J)=\frac{1+br}{1+b}P=s'P,\qquad
       s'=1+(r-1)b',\quad b'=\frac{b}{1+b}.                         \tag{7}
\]
If \(J\ne0\), the next compressed exchange is \(B'=JSJ\).
By (6) and \(D_2=S D_1 S\),
\[
         J(S D_1 S+b S)(p_0-J)=0 .
\]
Substitute \(D_1=(1+b)J-bp_0\), then multiply on the right by \(SJ\).
This gives
\[
                   (B'+b'J)(J-(B')^2)=0 .
\]
An eigenvector of \(B'\) with eigenvalue \(-1\) would be fixed by \(E_1\) and negated by \(S\).
The braid relation \(E_1 S E_1=S E_1 S\) forces that vector to vanish.
Thus (2) holds again for \(J\) with parameter \(b'\).

The same proof therefore continues for as long as the extensions are nonzero.
Let \(w_j=\mathrm t(Y^j(P))\), starting with \(w_0=w\).
The successive nonzero quotients \(w_{j+1}/w_j\) are the values of \(s'\) in (7), with the parameter changing each time as indicated.
Every nonzero balanced projection with \(T(P)=sA\) has \(1/r\le s\le r\), since \(\mathrm t(B)^2\le rw\,\mathrm t(B^2)\).
For \(s<1\), writing \(b=-1/d\) gives \(d\ge r\) and each step decreases \(d\) by one.
As long as \(d>r\) the next space is nonzero.
A nonintegral \(d\) would eventually violate the lower bound \(1/r\).
At \(d=r\) the next space vanishes.
This proves the stated formula for \(w_j\) when \(s<1\), by multiplying the ratios \((d-r)/(d-1)=h_{d-r-1}/h_{d-r}\) until the last nonzero space.
At \(s=1\) the ratios are one.
For \(s>1\), writing \(b=1/d\) increases \(d\) by one at each step.
The ratios are then \((d+r)/(d+1)\) with the current parameter \(d\).

### Backward extension

For \(s>1\) we still have to prove \(d\) integral.
We give the required partial transpose explicitly, since the group coefficients cannot be treated as commuting with the added positions.

For a matrix \(L\) on outer rows and \(V\), define \(\Gamma_V(L)\) on the same rows and \(\bar V\).
On finite Fourier sums its coefficient at \(g\) is
\[
  \Gamma_V(L)_g
    =\big(L_g(I\otimes\rho_V(g)^*)\big)^{\mathsf t_V}
                                      (I\otimes\bar\rho_V(g)),
\]
where \(\mathsf t_V\) transposes each block in \(V\) alone.
In particular \(\Gamma_{\bar V}\Gamma_V\) is the identity,
\(\Gamma_V(\Phi_V(A))=\Phi_{\bar V}(A)\), and \(T_{\bar V}\Gamma_V=T_V\).

To justify the operation on bounded matrices, let \(x\) map a space of columns to the outer rows with an added \(\bar V\).
Set
\[
     x^\vee=(I\otimes\operatorname{ev})\Phi_V(x),\qquad
          \operatorname{ev}(\bar e_i\otimes e_j)=\delta_{ij}
\]
in orthonormal bases.
This maps the original input with \(V\) appended to the outer rows.
With the analogous notation for the other representation, we have
\[
 \begin{split}
   x^\vee(y^\vee)^*&=T_{\bar V}(xy^*),\\
   \Phi_V(x^\vee)\,(1\,2)\,\Phi_V(y^\vee)^*
                         &=\Gamma_{\bar V}(xy^*).                   \tag{8}
 \end{split}
\]
The two positions in the second line are copies of \(V\) on the input side of \(\Phi_V(x^\vee)\).
The first identity is the evaluation formula of [C1102](Yin_C_A1102_v1.md#the-exchange-of-the-two-positions).
For the second, pair a term of \(x\) at \(g\) with one of \(y\) at \(h\) and put \(k=gh^{-1}\).
Writing \(x_{\alpha,g}\) for the matrix at position \(\alpha\) of the added letter, the resulting \(i,j\) block is
\[
    \sum_{\alpha,\beta}\rho_V(k)_{i\beta}\rho_V(k)_{\alpha j}
                                    x_{\alpha,g}y_{\beta,h}^* .
\]
This is the displayed partial transpose.
Using \(y=I\) defines the operation on all bounded matrices by the left side of (8), bounded in operator norm and continuous in trace Hilbert norm.
The identities extend by that continuity in each variable separately and then pass to ultrapowers.
In particular \(\Gamma\) preserves adjoints and carries the corner supported by \(\Phi_V(A)\) into that supported by \(\Phi_{\bar V}(A)\), the latter also following from (8) since the evaluation contracts only representation positions and intertwines the outer row twist.

For the matrix \(H\) in (3),
\[
                       \Gamma_V(H)=\Gamma_V(P)^2 .                  \tag{9}
\]
Here is a block verification.
Write a term of the first factor \(P\) at \(g\) as \(L(I\otimes\rho_V(g))\), and one of the second factor at \(h\) as \(N(I\otimes\rho_V(h))\).
In \(p_0 E_1 p_0\) the full representation matrices commute with the exchange, so the second block matrix becomes \(N'=(I\otimes\rho_V(g))N(I\otimes\rho_V(g)^*)\) on moving them to the right.
For a path \(a,c,b\) of outer indices the partial trace over \(0\) of
\((L_{ac}\otimes I)E_1(N'_{cb}\otimes I)\) is \(N'_{cb}L_{ac}\).
The representation factor remaining on position \(1\) is \(\rho_V(gh)\).
The transpose now gives \(L_{ac}^{\mathsf t}(N'_{cb})^{\mathsf t}\), with \((N'_{cb})^{\mathsf t}=\bar\rho_V(g)N_{cb}^{\mathsf t}\bar\rho_V(g)^*\).
Restoring \(\bar\rho_V(gh)\) gives the product on the right of (9).
This calculation extends as for (8), with two separate factors before specializing them to \(P\).

Suppose \(1<s<r\), so \(0<b<1\).
By (6) and (9) the selfadjoint matrix \(\Gamma_V(P)\) satisfies
\[
        (\Gamma_V(P)-sI)(\Gamma_V(P)-bI)=0
                   \quad\text{on } I=\Phi_{\bar V}(A).
\]
Thus
\[
    R_0=\frac{\Gamma_V(P)-bI}{s-b}
       \quad\text{is a projection},\qquad
    T_{\bar V}(R_0)=\frac{1-b}{s-b}A.
\]
Use its inclusion \(x\) into the \(I\) corner, so \(xx^*=R_0\).
Put \(s_-=(s-b)/(1-b)\).
By (8), \(y=\sqrt{s_-}(x^\vee)^*\) is an isometry from \(A\) into \(R_0\otimes V\).
Moreover \(T_V(yy^*)=s_- R_0\).
Indeed applying the same evaluation with conjugate representation to \(y\) gives \(\sqrt{s_-}x^*\), by the two evaluation contractions on basis vectors, or by [C1102 (2)](Yin_C_A1102_v1.md#twists-and-the-two-supports-of-a-column) with outer matrix indices transposed.

In the coordinates supplied by this isometry, the compressed exchange for \(yy^*\) is, by (8),
\[
      \Phi_V(y)^*(1\,2)\Phi_V(y)
         =s_-\,\Gamma_{\bar V}(R_0)
         =\frac{P-b\Phi_V(A)}{1-b}.
\]
It satisfies (2) with \(b_-=b/(1-b)\), and \(s_-=1+(r-1)b_-\).
Consequently this is another balanced space to which the same argument applies, with \(d\) replaced by \(d-1\).
If \(1<d<2\), the displayed compression has eigenvalue \(-1/(d-1)<-1\) on the nonzero complement of \(P\), which is impossible.
Iteration forces \(d\) to be an integer, including \(d=1\) for the full projection.
This proves \(w_j=(w/h_d)h_{d+j}\) for \(s>1\) from the forward ratios.

### Recovering dimensions before rescaling

A kernel can gain dimension in a tracial ultrapower.
We show that this does not happen at any symmetric extension in this argument.
Use a balanced pair \(P\le A\otimes V\) satisfying (2), and consider
\[
  Y(P)\otimes V \ \xrightarrow{\,L\,}\
       P\otimes\Lambda^2 V\ \xrightarrow{\,N\,}\
       A\otimes\Lambda^3 V .                                       \tag{10}
\]
The arrows are the orthogonal antisymmetrizations in the last two and the last three positions, respectively.
The composition is zero by symmetry in positions \(0,1\) at the source.
The first kernel is \(Y^2(P)\).
At the middle term the complex is exact on affiliated columns.

Indeed consider a vector in the middle term orthogonal to the image of \(L\).
It is negated by \(S\) and killed by \(J=Y(P)\) with the final position appended.
By (2), \(D_1\) acts on it by \(-b\), and so does \(D_2=S D_1 S\).
The compression of total antisymmetrization on this term is the compression of \((p_0-D_1-D_2)/3\) by the three cosets of the last transposition subgroup.
It therefore acts on this vector by \((1+2b)/3>0\), since \(b\ge-1/r\).
This gives exactness, using range projections for the images.

The same applies at every successive balanced pair by (7).
For the original sequence of rescalings let \(P_{n,j}=Y^j(P_n)\).
Suppose the projections at levels \(j,j+1\) in the ultrapower are exactly the balanced extensions \(Y^j(P),Y^{j+1}(P)\), as already proved for \(j=0\).
Use (10) with \(P_{n,j}\) in the middle and its preceding space as the original rows, using \(A\) when \(j=0\).
All three spaces and both arrows then give the displayed complex of the corresponding balanced pair in the ultrapower.
In particular the ranks of the limiting arrows are at most the ultralimits of their ranks.
Indeed the sequence of range projections gives a projection containing the range of the limiting arrow.
Before passage to the ultrapower the sum of ranks is at most the dimension of the middle term, since the composition is zero.
In the ultrapower their sum equals this dimension by exactness.
Neither rank can therefore drop.
The kernel of the first arrow has exactly the limiting dimension, so the sequence of its kernel projections gives the whole limiting kernel.
This is the assertion at level \(j+2\).
A zero space of course has only zero subsequent extensions.

It follows that \(\mathrm t(X_j)=w_j\) at every level.
These dimensions are integers, since the original spaces and symmetry operations are over \(D\).
For \(s<1\) the last nonzero dimension is \(w/h_{d-r}\).
For \(s>1\) take the \((r-1)\)-st forward difference of the sequence \((w/h_d)h_{d+j}\).
The result is the constant \(w/h_d\) since \(h_{d+j}\) has leading coefficient \(1/(r-1)!\) as a polynomial in \(j\).
This proves both divisibilities.

### Bounds for proper subspaces

For a nonzero homogeneous form \(L\) of degree \(m\), let
\[
  B_i(L)=S_i\ominus L S_{i-m},\qquad b_i=\mathrm t(B_i(L)),
                 \qquad S_j=0\quad(j<0).
\]
Here \(S_i\) is the degree \(i\) component with the symmetric tensor metric.
We suppress \(L\) when fixed.
For \(i\ge1\) the space \(B_{i+1}\) is contained in \(Y(B_i)\), with equality for \(i\ge m\).
Indeed the orthogonality condition for \(i\ge m\) is that a symmetric tensor is orthogonal to the column \(L\) with all further positions appended, as in [C1109](Yin_C_A1109_v1.md#successive-symmetric-spaces).
Thus \(B_{i+1}\wedge\Phi(U)\subset Y(U)\) for \(U\le B_i\).

Write \(p_i\) for the largest ratio \(\mathrm t(Y(U))/\mathrm t(U)\) over nonzero proper \(D\)-subspaces \(U<B_i\), taking zero for an empty set of tests.
Put \(p_0=0\).
For \(U\le B_i\) of positive dimension \(w\) over \(D\), the upper end of its optimal law over \(B_{i-1}\) is at most
\[
           t=\max\{p_{i-1},w/b_{i-1}\}.                              \tag{11}
\]
Indeed [C1120](Yin_C_A1120_v1.md#both-extreme-projections) reduces the intersection tests to projections over \(D\).
For a proper subspace of \(B_{i-1}\) use the preceding inclusion, and for all of \(B_{i-1}\) use \(w\).
At \(i=1\) the only nonzero test is the full space.
In particular \(p_{i-1}\le b_i/b_{i-1}\) makes the law of \(B_i\) constant.

For any upper bound \(t>0\) on this upper end, use \(J(x)=x f(x)\).
Then
\[
 \mathrm t(Y(U))\le kJ(t)+J(w-kt)\le w f(t),
                  \qquad k=\lfloor w/t\rfloor .                    \tag{12}
\]
In fact the slopes of the law, with multiplicity, form a list of length \(b_{i-1}\) of nonnegative numbers of sum \(w\).
The multiplicities are integers by C1120, since the spectral cuts at every price are over \(D\).
By [C1109 (6)](Yin_C_A1109_v1.md#exchange-against-a-symmetric-block) we can bound the dimension by the sum of \(J\) on this list.
Convexity moves the mass to entries \(t\), at most one remaining positive entry and zeros, giving (12).
We use the integer part of each dimension bound.

### Five variables

Take \(r=5\) and a nonzero linear form \(F\).
Use \(B_i=B_i(F)\).
By [C1120](Yin_C_A1120_v1.md#products-of-forms) we have
\(b_1=4,\ b_2=10,\ b_3=20\).
For a subspace of \(B_1\) of dimension \(1,2,3\) the bounds on \(\mathrm t(Y(U))\) are respectively \(1,3,6\).
At dimension three the value seven would be equality with \(s=3,\ d=2\), requiring \(h_2=15\) to divide three.
Hence \(p_1\le2\).

For proper \(U<B_2\), (11) gives \(t\le9/4\), so \(p_2\le f(9/4)=41/21\).
With denominator at most nine this gives \(p_2\le17/9\).
The law for \(B_3\) is therefore constant at \(2\).
Consequently \(b_4\le20 f(2)=36\).
Equality would give \(d=4\), \(w=20\), in contradiction to \(h_4=70\) dividing \(w\).
Since \(h_4-h_3=35\), we have \(b_4=35\).

For proper \(U<B_3\), (11) gives \(t\le19/10\).
Thus \(p_3\le85/49=f(19/10)\).
In fact \(p_3\le29/17\).
The only denominators \(1\le w\le19\) for which \(\lfloor85w/49\rfloor>(29/17)w\) are \(7,11,14,15,18\).
For these the first bound of (12) with \(t=19/10\) gives the integer bounds \(11,18,23,25,30\), respectively.
Thus \(B_4\) has constant slope \(7/4\), and
\[
               b_5\le 35 f(7/4)<58 .
\]
Moreover \(p_4\le8/5\) by (11) and (12), since
\(\max\{29/17,34/20\}=29/17\) and \(f(29/17)=8/5\).

We record two bounds for an arbitrary nonzero form \(G\) in these variables.
For every proper \(U<S_3\) of positive dimension \(w\) over \(D\) we have \(\mathrm t(Y(U))<2w\).
Indeed the full spaces \(S_i\) have constant slopes \(h_i/h_{i-1}\) over \(S_{i-1}\), by the intersection bound of C1109 iterated from \(S_1\), since \(f(h_i/h_{i-1})=h_{i+1}/h_i\).
Thus the slopes for \(U\) are at most \(7/3=h_3/h_2\).
Equality \(\mathrm t(Y(U))=2w\) would make every nonzero slope \(7/3\), by the strict increase of \(f\) and the sum of \(J\) in (12).
The support \(A'\) of the optimal law is over \(D\) by C1120, since its complement is the largest zero-price maximizing projection.
We have \(U\le\Phi(A')\), \(\mathrm t(U)=(7/3)\mathrm t(A')\), and (1) on this corner.
The equality theorem would require \(h_3=35\) to divide \(0<w<35\).

It follows that the upper end of the law over \(S_3\) of any proper \(D\)-subspace of \(S_4\) is at most
\(\max\{2-1/34,69/35\}=69/35\), by testing proper subspaces and then the whole space.
Consequently the following bounds hold.

* For quartic \(G\), \(\dim B_5(G)\le69 f(69/35)<123\).
  Thus \(\dim G S_1\ge4\).
* For quintic \(G\), the upper end of the law for \(B_5(G)\) is at most
  \(\max\{f(69/35),125/70\}=125/70\).
  Hence
  \[
       \dim B_6(G)\le125 f(125/70)<208,\qquad
       \dim B_7(G)\le207 f(f(125/70))<324 ,
  \]
  using [C1109 (9)](Yin_C_A1109_v1.md#successive-symmetric-spaces) for the successive upper ends.
  Thus \(\dim G S_2\ge7\).
  If \(\dim G S_1\le3\), take a two-dimensional subspace of its linear right annihilators and let \(U\) be its orthogonal complement in \(S_1\).
  The orthogonal complement of all linear multiples on the right of that two-dimensional space in \(S_2\) is \(Y(U)\).
  These multiples are killed by \(G\), so \(\dim G S_2\le\dim Y(U)\le6\) by the dimension-three test above, a contradiction.
  Thus \(\dim G S_1\ge4\) also in this case.

Return to \(F\).
If \(F G=0\) for a nonzero quartic \(G\), then \(b_5=57\), since \(h_5-h_4=56\).
As \(p_4\le8/5<57/35\), the law for \(B_5\) is constant and
\[
                  b_6\le57 f(57/35)=57\cdot125/81<88 .
\]
But \(b_6\ge h_6-h_5+\dim G S_1\ge84+4\), a contradiction.
Thus \(b_5=56\).
This gives constant slope \(8/5\) and \(b_6\le56 f(8/5)<86\).

Finally if \(FG=0\) for a nonzero quintic \(G\), we must have \(b_6=85\).
The upper end for \(B_6\) is at most \(f(8/5)=35/23\).
The first bound in (12) gives
\[
      b_7\le55 J(35/23)+J(30/23)<124 .
\]
This contradicts \(b_7\ge h_7-h_6+\dim G S_1\ge120+4\).
We have proved the five-variable assertion.

### Six variables

Take \(r=6\).
Suppose \(F G=0\) for nonzero forms of degrees one and two, respectively.
The two spaces of multiples constrain one another.
We will obtain a sequence of alternating degrees with exactness through total degree ten, contradicting the length bound for a finite graded module.

The following two lists will be used to bound the dimensions \(b_i\) for linear and quadratic forms, respectively.
\[
\begin{array}{c|rrrrrrrrrrr}
 i&0&1&2&3&4&5&6&7&8&9&10\\ \hline
 u_i&1&5&15&36&75&141&246&405&636&961&1406\\
 v_i&1&6&20&51&111&216&387&651&1041&1597&
\end{array}                                                        \tag{13}
\]
They satisfy \(u_i+v_{i-1}=h_i\) for \(1\le i\le10\) and \(v_i+u_{i-2}=h_i\) for \(2\le i\le9\).
If \(a_i\) denotes either row, then
\[
             \lfloor a_i f(a_i/a_{i-1})\rfloor=a_{i+1}               \tag{14}
\]
from \(i=2\) through the penultimate entry, by substitution.
We verify that whenever \(b_j=a_j\) through index \(i\), the law of \(B_i\) over \(B_{i-1}\) is constant for all these \(i\).
Thus the next actual dimension is at most \(a_{i+1}\) by (12), without assuming equality at the next index.

Here are upper bounds for the proper subspace ratios \(p_j\), using the respective dimensions only through index \(j\).
\[
\begin{array}{c|cccccccc}
 j&1&2&3&4&5&6&7&8\\ \hline
 u&11/4&62/27&69/34&138/74&243/140&1318/803&1421/906&1524/1009\\
 v&16/5&5/2&43/20&213/110&261/146&284/169&307/192&
\end{array}                                                        \tag{15}
\]
Each bound is at most \(a_{j+1}/a_j\), proving the required constancy by (11).
We supply the arithmetic for (15).

For the first column, a subspace of \(B_1\) of dimension \(w\) has ratio at most \(\lfloor w f(w)\rfloor/w\), whose maxima for \(1\le w\le4\) and \(1\le w\le5\) give the displayed bounds.
For subsequent columns let \(p\) denote the previous bound, \(a=a_{j-1}\), \(b_0=a_j\).
A convenient bound for \(p_j\) is
\[
 \max\left\{ f(p),\ f((b_0-2)/a),\
        \frac{\lfloor (b_0-1) f((b_0-1)/a)\rfloor}{b_0-1}\right\}.    \tag{16}
\]
Indeed use (11) and (12), separating \(w=b_0-1\) from \(w\le b_0-2\).

For row \(u\), (16) gives columns \(2,3,4,6,7,8\) in order, using the fifth column when reaching the sixth.
In column four the bound for dimensions at most \(73\) is \(76/41=f(69/34)\) by the first two terms of (16).
To obtain column five, let \(U<B_5\) have dimension \(w\le137\).
Test its law over \(B_4\) on dimensions at most \(73\), then \(74\), then \(75\).
The three upper bounds are \(76/41,137/74,137/75\), respectively.
Thus the ratio for \(U\) is at most \(f(76/41)<243/140\).
For \(w=138,139,140\), (11) and (12) with upper end at most \(138/74\) give dimension bounds \(239,241,243\), respectively.
This gives column five.

For row \(v\), in column two every proper subspace of positive dimension \(w\) has upper end at most \(16/5\) by (11).
Here \(f(16/5)=91/36\), and \(\lfloor91 w/36\rfloor\le(5/2)w\) for \(w=1,\ldots,18\).
For \(w=19\) the first bound of (12) gives \(\lfloor5J(16/5)+J(3)\rfloor=47\).
This gives column two.
In column three the upper end is at most \(5/2\), with \(f(5/2)=28/13\).
For \(1\le w\le50\), the inequality \(\lfloor28w/13\rfloor>(43/20)w\) occurs only for \(13,26,33,39,46\).
For these dimensions the first bound of (12) gives integer bounds \(27,54,70,82,97\), respectively.
This gives column three.

Column four of row \(v\) follows from (16), with the sharper bound \(238/123=f(43/20)\) at dimensions at most \(109\).
For column five and \(w\le212\), the tests on dimensions at most \(109\), then \(110\), then \(111\) give the upper end at most
\(\max\{238/123,212/110,212/111\}=238/123\).
The resulting ratio bound is \(261/146=f(238/123)\).
For \(w=213,214,215\), (11) and (12) with upper end at most \(213/110\) give dimension bounds \(380,382,384\), respectively, which also give the stated ratio bound.
The last two columns follow by (11) and (12), applying \(f\) to the previous bound each time.
This completes the proof of (15).

For every nonzero linear form the first three dimensions are \(u_0,u_1,u_2\), by [C1120](Yin_C_A1120_v1.md#products-of-forms).
For every nonzero quadratic form the first three are \(v_0,v_1,v_2\).
A pair \(F G=0\) gives \(b_3(F)\ge36\) because the kernel on \(S_2\) contains \(G\).
Equality follows from (14), and then \(b_4(F)\le75\).
Since \(G S_1\) lies in the kernel of \(F\) on \(S_3\),
\[
                  \dim G S_1\le75-(h_4-h_3)=5 .
\]
Thus some nonzero linear \(H\) satisfies \(G H=0\).

For the extension of this pair to a longer sequence we also need the implication in the other direction.
For every nonzero quadratic \(G\) with \(G H=0\) and \(H\) nonzero linear, one has \(b_3(G)\ge51\), hence \(b_3(G)=51\) by (14).
So \(b_4(G)\le111\), and the kernel of \(G\) on \(S_2\) contains \(H S_1\), of dimension six.
Thus \(b_4(G)=111\), and (14) gives \(b_5(G)\le216\).
Since \(H S_2\) lies in its degree-three kernel,
\[
                  \dim H S_2\le216-(h_5-h_3)=20<21 .
\]
Consequently \(H\) has a nonzero quadratic right annihilator.
The argument can be repeated to obtain a sequence \(L_1=F,L_2=G,L_3=H,\ldots\) of alternating linear and quadratic forms whose successive products vanish.

For every linear term \(L_j\) of this sequence its dimensions \(b_i(L_j)\) agree with \(u_i\) through \(10\).
For every quadratic term they agree with \(v_i\) through \(9\).
Indeed argue simultaneously in increasing \(i\) from the three initial entries.
The upper bounds are (14) and (15).
For \(m=\deg L_j\) we have the lower bound
\[
                     b_i(L_j)\ge h_i-b_{i-m}(L_{j+1}),
\]
because the image of \(L_{j+1}\) in degree \(i-m\) is in the kernel of \(L_j\) on that component.
This is the matching bound by (13) and induction.
In particular those images equal the corresponding kernels throughout the indicated range.

Truncate the graded right module \(S/F S\) by discarding degrees above ten.
By [C1116](Yin_C_A1116_v1.md#finite-modules-and-their-tables) this finite module has a minimal graded free resolution of length at most six.
In degrees at most ten, its first relation module is generated minimally by \(F\).
The kernel at the next step is generated in that range by \(G\), by the image and kernel equality just proved.
Inductively, after the free generator for \(L_j\) the next kernel is generated in the remaining range by \(L_{j+1}\).
Indeed the ranges needed for the linear terms have upper degrees at most ten before their degree shifts, and those for the quadratic terms at most nine.
Generators in higher degrees cannot contribute in this range.
At each step the indicated generator is nonzero and of the lowest possible degree in that kernel, so is minimal.
The degrees of the first seven generators after the initial free term are therefore \(1,3,4,6,7,9,10\).
This contradicts the length bound and proves the six-variable assertion.

For both dimensions reversal to the conjugate representation by [C1102 (2)](Yin_C_A1102_v1.md#twists-and-the-two-supports-of-a-column) gives the assertions with factors reversed.

### Scope of the argument

The search on 21 December 2026 UTC covered compressed exchanges, partial transposes and extremal symmetric extensions of spaces of columns.
The argument above uses the trace and rank results linked in the proof.
It establishes the equality restrictions directly, including the recovery of the original dimensions.
The strict cases of the exchange bound allow growth other than the displayed sequences.

## Current assessment

[Selected decision](#decision-reviewed-symmetric-growth)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T17:37 |
| status | open |
| reason | The exchange identities, forward and backward extensions, rank recovery and conclusions in five and six variables await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equality restrictions, dimensions, divisibility and annihilators in five and six variables. |
| argument | [Argument](#argument) | Formulas (1)–(16), the two propagation arguments, rank comparison and applications. |
| dependency | [C1102](Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Twists, contractions, trace adjoints, ultrapowers and reversal. |
| dependency | [C1106](Yin_C_A1106_v1.md#decision-reviewed-optimal-law) | Optimal law and rescaling. |
| dependency | [C1109](Yin_C_A1109_v1.md#decision-reviewed-quadratic) | Intersection tests, exchange moments, convex bounds and successive symmetric spaces. |
| dependency | [C1116](Yin_C_A1116_v1.md#decision-reviewed-equivariant-tables) | Length of the minimal graded free resolution of a finite module. |
| dependency | [C1120](Yin_C_A1120_v1.md#decision-reviewed-twist-descent) | Descent of the optimal projections and the linear and quadratic tests. |

### Decision reviewed-symmetric-growth

| Field | Value |
| --- | --- |
| date | 2026-12-21T17:48 |
| status | proved |
| reason | The independent review verifies the exchange identities at equality, exact dimension recovery, all five- and six-variable estimates and the contradiction with resolution length. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equality restrictions, dimensions, divisibility and annihilators in five and six variables. |
| argument | [Argument](#argument) | Formulas (1)–(16), the two propagation arguments, rank comparison and applications. |
| dependency | [C1102](Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Twists, contractions, trace adjoints, ultrapowers and reversal. |
| dependency | [C1106](Yin_C_A1106_v1.md#decision-reviewed-optimal-law) | Optimal law and rescaling. |
| dependency | [C1109](Yin_C_A1109_v1.md#decision-reviewed-quadratic) | Intersection tests, exchange moments, convex bounds and successive symmetric spaces. |
| dependency | [C1116](Yin_C_A1116_v1.md#decision-reviewed-equivariant-tables) | Length of the minimal graded free resolution of a finite module. |
| dependency | [C1120](Yin_C_A1120_v1.md#decision-reviewed-twist-descent) | Descent of the optimal projections and the linear and quadratic tests. |
| review | [R1077](../audits/reviews/Yin_R_A1077_v1.md#finding) | Full equality classification, divisibility, bounds in five and six variables and the five specified dependencies. |
