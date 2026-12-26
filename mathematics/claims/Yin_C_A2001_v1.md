---
author: Yin
---

# A positivity test and the change of a radial limit on imposing one commutator

A delegated researcher investigated this question on 26 December 2026 UTC for Yin on [A0001](../tasks/Yin_T_A0001_v1.md#contract), comparing [S99](../strategies/Yin_S_A0099.md#route) and [S72](../strategies/Yin_S_A0072.md#route).
I checked the calculation, including the limits when retaining some of the coset records, and obtained the estimate (16) with a different subgroup at every record.

## Statement

For a square matrix over a rational group ring, a finite sum of squares of rational coefficients can certify that its nullity is less than one.
A congruence with a linear polynomial in a new free shift detects whether the nullity is positive.
This leads to an order implication in which both occurrences of an inverse have cancelled.
Every matrix of full rank satisfies this implication, including those with no square-summable inverse.

There is also a way to use the original relations.
At a least failure take the positive polynomial residual of an approximate inverse and insert a shift commuting with a proper subgroup between successive residuals.
The radial limit of the squared resolvent norm multiplied by \(1-r^2\) vanishes for **every** such subgroup.
One can go from this vanishing to the full nullity by imposing a single commutation relation.
The transfer estimate below controls the source at all scales.
Even for \(G=\mathbb Z\), the sum of absolute values over the elements killed by the quotient can grow exponentially after combining terms with the same displacement.

Throughout, operators act by left convolution, \(\tau\) is the group trace at the identity, \(\mathrm t=\operatorname{Tr}_n\otimes\tau\) sums the matrix diagonals, and \(\|Y\|_2^2=\mathrm t(Y^*Y)\).
Write \(I\) for the matrix identity.
The group in a trace or norm is the group on which the expression is evaluated.
Passage to an overgroup preserves the operator laws at this trace by the decomposition over right cosets.

The results are the following.

1. For a rational square matrix, (1) detects nullity strictly between zero and one by a finite coefficient test and positivity of a congruence over a free product.
   The order implication in (3) fails there even if the group trace has been extended cyclically to formal inverse words as specified below.
2. On adjoining a letter commuting with a subgroup, (4) and (5) detect the norm of the compressed range projection, and (6) detects its eigenspace at one.
3. At a least rational failure, (7) holds simultaneously on all proper subgroups after row normalization.
   The finite matrix in (8) satisfies (9)–(11) with a jump from zero to the fractional nullity on imposing one commutator for an appropriate subgroup.
   Existence of a positive limit in (12) under the stated conditions is equivalent to failure of A0001.
4. The example (13), record estimates (14) and (16), and transition formula (15) delimit this reduction.
   The missing step is the signed cancellation specified after (15), even with all the hypotheses on the minimum.

## Argument

### A sign test that needs no trace on an inverse square

Let \(A\in M_n(\mathbb QG)\), \(Q=\pi_{\ker A^*}\), \(D=I-Q\) and \(a=\mathrm t(Q)\).
The projection \(D\) is onto the closure of the range of \(A\).
Polar decomposition gives \(\dim_G\ker A=a\).
Take the free product \(G*\langle z\rangle\) with an infinite cyclic group and put
\[
           H_j(c)=cI-E_{jj}\operatorname{Re}z,\qquad
                   \operatorname{Re}z=(z+z^{-1})/2 .
\]
Then \(0<a<1\) if and only if both tests below hold.
\[
 \begin{aligned}
 &\|I-AY\|_2^2<1 &&\text{for some }Y\in M_n(\mathbb QG),\\
 &A^*H_j(c)A\ge0 &&\text{for some }1\le j\le n,\quad
                                      c\in\mathbb Q,\quad 0<c<1 .
 \end{aligned}                                                       \tag{1}
\]
The second test is positivity in the regular representation of the free product.
The first test has a finite witness.
Positivity in the second test still requires an argument on the full space.

For the first test, \(Q(I-AY)=Q\), so its infimum is at least \(a\).
For any integer \(L>\|A\|^2\), take
\[
       Y_d=L^{-1}A^*\sum_{i=0}^{d-1}(I-AA^*/L)^i.
\]
Then \(I-AY_d=(I-AA^*/L)^d\), so \(\|I-AY_d\|_2^2\rightarrow a\) by spectral calculus.
For the second test, if \(a=0\) the range is dense and \(H_j(c)\) itself would have to be positive.
The column \(u=e_j\sum_{k=0}^{m-1}z^k\) has
\[
                  \tau(u^* H_j(c)u)=mc-(m-1)<0
                    \qquad(m>1/(1-c)).                              \tag{2}
\]
Conversely choose \(j\) with \(b=\tau(Q_{jj})\ge a/n>0\).
We show that every \(c\ge\sqrt{1-b^2}\) gives the second inequality.

Partition the free product into lines \(\{z^k w:k\in\mathbb Z\}\), where the center \(w\) is empty or starts with a nonidentity syllable of \(G\).
The set of noncenters meets each right coset of \(G\) in at most one element, by reduced words.
For a unit vector \(\xi\) in the range of \(D\), put \(s=\|\xi_j\|^2\) and let \(v\) be the squared mass of \(\xi_j\) on the noncenters.
On any \(G\)-coset the squared norm of the functional evaluating coordinate \(j\) at one point on this range is \(\tau(D_{jj})=1-b\).
Summing over the cosets yields \(v\le 1-b\).
Orient each line away from its center.
Each noncenter occurs once as a child and once as a parent, while each center occurs twice as a parent.
Cauchy–Schwarz on the oriented edges gives
\[
       \operatorname{Re}\langle z\xi_j,\xi_j\rangle
                \le\sqrt{v(2s-v)}\le \sqrt{1-b^2}.
\]
This proves (1).

If \(Z\) is an inverse symbol with \(AZ=I\) in a star algebra extending the matrix group ring of the free product, then
\[
       (Zu)^* A^* H_j(c) A (Zu)=u^* H_j(c)u .                       \tag{3}
\]
One can read columns in the matrix algebra by placing them in the first column and setting the others to zero.
The proposed order implication asks for nonnegativity of the **group trace on the right** whenever the middle matrix on the left is positive in the regular representation and the first test in (1) holds.
The implication can be asked directly on the two group-ring expressions, without assuming existence of any formal inverse.
By (1)–(2), requiring the implication for every choice of the indicated parameters and columns excludes exactly the indicated fractional interval.
In particular it holds for a full rank \(A\) even if the analytic inverse only exists as an affiliated operator.
For example \(1-g\) on the infinite cyclic group has full rank, while \(1/(1-e^{it})\) is not square integrable near zero.

The cyclic identities of [C1992](../claims/Yin_C_A1992_v1.md#decision-reviewed-formal-inverses) and [C1997](../claims/Yin_C_A1997_v1.md#decision-reviewed-cyclic-inverses) impose no such order principle by themselves.
To test their construction with an extra free shift, one can take the algebraic free product of the scalar corner in C1997 with \(\mathbb C[\langle z\rangle]\) and take matrices again.
The functional equal to the given traces on the two factors and zero on alternating products of centered letters is a trace.
Indeed one may rotate a single centered letter past an alternating centered word.
Both evaluations vanish unless the word has length one and is in the same factor, by multiplying neighboring letters in the same factor and separating their scalar and centered parts.
In the remaining case use cyclicity in that factor.
This extends the group trace by reduced words and retains the inverse identities, so (2)–(3) give a negative value on the transformed matrix from the involution example of C1997 and would do so at a transformed least failure.
There is no assertion of the norm bounds of C1997 on this further extension.

### A shift commuting with a subgroup

For \(H\le G\) let
\[
      \Gamma_H=\mathbb F(G/H)\rtimes G,\qquad z=z_H ,
\]
where the free generators are \(z_{gH}\) and \(G\) acts by permuting their subscripts by left multiplication.
Equivalently we adjoin \(z\) commuting with \(H\) and impose no other relations.
Indeed \(z_{gH}=gzg^{-1}\) is well defined under just those relations and gives the inverse to the map from the presentation.
The group is torsion-free when \(G\) is, by projecting a torsion element to \(G\) and then using the free kernel.
For \(H=\{e\}\) this is the free product above.
For \(H=G\) it is \(G\times\mathbb Z\).
If \(G=\langle H,s\rangle\), the map \(\pi:\Gamma_H\rightarrow\Gamma_G\) sending every free generator to \(z\) imposes just \([z,s]=e\).

Write \(E_H\) for the trace-preserving subgroup expectation, which retains the Fourier coefficients in \(H\), also on matrices.
The following observation describes how a range can change its concentration along \(z\).
For any nonzero projection \(F\in M_n(\mathcal N(G))\), let
\[
       \delta_H(F)=1-\|E_H F\| .
\]
Fourier transform a unit vector \(\xi\in\operatorname{ran}F\) along the left \(z\)-lines in \(\Gamma_H\), and let \(w_\xi\) be the sum of the squared moduli over the lines and coordinates.
It integrates to one for normalized Haar measure \(dm\) on the circle.
Then
\[
        \inf_{\xi\in\operatorname{ran}F,\ \|\xi\|=1}
                \left(\int\sqrt{w_\xi}\,dm\right)^2
                  =\delta_H(F).                                      \tag{4}
\]
Moreover
\[
 \delta_H(F)\ \ge\
   \inf_{\xi\in\operatorname{ran}F,\ \|\xi\|=1}
          \langle (1-\operatorname{Re}z)\xi,\xi\rangle
       \ \ge\ 1-\sqrt{1-\delta_H(F)^2}.                               \tag{5}
\]

Write a site as \(w g\) with \(w\) a reduced word in the free kernel and \(g\in G\).
Take as centers the sites at which \(w\) does not start with \(z^{\pm1}\).
In a right \(G\)-coset through a word starting with \(z_{aH}^{\pm1}\), the noncenters correspond exactly to left multipliers \(b\in H a^{-1}\).
Thus they form a single right \(H\)-coset there, and in the coset with empty free word there are none.
With \(N\) the orthogonal projection onto noncenters we have \(NFN=N(E_H F)N\) by compression on each coset.
Hence the noncenter mass of \(\xi\) is at most \(\|NF\|^2\le\|E_HF\|\).
The vector of the center values is the integral of the vector of the Fourier transforms.
Its norm is at least \(\sqrt{\delta_H(F)}\) and at most \(\int\sqrt{w_\xi}\,dm\).
The same oriented edge estimate as above on all coordinates gives the lower bound in (5).

For the upper bounds choose a unit vector \(\eta\) in the original range over \(G\) with mass \(b\) on \(H\) arbitrarily close to \(\|E_HF\|\).
This is possible since the compression of \(F\) to \(H\) is \(E_H F\) there.
Average its right translates by \(z^j\), \(1\le j\le m\), with coefficient \(m^{-1/2}\).
They are orthogonal since the right cosets \(G z^j\) are disjoint, and the average still belongs to \(\operatorname{ran}F\).
The sites \(g z^j=z_{gH}^j g\) for \(g\notin H\) all lie on different \(z\)-lines.
For \(g\in H\) they lie on the line centered at \(g\).
The density therefore equals
\[
             1-b+b m^{-1}\left|\sum_{j=1}^m e^{ijt}\right|^2 .
\]
Its first cosine integral tends to \(b\).
The square root has integral tending to \(\sqrt{1-b}\), since the integral of \(m^{-1/2}|\sum_{j=1}^m e^{ijt}|\) tends to zero by the bound \(m^{-1/2}\min(m,2/|1-e^{it}|)\).
This proves (4) and (5).

### Distinguishing an exact subgroup component from concentration

In (4) and (5) it is possible to have zero infimum without any nonzero vector in the original range supported in \(H\).
For instance on \(G=\mathbb Z^2\) take the projection onto the column \((1,(h-1)t)^{\mathsf T}\), for independent generators \(h,t\), and \(H=\langle h\rangle\).
The diagonal formula for its expectation in [C150](../claims/Yin_C_A0150_v1.md#two-copies-suffice-without-a-gap-in-the-expectation) gives norm one and no eigenvalue one.
Any vector in the range supported in \(H\) would be fixed by its compression to \(H\).
Here is a test of the actual component.

For \(0<u<1\) set \(p(u)=\arccos(1-u)/\pi\) and define
\[
  \pi_H=\mathbf1_{\{1\}}(E_H F),\qquad
  b_H(u)=\mathrm t\!\left(\mathbf1_{(1-u,1]}(F(\operatorname{Re}z)F)\right).
\]
Then
\[
                   \lim_{u\downarrow0}\frac{b_H(u)}{p(u)}
                                 =\mathrm t(\pi_H).                  \tag{6}
\]
Indeed \(\mathrm t(\pi_H(I-F))=0\) implies \(\pi_H\le F\), and \(\pi_H\) commutes with \(z\).
The contribution on \(\pi_H\) is exactly \(p(u)\mathrm t(\pi_H)\) by the product trace on \(H\times\langle z\rangle\).
Write \(F'=F-\pi_H\), \(E'=E_H F'\), and let \(R_u\) be the spectral projection in (6) with \(F'\) replacing \(F\).
For a unit vector \(\xi\) in its range put \(v=\|N\xi\|^2\).
The oriented edge bound yields \(1-v\le\sqrt{2u}\) since \(1-u\le\sqrt{v(2-v)}\).
Also
\[
   \langle E'N\xi,N\xi\rangle=\|F'N\xi\|^2
             \ge |\langle F'N\xi,\xi\rangle|^2=v^2.
\]
The two subspaces cut out by \(N\) reduce \(E'\).
Consequently \(\langle (I-E')\xi,\xi\rangle\le v-v^2+1-v\le2\sqrt{2u}\).

For fixed \(0<d<1\) and \(0<u<1/4\) let \(f=\mathbf1_{(1-d,1]}(E')\) and \(g=\mathbf1_{(1-4u,1]}(\operatorname{Re}z)\).
These commute since \(z\) commutes with \(H\).
Using the preceding estimate for \(I-f\) and \(\langle(1-\operatorname{Re}z)\xi,\xi\rangle\le u\) for \(I-g\) gives
\[
          \|(I-fg)\xi\|^2
           \le 2\sqrt{2u}/d+1/4 .
\]
Thus \(fg\) is injective on the range of \(R_u\) at small \(u\).
Polar decomposition gives \(\mathrm t(R_u)\le\mathrm t(f)p(4u)\).
Divide by \(p(u)\), use \(p(4u)/p(u)\rightarrow2\) and then let \(d\downarrow0\).
The operator \(E'\) has no spectral mass at one by construction, proving (6).

### The least rational failure

If [A0001](../tasks/Yin_T_A0001_v1.md#contract) fails, [C1986](../claims/Yin_C_A1986_v1.md#decision-reviewed-several-parameters) supplies a rational failure on a finite direct power by taking one parameter for each nonrational coefficient.
Minimize the sum of the two matrix sizes among rational failures on all torsion-free groups, then minimize the number of terms counted separately in all entries.
The deletion argument of [C892](../claims/Yin_C_A0892_v1.md#the-size-of-the-witness) uses only rational submatrices to give a square matrix \(B\) of size \(n\), with
\[
                  P=\pi_{\ker B},\qquad 0<a=\mathrm t(P)<1 .
\]
In each row multiply on the left by the inverse of one of its labels, so that each row uses the identity.
Use as \(G\) the subgroup generated by the remaining labels.
These operations preserve the full kernel up to restriction to the subgroup and preserve the two minima.
This choice by number of terms is important.
The free multipliers of C1992 preserve size and rank but can increase the number of terms.

For **every** proper subgroup \(H<G\) we have
\[
         \ker E_H(B^*B)=0,\qquad \mathbf1_{\{1\}}(E_H P)=0.          \tag{7}
\]
In fact write \(B=\sum_{vH} v B_v\) with \(B_v\) over \(\mathbb QH\), using one representative of each occupied left coset.
Then \(E_H(B^*B)=\sum B_v^*B_v\).
Some row splits over at least two cosets by the normalization and generation.
Replace that row in \(B\) by any one of its nonempty coset pieces, retaining the group labels.
All resulting matrices have integer rank by the second minimum.
The unchanged \(n-1\) rows have rank \(n-1\) since their rank is integral and at least \(n-a-1>n-2\).
At least one replacement is full rank, since otherwise all pieces would vanish on the kernel of the unchanged rows, contradicting the rank of \(B\).
For \(n=1\) the unchanged list is empty and the same reasoning applies.
A vector killed by every \(B_v\) is killed by that full rank replacement.
This proves the first assertion, a rational version of the row argument in [C1964](../claims/Yin_C_A1964_v1.md#recovering-all-entries-on-the-original-support).
For the second, the projection \(\pi_H\) in (6) with \(F=P\) lies under \(P\).
It is over \(H\), so \(B^*B\pi_H=0\) implies \(E_H(B^*B)\pi_H=0\).
Thus the coefficient in (6) jumps from zero for all proper \(H\) to \(a\) for \(H=G\).

### The same jump on finite input matrices

This jump can be read without using \(P\) to form the test operator.
Choose an integer \(L>\|B\|^2\) and put
\[
                  R=(I-B^*B/L)^d,\qquad \mathrm t(R^2)<1           \tag{8}
\]
for a sufficiently large integer \(d\).
Such \(d\) exist since \(\mathrm t(R^2)\rightarrow a\).
The strict inequality can be tested using finite coefficients.
The positive contraction \(R\) satisfies \(\pi_{\ker(I-R)}=P\).
The matrix \(A=I-R\) in (1) now has \(Y=I\) as witness of the first test.

Consider the power series on the actual groups
\[
 \begin{split}
   a_k(H)&=\|(zR)^k\|_{2,\Gamma_H}^2,\\
   J_H(r)&=\|(I-rzR)^{-1}\|_{2,\Gamma_H}^2
                        =\sum_{k\ge0} r^{2k} a_k(H),\qquad 0<r<1 .
 \end{split}                                                         \tag{9}
\]
The inverse converges by the norm geometric series and the powers are orthogonal by their \(z\)-exponent.
For \(T=E_H R\), \(S=E_H(R^2)\), we have the following estimates for every subgroup, including \(G\).
\[
 \begin{split}
 \tfrac12\mathrm t((I-r^2 T)^{-1})
   &\le \mathrm t((I-r^2 T^2)^{-1})\le J_H(r)\\
   &\le \mathrm t((I-r^2 S)^{-1})
    \le \mathrm t((I-r^2 T)^{-1}).                                  \tag{10}
 \end{split}
\]

To prove them, on \(M_n(\mathcal N(H))\) use the positive map
\[
                      \Phi(X)=E_H(R X R).
\]
Then \(a_k(H)=\mathrm t(\Phi^k(I))\).
Indeed \((zR)^k=z^k R_{k-1}\cdots R_0\) with \(R_j=z^{-j}Rz^j\).
In the product with its adjoint, replace the innermost \(R_{k-1}^2\) by \(S\) under the trace, then replace \(R_{k-2} S R_{k-2}\) by \(\Phi(S)\), and continue.
Here the conjugate groups \(z^{-j}Gz^j\) are free with amalgamation over \(H\).
For a product of letters from outside \(H\) with neighboring indices distinct, its expansion has nonzero powers of \(z\) between the letters.
In the free kernel the successive powers have distinct neighboring subscripts, since multiplication of a prefix by the next letter outside \(H\) changes its coset.
Thus it cannot lie in \(H\), also when one or both outer powers are absent.
For just one letter with both powers absent this is immediate in \(G\).
This gives the centered product rule by linearity, and the trace replacement follows by reducing products in the other copies into a sum of an \(H\) term and centered alternating words.
All products for a fixed \(k\) have finite support.

For \(X\ge0\), expansion around \(T\) gives \(\Phi(X)\ge TXT\) by positivity of \(E_H((R-T)X(R-T))\).
Iteration gives \(a_k(H)\ge\mathrm t(T^{2k})\).
On the trace Hilbert space of the subgroup matrix algebra, \(\Phi\) is a positive selfadjoint contraction since
\[
                \langle X,\Phi(X)\rangle
                         =\|R^{1/2} X R^{1/2}\|_2^2 .
\]
It is bounded above there by \(\mathcal L(X)=(SX+XS)/2\), because the difference of the quadratic forms is \(\|RX-XR\|_2^2/2\).
The computations on bounded matrices extend by density.
Taking the inverse of \(I-r^2\Phi\) and comparing with \(I-r^2\mathcal L\) thus gives
\[
       J_H(r)=\langle I,(I-r^2\Phi)^{-1}I\rangle
            \le\langle I,(I-r^2\mathcal L)^{-1}I\rangle
            =\mathrm t((I-r^2 S)^{-1}) .
\]
The remaining comparisons use \(S\le T\) and \(1-r^2 x^2\le2(1-r^2 x)\) for \(0\le x\le1\).
This proves (10).

In particular, \(a_k(H)\) decreases since \(\Phi(I)\le I\) and \(\Phi\) preserves the order of matrices.
The limit equals \(\lim_{r\uparrow1}(1-r^2)J_H(r)\) by splitting off any finite prefix of the series.
The upper and lower bounds with \(T\) and \(T^2\) give the same limit by bounded convergence.
Also
\[
 L^{-1} E_H(B^*B)\le I-T\le d L^{-1} E_H(B^*B)
\]
by scalar spectral calculus before expectation.
Consequently
\[
     \lim_{k\rightarrow\infty}a_k(H)
       =\lim_{r\uparrow1}(1-r^2)J_H(r)
       =\dim_H\ker E_H(B^*B)
       =\begin{cases}
           0,& H<G,\\
           a,& H=G .
         \end{cases}                                                \tag{11}
\]
Here the residue means this radial limit, with no assertion of a meromorphic extension.
At the trivial subgroup \(a_k(\{e\})\le n\,\mathrm t(R^2)^k\), since \(\Phi(I)=E_{\{e\}}(R^2)\le\mathrm t(R^2)I\).
For a general proper \(H\), (10) gives bounds in terms of the coset pieces in (7) even without a spectral gap.

### What is left when one commutator is imposed

Take an inclusion-minimal finite generating subset of the normalized labels, remove one element \(s\) and let \(H\) be generated by the others.
Then \(H\) is proper and \(G=\langle H,s\rangle\).
Neither a splitting of \(G\) nor an image of \(G\) in an approximation class is required, in particular on the groups considered in [C1359 v2](../claims/Yin_C_A1359_v2.md#consequences).
Let \(N_0=\ker(\pi:\Gamma_H\rightarrow\Gamma_G)\), the normal closure of \([z,s]\).
For \(U_k=(zR)^k\) in the source define
\[
       c_k(v)=\operatorname{Tr}_n\big((U_kU_k^*)_v\big),\qquad v\in N_0 ,
\]
using matrix Fourier coefficients.
Taking the identity coefficient after the quotient gives
\[
 \sum_{v\in N_0\setminus\{e\}} c_k(v)
                  =\mathrm t(R^{2k})-a_k(H),\qquad
       |c_k(v)|\le a_k(H).                                           \tag{12}
\]
The bound is trace Cauchy–Schwarz against a translate of \(U_k\).
Each sum is finite.
Every individual term goes to zero uniformly in the choice of \(v\), although their sum would tend to \(a>0\).

Thus to exclude A0001 failures it suffices to rule out a positive limit in (12) for rational positive contractions \(R\) with \(\mathrm t(R^2)<1\), \(G\) torsion-free, \(H<G\), \(G=\langle H,s\rangle\) and \(I-E_H R\) injective.
Conversely, a positive limit under those hypotheses gives a failure directly on \(I-R\).
Indeed the argument for (9)–(10) only uses positivity and contractivity of \(R\), so \(a_k(H)\rightarrow0\), while \(\lim_k\mathrm t(R^{2k})=\dim_G\ker(I-R)\le\mathrm t(R^2)<1\).
To use the full support minimum, one can retain (8) and the absence of a kernel on every proper subgroup in (7).
This is an equivalent obstruction, with the hard step of controlling a signed sum in a free normal subgroup still open.

### The absolute sum fails even after grouping displacements

Take \(G=\langle g\rangle\cong\mathbb Z\), \(H=\{e\}\) and
\[
  R=1-\tfrac1{16}(1-g)^2(1-g^{-1})^2
   =\tfrac58+\tfrac14(g+g^{-1})-\tfrac1{16}(g^2+g^{-2}).
\]
Its Fourier function is \(1-\sin^4(t/2)\).
It is a positive contraction with \(\tau(R^2)=67/128<1\), and \(I-R\) is injective.
The source is free on \(z,g\).
For \(k\ge2\) one has
\[
        \sum_{v\in N_0\setminus\{e\}} |c_k(v)|
           \ \ge\ 16^{-4}\,
                \frac{(5/4)^{2(k-2)}}{4(k-2)+1}.                    \tag{13}
\]

In fact a word in \(U_k\) is \(w(i)=z g^{i_1}\cdots z g^{i_k}\) for \(i_\ell\in\{-2,-1,0,1,2\}\).
In \(w(i)w(j)^{-1}\) take
\[
  (i_{k-1},i_k)=(-2,2),\qquad
  (j_{k-1},j_k)=(2,-2)
\]
and require the sums of the first \(k-2\) indices to be the same.
The image in the quotient is the identity.
In the source there are \(k\) positive \(z\)'s followed by \(k\) negative ones, separated at the change of sign by \(g^4\).
This determines the last two exponents \(i_k=2,\ j_k=-2\) uniquely.
The other exponents on the two sides can be read separately by expanding each run of \(z\)'s into individual letters with intervening zero exponents.
A pair with \(i_k=j_k\) would have a cancellation and cannot contribute.
Thus each such coefficient of \(U_kU_k^*\) has just one contribution and is away from the identity.
Replace the coefficients of \(R\) by their absolute values to obtain the Laurent polynomial \(R_+\).
Summing these absolute contributions gives \(16^{-4}\|R_+^{k-2}\|_2^2\).
The coefficient sum of this power is \((5/4)^{k-2}\), on at most \(4(k-2)+1\) powers of \(g\).
This proves (13) by Cauchy–Schwarz.
In contrast, the signed sum in (12) tends to zero.
The use of nonnegative walks in [C1886](../claims/Yin_C_A1886_v1.md#statement) does not give a majorant of admissible growth here.

Even a bound on \(J_G(r)\) as \(r\uparrow1\) would be too strong for a full rank input.
For \(R_0=(2+g+g^{-1})/4\), the source terms are \((3/8)^k\) and \(I-R_0\) is injective.
But in the quotient \(\tau(R_0^{2k})=\binom{4k}{2k}/16^k\), whose sum diverges since the central binomial coefficient is the largest of the \(4k+1\) coefficients.
Finally if torsion is allowed, take \(G=\langle g:g^2=e\rangle\), \(H=\{e\}\), \(R=(1-g)/2\).
Then \(a_k(H)=2^{-k}\) and \(\tau(R^{2k})=1/2\) for \(k\ge1\).
The order and transfer calculations alone therefore cannot rule out the jump.

### A question about signed cancellation

One possible test uses the individual free generators \(z_{gH}\) before passing to the quotient.
Expand \(R=\sum_x R_x x\).
For a length \(k\) path \(x=(x_1,\ldots,x_k)\) write \(p_0(x)=e\), \(p_i(x)=x_1\cdots x_i\) and \(W(x)=R_{x_1}\cdots R_{x_k}\).
Its free word has the letters \(z_{p_i(x)H}\), \(0\le i<k\), in order, and its final \(G\) coordinate is \(p_k(x)\).
For a set \(J\subseteq\{1,\ldots,k-1\}\) let \(C_k(J)\) sum
\(\operatorname{Tr}_n(W(x)W(y)^*)\)
over pairs with the same final coordinate and with \(p_i(x)H=p_i(y)H\) for \(i\in J\).
This combines signs **before** estimating the sum.
It is nonnegative since it is a sum of squares over the prescribed records.
The two extremes are \(C_k(\varnothing)=\mathrm t(R^{2k})\) and \(C_k(\{1,\ldots,k-1\})=a_k(H)\).

In fact **arbitrarily spaced** records give
\[
   C_k(J)\le \mathrm t(\mathbf1_{(1-\delta,1]}(S))
                             +n(1-\delta)^{|J|+1},
           \qquad 0<\delta<1 .                                      \tag{14}
\]
To see this, split the path at \(J\) into consecutive lengths \(l_1,\ldots,l_m\), so \(m=|J|+1\).
Multiplying the unrestricted steps within each piece replaces its matrix by \(R^{l_i}\).
The record test is equality of free words for
\(z R^{l_1} z R^{l_2}\cdots z R^{l_m}\)
with the same final coordinate.
Thus the calculation in (9) gives the trace of successive maps \(X\mapsto E_H(R^{l_i} X R^{l_i})\) starting from \(I\) in the order \(i=1,\ldots,m\).
Every intermediate \(X\) satisfies \(0\le X\le I\).
The next trace is
\[
   \mathrm t(X E_H(R^{2l_i}))\le\mathrm t(XS)
     \le(1-\delta)\mathrm t(X)
                   +\delta\,\mathrm t(\mathbf1_{(1-\delta,1]}(S)).
\]
Iteration proves (14).
Under (7)–(8), \(I-S\) is injective by \(S\le T\), so this bound tends uniformly to zero as the number of records tends to infinity, by first fixing \(\delta\) and then taking it to zero.

Average \(C_k(J)\) over independent retention of every record with probability \(p\), calling the result \(F_k(p)\).
This is a finite polynomial weighting a pair by \((1-p)^d\), where \(d\) counts its distinct times of disagreement.
By (14), \(F_k(p_k)\rightarrow0\) whenever \(k p_k\rightarrow\infty\), since the average of the second term is \(n(1-\delta)(1-p_k\delta)^{k-1}\).
The transition can already occur when the expected number of records stays bounded.
In fact, on the trace Hilbert space of \(M_n(\mathcal N(G))\) set
\[
                \mathcal V(X)=PXP,\qquad
                \mathcal T=\mathcal V E_H\mathcal V .
\]
Both \(\mathcal V\) and \(E_H\) are orthogonal projections on this space, so \(\mathcal T\) is a positive contraction.
For fixed \(s\ge0\),
\[
        \lim_{k\rightarrow\infty}F_k(s/k)
           =\langle P,\exp(-s(I-\mathcal T))P\rangle .                \tag{15}
\]
Indeed, conditional on exactly \(j\) retained times, the subset is uniform.
For fixed \(j\), the smallest of the \(j+1\) gaps tends to infinity in probability, since a gap at most \(b\) requires a point within \(b\) of an endpoint or a pair at distance at most \(b\), an event of probability \(O_j(b/k)\).
In the calculation of \(C_k(J)\) above, multiplication on both sides by \(R^{l_i}\) thus converges to \(\mathcal V\) on each fixed Hilbert space vector, by spectral calculus.
For \(X\in M_n(\mathcal N(G))\), the difference in trace Hilbert space norm is at most \(2\|X\|\|R^{l_i}-P\|_2\rightarrow0\), and contractivity gives the extension by density.
There are only \(j+1\) factors, all contractive, so the scalar product with \(I\) tends in probability to \(\langle P,\mathcal T^j P\rangle\).
The bound \(n\) gives convergence of these conditional averages.
The binomial probabilities tend to \(e^{-s}s^j/j!\), with uniformly small tails by the mean bound \(s\).
This proves (15).

At \(s=0\) the value in (15) is \(a\).
Its negative derivative there is
\[
       a-\|E_H P\|_2^2
           =\sum_{g\notin H}\|P_g\|_{\rm HS}^2 ,
\]
where \(P_g\) is the matrix Fourier coefficient.
This is the mass outside \(H\) in the Laplacian of [C1893 (1)](../claims/Yin_C_A1893_v1.md#statement).
It is positive at the putative failure by (7), since otherwise \(P=E_H P\).
In particular (15) resolves the transition at each fixed \(s\) using only the kernel and its conditional expectation.
This calculation cannot force \(a=0\).

The remaining question is whether torsion-freeness and the support minimum imply
\[
          \lim_{p\downarrow0}\limsup_{k\rightarrow\infty}
                         |F_k(0)-F_k(p)|=0
\]
by retaining cancellations between paths at **different** coset records.
For a test directly on finite sums, one could seek a sequence \(k_i\rightarrow\infty\) along which \(-F'_{k_i}(0)=o(k_i)\).
This would suffice because differentiating the finite retention average gives
\[
   -F_k'(0)=(k-1)C_k(\varnothing)-\sum_{i=1}^{k-1} C_k(\{i\}),
\]
and the argument for one uniformly chosen record gives \(-F_k'(0)/k\rightarrow a-\|E_H P\|_2^2\).
Equivalently, the single-record formula gives the signed sum
\[
     -F_k'(0)=\sum_{i=1}^{k-1}\sum_{g\notin H}
       \operatorname{Tr}_n\big((R^{2i})_g^*(R^{2(k-i)})_g\big).
\]
Indeed \(C_k(\{i\})=\mathrm t(E_H(R^{2i})E_H(R^{2(k-i)}))\), and the unrestricted trace has all the same summands, including those outside \(H\).
The missing bound would have to exploit the signed weights of paths with a mismatched prefix at the selected time and the same final point.
It is still equivalent to excluding the failure in the minimal situation.
The involution above fails it, and (13) rules out proving vanishing in (12) by summing absolute errors over \(N_0\).
Even faster decay at positive retention by itself would leave precisely the same difficulty.

### Varying the subgroup at every record

There is a stronger estimate allowing different subgroups \(H_i\), \(1\le i<m\), in the \(m-1\) successive records.
The subgroup at each position is fixed before comparing the paths.
Keep the same endpoints and path weights, writing \(C\) for the resulting sum.
With \(S_i=E_{H_i}(R^2)\), for every choice of positive gaps \(l_1,\ldots,l_m\) and \(m\ge2\) we have
\[
             0\le C\le\prod_{i=1}^{m-1}
                           \mathrm t(S_i^m)^{1/(m-1)} .              \tag{16}
\]
In particular at the minimum of (7) and with (8), the convergence to zero is uniform even over all such lists of proper subgroups.
Indeed each \(S_i\) takes just finitely many possible values inside \(M_n(\mathcal N(G))\), since \(R^2\) has finite support.
Each such value has zero spectral mass at one, so even the maximum of the corresponding \(\mathrm t(S_i^m)\) tends to zero.
With a common \(H\) and gaps all one, (16) and the lower bound in the proof of (10) in particular give
\[
                    \mathrm t(T^{2k})\le a_k(H)\le \mathrm t(S^k)
\]
at every \(k\ge1\), with the upper bound an equality when \(k=1\).

Write \(E_i=E_{H_i}\), with \(E_0,E_m\) the identity, and put \(\mathcal A_i(X)=R^{l_i} X R^{l_i}\).
For \(X_0=I\) define \(X_i=E_i\mathcal A_i(X_{i-1})\).
Then \(C=\mathrm t(X_m)\).
In fact after the \(i\)-th gap the Fourier site is \(p_{l_1+\cdots+l_i}(x)^{-1}p_{l_1+\cdots+l_i}(y)\).
A pair of steps \(x',y'\) updates a site \(v\) to \(x'^{-1}v y'\) with matrix coefficient multiplied on the left by \(R_{x'}^*\) and on the right by \(R_{y'}\), since \(R=R^*\).
The expectation retains exactly the desired records.
This computes the endpoint sum with the two paths interchanged, which leaves it unchanged.

Here is the trace estimate used in this iteration.
On a finite tracial algebra with trace \(\mathrm t\), let \(\Phi\) be a bounded positive map with positive trace adjoint \(\Phi^*\) on the algebra.
For bounded positive \(X,Y\), and \(\alpha,\beta>0\) with \(\alpha+\beta=1\),
\[
 \mathrm t(Y\Phi(X))\le
 \mathrm t(X^{1/\alpha}\Phi^*(I))^\alpha
 \mathrm t(Y^{1/\beta}\Phi(I))^\beta .                               \tag{17}
\]
For finite spectral sums use the positive weights \(\mathrm t(q\Phi(p))\) for the spectral projections \(p,q\) of \(X,Y\), respectively.
The scalar Hölder inequality on these weights gives (17).
Approximation in norm proves it as stated.
The identity map gives the two-factor trace Hölder inequality for positive inputs.
In particular \(\|U\|_p=\mathrm t(U^p)^{1/p}\) for \(U\ge0\), \(1<p<\infty\), is the supremum of \(\mathrm t(U Y)\) over positive \(Y\) of conjugate norm at most one, attained for \(U\ne0\) by scaling \(U^{p-1}\).
These norms are monotone on positive elements.

Use \(\Phi=E_i\mathcal A_i E_{i-1}\) and put \(S_0=S_m=R^2\).
Then \(\Phi(I)\le S_i\), \(\Phi^*(I)\le S_{i-1}\).
For \(1<i<m\), set \(\alpha=(i-1)/(m-1)\) and \(\beta=(m-i)/(m-1)\).
Apply (17), and then the two-factor bound to each marginal using exponents \(m/(m-1)\) and \(m\).
Taking the supremum over \(Y\) of norm at most one in exponent \(m/(m-i)\) gives
\[
       \|X_i\|_{m/i}
       \le \|X_{i-1}\|_{m/(i-1)}
                  \|S_{i-1}\|_m^\alpha\|S_i\|_m^\beta .
\]
At the first step \(\|X_1\|_m\le\|S_1\|_m\).
At the last step \(\mathrm t(X_m)\le\|X_{m-1}\|_{m/(m-1)}\|S_{m-1}\|_m\).
Each interior index \(j\) contributes its norm of \(S_j\) with total exponent \((m-j+j)/(m-1)\), including when \(m=2\).
This gives (16).

Thus even estimates uniform over these subgroup choices do not control the sum with the records erased.
For example (16) still holds in the involution example where imposing the commutator gives a positive jump.
The bound sought after (15) concerns cancellation between distinct records.

## Current assessment

[Selected decision](#decision-reviewed-commuting-shift)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:08 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sign test, cyclic trace limitation, concentration and exact subgroup component, minimal rational failure, radial criterion, absolute sum, fixed and changing records and the critical probability. |
| argument | [Argument](#argument) | All proofs (1)–(17), the three examples after (12), the limits and the signs in the derivative. |
| dependency | [C1997](Yin_C_A1997_v1.md#decision-reviewed-cyclic-inverses) | Cyclic extension for matrices of prescribed regular rank, including the example from an involution. |
| dependency | [C150](Yin_C_A0150_v1.md#decision-free-copies) | The subgroup expectation in the two-coordinate example over the two-torus. |
| dependency | [C1986](Yin_C_A1986_v1.md#decision-reviewed-several-parameters) | From a nonintegral complex rank to a rational failure in a torsion-free group. |
| dependency | [C892](Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | The deletion argument for the shape and nullity interval of the least witness, applied only to rational submatrices. |
| dependency | [C1893](Yin_C_A1893_v1.md#decision-reviewed-diagonal-products) | Identification with the coefficients in (1) there. |
| support | [C1992](Yin_C_A1992_v1.md#decision-reviewed-formal-inverses) | Earlier formal trace comparison. |
| support | [C1964](Yin_C_A1964_v1.md#recovering-all-entries-on-the-original-support) | Related minimal row argument, proved here over the rationals. |
| support | [C1359 v2](Yin_C_A1359_v2.md#consequences) | Scope of groups without approximation hypotheses. |
| support | [C1886](Yin_C_A1886_v1.md#statement) | Contrast with nonnegative paths. |

### Decision reviewed-commuting-shift

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:14 |
| status | proved |
| reason | I accept the proof, with the subgroup expectation in (15) understood as the operator on the full trace Hilbert space. Even the uniform estimate with changing subgroups does not resolve cancellation on removing the records. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sign test, cyclic trace limitation, concentration and exact subgroup component, minimal rational failure, radial criterion, absolute sum, fixed and changing records and the critical probability. |
| argument | [Argument](#argument) | All proofs (1)–(17), the three examples after (12), the limits and the signs in the derivative. |
| dependency | [C1997](Yin_C_A1997_v1.md#decision-reviewed-cyclic-inverses) | Cyclic extension for matrices of prescribed regular rank, including the example from an involution. |
| dependency | [C150](Yin_C_A0150_v1.md#decision-free-copies) | The subgroup expectation in the two-coordinate example over the two-torus. |
| dependency | [C1986](Yin_C_A1986_v1.md#decision-reviewed-several-parameters) | From a nonintegral complex rank to a rational failure in a torsion-free group. |
| dependency | [C892](Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | The deletion argument for the shape and nullity interval of the least witness, applied only to rational submatrices. |
| dependency | [C1893](Yin_C_A1893_v1.md#decision-reviewed-diagonal-products) | Identification with the coefficients in (1) there. |
| support | [C1992](Yin_C_A1992_v1.md#decision-reviewed-formal-inverses) | Earlier formal trace comparison. |
| support | [C1964](Yin_C_A1964_v1.md#recovering-all-entries-on-the-original-support) | Related minimal row argument, proved here over the rationals. |
| support | [C1359 v2](Yin_C_A1359_v2.md#consequences) | Scope of groups without approximation hypotheses. |
| support | [C1886](Yin_C_A1886_v1.md#statement) | Contrast with nonnegative paths. |
| review | [R1968](../audits/reviews/Yin_R_A1968_v1.md#finding) | Independent review through (17), the three examples, derivative and all the stated uses of the inputs. |
