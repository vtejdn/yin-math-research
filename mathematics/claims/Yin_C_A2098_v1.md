---
author: Yin
---

# A necessary condition on one factor for regularity of direct products

A delegated researcher obtained the test for bounded matrices and the estimate on individual powers for Yin on 27 December 2026 UTC.
I extended both to affiliated matrices and the equality calculation to pairs with algebraic inverses on the successive images.
The question for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) is how to test the [direct products of C2095 v2](Yin_C_A2095_v2.md#two-factors-which-separately-satisfy-deletion) without first finding a lamp subgroup.
Here the first factor is fixed.
There is no torsion hypothesis on it.

## Statement

For a countable group \(P\) write \(M_P=\mathcal N(P)\), \(U_P=L^0(M_P)\) and \(D_P,R_P\) for the actual division and star-regular closures of \(\mathbb CP\) inside \(U_P\).
Use the left regular representation, the group trace \(\tau\) summed on matrix diagonals as \(\mathrm t\), and rank given by the trace of the range projection.
Write \(\mathcal S_P\subset\mathbb R/\mathbb Z\) for the monoid of residues of ranks of finite matrices over \(\mathbb CP\).
By [C1985, linear operations](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic), matrices over \(D_P\), called rational here, give the same residues.
In particular \(D_P=R_P\) forces \(\mathcal S_P\) to be a group by taking kernel projections.

Let \(z\) generate an extra infinite cyclic factor and take any \(m\)-by-\(n\) rational matrix \(A(z)\) on \(P\times\langle z\rangle\), possibly unbounded.
For \(j\in\mathbb Z\) use the supremum
\[
  d_j=\sup\{\operatorname{rk}(f C):\ A(z)e=z^j C,\quad
                       f A(z)=z^j D\}.                              \tag{1}
\]
Here \(e,f\) are projections on the input and output over \(M_P\), and \(C,D\) are matrices over \(U_P\).
The equalities are in the affiliated algebra, equivalently almost everywhere on the circle.
In particular \(f C=D e\).
If \(A\) is bounded with Fourier coefficients \(B_i\) in trace \(L^2\), then
\[
  e_j=\bigwedge_{i\ne j}\pi_{\ker B_i},\qquad
  f_j=\bigwedge_{i\ne j}\pi_{\ker B_i^*},\qquad
  d_j=\operatorname{rk}(f_j B_j e_j).                                  \tag{1a}
\]
Indeed those are the largest possible projections by Fourier uniqueness, with \(C=B_j e_j,\ D=f_j B_j\).
Neither their rationality nor any independence or orthogonality of the different coefficients is assumed.

**Test.**
If \(D_{P\times L}=R_{P\times L}\) for all the two-generator cyclic central extensions \(L\) of \(\mathbb Z\wr\mathbb Z\) described below, then each \(A\) has only finitely many indices \(j\) with \(d_j>0\).
It suffices that \(\mathcal S_{P\times L}\) be a group for all those extensions.
This applies in particular to torsion-free \(P\) with \(D_P=R_P\).
The central extension is torsion-free, solvable and locally indicable, so its division closure is a division ring by [JZLA20, Proposition 6.5](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) with trivial kernel.
By [C132](Yin_C_A0132_v1.md#statement), even \(D_{P\times\langle z\rangle}\) is already regular when \(D_P\) is regular.

More precisely, suppose infinitely many \(d_j\) are positive.
Replace \(z\) by \(z^{-1}\) if necessary so this holds for \(j\ge0\).
Use the groups \(L_I\) with independent centers from [C2090 (2)](Yin_C_A2090_v1.md#a-family-of-solvable-factors), or their quotients \(\widehat L_I\) by \(d_i^{\rm cen}=d^{M_i}\) for \(i\in I\) as in [C2093 (11)](Yin_C_A2093_v1.md#a-cyclic-center-suffices).
Here \(d_i^{\rm cen}\) denotes the separate central group generator, distinct from the numerical \(d_i\) in (1).
The shift \(u\) has infinite order, \(y\) is the letter at the origin and \(Y=u^2 y u^{-2}\).
Thus for \(j\ge0\), \(u^j Y u^{-j}\) commutes with \(y\) for \(j\notin I\), and for \(j\in I\) their group commutator is central of infinite order.
In the product with either choice of group use the same rational matrix
\[
   T=\begin{pmatrix}
          -y A(u)& A(u)\\
          -y A(u)Y & A(u)Y
      \end{pmatrix}.                                                 \tag{2}
\]
Subgroup inclusion from \(P\times\langle z\rangle\) with \(z\mapsto u\) preserves the actual inverse gates.

For the independent centers the rank \(r_I\) of (2) satisfies
\[
                 r_J-r_I\ \ge\ \sum_{j\in J\setminus I} d_j
                              \qquad(I\subseteq J).                  \tag{3}
\]
For either center one can choose an increasing family of sets \(I_\xi\), \(0<\xi<1\), and in the cyclic case choose the powers before the proposed complement, so that outside a countable set of \(\xi\)
\[
      [-a r_{I_\xi}]\notin\mathcal S_{P\times L}
                          \qquad(a=1,2,\ldots).                      \tag{4}
\]
Consequently the kernel projection of (2) has at least one entry in \(R_{P\times L}\setminus D_{P\times L}\).
For finitely generated \(P\) that entry admits the two fractions and the commutator equation of A0003 by [C131 v1](Yin_C_A0131_v1.md#which-rationality-is-detected).
The powers and the cut will be those already fixed in C2093 when \(d_j/2^{-(j+1)^2}\rightarrow\infty\) as \(j\rightarrow\infty\).
In the general test we allow a new choice.

Here (3) holds for every \(A\) whether or not the list of positive \(d_j\) is infinite.
For an affine realization of \(A\), the rank drops of powers of a single rational matrix over \(P\) bound the tails of (1) by [the estimate (6a)](#a-bound-from-the-actual-rational-realization).
For the [inverse pairs in (7)](#inverses-on-the-successive-images) there is equality from the corresponding starting power.
In particular if \(D_P=R_P\), stabilization of the kernels of such a pair's first member is equivalent to rationality of the kernel projection of its indicated test (2) on every one of the cyclic extensions, allowing all choices of powers and cuts.
This includes all rational matrices whose positive powers are partial isometries.
It does not settle stabilization for every rational matrix as in [C146](Yin_C_A0146_v1.md#statement).

## Argument

### Splitting a single coefficient

Fix \(j\ge0\) with \(d_j>0\) and \(0<\gamma<d_j\).
Choose witnesses in (1) with \(\operatorname{rk}(f C)>\gamma\).
Shrink \(e,f\) to the initial and final projections of \(f C\), which preserves this rank.
Then \(a=f C=D e\), with the original \(C,D\), has an affiliated inverse \(a^\dagger\) on its supports.
Write \(b=f D(1-e)\), \(c'=(1-f)C e\) using the new projections.
With these decompositions of input and output,
\[
   A(u)=\begin{pmatrix}a u^j& b u^j\\ c' u^j&D_0(u)\end{pmatrix}.
\]
Left multiplication by \(1-c'a^\dagger\) and right multiplication by \(1-a^\dagger b\) are invertible triangular operations over \(U_P\).
They put \(A(u)\) into block diagonal form with blocks \(a u^j\) and
\[
    A_{\rm rest}(u)
      =(1-f)(1-c'a^\dagger)A(u)(1-a^\dagger b)(1-e).
\]
These same operations repeated on both copies in (2) commute with the second factor.
The total rank therefore splits as a sum of the ranks of (2) evaluated on the two blocks, with zero padding allowed.

For the first block use the top right pivot \(a u^j\).
The remaining map is
\[
     -y a u^jY+a u^jY u^{-j}a^\dagger y a u^j
        =\big((u^j Y u^{-j})y-y(u^j Y u^{-j})\big)a u^j .
\]
Its rank is zero for \(j\notin I\) and \(\mathrm t(e)\) for \(j\in I\).
In the latter case the parenthesis is the difference of the central commutator and the identity times a unitary.
It is injective because the commutator has infinite order.
The pivot itself contributes \(\mathrm t(e)\) in both cases.

### Comparing the remainder

The proof of [C2090 (3)–(4)](Yin_C_A2090_v1.md#comparing-every-word-matrix) and [C2093 (12)–(14)](Yin_C_A2093_v1.md#choosing-the-powers-before-the-matrix) works for word matrices in the second factor with **arbitrary bounded matrix coefficients over \(M_P\)**.
Indeed the compression to a finite set \(F\) of cosets of the common quotient \(Q=\mathbb Z\wr\mathbb Z\) retains those same coefficients multiplied by central group letters.
The two trace bounds are \(|F|r\le\operatorname{rk}T_F\le |SF|r\), where \(S\) contains the identity and the quotient support and \(r\) is the global rank.
They follow by compressing the global kernel and range projections on the input and output cosets as in [C134](Yin_C_A0134_v1.md#finite-coset-matrices).
The blocks act by bounded right module maps and the other factor commutes with every coefficient.
The specialization of the central variables uses [C12 v2](Yin_C_A0012_v2.md#statement) for a finite tracial von Neumann coefficient algebra.
Neither the comparison nor its error uses a coefficient norm bound.
For independent centers the comparison is nondecreasing by passing to Følner sets.
For the cyclic center, if \(l\) is the first changed index and bounds the word lengths in the second factor, the rank can decrease by at most
\[
                    h\left(\epsilon_l+\sum_{i\ge l}\epsilon_i\right) \tag{5}
\]
at width \(h\), using the respective errors \(\epsilon_i\) in the windows and powers of C2093.
Indeed each power substitution loses at most \(h|F_l|\epsilon_i\) by (12)–(13) there and normalization costs at most \(h\epsilon_l\) for the enlarged set of indices.

The comparison for word matrices also applies with arbitrary affiliated coefficients over \(U_P\).
For a finite list \(a_i\) of those coefficients use right multiplication of all columns by the same \(d=(1+\sum_i a_i^*a_i)^{-1/2}\).
It gives bounded coefficients since \(d a_i^* a_i d\le1\), and preserves rank in both products by affiliated invertibility.

Use a fixed Schur realization of \(A(u)\) over the group ring with an invertible block over the subgroup, as in [C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).
Consequently (2) on \(A_{\rm rest}\) has a Schur realization over \(U_P\) coefficients and words in \(u,y\), by left and right multiplication and taking a fixed number of copies of the original realization.
All inverse blocks are unchanged affiliated units.
Both the width and the word lengths are bounded independently of \(j,e,f\), since the extra multipliers occur only in \(U_P\).
Removing the invertible block subtracts the same integer at both parameters.

For \(I\subseteq J\) differing at \(j\), the rank gain with independent centers is thus at least \(\mathrm t(e)>\gamma\).
Let \(\gamma\uparrow d_j\).
Apply this separately to the additions of any finite subset of \(J\setminus I\) one by one and use monotonicity on the remainder.
This gives (3) without simultaneous choices of the projections.

### Choosing the cyclic extension

For infinitely many positive \(d_j\), enumerate the rationals in \((0,1)\) without repetition on the active indices \(j\ge0\) with \(d_j>0\).
Put \(I_\xi=\{j\text{ active}:q_j<\xi\}\).
Choose positive errors
\[
  \epsilon_i=2^{-(i+1)^2}\min\big(\{1\}\cup\{d_j:0\le j\le i,\ d_j>0\}\big)
\]
and use the windows and powers of C2093 (13) with these errors.
For two different parameters the first differing index \(l\) is active, and (5) divided by \(d_l\) tends to zero as \(l\rightarrow\infty\) for each fixed width.
If \(d_j/2^{-(j+1)^2}\rightarrow\infty\), use all indices in the original enumeration and the original errors instead.
There are then only finitely many inactive indices, which can be included among the initial comparisons below.

For a fixed template \(B(w)\) with complex coefficients \(w\) on the product, and \(a\ge1\) integral, choose \(N\) large enough for both word length bounds and for the combined error (5) for \(a\) remainders and \(B\) to be smaller than \(a d_l/2\) whenever \(l\ge N\) is active.
Partition by the finitely many comparisons below \(N\).
On each interval the sum \(a r_{I_\xi}+\operatorname{rk} B(w)\) is strictly increasing for every fixed \(w\), using the splitting at \(l\) with \(\gamma=d_l/2\).
For independent centers use (3) directly.
For a fixed integer target the sublevels in \(w\) are Zariski closed by [C128](Yin_C_A0128_v1.md#statement).
For each template one can restrict to the finitely generated subgroup of the first factor used by its words, since subgroup inclusion preserves regular ranks.
The sublevels decrease strictly past every parameter of equality.
By the [descending chain argument of C2090](Yin_C_A2090_v1.md#excluding-all-complex-complements), equality occurs for at most countably many parameters even with changing coefficients.
Taking the countable union over the templates, targets and multiples proves (4).

### Hankel sections of bounded inputs

For this paragraph assume \(A\) is bounded.
The two Hankel blocks of \(A(z)\) have finite \(M_P\)-rank by [C406 (1)–(2)](Yin_C_A0406_v1.md#the-two-crossing-directions), applied to the trivial action of \(\mathbb Z\) with coefficient algebra \(M_P\).
The larger ring there contains \(D_{P\times\mathbb Z}\).
If the bounds on the ranks of the finite sections are \(h_+,h_-\), then
\[
             \sum_{j>0} j d_j\le h_+,\qquad
             \sum_{j<0} |j| d_j\le h_- .                            \tag{6}
\]
Indeed compress first from heights \(-N,\ldots,-1\) to \(0,\ldots,N-1\).
For each \(1\le j\le N\) include copies of \(e_j\) at \(-j,\ldots,-1\) and read copies of \(f_j\) at \(0,\ldots,j-1\).
Use one horizontal concatenation at the input and a vertical stack at the output.
Every block \(f_k B_i e_j\) vanishes unless \(k=i=j\), by (1a).
The surviving map at \(j\) consists of \(j\) copies of \(f_jB_j e_j\) matching heights differing by \(j\).
Its rank adds across the external copies, even if the input projections were not orthogonal.
The rank cannot exceed that of the original section.
Take increasing \(N\) and reverse heights for the second bound.
Thus rationality alone supplies summability where preservation on all the products would require finite support.

### A bound from the actual rational realization

There is a stronger bound at each order on the original group.
Use a constant-border affine realization of \(A(s^{-1})\),
\[
             C L(s)^{-1} B,\qquad L(s)=L_0+sL_1 ,
\]
where the square pivot is a unit for almost every \(s\) on the circle, and the matrices are over \(\mathbb CP\).
One obtains it by the [linear realization operations of C131 v2](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) with \(s^{-1}\) itself a scalar inverse gate.
Choose \(c\ne0\) with \(L(c)\) a unit and set \(X=I-cL(c)^{-1}L_1\) over \(D_P\).
For \(N\ge0\),
\[
       \boxed{\quad\sum_{j>N}d_j
               \le \operatorname{rk} X^N-\operatorname{rk}X^{N+1}.\quad} \tag{6a}
\]
The right side also bounds the rank of the horizontal concatenation of the \(C_j\) from witnesses \(A(z)e_j=z^j C_j\) on any finite list of distinct \(j>N\), or the vertical stack of the \(D_j\) from \(f_j A(z)=z^j D_j\) on that list.
These symbols denote arbitrary witnesses here, independent of the choices in (1a).
For the special form \(A(z)=C(I-zX)^{-1}B\) with constant \(B,C\) over \(D_P\), all three bounds hold on \(j\ge N\) with this \(X\).
The corresponding bounds for negative indices use the realization after reversing \(z\).
Thus a nonterminating obstruction in (1) requires a particular finite matrix over \(D_P\) with nonstabilizing kernels of powers on this same group.

To prove this, note that
\[
           L(c)^{-1}L(s)=(1-s/c)X+(s/c)I .
\]
We have to treat a matrix
\[
             A_s=b(s)C (X+\lambda(s)I)^{-1}B'
\]
with \(\lambda(s)=s/(c-s)\), \(b(s)=(1-s/c)^{-1}\), \(B'=L(c)^{-1}B\).
In the special form use \(\lambda(s)=-s,\ b(s)=-s,\ B'=B\).
All the identities \(A_s e_j=s^{-j}C_j\), \(f_j A_s=s^{-j}D_j\) hold off countable exceptional sets for \(s\ne0\).
Indeed they hold almost everywhere on the circle by (1).
Realize each difference by a polynomial matrix with inverse pivot over \(U_P\), clearing scalar powers of \(s\).
The pivot and its border both have maximal rank off countable sets by [C143](Yin_C_A0143_v1.md#full-rank-away-from-a-countable-set), so their rank difference vanishes generically since it vanishes almost everywhere on the circle.

Take the right affiliated column module and split it by the range projection of \(X^N\) as \(M\oplus W\), \(M=\operatorname{im} X^N\).
The matrix has the form
\[
                    X=\begin{pmatrix} Y&Z\\0&D\end{pmatrix},
                \qquad D^N=0\text{ on } W ,
\]
since \(X\) preserves the image, and its \(N\)-th power is zero on the quotient.
For \(N=0\) the quotient is zero.
In the corner of \(M\) put \(p=\pi_{\ker Y},\ q=\pi_{\ker Y^*}\).
The trace of \(p\) is the right side of (6a), by the image of \(Y\) being \(\operatorname{im} X^{N+1}\).
On \(M\oplus M\oplus W\) set
\[
  \widetilde X=\begin{pmatrix}Y&q&Z\\p&-Y^*&0\\0&0&D\end{pmatrix},
          \qquad J(x,w)=(x,0,w).
\]
The first diagonal block of size two is invertible with inverse
\(\left(\begin{smallmatrix}Y^\dagger&p\\q&-(Y^\dagger)^*\end{smallmatrix}\right)\), by the support equations.
Moreover \(\widetilde X J-JX\) has only the component \(p x\) in the extra copy of \(M\).
The inverse identity
\[
  (\widetilde X+\lambda I)^{-1}J-J(X+\lambda I)^{-1}
      =(\widetilde X+\lambda I)^{-1}(JX-\widetilde XJ)(X+\lambda I)^{-1}
\]
shows that \(A_s\) differs in rank distance by at most \(\mathrm t(p)\) from
\(\widetilde A_s=b(s) C J^*(\widetilde X+\lambda(s)I)^{-1}J B'\) at generic \(s\).
The expression \(s^N(\widetilde X+\lambda(s)I)^{-1}\) admits a realization with all pivots invertible at zero.
Indeed the first block shifted by \(\lambda(s)I\) is already invertible there, and the inverse of \(D+\lambda I\) on the quotient is \(\sum_{k=0}^{N-1}(-D)^k\lambda^{-k-1}\).
The factor \(s^N\) cancels each pole in this sum and in the off-diagonal block by triangular inversion.
These corner inverses can be taken on the whole module by padding the complementary projection with the identity.
Thus \(s^j\widetilde A_s\) has value zero at \(s=0\) when \(j>N\), and also at \(j=N\) in the special form because \(b(0)=0\).

For a finite list of the relevant indices, multiply \(A_s-\widetilde A_s\) on the left by the vertical stack of \(s^j f_j\) and on the right by the horizontal concatenation of \(e_j\).
The part from \(A_s\) is generically constant block diagonal with blocks \(f_j C_j\), since for \(k\ne j\) the identity \(s^{-k}D_k e_j=s^{-j} f_k C_j\) forces both sides to vanish.
After this substitution the expression is defined at zero with that value.
Its rank there cannot exceed its generic rank, by applying the same maximal-rank argument to a Schur realization whose pivot is invertible at zero.
This proves (6a) upon taking the supremum over the choices of witnesses and finite lists.
Using only the horizontal concatenation of \(s^j e_j\), or only the vertical stack of \(s^j f_j\), proves the two one-sided assertions.

### Inverses on the successive images

Let \(v,w\) be square matrices of the same size over \(D_P\).
Write \(P_j=w^j v^j,\ Q_j=v^j w^j,\ s_j=\operatorname{rk} v^j\), with \(P_0=Q_0=I\).
Assume for all \(j\ge1\)
\[
 v^j w^j v^j=v^j,\qquad w^j v^j w^j=w^j,\qquad
                  P_1 Q_j=Q_j P_1,\qquad Q_1 P_j=P_j Q_1.           \tag{7}
\]
Use the rational matrix
\[
             A(z)=(I-P_1)(I-zv/2)^{-1}(I-Q_1).
\]
The inverse exists by the generic full rank of the pencil, invertible at zero, and Fourier decomposition.
For this test on either center we have
\[
  d_j=s_j-2s_{j+1}+s_{j+2}\quad(j\ge0),\qquad
  r_I=\sum_{j\ge0}(1+\mathbf1_I(j))d_j.                              \tag{8}
\]
This gives equality in the special form of (6a), with \(X=v/2\).

To see this, work on right affiliated columns.
The \(P_j\) are nested decreasing idempotents because their images are the descending images of \(w^j\) and their kernels are the ascending kernels of \(v^j\).
The \(Q_j\) have the same property with \(v,w\) exchanged.
Also
\[
     v P_{j+1}=Q_1 P_j v=P_j v,\qquad
     Q_{j+1} v=v Q_j P_1=v Q_j,
\]
by (7).
Put
\[
           E_j=(I-Q_1)(P_j-P_{j+1}),\qquad
           F_j=(I-P_1)(Q_j-Q_{j+1}).
\]
Within each family the idempotents annihilate one another for different indices.
The preceding identities give \(v^j E_j=F_j v^j\), identifying their images with inverse \(w^j\) there.
Indeed \(v^j P_{j+1}=P_1 v^j,\ Q_{j+1}v^j=v^jQ_1\) and \(P_j E_j=E_j,\ Q_j F_j=F_j\).
On \(\operatorname{im} Q_j\) the restriction of \(v\) has image \(\operatorname{im} v^{j+1}\) and kernel \(\operatorname{im}((I-P_1)Q_j)\).
Thus the ranks of \(E_j,F_j\) both equal \(s_j-2s_{j+1}+s_{j+2}\).

We have
\[
                A(z) E_j=(z/2)^j v^j E_j,\qquad
                 F_j A(z)=(z/2)^j F_j v^j .
\]
For the first identity \(v^{j+1}E_j=0\), and \(P_1 v^i E_j=v^i P_{i+1}E_j=v^i E_j\) for \(0\le i<j\).
For the second, \(F_j v^{j+1}=0\), and \(F_j v^i Q_1=F_j Q_{i+1}v^i=F_j v^i\) for \(0\le i<j\).
In both cases the resolvent calculation therefore terminates.
Take the orthogonal projections onto the images of \(E_j,F_j^*\) for (1).
The corresponding sandwiches have rank \(\operatorname{rk} E_j\), since the first projection has the indicated image and the second has kernel \(\ker F_j\).
Thus \(d_j\ge s_j-2s_{j+1}+s_{j+2}\).
The right sides sum for \(j\ge N\) to \(s_N-s_{N+1}\), since \(s_j\) is decreasing and bounded below.
The special bound (6a) proves equality.

In the algebraic direct sums of these images the test (2) therefore splits into the monomial tests already computed.
For finite lists beginning at zero, the rank outside the chosen input summands is at most twice the rank of \(I-Q_1-\sum_j E_j\) with the same finite sum.
Indeed \(A(z)=A(z)(I-Q_1)\), and all these idempotents commute with the second group.
The latter rank tends to zero since \(\operatorname{rk}(I-Q_1)=s_0-s_1\).
Taking limits gives (8) even with unbounded coefficients and nonorthogonal decompositions.
If the kernel projection of (2) is rational on every indicated product, the test (4) makes the second differences eventually zero.
Then \(s_j-s_{j+1}\) is eventually zero, and faithfulness forces the kernels of the powers of \(v\) to stabilize.

Conversely, if these kernels stabilize and \(D_P=R_P\), only finitely many of the summands in (8) are needed and the residual idempotent has rank zero.
Each monomial test has a rational inner inverse.
Indeed the pivot between its two idempotent images has inverse given by the inverse shift, the scalar \(2^j\) and \(w^j\) on the final image.
After elimination the other map is zero or a supported unit, in the latter case using the affiliated inverse of the central commutator minus the identity.
These operations use matrices over the division closure and the idempotents in (7).
Adding the inner inverses with the corresponding input inclusions and output projections gives a rational \(H\) with \(THT=T\).
For \(E=I-HT\) the orthogonal projection onto \(\operatorname{im} E=\ker T\) is
\[
       EE^*(EE^*+(I-E^*)(I-E))^{-1}.
\]
The positive terms have complementary supports because \(\ker(I-E)=\operatorname{im}E\).
Matrix inversion over the division closure gives the assertion.

If every \(v^j\) is a partial isometry, take \(w=v^*\).
Then \(Q_j P_1 Q_j\) is a projection by conjugating the initial projection of \(v v^j\) by \(v^j\), since that initial projection is dominated by \(P_j\).
Subtracting its square gives \(Q_jP_1(I-Q_j)P_1Q_j=0\), proving commutation.
The same reasoning for \(v^*\) gives the other commutation.
In this case \(A\) is bounded as in (1a), by the geometric series.
The proof of (8) used neither this bound nor a similarity to partial isometries.

## Current assessment

[Selected decision](#decision-reviewed-monomial-sections)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T15:47 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Test (1)–(4) for a fixed first factor, including unbounded rational inputs, the bounds (6) and (6a), and equality and stabilization for (7)–(8). |
| argument | [Argument](#argument) | Splitting and comparing one term at a time, selection of centers, Hankel and resolvent estimates, the idempotent splittings and all implications for rationality. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur realization and invariance of rank residues on passing to rational matrices. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Stability of regularity on adjoining an infinite cyclic direct factor. |
| dependency | [JZLA20 U001](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) | Proposition 6.5 with trivial kernel and locally indicable quotient. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | The independent central extension, its commutators and the rank comparison and countable avoidance arguments. |
| dependency | [C2093](Yin_C_A2093_v1.md#decision-reviewed-cyclic-center) | Cyclic quotient and quantitative comparison by power substitutions in finite windows. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence with the unrestricted commutator equation and the two fractions for affiliated entries in the regular closure. |
| dependency | [C134](Yin_C_A0134_v1.md#decision-coamenable-annihilators) | The finite coset rank bounds via the two support projections. |
| dependency | [C12 v2](Yin_C_A0012_v2.md#decision-reviewed-generic-rank) | Maximal rank after adjoining central torus variables with finite tracial coefficients. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Zariski closed sublevels for complex coefficient parameters. |
| dependency | [C406](Yin_C_A0406_v1.md#decision-reviewed-hankel-crossings) | Hankel sections of bounded rational inputs have uniformly bounded ranks. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Constant-border affine realization of finite rational expressions. |
| dependency | [C143](Yin_C_A0143_v1.md#decision-analytic-laurent-specialization) | Generic maximal rank for polynomial matrices with affiliated coefficients. |
| support | [C146](Yin_C_A0146_v1.md#statement) | Broader stabilization problem for all rational matrices over the same group. |
| support | [C2095 v2](Yin_C_A2095_v2.md#two-factors-which-separately-satisfy-deletion) | Motivating direct product question. |

### Decision reviewed-monomial-sections

| Field | Value |
| --- | --- |
| date | 2026-12-27T16:03 |
| status | proved |
| reason | I accept the test with the two-sided hypotheses in (1), the order estimate and the equivalence for (7). The proof and independent finding cover unbounded coefficients and the idempotent splittings. Stabilization for all rational matrices on a given factor remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Test (1)–(4) for a fixed first factor, including unbounded rational inputs, the bounds (6) and (6a), and equality and stabilization for (7)–(8). |
| argument | [Argument](#argument) | Splitting and comparing one term at a time, selection of centers, Hankel and resolvent estimates, the idempotent splittings and all implications for rationality. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur realization and invariance of rank residues on passing to rational matrices. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Stability of regularity on adjoining an infinite cyclic direct factor. |
| dependency | [JZLA20 U001](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) | Proposition 6.5 with trivial kernel and locally indicable quotient. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | The independent central extension, its commutators and the rank comparison and countable avoidance arguments. |
| dependency | [C2093](Yin_C_A2093_v1.md#decision-reviewed-cyclic-center) | Cyclic quotient and quantitative comparison by power substitutions in finite windows. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence with the unrestricted commutator equation and the two fractions for affiliated entries in the regular closure. |
| dependency | [C134](Yin_C_A0134_v1.md#decision-coamenable-annihilators) | The finite coset rank bounds via the two support projections. |
| dependency | [C12 v2](Yin_C_A0012_v2.md#decision-reviewed-generic-rank) | Maximal rank after adjoining central torus variables with finite tracial coefficients. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Zariski closed sublevels for complex coefficient parameters. |
| dependency | [C406](Yin_C_A0406_v1.md#decision-reviewed-hankel-crossings) | Hankel sections of bounded rational inputs have uniformly bounded ranks. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Constant-border affine realization of finite rational expressions. |
| dependency | [C143](Yin_C_A0143_v1.md#decision-analytic-laurent-specialization) | Generic maximal rank for polynomial matrices with affiliated coefficients. |
| support | [C146](Yin_C_A0146_v1.md#statement) | Broader stabilization problem for all rational matrices over the same group. |
| support | [C2095 v2](Yin_C_A2095_v2.md#two-factors-which-separately-satisfy-deletion) | Motivating direct product question. |
| review | [R2067](../audits/reviews/Yin_R_A2067_v1.md#finding) | Independent check of (1)–(8), the coefficient comparisons, generic specialization, power inverses and the direct inputs. |
