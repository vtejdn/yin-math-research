---
author: Yin
---
# Rank distance from the conditional expectation of an integral kernel projection

How accurately can finite equations over a group recover a diagonal entry of a kernel projection after averaging out a central cyclic factor?
We exhibit a single integral row for which each element of the complex regular closure differs from this average on every nonzero vector in its domain.
The same separation holds for an injective average with divergent negative logarithm.
We prove a rank bound that also rules out monic polynomial equations with coefficients in the rank closure.

This project deduction was developed for Yin by a delegated researcher on 21 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract).
We use the [two lengths in C1079](Yin_C_A1079_v1.md#matching-two-lengths) and keep track of the norms of the auxiliary coordinates.
For the rank bound we use finite boxes of shifts and condition on all but a sparse set of lamp columns.

## Statement

Let
\[
  H=(C_2\wr\mathbb Z)\times(C_2\wr\mathbb Z^2)\times\langle v\rangle,
  \qquad G=H\times\langle z\rangle
\]
with restricted wreath products and infinite cyclic factors.
Let \(A\) be the subgroup of all lamps in \(H\).
Write \(s_1\) for the shift on the first line and \(s_2,u\) for the vertical and horizontal shifts on the plane.
Let \(S_i\) be the averaging projection of the origin lamp in the respective factor, \(i=1,2\).
Use left convolution, group trace \(\tau\), its sum \(\mathrm t\) on matrix diagonals, and the [omitted-zero logarithm](../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions) \(\mathcal P\).
Let \(\mathbb E_H\) take the constant Fourier coefficient in \(z\), also entrywise on matrices.
Use \(r\) for the trace of the range projection and the closed operations on affiliated matrices.

For a group \(J\) and \(F=\mathbb Q,\mathbb C\), let \(R_F(J)\) be the actual regular closure of \(FJ\) in \(L^0(\mathcal N(J))\) and \(E_F(J)\) its closure for the distance \(r(X-Y)\), as in [C725](Yin_C_A0725_v1.md#statement).
For an integral matrix \(T\) over \(G\) write
\[
          \Pi_T=\pi_{\ker T},\qquad B_T=\mathbb E_H((\Pi_T)_{11}).
\]

### Two integral systems

Take the single row \(T_0=[2-uz,-2S_2]\).
There is also a finite integral matrix \(T_*\) with 25 columns such that \(B_0=B_{T_0}\) and \(B_*=B_{T_*}\) both belong to \(\mathcal N(A)\), have atomless spectral distributions and satisfy
\[
       r(B_0-Y)=r(B_*-Y)=1\qquad(Y\in E_{\mathbb C}(H)).             \tag{1}
\]
Both averages are injective.
Their logarithms satisfy
\[
     \mathcal P_H(B_0)>-\infty,\qquad
     \mathcal P_H(B_*)=\mathcal P_H(\mathbb E_H(\Pi_{T_*}))=-\infty .
                                                                        \tag{2}
\]
The full matrix \(\mathbb E_H(\Pi_{T_*})\) is injective as well.
All integral matrices on these groups have nonnegative omitted-zero logarithm by [C1079](Yin_C_A1079_v1.md#conditional-expectation-along-a-central-cyclic-factor).
The divergence in (2) occurs after taking the expectation.

### Two averages from the same marker

View the translates \(s_i^{-a}S_i s_i^a\), \(a\in\mathbb Z\), as bits on a line, with a one denoting an open edge from \(a\) to \(a+1\).
Let \(q_j,f_j\) indicate on lines one and two, respectively, the word with zeros at \(-1,j\) and ones at \(0,\ldots,j-1\), for \(j\ge0\).
Put \(L_i=1-s_iS_i s_i^{-1}\), so \(\sum_j q_j=L_1\) and \(\sum_j f_j=L_2\) up to null events.
Use the [original marker and range projection of C1079](Yin_C_A1079_v1.md#the-scalar-projection-and-the-full-kernel),
\[
 \begin{aligned}
   R&=1-L_1+\sum_{j\ge0}q_j f_j,\qquad V=1-uz/2,\\
   Y_R&=V^{-1}R,\qquad P=\pi_{\overline{\operatorname{im}Y_R}},\qquad
   X=\mathbb E_H(Y_RY_R^*).
 \end{aligned}
\]
Then
\[
 \boxed{\quad \mathbb E_H(P)\in E_{\mathbb Q}(A)\setminus R_{\mathbb Q}(H),
    \qquad \inf_{Y\in E_{\mathbb C}(H)} r(X-Y)=\tfrac12 .\quad}        \tag{3}
\]
Thus the comparison of these two positive averages by constant factors in C1079 does not preserve rank approximation.

### Polynomial rank bound

For \(B=B_0,B_*,X\), respectively, take \(F_B=1,1,L_1\).
Write \(B_k=BI_k\), \(F_{B,k}=F_BI_k\).
For \(d,k\ge1\) and \(M\in M_k(E_{\mathbb C}(H))\) one has
\[
   \boxed{\quad
     r\left(M B_k^d+\sum_{\ell<d}\sum
              M_0 B_k M_1 \cdots B_k M_\ell\right)
                 \ \ge\ r(M F_{B,k}) .\quad}                         \tag{4}
\]
The inner sums are finite, with \(0\le\ell<d\) occurrences of \(B_k\) per term and arbitrary coefficients in \(M_k(E_{\mathbb C}(H))\) that may vary from term to term.
In particular for \(B_0,B_*\) every such monic polynomial is injective.
No polynomial with a nonzero leading coefficient on the left and lower terms as in (4) can vanish at either average.
The bound is attained with zero lower terms for these two averages and with constant term \(-(4/3)^d M\) for \(X\).

Here is a consequence for a finite system over \(\mathbb CH\) with arbitrary auxiliary columns.
Consider
\[
                 \sum_{j=0}^d U_j x_j + Wt=0,\qquad
                 x_j=B_k^j x ,\qquad d\ge1 ,
\]
where \(x\) has height \(k\) and \(t\) is free.
On affiliated columns the space of initial values \(x\) admitting such a \(t\) has dimension at most
\[
                 k-r\big((I-WW^\dagger)U_d F_{B,k}\big),              \tag{4'}
\]
where dimension is the trace of the projection onto the solution space and the dagger is the relative inverse.
If the system before substitution determines \(x_d\) uniquely whenever the earlier coordinates are fixed and a solution exists, then \(B_0,B_*\) admit only \(x=0\) after substitution.
In particular no such finite system specifying a single output can agree with either graph even on one nonzero input.

## Argument

### Diagonal entries from graph equations

For a positive contraction \(K\in\mathcal N(A)\) put
\[
 \begin{aligned}
        D_K&=V^{-1}K(V^{-1})^*,\\
        X_K&=\mathbb E_H(D_K)=\sum_{m\ge0}4^{-m}u^mKu^{-m},\\
        B(K)&=\mathbb E_H\big(1-V^*(VV^*+K)^{-1}V\big)
              =\mathbb E_H\big(D_K(1+D_K)^{-1}\big).
 \end{aligned}                                                         \tag{5}
\]
The series comes from equal powers of \(z\) in the two norm convergent expansions.
The last equality follows by factoring \(VV^*+K=V(1+D_K)V^*\).
In particular \(X=X_R\), and \(\|V^{-1}\|\le2\) gives
\[
                       X_K/5\le B(K)\le X_K .                         \tag{6}
\]

Suppose the auxiliary vector \(b\) ranges over a closed subspace with projection \(Q\), and the first coordinate equals \(V^{-1}Cb\) for a bounded row \(C\) with \(CQC^*=K\).
The projection on this graph has first diagonal entry \(D_K(1+D_K)^{-1}\).
Indeed the graph map from that subspace is the column with entries \(U=V^{-1}C\) restricted to the subspace and the inclusion.
Its Gram operator is \(1+U^*U\) there, and the first diagonal entry of the projection is \(U(1+U^*U)^{-1}U^*\).
For \(T_0\) we get \(B_0=B(S_2)\).
The first \(m\ge0\) with \(u^m S_2u^{-m}=1\) in a lamp configuration has geometric law with probabilities \(2^{-m-1}\).
Since \(X_{S_2}\ge4^{-m}\) there, (6) proves injectivity and the finite logarithm for \(B_0\).

### The auxiliary coordinates for two matching lengths

For \(\sigma=0,1\) take \(S_1^0=S_1,\ S_1^1=1-S_1\) as two choices of the first bit, and \(S_2^\sigma=S_2\) in both cases.
Here superscripts label choices.
Define \(L_i^\sigma\) and \(q_j^\sigma\) with these bits in place of the original ones.
The events \(q_j^\sigma\) together partition the first lamp space up to a null set, since the incoming bit is closed in exactly one choice and the run then ends almost surely.
Each \(q_j^\sigma\) and each \(f_j\) has probability \(p_j=2^{-j-2}\).

Use a column \(t\) of twelve coordinates, six for each \(\sigma\).
For a fixed choice suppress the superscript on the coordinates \(x,y,w_1,w_2,r_1,r_2\).
Let \(Lt=0\) consist of the following equations for both choices and \(i=1,2\),
\[
 \begin{aligned}
       L_i^\sigma x&=x,\qquad L_i^\sigma y=y,\\
       (1-s_iS_i^\sigma v)w_i&=x,\qquad
       (1-s_iS_i^\sigma)r_i=y,\\
       (1-S_i^\sigma)(w_i-r_i)&=0 .
 \end{aligned}                                                         \tag{7}
\]
Let \(Ct=x^0+x^1\).
We claim that
\[
                C\pi_{\ker L}C^*
                 =\sum_{\sigma,j}\frac{q_j^\sigma f_j}{4j+6}.        \tag{8}
\]

To see this, consider first one line and decompose its first sites by the run length \(j\).
The [endpoint calculation of C563 (7)–(8)](Yin_C_A0563_v1.md#reading-lengths-and-moving-a-marker) applies to either choice of bits.
On a run of \(j\) open edges the solution for \(w_i\) consists of the \(j+1\) translates of the first-site input \(x\) by \((s_iS_i^\sigma v)^a\), \(0\le a\le j\).
For \(r_i\) the same formula uses \(y\) without \(v\).
There are no homogeneous solutions, since the intervals are almost surely finite.
At the last site the common translation from the first site is isometric, so equality there gives \(y=v^j x\) on the first sites of length \(j\).
The length projections of the two lines commute with one another and with \(v\).
On \(q_j^\sigma f_l\) this forces \((v^j-v^l)x=0\), hence \(x=0\) if \(j\ne l\), by the bilateral shift on the independent cyclic factor.

On \(q_j^\sigma f_j\) every first input \(x\) yields the indicated solution.
The squared norm of the six coordinates is exactly
\[
                     (2+4(j+1))\|x\|^2=(4j+6)\|x\|^2 .
\]
Indeed on each line the translates for distinct pairs of run length and offset are orthogonal, since a site determines both its interval and its offset.
The same orthogonality makes the solutions for distinct \(j\) orthogonal.
Every Hilbert space solution is their orthogonal sum, since the finite interval formulas determine each coordinate and truncation in \(j\) converges in squared norm.
The choices of \(\sigma\) use separate coordinates.
Normalizing these maps from \(q_j^\sigma f_j\) into \(\ker L\) gives (8) by applying \(C\) to each map and multiplying by its adjoint.

Use variables \((a,b,c)\) of sizes \(1,12,12\) and impose
\[
                   t=b+zc,\qquad Lt=0,\qquad Va=Ct .                 \tag{9}
\]
Substitute for \(t\) and clear the denominators to obtain \(T_*\) over \(\mathbb ZG\).
For \(W=[I,zI]\) we have \(WW^*=2I\).
If \(Q=\pi_{\ker(LW)}\), then \(WQW^*=2\pi_{\ker L}\), since \(W/\sqrt2\) maps the orthogonal complement of its kernel unitarily onto the target.
Consequently (5) and the graph calculation with row \(CW\) give
\[
            B_*=B(K_*),\qquad
            K_*=\sum_{\sigma,j}\frac{q_j^\sigma f_j}{2j+3} .          \tag{10}
\]
Thus the added coordinates change the weights in the diagonal entry by a specified factor.

Conditional on \(q_j^\sigma\), the nonzero values of \(u^m K_*u^{-m}\) occur independently at each horizontal position with probability \(p_j\).
Let \(E_n\) be the event of no such value for \(0\le m<n\), also viewed as a projection.
Then
\[
 \tau(E_n)=2\sum_{j\ge0}p_j(1-p_j)^n\longrightarrow0,\qquad
 \sum_{n\ge1}\tau(E_n)=2\sum_{j\ge0}(1-p_j)=\infty .
\]
By (6) the average \(B_*\) is injective, and on \(E_n\) its compression is at most \((4/3)4^{-n}E_n\).

Let \(Q_0\) be the kernel projection of \(\mathbb E_H(\Pi_{T_*})\).
Faithfulness of the trace gives \(Q_0\Pi_{T_*}=0\) by taking the trace of \(Q_0\Pi_{T_*}Q_0\).
The kernel in (9) contains the vectors \((0,-z\xi,\xi)\) for all twelve-component vectors \(\xi\), so comparison of powers of \(z\) in the product with \(Q_0\) shows that all the auxiliary columns of \(Q_0\) vanish.
By selfadjointness only the first diagonal entry can remain, and it vanishes by injectivity of \(B_*\).
This proves full injectivity.
For either injective average in (2) involving \(T_*\), the first coordinate on \(E_n\) gives spectral mass at least \(\tau(E_n)\) in \((0,(4/3)4^{-n}]\).
Indeed a smaller mass would force this subspace to meet the spectral subspace strictly above the threshold by dimension addition.
Integrating between consecutive thresholds proves the two divergent logarithms, as in [C1079](Yin_C_A1079_v1.md#the-scalar-projection-and-the-full-kernel).

### Taking the constant coefficient

We describe a common calculation for \(B(K)\) and \(\mathbb E_H(P)\).
For a lamp function \(f\) let \(\alpha_i f=u^ifu^{-i}\).
In a lamp configuration replace each \(f\) by the diagonal sequence \((\alpha_{-i} f)_{i\in\mathbb Z}\) and \(uz\) by the bilateral shift \(S\delta_i=\delta_{i+1}\) on \(\ell^2(\mathbb Z)\).
For any polynomial in these operators and their adjoints, taking \(\mathbb E_H\) gives the entry at \((0,0)\) of the resulting matrix.
Indeed the replacements obey the same conjugation rule and the entry vanishes for each nonzero net shift, precisely the terms of nonzero degree in \(z\).
The entry at \((h,h)\) likewise gives the translate by \(\alpha_{-h}\).

This calculation extends to the inverse in (5) by uniform polynomial approximation, since \(VV^*+K\) and its replacements have spectra in \([1/4,13/4]\).
It extends to \(V^{-1}\) by its norm convergent series.
For \(P\) we use the support of \(Y_RY_R^*\).
The same gap
\((4/9)R\le Y_R^*Y_R\le4R\) holds before and after the replacement with the corresponding diagonal projection.
Thus the support is obtained by uniform polynomial approximation on \(\{0\}\cup[4/9,4]\) by polar decomposition.
In particular \(B(K),\mathbb E_H(P)\) belong to \(\mathcal N(A)\).

For the calculation of \(P\), mark the positions \(i\) with \(\alpha_{-i}R=1\).
There are almost surely infinitely many marks in each direction.
Indeed all positions are marked on \(1-L_1\), and conditional on \(q_j\) the marks are independent with positive probability \(p_j\).
On an interval \([a,a+l-1]\) from a mark up to the site before the next, vectors \(\xi\) in the image of the replaced \(Y_R\) satisfy
\(\xi_{a+i}=2^{-i}\xi_a\) for \(0\le i<l\).
Conversely these relations on all intervals suffice, since \((1-S/2)\xi\) is then supported on marked positions.
Projecting onto these orthogonal lines gives
\[
           \mathbb E_H(P)=\frac{4^{-i}}{\sum_{b=0}^{l-1}4^{-b}}
               \quad\text{when the origin has offset }i
                        \text{ in an interval of length }l .          \tag{11}
\]
This function takes countably many rational values.
It is a rank limit of elements of \(\mathbb QA\).
Indeed on \(1-L_1\) the value is one, and on \(L_1\) one can truncate the search for the first length \(j\) and the two marks bounding the interval, returning zero when the searches exceed the cutoff.
Each resulting function is a rational combination of finite products of lamp projections and their complements.
The probability of disagreement tends to zero, which is exactly rank convergence for lamp functions.
By [C1079 (1)](Yin_C_A1079_v1.md#conditional-expectation-along-a-central-cyclic-factor) the logarithm of \(\mathbb E_H(P)\) is \(-\infty\), excluding membership in \(R_{\mathbb Q}(H)\) by the [regular closure comparison of C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) and the integral bound for \(H\) in C1079.
This proves the first assertion of (3).

### Finite boxes for the coefficients

We now prove (4).
We will keep the lamp functions \(B\) unchanged and approximate only the coefficients.
First suppose all coefficients belong to \(M_k(R_{\mathbb C}(H))\).
Write \(H=A\rtimes\mathbb Z^4\), where
\(w^i=s_1^a s_2^t u^h v^b\) for \(i=(a,t,h,b)\) and \(v\) acts trivially.
For \(N\ge2\) take the box \(I_N=\{0,\ldots,N-1\}^4\) as representatives modulo \(N\).
Let \(P_{\bar g}\) be the permutation by addition of the shift component of \(g\) modulo \(N\).
The map
\[
             g\longmapsto P_{\bar g}\otimes g
\]
extends to a trace preserving normal representation into \(M_{N^4}(\mathcal N(H))\) with trace divided by \(N^4\).
Indeed the change of indices \((i,x)\mapsto(i-\bar x,x)\) on \(I_N\times H\), reducing the first coordinate modulo \(N\), identifies this action with copies of the regular representation.
The trace identity holds on group elements and passes by normality.
The same identification extends the representation to affiliated matrices, preserving ranks and relative inverses.

Conjugate the image by the diagonal unitary with entries \(w^{-i}\).
A lamp function \(f\) becomes diagonal with entries \(w^{-i}fw^i\), and each of the four positive shifts acts by plain translation except where it crosses a face of the box.
At a crossing it has the label given by its \(N\)-th power.
Delete the crossing entries of each shift and use the adjoints for negative shifts.
The rank cost for each generator is \(1/N\) in the divided trace.
Use these replacements in fixed expressions for the coefficients, including the leading \(M\).
Here each group element in an expression is first written as a word in lamps and the four shifts and their inverses.
By the [rank estimates of C417 (8)](Yin_C_A0417_v1.md#operations-and-limits), sums and products add the errors, adjoints preserve them and relative inverses cost at most a factor three.
Thus the errors in the whole polynomial and in \(M F_{B,k}\) are \(O(1/N)\) in rank, with constants depending on the fixed expressions.
We do not replace the diagonal images of \(B\) or \(F_B\).

The resulting coefficient matrices have entries depending on finitely many lamps.
This holds even for relative inverses, since one takes ordinary relative inverses on each part of a finite partition by lamp configurations.
We are left with finite matrices of measurable functions of the lamps, whose ranks are the integrals of their pointwise ranks divided by \(N^4\), by the pointwise range projections.

### Varying the horizontal columns independently

Fix the box and reveal the entire first lamp line.
For an index \(i=(a,t,h,b)\) the entry \(w^{-i}Bw^i\) now depends on the plane lamps through a sequence \((r_n)_{n\in\mathbb Z}\) and the horizontal offset \(h\ge0\).
Use the bit
\[
                  u^{-n}s_2^{-t} S_2 s_2^t u^n
\]
at column \(n\), row \(t\).
Call an index active when the corresponding diagonal entry of \(F_B\) equals one.
For \(X\) the inactive entries of \(B\) are the constant \(4/3\).
For active entries the sequences are as follows.

* For \(B_0\) the value \(r_n\) is the bit at \((n,t)\).
* For \(B_*\) the first line at offset \(a\) selects one \((\sigma,j)\) by \(q_j^\sigma\).
  The value \(r_n\) is \(\kappa_j=1/(2j+3)\) times the indicator of the word with zeros at rows \(t-1,t+j\) and ones strictly between them in column \(n\).
* For \(X\) the first line at offset \(a\) selects \(j\) by \(q_j\) on the active set.
  Use the same word in the plane with weight \(\kappa_j=1\).

Thus the active entries fall into finitely many families indexed by \(t\) for \(B_0\), and by \((t,j)\) for \(B_*,X\).
Within a family the sequence is shared.
Write \(\kappa=1\) for \(B_0\) and \(\kappa=\kappa_j\) otherwise.
The different families need not be independent at a given column.

Choose a finite vertical window containing all sites used by these families.
Reserve for each family an infinite set of negative columns, disjoint from the other reserved sets and avoiding all columns used by the coefficient matrices.
Within each set take successive distances at least \(L\), where \(L\ge1\) is so large that for every family
\[
                     \tfrac14\cdot\tfrac43(4/9)^{L-1}<\kappa .        \tag{12}
\]
These choices can be made deterministically given the first line, for instance by interlacing arithmetic progressions sufficiently far to the left.
If there are no active indices the desired pointwise lower bound is zero.

In a reserved column for \(B_0\) consider the pair of window patterns consisting of all zeros and the pattern with only the designated bit one.
For \(B_*,X\) take the pair consisting of all ones and the pattern with only the two designated endpoints zero.
The second pattern in this latter pair turns on exactly the chosen word, since the pair of endpoints determines \(t,j\).
Reveal whether the pattern belongs to the pair, revealing it in full when it does not.
Reveal all bits outside these reserved windows.
Almost surely each family has infinitely many columns in its pair, by independence and the fixed positive probability in its reserved set.
Conditional on the revealed data, the remaining choices are independent fair bits by the product law.
Each choice changes just one family's \(r_n\) between zero and \(\kappa\).
All \(r_n\) at \(n\ge0\) are fixed, as are the coefficient matrices.

For \(X\) the entry at horizontal offset \(h\) is
\[
      \sum_{m\ge0}4^{-m}r_{h-m}
         =\sum_{m=0}^h4^{-m}r_{h-m}+4^{-h}\sum_{n<0}4^n r_n .         \tag{13}
\]
The parameter \(\sum_{n<0}4^n r_n\) has no atoms conditionally, since the first differing digit from the rightmost negative column outweighs all earlier columns and each individual infinite choice has probability zero.
The parameters for different families are conditionally independent.

### The parameter for a diagonal entry of the graph projection

For \(B_0,B_*\), put \(\lambda=1/2\) and use the same conditioned sequences.
By (5) and the constant coefficient calculation, the entry at offset \(h\) in each family is
\[
  1-\langle \eta_h,D^{-1}\eta_h\rangle,\qquad
  \eta_h=\delta_h-\lambda\delta_{h+1},\qquad
  D=\operatorname{diag}(1+\lambda^2+r_n)-\lambda(S+S^*) .              \tag{14}
\]
Split \(D\) between \(-1\) and \(0\) into half-line compressions \(D_-,D_+\).
Write \(g_-,g_+\) for the corresponding inverse entries at the endpoints \(-1,0\).
All endpoint entries for such compressions lie in \((0,4/3]\).
Indeed \(D\ge(1-\lambda S)(1-\lambda S)^*\), whose inverse has constant diagonal \(1/(1-\lambda^2)=4/3\).
For a compression the inverse quadratic form at a vector \(\xi\) in the subspace is the supremum of \(2\operatorname{Re}\langle\xi,y\rangle-\langle y,Dy\rangle\) over that subspace, bounded by the supremum on the whole space.

By Schur complementation, the compression of \(D^{-1}\) to the nonnegative half-line equals
\[
     D_+^{-1}+\theta\, ww^*,\qquad
     w=D_+^{-1}\delta_0,\qquad
     \theta=\frac{\lambda^2g_-}{1-\lambda^2g_-g_+}.                  \tag{15}
\]
The denominator is positive by the endpoint bound.
Here \(w_0=g_+>0\), and solving the equation on \([h+1,\infty)\) yields
\[
       w_{h+1}=\lambda (D_{[h+1,\infty)}^{-1})_{h+1,h+1}w_h,
                  \qquad 0<w_{h+1}\le(2/3)w_h
\]
by induction, with the subscript denoting compression before inversion.
Consequently (14) is affine in \(\theta\) with strictly negative slope \(-|w_h-\lambda w_{h+1}|^2\) for every \(h\ge0\).
The intercept and slope depend only on the revealed data.

To verify the conditional law of \(\theta\), let \(g_n\) be the inverse endpoint entry of the compression to \((-\infty,n]\), \(n<0\).
Then \(g_{-1}=g_-\) and
\[
                 g_n=(1+\lambda^2+r_n-\lambda^2g_{n-1})^{-1}.
\]
Each update as a function of its previous value is strictly increasing on \([0,4/3]\) and has derivative at most \(4/9\), since the denominator is at least \(11/12\).
For two distinct remaining choices in one family take the largest \(n<0\) where they differ.
The preceding \(L-1\) sites agree by the spacing of the reserved columns.
Thus the two values at \(g_{n-1}\) differ by at most \((4/3)(4/9)^{L-1}\).
By (12) the difference \(\kappa\) at \(r_n\) cannot be canceled, so the two \(g_n\) differ and every subsequent common update preserves the difference.
Since (15) is strictly increasing in \(g_-\), the parameter \(\theta\) determines the entire remaining choice in this family.
It is therefore conditionally atomless, and the parameters across families are conditionally independent.

### A nonzero minor

After conditioning, let \(M'\) denote the truncated leading coefficient and \(F'\) the diagonal image of \(F_{B,k}\) in the box.
Write \(m\) for the ordinary rank of \(M'F'\).
When \(m>0\) choose a nonzero minor of order \(m\) of \(M'\) with all columns active.
Take the same rows and columns in the truncated polynomial.
Every diagonal entry of the image of \(B_k\) is affine in the family parameters, with nonzero slope on every active column by (13) or (15).
The determinant of the selected submatrix is a polynomial in these parameters.
Its homogeneous part of degree \(dm\) is the chosen minor times the product over the selected columns of the \(d\)-th powers of their linear parts.
Indeed each lower term has degree at most \(d-1\) even when its matrices fail to commute with the diagonal image of \(B_k\).
The homogeneous part is nonzero even when several columns share one parameter.
A nonzero polynomial in finitely many independent atomless real variables vanishes with probability zero, by induction using the finite root set in one variable.
The truncated polynomial therefore has ordinary rank at least \(m\) almost surely.

Integrate this bound, divide by \(N^4\) and let \(N\rightarrow\infty\) using the rank errors above.
This proves (4) for regular coefficients.
Approximating the finitely many coefficients in rank and using the product and sum bounds proves it on \(E_{\mathbb C}(H)\).
For \(B_0,B_*\), taking \(d=k=1,\ M=1\) proves (1), and testing scalar constants proves absence of atoms.
For \(X\) the same test with arbitrary constant term gives the lower bound \(1/2\) in (3).
Taking \(Y=4/3\) realizes it since \(X=4/3\) on \(1-L_1\).
More generally \(X^d-(4/3)^d\) is supported on \(L_1\), giving the asserted equality case for (4) by the product bound.
For the other two averages equality with zero lower terms follows directly from that bound.

Finally, the initial values in (4') form the kernel of
\[
                   \sum_{j=0}^d (I-WW^\dagger)U_j B_k^j .
\]
Indeed on this kernel one can take \(t=-W^\dagger\sum_j U_jB_k^j x\), and the reverse inclusion follows by multiplying the equation by \(I-WW^\dagger\).
Formula (4) applies to these rectangular left coefficients by padding with zero rows or columns and enlarging the diagonal copies of \(B\) if necessary.
Subtracting the rank lower bound from \(k\) gives (4').
Uniqueness of \(x_d\) forces \((I-WW^\dagger)U_d\) to have zero kernel by setting all earlier coordinates to zero.
This proves the last assertion, with \(d=1\) giving the graph case.

## Current assessment

[Selected decision](#decision-reviewed-averaged-entries)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T12:10 |
| status | open |
| reason | The candidate computes the rank distances and proves a polynomial rank bound using finite boxes and independent parameters in the diagonal entries. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both integral systems, atomless distributions, logarithms, the two original averages, the matrix polynomial rank bound with equality cases and its consequence for finite systems. |
| argument | [Argument](#argument) | Formulas (5)–(15), the norms in the graph equations, injectivity on the auxiliary coordinates, finite boxes, the conditional laws, the minor argument and elimination of the auxiliary columns in (4'). |
| dependency | [C1079 statement](Yin_C_A1079_v1.md#statement) | The original marker, divergent logarithm of the expected range projection and integral determinant bound on the two groups. |
| dependency | [C1079 argument](Yin_C_A1079_v1.md#argument) | Matching lengths, support of the range projection, the trace argument for the full kernel and the spectral count from unmarked intervals. |
| dependency | [C563](Yin_C_A0563_v1.md#decision-reviewed-sampling-sections) | Endpoint maps (7)–(8) and the finite interval formulas for the two choices of independent lamp bits. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Both logarithmic tails on the rational regular closure under the integral determinant class hypothesis. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Rank continuity of products, sums and adjoints and the bound (8) under relative inversion. |

### Decision reviewed-averaged-entries

| Field | Value |
| --- | --- |
| date | 2026-12-21T12:18 |
| status | proved |
| reason | The normalized auxiliary columns give the claimed two integral systems. Conditioning on independent columns then proves the minor estimate, even with arbitrary coefficients in the complex rank closure. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both integral systems, atomless distributions, logarithms, the two original averages, the matrix polynomial rank bound with equality cases and its consequence for finite systems. |
| argument | [Argument](#argument) | Formulas (5)–(15), the norms in the graph equations, injectivity on the auxiliary coordinates, finite boxes, the conditional laws, the minor argument and elimination of the auxiliary columns in (4'). |
| dependency | [C1079 statement](Yin_C_A1079_v1.md#statement) | The original marker, divergent logarithm of the expected range projection and integral determinant bound on the two groups. |
| dependency | [C1079 argument](Yin_C_A1079_v1.md#argument) | Matching lengths, support of the range projection, the trace argument for the full kernel and the spectral count from unmarked intervals. |
| dependency | [C563](Yin_C_A0563_v1.md#decision-reviewed-sampling-sections) | Endpoint maps (7)–(8) and the finite interval formulas for the two choices of independent lamp bits. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Both logarithmic tails on the rational regular closure under the integral determinant class hypothesis. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Rank continuity of products, sums and adjoints and the bound (8) under relative inversion. |
| review | [R1039](../audits/reviews/Yin_R_A1039_v1.md#finding) | Entire construction, logarithms, exact rank distances, polynomial estimate and consequence for finite equations, including all dependencies. |
