---
author: Yin
---

# Which components of a centered sparse kernel can transmit the mean

<a id="statement"></a>
## Three identity blocks and the local test

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [the centered indicator model (1) and the spectral conclusions](Yin_C_F0809_v1.md#statement) there, with the same probability \(p=d/n\le1/2\) in all letters.
In particular \(d\to\infty\), all the diagonals vanish, and the laws across sizes may be coupled arbitrarily.
We keep the realized Moore–Penrose inverse on every sample, with a freely injective affine denominator.
The conclusions below are almost sure weak Brown convergence, weak convergence of the means and all stated centered potential limits, with algebraic multiplicities, weights \(1/(mn)\) and normalized free output trace for output order \(m\).

We give a sufficient component condition for the pencils (14), including [a version with arbitrary middle flags](#copies).
It gives an [explicit example at every diverging degree](#all-degrees) and [a second family](#integer) with an exact condition on the kernel even arbitrarily close to a root of a local determinant.
A development agent for Yin obtained the component calculation and the examples on 2026-12-27.

Use numbers (1)–(13) from the centered indicator model, including its [graph and deletion process](Yin_C_F0809_v1.md#graph), [stable ideal and actual forces](Yin_C_F0809_v1.md#test), [estimates (7)–(10)](Yin_C_F0809_v1.md#peel) and [restricted equations (11)–(13)](Yin_C_F0809_v1.md#shorter).
In particular \(g=n/(\log n)^6\), and the hypotheses on components of size at most \(L_n=\lceil 400\log n/d\rceil\) are used only on the sizes with \(d<8\log n\).
At the remaining sizes the signed comparison in that model applies directly.

<a id="family"></a>
## A nonconstant numerator with a chain of three identity blocks

Consider common real centered Bernoulli laws as in (1).
We give explicit choices of the pencils below.
First we specify the general construction and its required linear spans.

Use real coefficients with
\[
             Q=\begin{pmatrix}
                    A&X&0&0\\
                    0&I&Y&0\\
                    0&0&I&Z\\
                    0&0&0&I
                 \end{pmatrix},\qquad
          A=A_0+\sum_j A_j W_j,\qquad A_j=A_j^{\mathsf T}
                                         \quad(j\ge0).                \tag{14}
\]
Here \(A\) is a noisy strictly expanding pencil of order \(a\), \(X=\sum_j X_j W_j\) a column of length \(a\), and \(Y=\sum_j Y_j W_j,\ Z=\sum_j Z_j W_j\) have one channel each.
Write \(X_\Sigma=\sum_j X_j\), and use analogous notation for other coefficients.
Assume \(Z_\Sigma=0\).
Use one output channel and the original \(M_z\), strictly expanding and inequivalent to a constant tuple.
Take one letter \(*\) occurring only in \(Y\), with coefficient one, and assume \(X(b)=\sum_j b_j X_j\) ranges over \(\mathbb C^a\) for combinations with \(Z(b)=\sum_j b_j Z_j=0\).
Using only combinations with zero \(X,Y,Z\) coefficients, suppose the two diagonal pencils \(A,M_z\) with their original drifts remain noisy and strictly expanding, and admit a common scalar substitution at which both are invertible over the level field.
These hypotheses imply free injectivity of \(Q\), by triangularity and [the free injectivity test for full pencils](Yin_C_F0385_v15.md#statement).
In particular no inverse at zero is required.

**Proposition.**
Suppose that, for every \(v\in\ker A(W)\), the component \(X_\Sigma^{\mathsf T} v_i\) can be controlled on the small sets as follows.
Either apply (12) with \(H=A,\ D'=X_\Sigma^{\mathsf T}\), or apply (11)–(12) on fixed channel combinations of \(v\) giving this same component, with the indicated lower bound for the stack of their noise matrices.
After obtaining an all-site bound for a component one may also apply fixed polynomials in the letters to it, since those operators have polynomial norm.
Then the spectral conclusions follow.
The [first example](#all-degrees) works for every \(d\longrightarrow\infty\), with no arithmetic qualification.
The [second example](#integer) illustrates the local test with an integer degree parameter.

<a id="argument"></a>
<a id="border"></a>
### Using the two different outer pencils

The two kernels of (14) have the following bases, expressed on any basis \(u\) of \(\ker A\), since \(A\) is selfadjoint on Hermitian tuples.
\[
         (u,0,0,0)\in\ker Q,\qquad
         (u,-X^*u,Y X^*u,-Z Y X^*u)\in\ker Q^* .                       \tag{15}
\]
Take \(N_L=Q^*,\ N_R=A\) in [the changed physical pencil (2)](Yin_C_F0660_v1.md#statement), \(F_L=J\) inserting the denominator outputs in the middle, \(F_R=P_A\) reading the \(A\) inputs there and \(F_{RL}=0\).
Use zero changes \(Z_L,Z_R\).
Then (15) gives the smaller border identity exactly on every finite Hermitian tuple with the indicated bases.
Use measurable bases, for instance by a maximal nonsingular minor with a fixed tie rule.
All hypotheses on the two outer pencils and the basis changes hold.
This removes the three identity slots from the last group only.
Use the following original order of the groups before the triangular basis changes
\[
                H=\begin{pmatrix}
                     Q^*&0&0\\ -J&M_z&0\\0&-P_A&A
                   \end{pmatrix},\qquad
                 N_j=\operatorname{diag}(H_j,H_j^{\mathsf T}).
\]
Here \(H_j\) denotes the coefficient of this pencil, distinct from the notation for a general system in (11).
The plus orientation is the first summand.
Write \(r,s_1,s_2,s_3\) for the four slots in its first group, in the order of (15), and use the same labels on the opposite orientation.
The positive signs are those of the real symmetric letters.

We may compute all actions in these original coordinates.
Indeed under \(N_j\mapsto B N_j V\) the stable input ideal changes by conjugation by \(V^{-1}\) and
\(\mathcal T\mapsto V^{-1}\mathcal T B^{-1}\) by [the change of basis rule (S7)](Yin_C_F0653_v1.md#flip).
The stack inputs in the original coordinates are obtained by applying \(V\), and the row on the output by right multiplication by \(B\).
Arbitrary rows on a stack still give arbitrary rows.
Use the transformed output selector \(P\) in the original coordinates for the raw forces.
Its image in the plus orientation has zero projection to the first group by triangularity.
This also follows by undoing the pure middle source in [the changed system](Yin_C_F0660_v1.md#bases).
Thus every plus column has \(r\in\ker A(W)\), by the vanishing of the transverse border and the first equation.
The opposite column can have a source in its \(Q\) group.
We will keep that source.

<a id="selector"></a>
### A projection obtained from combinations with zero chain coefficients

Use the scalar substitution specified after (14), with \(U_+=H(u)\) at it and \(U=\operatorname{diag}(U_+,U_+^{\mathsf T})\).
For a combination \(N[b]=\sum_j b_j N_j\) with \(X(b)=Y(b)=Z(b)=0\), write \(H[b]=\sum_j b_j H_j\) for its plus summand.
Consider the plus input action \(U_+^{-1}H[b]\).
It kills the three pure \(s_l\) inputs and has zero \(s_l\) outputs.
Indeed these three columns and rows of the noise combination vanish in the outer group and the first equation of \(U_+\) is block diagonal there.
There are no intergroup noise terms in this system.

The nonunital algebra generated by these restricted inputs contains the projection
\[
      E_+=I-\pi_{s_1}-\pi_{s_2}-\pi_{s_3}
\]
on the plus summand, with \(\pi_{s_l}\) the coordinate projections.
On the plus diagonal factors \(A,M_z,A\) the simultaneous diagonal image of the noise ideal contains their joint identity, by [density on the strict diagonal factors](Yin_C_F0628_v1.md#actions).
Indeed the normalized drift equals the identity minus a combination of the normalized noises, and each diagonal representation is simple with some nonzero noise.
The same identity occurs on equivalent factors.
Take a lift which is a sum of words of positive length.
On the complementary coordinates to the \(s_l\)'s its restriction is block triangular with identity diagonal.
Apply a polynomial equal to one modulo \((x-1)^3\) and zero at zero.
It gives exactly \(E_+\).
On the opposite orientation each generator is \(U_+^{-{\mathsf T}}(U_+^{-1}H[b])^{\mathsf T}U_+^{\mathsf T}\).
To obtain the projection on **both** summands at once, use the same diagonal density argument on their direct sum, with the opposite summand first put in these transpose coordinates.
Its nonzero part has the reversed triangular order and the three transposed simple diagonal factors, all noisy.
In those coordinates each of its generators also kills the silent coordinates on both sides.
The polynomial therefore gives the doubled projection
\[
                E=\operatorname{diag}(E_+,U_+^{-{\mathsf T}}
                                             E_+ U_+^{\mathsf T}).
\]
It belongs to the stable input ideal \(\mathcal V\) of the full tuple since it is an idempotent in the noise ideal.
This construction uses linear combinations only for the actions.
Every physical increment is still a change in one original letter.

<a id="read"></a>
### The component requiring an all-site bound

Put \(F=I-E\), and define
\[
           H'=N_* F U^{-1},\qquad B_j'=H' N_j,\qquad
                                 H_j'=B_j' F U^{-1}.
\]
The following computations use the displayed original order.
In the plus orientation \(F U^{-1}\) reads the three silent rows unchanged, with zero in all other rows.
In the minus orientation this product is \(U_+^{-{\mathsf T}}(I-E_+)\).
The inverse transpose acts as the identity on those pure silent outputs, since the first diagonal group of \(U_+\) has no chain coefficients and its first equation involves no later group.
Thus \(H'\) on plus reads \(s_1\) into \(s_2\), and on minus reads \(s_2\) into \(s_1\).
The mark on the middle \(M_z\) makes no contribution in these products.
Consequently
\[
 \begin{array}{c|cc}
     & B_j' & H_j'\\ \hline
   + & r\longmapsto X_j^{\mathsf T} r\text{ in }s_2 &0\\
   - & s_3\longmapsto Z_j s_3\text{ in }s_1
                 & s_3\longmapsto Z_j s_3\text{ in }s_1 .
 \end{array}                                                         \tag{16}
\]
All unlisted blocks vanish.
In particular \(H' N_0=N_* F\) since the substitution has \(X(u)=Z(u)=0\).
Also \(H_j' N_k=0\) for \(k>0\), because the \(s_3\) row of the first block of the minus summand has no noise.
Hence \(H_j' N_0=B_j' F\).

Apply these identities to the actual solution equations twice.
The result on each stack is
\[
     N_* S_i=N_* E S_i+H'b_i'
                 -\sum_{j,h}W_{j,ih}
                           \big(B_j' E S_h+H_j' b_h'\big).             \tag{17}
\]
The maps \(N_* E,B_j' E\) belong to \(N_*\mathcal V\), since \(E\in\mathcal V\) and \(F,U^{-1}N_j\) belong to the unital input algebra.
Both \(H'P\) and \(H_j'P\) belong to \(N_*\mathcal T\) by the stable output membership of \(P\) and (S5).
By (7), after applying \(\rho\) all force terms at every site are bounded by \(C e^{g/7000}M(\rho)\), and the other terms are bounded by \(C e^{g/10^4}M(\rho)\) at the good sites.
This handles all of (17) off \(N_1(E_{\rm bad})\) except the constant part of (1) on the \(B_j' E S_h\).
Here \(E_{\rm bad}\) denotes the set called \(E\) in (7), to distinguish it from the projection.

For \(1\le l\le a\), take the channel map \(L_l\) reading \(r_l\) into \(s_2\) on plus and zero elsewhere, including on minus.
In this notation \(r_l\) is the \(l\)-th channel of \(r\).
By selecting \(X(b)=e_l,\ Z(b)=0\) in (16), we have \(L_l=\sum_j b_j B_j' E\), so \(L_l\in N_*\mathcal V\).
For \(v_i=(\rho L_l S_i)_{l=1}^a\), the site column \(v\) belongs to \(\ker A(W)\).
Indeed it is a linear combination of the plus \(r\) solutions with the **same** coefficients in all \(a\) coordinates, those of \(\rho\) on the corresponding \(s_2\) positions.
Thus (13) gives the all-site bound for \(X_\Sigma^{\mathsf T} v_i\) under the stated local hypothesis.
In (11) for \(A\) the stack of positive-index matrices is injective by strict expansion, since a common kernel line would have image dimension at most one, with the scalar case following from nonzero noise.
If a smaller system is used in (11), the new evaluations are fixed linear combinations of the \(L_l\)'s.

Since \(Z_\Sigma=0\), the constant term still to bound in (17), after applying \(\rho\), is exactly
\[
                          c_1\sum_h X_\Sigma^{\mathsf T} v_h
\]
where \(c_1=p/\sqrt{np(1-p)}\) is common to the letters.
All remaining polynomial factors are absorbed by the margin in (10).
This proves (10) with radius one and gives the [same spectral transfer](Yin_C_F0809_v1.md#transfer).
In particular no first matching was assumed on the isolated vertices.

<a id="copies"></a>
### Repetitions and arbitrary middle flags in this construction

Here is a version with more general numerators and without requiring that a mark occur only in \(Y\).
Use \(k\) copies of the denominator in (14), with the same \(A,X,Y,Z\) and a fixed arbitrary \(k\ge1\).
Thus the full denominator has \(k\) identical diagonal blocks and zero off-diagonal blocks between the copies.
Allow arbitrary fixed output order and affine \(D,B,C\) in the realization, with no triangulation required of those three entries.
Use the following hypotheses.

* Keep the assumptions on \(A,X,Y,Z\), including the ability to realize arbitrary \(X(b)\) with \(Z(b)=0\), the local component condition for \(A\), and \(Z_\Sigma=0\).
* On the combinations with \(X(b)=Y(b)=Z(b)=0\), keep the common invertible scalar substitution and strict noisy \(A\).
  Require that **every** strict factor of the restricted \(M_z\), with the original drift, have a nonzero noise.
* In the full \(M_z\) allow any strict flag, with one active mark on each nonconstant orbit satisfying \(X_*=Z_*=0\).
  There is no condition on \(A_*,Y_*\) or the marked coefficients of \(D,B,C\) besides this activity.

The same proof gives the spectral conclusions.
For (15) take the direct sums on the outside, using the full \(M_z\) in the middle.
For the projection use the restricted middle flag in the diagonal density argument.
If it has \(b'\) factors, the exponent in the polynomial congruence at one can be taken as \(2k+b'\), by triangularity on the retained blocks.
This density calculation takes place in the normalized algebra and does not change the full middle flag used in the comparison.
The restriction to the combinations with \(X(b)=Y(b)=Z(b)=0\) still kills the silent coordinates on both sides in the indicated transpose coordinates.
Thus the same projection is available with its silent coordinate spaces repeated over the copies.

In the product \(N_* F U^{-1}\), none of the terms on \(M_z\) or on the last group contributes.
Neither does \(A_*\), since the retained rows of \(F U^{-1}\) are the three silent rows of the first group in each copy.
Equation (16) thus acquires the common scalar multiplier \(Y_*\) and uses the same displayed maps on each copy.
If \(Y_*=0\), then \(N_* F=0\), so the good-site bound for \(N_* E S_i\) is enough.
Otherwise divide the linear combinations giving \(L_l\) by \(Y_*\).
These maps read the corresponding positions simultaneously in all \(k\) copies.
The weighted sum \(v\) is still a single vector in \(\ker A(W)\), since the row coefficients on \(s_2\) now also sum over copies and each \(r\) still solves that same equation.
This proves (10) as before.
In particular strictness of the entire nonconstant part, or a decomposition of the sampled output into separate spectral problems, is unnecessary for this version.

<a id="all-degrees"></a>
## A family for every common probability

Here is a class of leading blocks in (14) for which the component estimate holds even at arbitrary real \(d\longrightarrow\infty\).
Use the following \(4\)-by-\(3\) pencil and its selfadjoint block of order seven
\[
  T=\begin{pmatrix}
       U_{11}&U_{12}&U_{13}\\
       0&I&U_{23}\\
       0&0&W_1\\
       U_{41}&U_{42}&U_{43}
     \end{pmatrix},\qquad
     A=\begin{pmatrix}0&T^*\\ T&I_4\end{pmatrix}.                     \tag{18}
\]
The \(U_{ij}\) are differences of disjoint pairs of letters different from the first.
Order the seven pairs as \(11,12,13,23,41,42,43\), using letters two through fifteen in that order.
Write \(x_1,x_2,x_3,y_1,\ldots,y_4\) for the corresponding coordinate vectors of the seven channels, also using these labels to indicate the components of a site column.
Take \(X_\Sigma=x_2\).
Use the following explicit remaining letters, with \(e_l\) in the seven-dimensional order just specified
\[
 \begin{split}
  X&=\sum_{l=1}^7 e_l(W_{2l+14}-W_{2l+15})+x_2 W_{30},\\
  Z&=W_{31}-W_{32},\qquad Y=\sum_{j=1}^{54} W_j .
 \end{split}                                                         \tag{19}
\]
Use letter \(33\) as the mark.
In \(M_z\) of order eleven take the twenty-one distinct first row and first column units on letters \(34\) through \(54\), one per letter.
These specify \(D,B,C\), with no constant terms.
Thus each such coefficient also carries the indicated term in \(Y\).
We check the assumptions after (14) and then the actual local bound.

<a id="strict"></a>
### The two strict tuples

The coefficient span with \(X,Y,Z\) set to zero includes all of the seven single entries \(U_{ij}\) of \(T\) and the \(W_1\) entry, together with their transposed positions in \(A\).
It also includes all first row and first column units in \(M_z\).
This follows by subtracting the pure \(Y\) coefficient when necessary, and the letters for \(X\) allow the choices with \(Z(b)=0\).
Use the substitution with \(T=\binom{I_3}{0}\), \(D=B=C=X=Y=Z=0\).
Then \(A\) and \(M_z\) are invertible, the latter away from zero.

For strictness of \(A\), let \(U_A\) be its value at this substitution.
The eight normalized noise maps on the seven-dimensional inputs are
\[
    U_A^{-1}(x_i y_\alpha^{\mathsf T}+y_\alpha x_i^{\mathsf T})
                 =h_i y_\alpha^{\mathsf T}+k_\alpha x_i^{\mathsf T},
      \qquad h_i=-x_i+y_i,\qquad
        k_\alpha=\begin{cases}x_\alpha&\alpha\le3,\\y_4&\alpha=4.\end{cases}
\]
Here \((\alpha,i)\) runs over \(11,12,13,23,33,41,42,43\).
Any invariant subspace with a vector having nonzero \(x_i\) coordinate contains some \(h_j\).
Indeed the \(4i\) map gives a vector \(\gamma y_4+\delta h_i\) with \(\gamma\ne0\), and the \(4j\) map for \(j\ne i\) gives \(\gamma h_j\).
If all \(x_i\) coordinates vanish, a nonzero vector has a nonzero \(y_\alpha\) coordinate and the corresponding \(\alpha i\) map gives a nonzero multiple of \(h_i\).
From any \(h_j\) the \(4j\) map gives \(-y_4\), and from \(y_4\) one recovers every \(h_i\).
Now the \(13,23,33\) maps on \(h_3\) give \(-x_1,-x_2,h_3-x_3\), respectively.
The subspace must therefore be the whole space.
Since the substitution is invertible, an image span of dimension no larger than a nonzero input subspace would have to be its image under \(U_A\), making the subspace invariant under these normalized actions.
This proves strict expansion.

For \(M_z\), any subspace with a vector nonzero in its first coordinate has full image span by the first column units.
A nonzero subspace on the other inputs gives the first output by the first row units, and its remaining output projection has at least its dimension by the invertible denominator substitution.
This proves strictness even on the indicated combinations.
The full numerator is nonconstant because preserving all the first row and first column units by invertible two-sided changes forces inverse scalar changes.
Such changes cannot identify the drifts at two distinct regular levels.
This proves the required channel properties.

<a id="shift"></a>
### The shifted sparse matrix on a connected component

Take any \(v\in\ker A(W)\).
Writing its first three entries as a column \(x\) and the other four as a column \(y\) on all sites, the equations are
\(T^*y=0,\ Tx+y=0\).
Taking the inner product of \(Tx\) with \(y\) gives \(y=0\), hence \(Tx=0\).
In particular
\[
                        W_1 x_3=0,\qquad x_2=-U_{23}x_3.              \tag{20}
\]
We need to control \(x_2\) everywhere from a bound on all components outside \(E_{\rm bad}\).
Use (11) and the deletion proof on **the first equation alone** with unknown \(x_3\), whose noise stack is injective.
That proof uses only the one color in this equation for the private-edge bound, with the same graph of all colors.
On a final component \(S\) of size \(s<L_n\), the resulting principal matrix is
\[
                          a_1(M_{1,S,S}+p I).
\]
Its inverse has norm at most \(2/(a_1p)\) eventually.
Indeed \(M_{1,S,S}\) is real symmetric with integer entries and the sum of its squared eigenvalues is at most \(20s\) by the internal edge estimate.
The product of its nonzero eigenvalues has modulus at least one, being up to sign a nonzero integer coefficient of the characteristic polynomial.
For any one nonzero eigenvalue the product of the other nonzero moduli is at most \(\exp(10s)\) by \(\log t\le t^2/2\) for \(t>0\).
Thus every nonzero modulus is at least \(e^{-10s}\).
Since \(s=O(1+\log n/d)=o(\log n)\) and \(p\le 8\log n/n\), this lower bound exceeds \(2p\) eventually.
The zero eigenspace receives exactly the shift \(p\).
This proves (12) for the one-channel equation with \(D'\) the identity.
Use (13) first on \(x_3\), then the second equation of (20) and the polynomial norm bound on \(U_{23}\) to get the same all-site estimate, with an additional \(o(g)\) in the exponent, on \(x_2=X_\Sigma^{\mathsf T}v\).
This is precisely the bound used in (17).
It holds whether or not \(W_1\) is invertible on the original sites.

<a id="larger"></a>
### More than one coordinate in the shifted equation

The scalar calculation in (20) extends to a homogeneous linear equation
\[
                        \sum_j H_j W_j x=0
\]
on \(r\) channels, with fixed integer matrices \(H_j\) such that \(\sum_j H_j\) has full column rank.
Here each product uses channel and site factors.
One may take a square row restriction retaining that rank.
The positive-index stack is injective.
On a component of size \(s\) consider the polynomial
\[
        P(t)=\det\left(\sum_j H_j\otimes M_{j,S,S}
                                + t\Big(\sum_j H_j\Big)\otimes I_s\right)
\]
for the restricted matrices.
Its leading coefficient is a nonzero integer.
The sum of the absolute values of its coefficients is at most \(\exp(C s)\).
Indeed take the row sums of the matrix of the sums of absolute coefficients of the entries.
Their total is \(O(s)\) by the internal edge bound with colors.
The permanent expansion is bounded by the product of those row sums, at most \(\exp(C s)\) by the arithmetic-geometric mean inequality.
This bounds the determinant coefficients as claimed.
If \(t^l\) is the lowest nonzero power of \(P\), then \(|P(p)|\ge p^l/2\) eventually, since \(p\exp(C s)\longrightarrow0\).
The remaining singular values have product at most \(\exp(O(s\log n))\) by the norm bound.
Including \(a_1\) thus costs at most \(\exp(O((\log n)^2))\) for the inverse.
In particular the argument can use a matrix forcing such as (20) even when the individual letters do not have invertible coefficient matrices.

<a id="integer"></a>
## A second family using the degree parameter

For (14) take
\[
          A=P+\sum_j A_j W_j,\qquad P=P^2=P^{\mathsf T},\qquad
                   A_\Sigma=0,\qquad X_\Sigma\in\operatorname{ran}P,  \tag{21}
\]
with \(P,A_j\) fixed real symmetric integer matrices.
Here \(P\) denotes a projection in \(A\), distinct from the earlier output selector.
Keep the remaining channel hypotheses of the [proposition for (14)](#family).
Then all the spectral conclusions hold when \(d\) is an integer on the sizes with \(d<8\log n\).

Indeed write \(\lambda=\sqrt{np(1-p)}\), with \(p=d/n\).
The principal sparse matrix on \(s\le L_n\) sites, multiplied by \(\lambda\), is
\[
       B(\lambda)=B_0+\lambda P_s,\qquad
         B_0=\sum_j A_j\otimes M_{j,S,S},\qquad P_s=P\otimes I_s.
\]
We use the same expression at a variable \(t\).
Let \(K=\ker B_0\cap\ker P_s\).
At \(t={\rm i}\) the kernel is exactly \(K\), by taking the imaginary part of the inner product with a kernel vector and using that \(P_s\) is an orthogonal projection.
Thus the generic rank equals \(as-\dim K\), since every \(B(t)\) kills \(K\).
Take a minor \(P_0(t)\) of that order nonzero at \({\rm i}\), with the empty case allowed.
It has integer coefficients of absolute sum at most \(\exp(C s)\) by the same row sum calculation as above, uniform in the chosen sets.
In particular
\[
             P_0(t)P_0(-t)=P_1(t^2)
\]
with \(P_1\) nonzero and of integer coefficients of absolute sum at most \(\exp(2Cs)\).
Now \(\lambda^2=d-d^2/n\) in lowest terms has denominator \(n/\gcd(n,d^2)\ge n/d^2\).
This is larger than \(\exp(2C s)=n^{o(1)}\) eventually.
A rational root of a nonzero integer polynomial has denominator dividing the leading coefficient, by clearing denominators and reducing modulo the denominator.
Thus \(P_1(\lambda^2)\ne0\), with modulus at least \(n^{-a s}\) by its degree.
Since \(|P_0(-\lambda)|\le \exp(C's\log n)\), the chosen minor at \(\lambda\) has modulus at least \(\exp(-C''s\log n)\).
Bounding the remaining singular values by the operator norm shows that \(B(\lambda)\) has kernel \(K\) and inverse on \(K^\perp\) of norm at most \(\exp(O((\log n)^2))\).
The multiplication by \(\lambda\) in passing to \(B(\lambda)\) has polynomial cost.
Since \(X_\Sigma^{\mathsf T}\) kills the site components of \(K\), this proves (12) and the assertion.

The same argument permits all \(d\) in this range with \(\lambda^2\) rational whose reduced denominator is at most \(n^{C_1}\) and at least \(n^{c_1}\), for fixed \(C_1>c_1>0\).
More generally one can omit every arithmetic assumption on \(d\) for (21), retaining the integer coefficient matrices, when \(d\log d/\log n\longrightarrow\infty\).
Indeed \(\lambda\ge\sqrt{d/2}\) and \(s\le L_n=o(\log d)\) then imply \(\lambda>2\exp(C s)\) eventually.
The integer leading coefficient of \(P_0(t)\) dominates the other coefficients in evaluation at \(\lambda\), giving \(|P_0(\lambda)|\ge1/2\) directly.

For a concrete example use
\[
     A=\begin{pmatrix}
          W_1-W_2 & W_3-W_4\\
          W_3-W_4 & I+W_5-W_6
        \end{pmatrix},\qquad
       X=\binom{W_7-W_8}{W_9},\quad
           Y=\sum_{j=1}^{23} W_j,\quad Z=W_{10}-W_{11}.              \tag{22}
\]
Take the pure \(Y\) mark on letter twelve.
On letters thirteen through twenty-three use the eleven first row and first column units of the numerator of order six.
The combinations with zero chain coefficients give all symmetric matrices on \(A\), by subtracting the pure \(Y\) coefficient.
Their images on any nonzero vector span both coordinates, and they allow \(A=I_2\) at a substitution with the three chain coefficients zero.
The first row and column units are recovered in the same way.
As in [the strictness proof](#strict), this proves strict expansion of the restricted numerator, invertibility at a common substitution with \(D=B=C=0\) over the level field, and nonconstancy.
The first two \(X\) coordinates are available with \(Z\) coefficient zero.
Equation (21) holds with \(P\) the second coordinate projection.

<a id="exact"></a>
### Orthogonality eliminates any distance requirement at other real degrees

There is a sharper version of the argument for (21).
It uses the actual kernel on the full sample.
Even if the degree is arbitrarily close to a root of a local determinant, an **exact** local test is sufficient.

Keep \(B_0,P_s\) for the principal matrices on a set \(S\) of size \(s\le L_n\).
On all sites write
\[
       B^{\rm full}(t)=\sum_j A_j\otimes M_j +t(P\otimes I_n),
       \qquad L_S(t)=B^{\rm full}(t)I_S.
\]
Thus \(L_S\) includes all exterior rows.
Because \(A_\Sigma=0\), the actual kernel of \(A(W)\) is precisely the kernel of \(B^{\rm full}(\lambda)\).
For arbitrary real \(d\) it suffices to have almost surely eventually, on all \(G^2\)-connected sets of size at most \(L_n\),
\[
             \ker L_S(\lambda)\ \subseteq\
                  \ker(X_\Sigma^{\mathsf T}\otimes I_s).             \tag{23}
\]
Here vectors in \(\ker L_S(\lambda)\) are exactly the solutions of the original homogeneous equation supported on \(S\), in the coordinates on that set.
Condition (23) is necessary as well for a bound on all \(X_\Sigma^{\mathsf T}v_i\) by any finite multiple of the maximum of \(\|v_h\|\) outside an arbitrary exceptional set of size at most \(a_n'\), uniformly over \(v\in\ker A(W)\).
Indeed a violating kernel vector extended by zero has that maximum zero for the exceptional set \(S\) itself.
The necessity concerns this component estimate.

To prove sufficiency we show for the actual vector \(v\in\ker A(W)\), with \(u=v|_S\), that
\[
           \|(X_\Sigma^{\mathsf T}\otimes I_s)u\|
                    \le \exp(O((\log n)^8))\,\|L_S(\lambda)u\|.       \tag{24}
\]
As before, choose the maximal-order minor \(P_0(t)\) of the principal matrix that is nonzero at \({\rm i}\).
If \(\lambda\) is at distance at least \(\delta_n=\exp(-(\log n)^6)\) from all its complex roots, then \(|P_0(\lambda)|\ge\delta_n^{as}\) since its leading coefficient is a nonzero integer.
The argument on the principal matrix already gives (24), as its kernel is \(K\) and its rows are included in \(L_S\).

Otherwise let \(\alpha\) be a root within \(\delta_n\).
We claim
\[
                            \|L_S(\alpha)^\dagger\|
                                      \le \exp(C(\log n)^3).          \tag{25}
\]
For rank zero this is immediate.
Otherwise take a nonzero minor of the actual rank at \(\alpha\), with polynomial \(Q_0(t)\) of order and degree at most \(as\).
Its integer coefficients have absolute sum at most \(\exp(O(s\log(2+s)))\), even by the permutation bound with bounded entry coefficients.
Let \(h\) be the absolute leading coefficient of \(P_0\), so \(1\le h\le e^{Cs}\).
Then \(h\alpha\) is an algebraic integer by substitution in the equation for \(P_0\), its field degree is at most \(as\), and every conjugate of \(\alpha\) has modulus at most \(1+e^{Cs}\) by the root bound.
Hence the nonzero algebraic integer \(h^{as}Q_0(\alpha)\) has conjugate moduli at most \(\exp(O((1+s)^2))\).
The product over the field embeddings is a nonzero integer, as one also sees from the constant coefficient of the monic minimal polynomial of this algebraic integer and the multiplicity of each conjugate.
This gives \(|Q_0(\alpha)|\ge \exp(-O((1+s)^3))\).
Bounding the remaining singular values by the polynomial norm of \(L_S(\alpha)\) gives (25), since \(s=O(\log n)\).
All constants are uniform on the selected sets and samples satisfying the graph estimates.

If \(\lambda=\alpha\), (23) and (25) give (24).
For \(\lambda\ne\alpha\), each \(u_0\in\ker L_S(\alpha)\) gives
\[
   0=(I_S u_0)^* B^{\rm full}(\lambda)v
                   -(B^{\rm full}(\alpha)I_Su_0)^*v
              =(\lambda-\bar\alpha)\langle u_0,P_s u\rangle .
\]
This uses selfadjointness of the constant matrix and of \(P\), and the inner product is conjugate linear in the first entry.
Since \(\lambda\) is real, the coefficient is nonzero.
Thus \(P_s u\) is orthogonal to the range \(P_s(\ker L_S(\alpha))\).
Taking \(u_0\) to be the orthogonal projection of \(u\) onto that kernel gives
\[
 \begin{split}
       \|P_s u\|&\le\|P_s(u-u_0)\|
            \le\|L_S(\alpha)^\dagger\|\,\|L_S(\alpha)u\|\\
          &\le e^{C(\log n)^3}
                  \big(\|L_S(\lambda)u\|+\delta_n\|P_s u\|\big).
 \end{split}
\]
Absorb the last term and use \(X_\Sigma\in\operatorname{ran}P\).
This proves (24) with no lower bound on \(|\lambda-\alpha|\).

Apply the deletion proof of (13) with the exterior equations included.
It requires (24) just on the restrictions of the actual kernel vector, since these are the columns used after deletion.
The fixed input \(v\) remains the same throughout all rounds.
On each final component the right side before the exponential factor is controlled by the entries already bounded and the polynomial multiplier \(\lambda\), since the distance to every other component is greater than two.
Thus (13) follows and proves the spectral conclusions under (23).

In particular a deterministic sufficient condition, with **no** separation from the excluded numbers, is that \(\lambda\) is not a root of any nonzero integer polynomial of degree at most \(a L_n\) and coefficient absolute sum at most \(\exp(C L_n)\), with the constant of the principal minor bound.
For such \(\lambda\) the principal kernel on every indicated set equals \(K\), hence (23).
For each \(n\) one can use \(L_n\le \lceil 400\log n\rceil\) in this exclusion eventually, so it leaves only finitely many possible exceptions at that size.
It also follows directly by (23) that every deterministic sequence with \(\lambda\) eventually transcendental, or of algebraic degree above \(a L_n\), is allowed.

## Current assessment

[Selected decision](#decision-transmitted-component-reviewed)

## Assessment history

### Decision transmitted-component-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:41 |
| status | open |
| reason | The proposed observation uses the stable actions on both orientations, a shortened outer pencil and orthogonality at distinct spectral parameters. The reductions, actual kernel test and explicit examples need independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Centered applications](#statement) | All-size conclusions under a component condition for the prescribed triangular denominator and examples. |
| support | [Family](#family) | Original hypotheses and conclusion for (14). |
| argument | [Changing one outer group](#argument) | Intertwined kernel bases and the two forced equations. |
| argument | [Joint selector](#selector) | Identity on the retained factors and zero on the three omitted slots. |
| argument | [Actual observations](#read) | Two substitutions, stable readings and the required kernel component. |
| support | [Copies](#copies) | Multiplicities, restricted noisy factors and arbitrary full flags. |
| support | [Example at all degrees](#all-degrees) | Concrete letters and coefficient choices for (18)–(19). |
| argument | [Strict expansion](#strict) | Verification on the restricted and full pencils. |
| argument | [Scalar estimate](#shift) | Control of the shifted matrix for every real diverging degree. |
| argument | [Several channels](#larger) | Integer matrix coefficients with full column rank sum. |
| support | [Second family](#integer) | Integer degree test, rational extensions, large degrees and (22). |
| argument | [No root distance condition](#exact) | Full restricted equations and orthogonality at distinct parameters for the actual kernel. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations and almost sure comparison. |
| dependency | [the centered indicator model (1) and the spectral conclusions](Yin_C_F0809_v1.md#statement) | Normalized inputs and the all-size conclusions at arbitrary diverging degree. |
| dependency | [graph and deletion process](Yin_C_F0809_v1.md#graph) | Graph counts and iterative removal down to small components. |
| dependency | [stable ideal and actual forces](Yin_C_F0809_v1.md#test) | The signed stable spaces and selectors. |
| dependency | [estimates (7)–(10)](Yin_C_F0809_v1.md#peel) | Projected Gaussian forces, site bounds and the conclusion needed for the transfer. |
| dependency | [restricted equations (11)–(13)](Yin_C_F0809_v1.md#shorter) | Bounds for observations satisfying a closed smaller equation. |
| dependency | [the free injectivity test for full pencils](Yin_C_F0385_v15.md#statement) | Free injectivity from a full affine pencil. |
| dependency | [the changed physical pencil (2)](Yin_C_F0660_v1.md#statement) | Change of the third group on the actual kernel. |
| dependency | [the change of basis rule (S7)](Yin_C_F0653_v1.md#flip) | Change of input and output channel coordinates in the two stable ideals. |
| dependency | [the changed system](Yin_C_F0660_v1.md#bases) | Pure middle probes and unbordered equations on the original slots. |
| dependency | [density on the strict diagonal factors](Yin_C_F0628_v1.md#actions) | Simultaneous density on restricted diagonal factors in both orientations. |
| dependency | [same spectral transfer](Yin_C_F0809_v1.md#transfer) | Reproduction on all but a small fraction of centers and consequences for the true evaluation. |

### Decision transmitted-component-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:47 |
| status | proved |
| reason | The independent review verifies the selector, the component bound, the extension to copies and the orthogonality calculation on the actual kernel. The large-degree statement now specifies that the arithmetic restriction removed is on the degree parameter, retaining the integer coefficient matrices as reviewed. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Centered applications](#statement) | All-size conclusions under a component condition for the prescribed triangular denominator and examples. |
| support | [Family](#family) | Original hypotheses and conclusion for (14). |
| argument | [Changing one outer group](#argument) | Intertwined kernel bases and the two forced equations. |
| argument | [Joint selector](#selector) | Identity on the retained factors and zero on the three omitted slots. |
| argument | [Actual observations](#read) | Two substitutions, stable readings and the required kernel component. |
| support | [Copies](#copies) | Multiplicities, restricted noisy factors and arbitrary full flags. |
| support | [Example at all degrees](#all-degrees) | Concrete letters and coefficient choices for (18)–(19). |
| argument | [Strict expansion](#strict) | Verification on the restricted and full pencils. |
| argument | [Scalar estimate](#shift) | Control of the shifted matrix for every real diverging degree. |
| argument | [Several channels](#larger) | Integer matrix coefficients with full column rank sum. |
| support | [Second family](#integer) | Integer degree test, rational extensions, large degrees and (22). |
| argument | [No root distance condition](#exact) | Full restricted equations and orthogonality at distinct parameters for the actual kernel. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations and almost sure comparison. |
| dependency | [the centered indicator model (1) and the spectral conclusions](Yin_C_F0809_v1.md#statement) | Normalized inputs and the all-size conclusions at arbitrary diverging degree. |
| dependency | [graph and deletion process](Yin_C_F0809_v1.md#graph) | Graph counts and iterative removal down to small components. |
| dependency | [stable ideal and actual forces](Yin_C_F0809_v1.md#test) | The signed stable spaces and selectors. |
| dependency | [estimates (7)–(10)](Yin_C_F0809_v1.md#peel) | Projected Gaussian forces, site bounds and the conclusion needed for the transfer. |
| dependency | [restricted equations (11)–(13)](Yin_C_F0809_v1.md#shorter) | Bounds for observations satisfying a closed smaller equation. |
| dependency | [the free injectivity test for full pencils](Yin_C_F0385_v15.md#statement) | Free injectivity from a full affine pencil. |
| dependency | [the changed physical pencil (2)](Yin_C_F0660_v1.md#statement) | Change of the third group on the actual kernel. |
| dependency | [the change of basis rule (S7)](Yin_C_F0653_v1.md#flip) | Change of input and output channel coordinates in the two stable ideals. |
| dependency | [the changed system](Yin_C_F0660_v1.md#bases) | Pure middle probes and unbordered equations on the original slots. |
| dependency | [density on the strict diagonal factors](Yin_C_F0628_v1.md#actions) | Simultaneous density on restricted diagonal factors in both orientations. |
| dependency | [same spectral transfer](Yin_C_F0809_v1.md#transfer) | Reproduction on all but a small fraction of centers and consequences for the true evaluation. |
| review | [Independent review](../audits/reviews/Yin_R_F0814_v1.md#finding) | Independent review of the transmitted component, repeated blocks, explicit examples and exact local kernel test. |
