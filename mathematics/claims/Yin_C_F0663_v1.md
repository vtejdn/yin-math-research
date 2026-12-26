---
author: Yin
---

# Failure of the original matching equations and convergence after changing the kernel border

<a id="statement"></a>
## What the three examples distinguish

Use the [triangular arrays and Moore–Penrose convention](../tasks/Yin_T_F0012_v4.md#axis-b-operators) with (L-off), (D-trunc) and the [single strict numerator conventions](Yin_C_F0661_v1.md#statement).
Put
\[
           M_z=\begin{pmatrix}D-z&C\\ B&Q\end{pmatrix},\qquad
           R=D-CQ^\dagger B,\qquad g_1=n/(\log n)^6.
\]
Use these labels throughout the examples.
The unrelaxed [concentration hypothesis](Yin_C_F0659_v1.md#statement) for all sufficiently large sizes is
\[
\begin{gathered}
   v_n\ge1,\quad (v_n+\log n)\log n=o(g_1),\qquad
                    \liminf_n n\alpha_n/\log n>2,\\
   \sup_{u\in\mathbb C}\mathbb P\{|(W_j)_{ih}-u|\le e^{-v_n}\}\le1-\alpha_n
               \quad(j\text{ active},\ i<h),\\
    \log(1+\max_{j,i}|(W_j)_{ii}|)=o(g_1)\quad\text{almost surely}.
\end{gathered}                                                         \tag{1}
\]
Use algebraic eigenvalue weights \(1/(mn)\), the normalized channel trace and the affiliated inverse in the weak limit
\[
          \mu_{R(W)}\Longrightarrow
                   \mu^{\rm Br}_{D(s)-C(s)Q(s)^{-1}B(s)}
                      \qquad\text{almost surely}.                     \tag{2}
\]
Write (B), (H) and (R) for [the bordered identity, its physical pencil and the rank condition](Yin_C_F0660_v1.md#statement), respectively (1), (2) and (R) there.
Use the insertion \(J\), the kernel bases \(U,V,D_L,D_K^*\) and the changes \(Z_L,Z_R\) of that identity.
A literal affine representation here is the special case with no changes and two level-independent affine maps that send the two auxiliary kernels bijectively to the prescribed kernel spaces for every finite Hermitian tuple.

* For [the thirteen-letter example](#obstruction), the earlier static channel identity fails at every mark, even after arbitrary fixed literal affine replacements of the two kernels at all finite Hermitian tuples.
  The same holds for [the nineteen-letter example](#shearexample).
  In the former we give an array satisfying (1) and another [allowing two sparse colors and a large diagonal](#thinexample) on which (2) follows from the one-step test.
  For the latter, (B) gives (2) for each of the arrays considered for it below.
* For both numerators a single [isolated site](#dynamic) can force the homogenized first coordinate to vanish at every ordinary comparison site for the full physical test.
  With independent sizes the obstruction can persist infinitely often at [the exact concentration endpoint](#threshold) \(n\alpha_n=2\log n\).
  The remaining conditions in (1) hold there.
* For [a sixteen-letter example with one large diagonal](#largediagonal), or for [atomless laws with a very small typical radius](#smallradius) on the first two numerators, the cost can instead be at least \(e^{a_n/2}\) with any prescribed \(a_n\ge g_1\).

In the dynamic tests the Gaussian solution probe and the first matching equations are specified below.
The almost sure failures apply for each fixed pair of literal representations at almost every level on the indicated sizes.
The exceptional event may depend on the pair.
These are limitations of those equations and bounds.
They give no failure of (2).

<a id="argument"></a>
<a id="obstruction"></a>
## A polynomial kernel image obstructing every affine replacement in the channel test

The first example distinguishes convergence in (2) from the earlier sufficient tests.
There are thirteen selfadjoint letters, with \(X=W_2,\ Z=W_3,\ Y=\sum_{j=1}^{13}W_j\).
Take the denominator
\[
         Q=\begin{pmatrix}
              W_1& X&0&0\\0&I&Y&0\\0&0&I&Z\\0&0&0&I
            \end{pmatrix}.
\]
At each finite tuple its two kernels consist of
\[
       (u,0,0,0)\in\ker Q,\qquad
       (u,-Xu,YXu,-ZYXu)\in\ker Q^*,\qquad u\in\ker W_1 .              \tag{3}
\]
These formulas follow by triangular substitution, and free injectivity follows from that of the first semicircular element.
Use one output channel and drift \(-z E_{11}+E_{33}+E_{44}+E_{55}\) in the numerator.
The first four noise matrices are
\[
       E_{22}+E_{34},\qquad E_{23}+E_{34},\qquad
       E_{45}+E_{34},\qquad E_{34}.
\]
Take the remaining nine to be \(E_{34}+G\) for the nine first row and first column units \(G\), without repeating \(E_{11}\).
The lower right pencil is exactly \(Q\).
The coefficient span contains all first row and first column units and \(E_{22}\).
Any subspace with some nonzero first coordinate has full image span.
On the other four coordinates the drift plus \(E_{22}\) acts as identity, and the first row units give an extra dimension on each nonzero subspace there.
This proves strict expansion.
Any two-sided change preserving the noises fixes all the first row and first column units, hence consists of inverse scalar changes.
This precludes equivalence to constants, by comparing two distinct regular levels.
The fourth noise and \(E_{34}+E_{14}\) have the same kernel, whereas their transposes have distinct kernels.
Thus no signed transpose equivalence is possible.

Suppose one tries to use any fixed affine \(N_L,B_L\) as in [the kernel representation (9)](Yin_C_F0643_v1.md#reduction).
Write \(P=N_L,\ H=B_L\) in this calculation, with subscripts \(0,j\) for their coefficients.
Thus \(H\) sends \(\ker P\) bijectively to the second kernel in (3) at **every** finite Hermitian tuple.
At the zero tuple of size one take the unique \(\eta\in\ker P_0\) with \(H_0\eta=e_1\).
For any finite exterior tuple \(T\) with \(T_1\) invertible, \(P(T)\) is invertible.
Add the zero site first and perturb letter two by
\[
                \varepsilon\begin{pmatrix}0&b^*\\ b&0\end{pmatrix}
\]
for any column \(b\) on the exterior, leaving the other letters block diagonal.
The first letter still has precisely the new coordinate as kernel.
Take the preimage under \(H\) of the second vector in (3) with \(u\) that coordinate.
It depends differentiably on real \(\varepsilon\) near zero, since the stacked equations with matrices \(P,H\) are consistent and a fixed full column rank minor remains invertible.
At zero its only nonzero site is \(\eta\).
Differentiating the exterior \(P\) equations gives the exterior derivative \(-P(T)^{-1}(P_2\eta\otimes b)\), in channel order.
The derivative of the image in (3) on the exterior is \((0,-b,Y(T)b,-Z(T)Y(T)b)\).
Consequently
\[
       H(T)P(T)^{-1}(P_2\eta\otimes I)
           =H_2\eta\otimes I+
                 \begin{pmatrix}0\\I\\-Y(T)\\ Z(T)Y(T)\end{pmatrix}.
                                                                         \tag{4}
\]
For each fixed size this identity extends to all complex tuples with \(P(T)\) invertible.
Indeed multiply by the determinant and use polynomial vanishing on a nonempty open subset of the real vector space of Hermitian tuples, whose real coordinate basis is also a complex basis of the complex matrix space.

Choose any invertible substitution \(U=P(T)\) of auxiliary order \(b_0\), and denote the normalized generators by \(L_{j,E}=U^{-1}(P_j\otimes E)\).
For every noise index \(*\), the generator \(L_{*,I}\) lies **outside** the stable power of the normalized noise ideal.
To prove this, use \(m'+1\) repeated diagonal copies of \(T\) in (4), with arbitrary consecutive superdiagonal blocks in the letters.
At step \(h\) let only the letter \(j_h>0\) have a nonzero such block \(D_h\).
The upper right block on the left of (4) is
\[
 (-1)^{m'-1}
   \left(H_{j_1}\otimes D_1-H(T)L_{j_1,D_1}\right)
     L_{j_2,D_2}\cdots L_{j_{m'},D_{m'}}
                          U^{-1}(P_2\eta\otimes I).
                                                                         \tag{5}
\]
This follows by inverting the upper bidiagonal matrix with diagonal \(U\).
The expression vanishes whenever \(m'\ge3\), since the right side of (4) has degree two.
If \(L_{*,I}\) were in the stable power, it could be expressed as a sum of products of at least two normalized noise generators, with a possible initial factor \(I\otimes E\).
Indeed powers of the ideal give words with the requisite noise count, and one can replace each drift by
\[
       L_{0,E}=I\otimes E-\sum_{j>0}L_{j,T_j E}.
\]
An intervening matrix unit on the right of a noise generator is absorbed in its auxiliary matrix.
To handle a possible initial \(I\otimes E\) in each product, note that the identities (5) with \(m'\ge3\) allow \(D_1\) to be multiplied on the right by \(E\).
The first parenthesis then acquires exactly this right multiplier \(I\otimes E\).
Thus (5) would vanish also for \(m'=2,\ j_1=3,\ j_2=*,\ D_1=D_2=I\).
But the fourth channel on the right of (4) is \(Z(T)Y(T)\), whose indicated upper right block is identity for every \(*\).
This proves the assertion.

Now [the channel test](Yin_C_F0643_v1.md#actions) on the enlarged tuple, in either orientation regime, would give on its first diagonal block
\[
                    P_*\sum_{j>0}K_j'P_j=P_*,
                   \qquad K_j'\in\mathcal T(P).
\]
In fact taking diagonal blocks respects the triangular normalized products, and the stable power maps into the stable power of the diagonal representation.
Each \((K_j'P_j)\otimes I\) belongs to that stable power, since \(K_j'\otimes I\) belongs to its right product with \(U^{-1}\) by [the auxiliary block calculation](Yin_C_F0643_v1.md#prescription).
Multiplying the amplified equality by \(U^{-1}\) gives the impossible membership of \(L_{*,I}\).
The contradiction applies to every choice of affine kernel representations in that test, independently of the size and coefficients of the second representation.

For an actual array take zero diagonals, purely imaginary strict uppers in the first color with independent centered uniform imaginary parts of variance \(1/n\), and independent real Gaussians of variance \(1/n\) in the second.
In every remaining color take independent centered real signs of modulus \((n p_n)^{-1/2}\) with total probability \(p_n=(\log n)^2/n\), and zero otherwise, for large sizes.
Use independent colors and Hermitian reflection throughout.
These arrays meet the exact signs, (L-off), (D-trunc) and (1), the latter with \(v_n=(\log n)^2\) and \(\alpha_n=p_n/2\) for large \(n\).
At every odd size \(W_1\) is alternating and has a nonzero kernel.
Conditionally on \(W_1\), for any fixed nonzero vector \(u\) of that kernel and each site \(i\), at least one of \(u_i,(Xu)_i\) is nonzero almost surely.
Indeed when \(u_i=0\) there is a nonzero coefficient at another site in the Gaussian row.
The third component of \(Q_*^*\pi_i(u,-Xu,YXu,-ZYXu)\) is \(-(Xu)_i\) for every letter.
For odd sizes at least three, a kernel vector can almost surely be taken with all entries nonzero, since every principal deletion of \(W_1\) is invertible by the nonzero determinant polynomial on even alternating matrices.
Then also \((Xu)_i\ne0\) almost surely at every site by the same Gaussian argument.
Thus [the local kernel test](Yin_C_F0644_v1.md#statement) supplies no site on these sizes.
Thus (2) follows from the concentration theorem under the indicated signs, even though neither of these earlier tests applies.

<a id="shearexample"></a>
### A change of column in a system with four denominator channels

Use \(m=2,\ q=4\), with channel order \(x_1,x_2,y_1,y_2,y_3,y_4\), also denoting the coordinate vectors by these letters.
Use the denominator of (3) with \(Y\) the sum of all nineteen letters.
Take the drift
\[
               -z(E_{11}+E_{22})+E_{44}+E_{55}+E_{66}
\]
and take the first five noise coefficients to be
\[
    E_{33}+E_{45},\quad E_{34}+E_{45},\quad E_{56}-E_{62}+E_{45},
     \quad E_{45}+E_{26}+E_{51},\quad E_{45}.
\]
Take the remaining fourteen to be \(E_{45}+G\) for \(G=E_{a1}\) with \(1\le a\le6\), or \(G=E_{1a},E_{2a}\) with \(3\le a\le6\).
The induced lower right block is the required \(Q\).
Any subspace with nonzero first coordinate somewhere has full image span by the first column units.
On the subspace \(x_1=0\), if the projection of an input space onto the four denominator channels has dimension \(d'>0\), both first coordinates belong to its image span by the indicated row units.
The drift plus \(E_{33}\) gives dimension \(d'\) in the projection of that span onto the denominator channels.
Thus the image dimension is at least \(2+d'\) and the input dimension at most \(1+d'\).
The remaining line \(x_2\) has the two independent images \(-z x_2,-y_4\) for \(z\ne0\).
This proves strict expansion.
Any two-sided change preserving the noises has scalar left multiplier, by the first column units.
The rows seen by the noises span all six input rows, including the second by the third noise, so the right multiplier is the inverse scalar.
This excludes equivalence to constants.
The matrices \(E_{45}\) and \(E_{45}+E_{15}\) have identical kernels and their transposes do not, excluding all signed transpose equivalences.

Use
\[
        N_L=\begin{pmatrix}W_1&0\\X&I\end{pmatrix},\qquad
        N_R=W_1,\qquad F_R=y_1^{\mathsf T},\qquad F_{RL}=0,\qquad
        F_L=\big(y_1,\ y_2-(y_3+z x_2)Y\big).
\]
Here \(X=W_2,\ Z=W_3\) as in (3).
Choose a common basis \(u\) of \(\ker W_1\) and lift it to the indicated kernels by (3) and by \((u,-Xu)\) for \(N_L\).
For each such column put \(r_2=-Xu,\ r_3=-Y r_2,\ r_4=-Z r_3\).
Take the corresponding column of \(Z_L\) to be \(x_2 r_3\), and take \(Z_R=0\).
Since \(M_z x_2=-z x_2-y_4 Z\),
\[
       y_1u+y_2r_2+y_3 r_3+y_4 r_4-M_z x_2 r_3
                  =y_1u+y_2 r_2+(y_3+z x_2)r_3
                  = F_L\binom{u}{r_2} .
\]
Also \(D_K Z_L=0\) and \(V^* F_R=D_K\).
The outer pencils are freely injective by their triangular form and their diagonal entries.
This proves (B) on every finite tuple, with level-independent \(Z_L\).
For the fourth letter the only coefficient outside the middle is in the middle row from \(-F_L\).
Its image lies in the span of \(y_3+z x_2\), which is contained in the image of \(M_4=E_{45}+E_{26}+E_{51}\).
Thus (R) holds with rank three.

Use the [array from the obstruction](#obstruction), now taking \(p_n=\sqrt{\log n}/n\) in colors three through nineteen.
The normalized nonzero sizes in those colors tend to zero, giving (L-off), and the diagonals vanish.
The atom at zero violates (1).
The obstruction (4)–(5) applies unchanged to all nineteen letters, since every one of them enters \(Y\).
Again there is almost surely no good site for the local kernel test in odd sizes at least three.
The original signed condition holds for all the letters, with the sign negative only on the first.
Thus (R) for (B) proves convergence in an example left outside both the literal affine matching test and the unrelaxed condition (1).

<a id="dynamic"></a>
## Failure of matching on the actual columns with the original first equations

The [selection by minors](Yin_C_F0657_v1.md#visibility) for the actual columns uses all sites for the initial normalization and ordinary sites for the target equations.
Under (L-off) and (D-trunc) the actual first-direction matching can be impossible, even allowing **every** direction on the primary stars, independently of any restriction to an ideal.
Here we test precisely the [full physical slots and common first equations](Yin_C_F0643_v1.md#matching), either in [the square projection system](Yin_C_F0624_v1.md#pencil) or with the [modified slots (3)](Yin_C_F0661_v1.md#slots).
We allow **any fixed pair of literal affine kernel representations** as in [the reduction (9)–(10)](Yin_C_F0643_v1.md#reduction), including the original copies of \(Q^*\).
This is a limitation of that implementation of the comparison.

Use either of the two examples of numerators above.
In both take zero diagonals, centered real uniform entries of variance \(1/n\) in all colors from two onwards, and the same purely imaginary first color as in [the obstruction](#obstruction) except at edges meeting site \(1\).
On each such strict upper edge of this color put zero with probability \(1-n^{-5}\), and each of \(\pm \mathrm i n^2\) with probability \(n^{-5}/2\).
Use the same independence and Hermitian reflection as before.
These entries have variance \(1/n\) and affect only \(O(n)\) of the \(O(n^2)\) entries of the [averaged Lindeberg condition](../tasks/Yin_T_F0013_v2.md#input-model).
In particular (L-off) holds, although (1) fails in this one color on these edges.
The exact signs hold.
By summability all the exceptional entries are zero eventually almost surely.
At odd sizes the complementary even alternating block is invertible almost surely by the same polynomial test as before.
Thus, eventually on the odd sizes,
\[
        \ker W_1=\mathbb C e_1,\qquad
               (X e_1)_i\ne0 \quad(i\ne1).                            \tag{6}
\]
The second property uses the continuous entries of \(X\).
In particular the local kernel test can use at most one site.

Write \(\ell=\left(\begin{smallmatrix}e_1\\-Xe_1\\YXe_1\\-ZYXe_1\end{smallmatrix}\right)\), and let \(A=N_L,\ F_L'=B_L\) be any literal left representation.
Let \(r\) be the unique vector in \(\ker A(W)\) with \(F_L'(W)r=\ell\).
For this representation there is a fixed channel row \(a'\) such that at **every** letter \(j>0\),
\[
                  a' A_j \pi_i r=(Xe_1)_i\qquad (i\ne1).              \tag{6a}
\]
This identity is deterministic whenever \(\ker W_1=\mathbb C e_1\).
To prove it add a single exterior site with scalar tuple \(T_s=(1,0,s,0,\ldots,0)\), \(s=0,1\).
At first the preimage is \(r\) extended by zero, since \(A(T_s)\) is invertible.
Perturb the edge from \(i\) to this new site by a real \(\varepsilon\) in letter \(j\) and its reflection.
The first kernel \(\ker W_1=\mathbb C e_1\) persists for small \(\varepsilon\), even for \(j=1\), by invertibility on the complement of \(e_1\).
Also \(Xe_1\) stays fixed.
Differentiate the preimage equations as in (4), now with the exterior equation giving derivative \(-A(T_s)^{-1} A_j \pi_i r\).
The derivative of the fourth channel of \(\ell\) at the exterior site is
\(-s(Xe_1)_i-\mathbf1_{\{j=3\}}(YXe_1)_i\).
Consequently
\[
 e_4^{\mathsf T} F_L'(T_s) A(T_s)^{-1} A_j\pi_i r
       =e_4^{\mathsf T}(F_L')_j\pi_i r+s(Xe_1)_i
                                        +\mathbf1_{\{j=3\}}(YXe_1)_i .
\]
Subtract at the two values of \(s\) to get (6a), with \(a'\) the difference of the two left multipliers.

Take the ordinary test sites \(O_1\) with \(1\) omitted, as permitted by the [omission schedule](Yin_C_F0623_v1.md#certificates).
For a Gaussian middle probe \(f\) there, the first unknown in the initial solution is \(t_f r\).
We show that for each fixed pair of representations \(t_f\) is almost surely nonzero at almost every level, eventually on the odd sizes.
This also deals with the possible input exclusions from the right representation.

On the subspace of sources supported on \(O_1\) and perpendicular in each channel to the site images of \(\ker N_R^*\), the input correction in the square system is zero.
For the modified slots, formed for the new three diagonal pencils in the same triangular orders, the added last source has zero pairing with \(\ker N_R^*\) there.
Thus on this subspace \(t_f\) is the coefficient of \(\ell\) in the original pure middle equations.
The subspace has codimension \(o(n)\) in the full middle space and is level independent.
For sources on the first \(m\) channels the coefficient before any restriction is
\[
               \frac{\ell^* B}{\|\ell\|^2}\,(R-z)^{-1} f .
\]
Indeed \(Bx+Qy=t_f\ell,\ y\perp\ker Q\), so \(x=(R-z)^{-1}f\) and testing against \(\ell\) gives the formula.
As the level varies, the rows acting on the free input before restriction span a space of dimension at least \(n\) almost surely.
It suffices by the expansion at infinity to show that
\[
                     \ell^* B R^j,\qquad 0\le j<n ,
\]
are independent even on restriction to the first output channel.
For fixed \(W_1\) as in (6), this is a nonzero polynomial test in the other independent real entries after clearing denominators.
In fact \(Q^\dagger=(Q^*Q+\pi_{\ker Q})^{-1}Q^*\) with fixed kernel by (3).
For a witness set \(X=Z=0\) and let the letter carrying the extra unit \(E_{11}\) equal the adjacency matrix of the path \(1,2,\ldots,n\).
Let the letter carrying the extra unit \(E_{m+1,1}\) equal \(e_1e_n^{\mathsf T}+e_ne_1^{\mathsf T}\), and put every other letter except \(W_1\) equal to zero.
These two units occur in both lists of coefficients.
Then \(C=0\), \(\ell\) has only its first component \(e_1\), and the displayed rows on the first output channel are \(e_n^{\mathsf T}\) times successive powers of the path adjacency matrix.
Each step reaches one new coordinate with coefficient one, proving independence.
The continuous product law now gives the rank assertion.
Hence restriction to the indicated subspace cannot kill the entire rational row.
A Gaussian probe on \(O_1\) almost surely gives a nonzero rational function, proving the claim.

Now put \(\delta=R_h Z_s f_{\rm full}\), using the full source of the corresponding system at the initial member \(s\).
Take any nonempty collection of primary centers in \(O_1\) and any first axes of any colors as in the [stacked comparison](Yin_C_F0643_v1.md#matching).
All their changed edges avoid site \(1\).
For each real axis differentiate the preimage \(r\) along the indicated Hermitian perturbation of the letters.
The kernel of \(W_1\) remains \(\mathbb C e_1\) locally, and \(Xe_1\) is unchanged.
Thus (6a) holds along the variation and the derivatives satisfy
\[
             A\dot r=-\dot A r,\qquad
               a' A_j\pi_i\dot r=0\qquad (i\ne1,\ j>0).
\]
Extend these identities complex linearly to every direction \(x\) on the axes.
By the [common equation \(\alpha_x Z_s f_{\rm full}=0\)](Yin_C_F0636_v1.md#statement), the source \(\beta_x\delta\) equals the full increment applied to the initial solution.
Its first group in the three original blocks is therefore \(t_f\dot A r\).
Writing \(r'\) for the first group of \(Z_s\beta_x\delta\), the first row says \(A(r'+t_f\dot r)\) plus the border is zero.
By transversality the border vanishes, and hence \(r'=-t_f\dot r+t' r\) for some scalar \(t'\).

The common equation \(R_h Z_s\beta_x=0\) forces \(\pi_h r'=0\) at every primary center.
Applying \(a'A_j\) there gives \(t'=0\) by (6) and (6a).
At any ordinary comparison site \(i\) and for **every** marked letter \(*\), the row \(a'\) applied to the first group of the required matching equation now reads
\[
                0=a'A_*\pi_i r'=t_f a'A_*\pi_i r=t_f(Xe_1)_i\ne0 .
\]
Here we tried to match with \(\xi_0=1\), possible by scaling if nonzero.
It follows that the homogenized matching kernel has first component identically zero at every such comparison site, regardless of the number of primary axes or the size of their coefficients.
The test (7) of the earlier matching argument fails already on the row extracting this first component.

For the second numerator the change of column in [the preceding example](#shearexample) still proves (2) on this very array.
The obstruction therefore separates two ways of handling the same singular samples.
It leaves open the convergence assertion for arbitrary noiseless triangular layers under the original array assumptions.

<a id="threshold"></a>
### The endpoint for this form of matching

The same obstruction occurs infinitely often with concentration parameters \(v_n=(\log n)^2\) and \(\alpha_n=2\log n/n\) in (1), even with zero diagonals and uniformly vanishing normalized strict upper bounds.
For large \(n\) put \(p_n=2\log n/n\) and let \(B_n\) be the first \(b'_n=\lfloor n/\log n\rfloor\) sites.
Take the initial omitted interval to contain \(B_n\), permitted by [the sublinear choice of its length](Yin_C_F0623_v1.md#certificates).
In the preceding example now use the sparse first color on **all** edges meeting \(B_n\).
On each such strict upper edge put zero with probability \(1-p_n\) and otherwise
\[
                \frac{\mathrm i\,\varepsilon V}
                          {\sqrt{n p_n\,\mathbb E V^2}},
\]
where \(V\) is uniform on \([1,2]\) and \(\varepsilon\) is an independent fair sign.
Use independent drawings and the same continuous laws as in the preceding example on the other entries.
Take independent sizes.
All normalized strict upper variances are \(1/n\).
The concentration bound holds since the continuous part of each sparse entry stays more than \(2e^{-v_n}\) away from zero and has total mass \(p_n\), and the dense laws have densities bounded by \(C\sqrt n\) on their supporting lines.
There is a zero atom of mass exactly \(1-2\log n/n\).

At an odd size, a specified \(v\in B_n\) is isolated in \(W_1\) with probability \((1-p_n)^{n-1}\sim n^{-2}\).
Conditionally on this event the complementary even alternating matrix is invertible with probability \(1-o(1)\), uniformly in \(v\).
Indeed with probability \(1-o(1)\) the nonzero edges match \(B_n\setminus\{v\}\) into distinct sites outside \(B_n\).
If a matching does not exist, some set of \(h\) sites on the first side has fewer than \(h\) neighbors on the other side.
This is the contrapositive of [Hall, Theorem 1, p. 27](../literature/pdf/Hal35.pdf#page=2) for the indexed neighborhoods.
Indeed from an unmatched first site of a maximum matching follow unmatched edges forward and matched edges back.
Every reached opposite site must be matched to a reached first site, since otherwise reversing along an augmenting path enlarges the matching.
All neighbors of the reached first sites are reached, and the starting site remains unmatched.
The conditional union bound for this event is at most
\[
 \sum_{h=1}^{b'_n-1}
    \binom{b'_n-1}{h}\binom{n-b'_n}{h-1}
              (1-p_n)^{h(n-b'_n-h+1)}
       \ \le\ \frac{1}{n}\sum_{h=1}^{b'_n-1}
                             \left(\frac{e^4}{\log n}\right)^h=o(1).
\]
Here \(n-b'_n-h+1\ge n-2n/\log n\).
The even number of unmatched sites outside \(B_n\) can be paired within the dense part.
On this support the determinant is a nonzero polynomial by using only the matching edges, and the conditional nonzero entries have a joint density on their supporting lines.
This proves the conditional assertion.

The events of isolation with invertible complement are disjoint over \(v\).
Thus their union has probability asymptotic to \(1/(n\log n)\).
The sum over odd sizes diverges, so by independence the event occurs infinitely often almost surely.
On those sizes (6) and its proof apply with \(v\) in place of \(1\), permuting the path witness in the rank test accordingly.
The primary and secondary sites in use all avoid \(v\).
Thus the [actual failure of matching](#dynamic) persists at the endpoint for each fixed literal representation.
For the second numerator (2) still follows from the changed border and its rank test.

<a id="largediagonal"></a>
### A single large diagonal can force large directions

We next keep continuous dense strict uppers in every color and (D-trunc).
One diagonal of size \(e^{a_n}\), with any prescribed \(a_n\ge g_1\), can force
\[
            |\xi_0|\le e^{-a_n/2}\|x\|                                \tag{6b}
\]
on the [same homogenized matching kernel](#dynamic), for every fixed pair of literal representations.
We use a bounded number of primary axes with polynomially bounded edge differences.
Thus even the norm bound in [the earlier test (7)](Yin_C_F0643_v1.md#matching) can fail at its stated scale.
For \(a_n=n\) no cost \(e^{o(n)}\) suffices.

Use one more internal layer in (3).
Write \(X=W_2,\ U_3=W_3,\ Z=W_4,\ Y=\sum_{j=1}^{16}W_j\).
Take \(m=1,\ q=5\) and for \(Q\) use the upper bidiagonal pencil with diagonal \(W_1,I,I,I,I\) and successive upper entries \(X,U_3,Y,Z\).
The numerator drift is \(-zE_{11}+\sum_{j=3}^6E_{jj}\).
Its first five noises are
\[
      E_{22}+E_{45},\quad E_{23}+E_{45},\quad
      E_{34}+E_{45},\quad E_{56}+E_{45},\quad E_{45},
\]
and the other eleven are \(E_{45}+G\) over all first row and first column units \(G\).
As in [the first example](#obstruction), the first row and column units and \(E_{22}\) give strict expansion and inequivalence to constants, and \(E_{45},E_{45}+E_{15}\) exclude every signed transpose equivalence by their kernels.
Free injectivity follows from the same triangular calculation.
For a one-dimensional kernel of \(W_1\) spanned by \(u\) the left kernel vector is
\[
         \ell=(u,-Xu,U_3Xu,-Y U_3Xu, ZY U_3Xu),
                      \qquad \ell_3=U_3 X u .
\]
The right kernel consists of the first component from \(\ker W_1\) with all others zero.

Take continuous centered uniforms of variance \(1/n\) on the imaginary line for the first color and on the real line for all the others, with independent strict uppers as before.
For color three use instead the real variable \(\varepsilon V/\sqrt{n\mathbb E V^2}\) with \(\varepsilon,V\) as in [the endpoint construction](#threshold), so that the absolute values are also bounded below by \(c/\sqrt n\).
Take all diagonals zero except \(X_{11}\), which is an independent fair sign times \(e^{a_n}\).
This gives (L-off), (D-trunc), the exact transpose signs and the first bound of (1) with \(v_n=(\log n)^2\) and \(\alpha_n=1/2\) eventually.

In odd sizes choose \(u\) with \(u_1=1\).
Almost surely the complementary even matrix \(A_0'= (W_1)_{\{1\}^c,\{1\}^c}\) is invertible and eventually has inverse of polynomial norm.
For the norm, remove any two of its sites.
The remaining even alternating matrix is invertible almost surely by the determinant polynomial, with the empty case allowed.
The Schur complement on the two sites is alternating with upper entry equal to the original fresh entry plus a translation independent of it.
Thus the corresponding off-diagonal entry of \((A_0')^{-1}\) has modulus above \(n^6\) with probability at most \(C\sqrt n\, n^{-6}\), by the uniform density.
Its diagonal vanishes, and a union over all pairs is summable.
In particular \(u\) has polynomial norm by solving the complementary equations.

Use only primary stars and leaves off site \(1\), as in the omitted interval construction.
At each real primary axis the first variation of \(W_1\) is still purely imaginary alternating, since the candidate values lie on that line.
The kernel therefore persists locally at odd size and the normalized \(u\) varies differentiably.
For a complex combination \(x\) of the axes extend the derivatives linearly.
With the bounded number of axes and polynomial bounds on the candidate differences, the derivative of \(u\) has norm at most \(n^C\|x\|\) by the same complementary equations.
Write \(X=X_{11} e_1 e_1^{\mathsf T}+X^\circ\).
Then
\[
                \ell_3=X_{11} U_3 e_1+ U_3 X^\circ u .
\]
The first term does not vary on these axes, and the second and its derivative have norms bounded by \(n^C\) and \(n^C\|x\|\), respectively.
Consequently, uniformly for \(i\ne1\),
\[
       |(\ell_3)_i|\ge e^{a_n}/n,\qquad
               |(\dot\ell_3)_i|\le n^C\|x\|                            \tag{6c}
\]
eventually almost surely.

For any literal representation \(A=N_L,\ F_L'=B_L\) and \(r\in\ker A\) with \(F_L'r=\ell\) there is again a fixed row \(a'\) satisfying
\[
                         a'A_j\pi_i r=(\ell_3)_i
                                   \qquad (j>0).
\]
Here is the modification of (6a) since \(u\) need no longer be a site vector.
For the scalar exterior tuple take the first five values \(1,0,0,s,-1-s\) with all subsequent values zero and \(s=0,1\).
Thus \(Y\) has exterior value zero.
For a variation of the edge in letter one use the Hermitian extension
\[
       \begin{pmatrix}
         W_1+\varepsilon^2 e_i e_i^{\mathsf T}&\varepsilon e_i\\
                  \varepsilon e_i^{\mathsf T}&1
       \end{pmatrix}.
\]
It has kernel spanned by \((u,-\varepsilon u_i)\) by elimination of the last coordinate.
Every other letter uses just the original edge variation and zero extension of \(u\).
For all these variations the last channel of \(\ell\) at the exterior site has derivative
\[
                       s(\ell_3)_i+
                             \mathbf1_{\{j=4\}}(Y\ell_3)_i .
\]
The terms from the derivative of \(U_3Xu\) disappear by the zero exterior value of \(Y\).
Thus the same subtraction of the exterior equations works with \(e_5\) and the opposite sign in the difference of the two left multipliers.
This proves the asserted identity on every tuple with one-dimensional first kernel and the indicated normalization.
It can therefore be differentiated also along the primary axes.

The coefficient \(t_f\) in the initial top group \(t_f r\) is again nonzero almost surely for almost every level eventually on the odd sizes.
Use the [same rank test on the rows at infinity](#dynamic), now clearing also the determinant of \(A_0'\) and the denominators of the projection onto the span of \((u,0,0,0,0)\).
Test for a nonzero polynomial in all strict upper entries at each of the two allowed diagonal values.
As a witness take \(W_1\) with isolated site \(1\) and invertible complement, take \(X^\circ=U_3=Z=0\), and use the same path and endpoint edge on the letters carrying \(E_{11}\) and \(E_{21}\).
Set the remaining letters to zero.
Although \(\ell\) now has a second component, only the first couples to \(B\), and the same independent rows result.
This witness is sufficient for polynomial nonvanishing because the strict upper laws have densities on their supporting real lines.

For \(r'\) from the first direction the proof after (6a) gives \(r'=-t_f\dot r+t' r\) and \(\pi_h r'=0\) at each primary center.
The new identity applied at one such center \(h\) and then at the comparison site \(i\) gives
\[
              \frac{t'}{t_f}=\frac{(\dot\ell_3)_h}{(\ell_3)_h},
              \qquad
         \xi_0=\frac{t'}{t_f}-\frac{(\dot\ell_3)_i}{(\ell_3)_i}.
\]
Equation (6c) proves (6b).
This test concerns the cost of the specified matching procedure only.

<a id="smallradius"></a>
### Atomless strict uppers with very small typical values

The estimate (6b) is also possible with zero diagonals, atomless strict uppers and the first bound of (1) at \(v_n=a_n+2\log n,\ \alpha_n=1/2\).
This time the radius is smaller than the range allowed in the sufficient condition.
Use either of the four-channel denominators of [the actual-column obstruction](#dynamic).
For \(X\) take the dense real distribution used on color three of the preceding example, so \(|X_{i1}|\ge c/\sqrt n\) off site one.
On the other colors keep the dense continuous laws of [the actual-column obstruction](#dynamic) except in the first color at the edges meeting site \(1\).
On each such strict upper edge put \(\mathrm i V'\) times an independent positive scale equal to \(e^{-a_n}\) or \(b_n'\) with probabilities \(1-n^{-5}\) and \(n^{-5}\), where \(V'\) is uniform on \([-1,1]\).
For all sufficiently large sizes choose \(b_n'>0\) by
\[
                (1-n^{-5})e^{-2a_n}+n^{-5}(b_n')^2=3/n .
\]
This gives variance \(1/n\) and (L-off) as before, and the density bound on each component gives the asserted concentration estimate.
For any \(v_n=o(g_1)\) the disk of radius \(e^{-v_n}\) about zero contains the smaller component eventually, precluding even the stated logarithmic concentration threshold there.

Almost surely eventually none of the larger scales is drawn.
On the odd sizes the complementary inverse bound of [the large diagonal example](#largediagonal) and the unchanged first column along every primary axis give
\[
                 \|u-e_1\|\le n^C e^{-a_n},\qquad
                 \|\dot u\|\le n^C e^{-a_n}\|x\| .
\]
Here \(u_1=1\) and the second estimate follows by differentiating the equations on the complement, where the source is minus the variation of that complementary matrix times the restriction of \(u\).
Thus for \(i\ne1\),
\[
          |(Xu)_i|\ge 1/n,\qquad
           |(\dot X u+X\dot u)_i|\le n^C e^{-a_n}\|x\|.
\]
Use (6a) with \(Xu\) replacing \(Xe_1\).
To verify this identity when \(u\) moves, take the first four exterior values \(1,0,s,-1-s\) with all others zero, so \(Y\) has value zero, and use the same second-order correction on letter one as above.
The exterior derivative of the last channel is then \(-s(Xu)_i-\mathbf1_{\{j=3\}}(YXu)_i\).
The preimage subtraction therefore gives the required identity.
The nonzero test on \(t_f\) uses the same path witness with isolated first site and the continuous product law, clearing the complementary determinant and the kernel projection denominators.
The final two ratio equations of [the large diagonal example](#largediagonal) now use \(Xu\) in place of \(\ell_3\) and prove (6b).
For the second numerator the change of column (B) still applies without the additional concentration bound.

<a id="thinexample"></a>
## Two sparse colors and an unrestricted diagonal

Apply [the other tests on the changed tuple](Yin_C_F0660_v1.md#options) with [conditions (2a) and (2b)](Yin_C_F0657_v1.md#partial).

Here is an example where the additional concentration estimate can be omitted on two colors, including the marked one.
Use the first [thirteen-letter numerator](#obstruction), in channel order \(x,y_1,y_2,y_3,y_4\), with transpose signs \(\sigma_1=-1\) and \(\sigma_j=1\) otherwise.
In (H) put
\[
 N_L=\begin{pmatrix}W_1&0&0\\ X&I&0\\0&Y&I\end{pmatrix},\qquad
 N_R=W_1,\qquad
 F_L=(y_1,y_2,y_3-y_4 Z),\qquad F_R=y_1^{\mathsf T},\qquad F_{RL}=0 .
\]
Equation (3) gives (B) with zero changes, by using bases coming from the same basis of \(\ker W_1\).
The free injectivity tests follow from the triangular equations.
Mark the fourth letter.
Its rank in (H) is two and its middle rank is one.
Use
\[
                    \mathcal J=\{1,3,5,6,\ldots,13\} .
\]

Take the combined tuple \(N\) from [the slot construction](Yin_C_F0661_v1.md#slots), using the physical pencil above and reversing the order of the transposed groups for the block calculations.
Here use the scalar substitution \(U=N_0+N_1\), invertible for \(z\ne0\) by the displayed coefficients.
Put \(L_j=U^{-1}N_j\) and \(\mathscr C=\sum_{j\in\mathcal J}\mathscr A L_j\).
For any pair \(C=(C_+,C_-)\) of middle matrices write \(B(C)\) for \(U^{-1}\) times the two pure middle matrices, each extended by zero on the two outer groups.
Then
\[
                          B(C)\in\mathscr I_\infty\cap\mathscr C .     \tag{7}
\]
Indeed the differences \(L_j-L_l\) for \(j,l\ge5\) have that form before claiming membership in \(\mathscr I_\infty\), with middle coefficients \(G_j-G_l\) and their transposes.
The row spans of those differences together give all middle rows, and their column spans likewise give all middle columns.
For example differences of two first column units give the first row direction, and subtracting a first column unit in a different row from a first row unit gives each prescribed row direction.
Transpose this argument for the columns.
Between two such normalized differences insert an element of \(\mathscr I_\infty\) with arbitrary middle blocks on the two orientations independently.
This is possible by [the density argument](Yin_C_F0623_v1.md#active) and the absence of a signed equivalence between the two middle blocks.
The resulting products lie in \(\mathscr C\) by the rightmost difference.
In each orientation the middle coefficient after removing the initial \(U^{-1}\) is the first difference of middle coefficients times an arbitrary matrix times the second difference.
Here the invertible middle substitution is absorbed in the arbitrary matrix and triangularity excludes all other paths between the two middle positions.
This proves (7) by the row and column spans.

Let \(P_0'=B((U_{{\rm mid},+},U_{{\rm mid},-}))\), and set \(R_0'=I-P_0'\), \(\widehat L_j=R_0' L_j R_0'\).
In each triangular order \(P_0'\) sends \((r,c,u)\) to \((0,c,\Theta c)\), where \(\Theta\) is the last component determined by the homogeneous last row of the substitution with middle input \(c\).
Consequently \(R_0'\) projects onto the two outer groups.
On those groups \(\widehat L_j\) acts by the two normalized diagonal coefficients of the outer pencils.
In fact there is no direct coefficient between the two outer groups and subtracting \(\Theta\) times the middle output cancels exactly the contribution of the middle in the last row of \(U^{-1}\).
Also \(L_j-\widehat L_j\) belongs to \(\mathscr I_\infty\) by (7).

On the three-dimensional group write \(T_j^\pm\) for these normalized outer coefficients.
They are computed with substitutions \(I+E_{32}\) and \(-E_{11}+E_{22}+E_{33}-E_{23}\) respectively, giving
\[
\begin{array}{c|cc}
       &T_j^+&T_j^-\\ \hline
   j=1&E_{11}+E_{32}&E_{11}-E_{23}\\
   j=2&E_{21}-E_{31}+E_{32}&-E_{12}+E_{23}\\
   j\ge3&E_{32}&E_{23}.
\end{array}
\]
Both first matrices square to \(E_{11}\).
The one-dimensional groups have normalized coefficient one at \(j=1\).
Thus \(P_1'=\widehat L_1^2\) is an idempotent in \(\mathscr I_\infty\), since \(\widehat L_1\) is in the noise ideal.
It is also in \(\mathscr C\), by \(L_1,P_0'\in\mathscr C\) and the left ideal property.
The marked coefficient \(N_4\) on the three-dimensional groups is \(E_{32}\) and \(E_{23}\) respectively.
By the table the only nonzero product on those groups with a following normalized noise is \(E_{32}T_2^+=E_{31}\).
The one-dimensional groups have zero marked coefficient.
It follows that
\[
                      N_4\widehat L_j=N_4\widehat L_j P_1'
                                  \qquad(j>0).
\]
Together with \(L_j-\widehat L_j\in\mathscr I_\infty\) this gives (2b).

For (2a) it remains to include \(N_4\mathscr I_\infty L_4\) and \(N_4\mathscr I_\infty L_2\) in \(N_4\mathscr I_\infty\mathscr C\), by [the ideal equality (2)](Yin_C_F0657_v1.md#forcing) and the right ideal property of \(\mathscr I_\infty\).
First \(L_4\in\mathscr C\) by subtracting a pure middle contribution (7) from \(L_5\).
Next
\[
                 L_2-L_4=B((E_{23},E_{32}))+D'
\]
where \(D'\) is \(U^{-1}\) applied to \(E_{21}\) on the three-dimensional first group on the plus side and \(E_{12}\) on the three-dimensional last group on the minus side.
On the plus side \(D'=D'P_1'\) because only the first input in that group is used.
On the minus side the image of \(D'\) lies on the first coordinate of the last group.
That line is invariant under every normalized generator by the table and \(L_0=I-L_1\), and is killed by \(N_4\).
Thus \(N_4 A' D'=N_4 A' D' P_1'\) for every \(A'\in\mathscr I_\infty\).
Since \(P_1'\in\mathscr C\), this proves the second inclusion and hence (2a).

For a concrete array take the continuously distributed alternating first color in [the obstruction](#obstruction).
For every other color take the independent sparse real signs there with \(p_n=(\log n)^2/n\), except in colors two and four where \(p_n=\sqrt{\log n}/n\).
Take zero diagonals except at site \(1\) in color two, with an independent fair sign times \(\exp(n^2)\).
All strict uppers are uniformly \(o(1)\), the diagonal test (D-trunc) holds and the exact signs include every diagonal.
The first inequality of (1) holds on \(\mathcal J\) with the earlier \(v_n\) and \(\alpha_n=(\log n)^2/(2n)\), while the two excluded colors and the one exceptional diagonal preclude the unrelaxed (1).
Thus (2) follows from the two relaxations.

In odd sizes the local kernel test still has only \(o(n)\) sites almost surely.
Indeed \(X\) has only \(o(n)\) zero rows, since at each fixed small \(\epsilon>0\) the probability of \(\lfloor\epsilon n\rfloor\) such rows is bounded by \(2^n(1-p_n)^{\lfloor\epsilon n\rfloor(n-\lfloor\epsilon n\rfloor)}\).
Given \(X\), every nonzero row is almost surely nonzero on \(\ker W_1\).
For any fixed real nonzero row this follows by adjoining the row to \(W_1\) and using the polynomial full column rank test, witnessed by an alternating matrix whose kernel is a coordinate line detected by that row.
Now use the third channel in (3) after applying \(Q_*^*\) at each site.
The [obstruction to every literal affine replacement](#obstruction) concerns the original static identity and applies unchanged.

<a id="limits"></a>
## Scope of the obstruction

The [actual-column examples](#dynamic) use the two common first equations of the mixed derivative calculation and the full physical slots at the primary sites.
They rule out obtaining the old first-direction bound under (L-off) and (D-trunc) by merely enlarging the available action space or changing to other literal affine representations of the kernels.
They give no counterexample to the Brown limit.
Indeed [a different border](#shearexample) proves that limit in one of the obstructed families.
For general noiseless extensions under the original array assumptions, a remaining question is how to perform the comparison when the marked responses cannot be obtained from the ordinary sites and no suitable change of border is known.

## Current assessment

[Selected decision](#decision-examples-reviewed)

## Assessment history

### Decision examples-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:20 |
| status | open |
| reason | The examples test the earlier static and dynamic identities, a triangular change, and the threshold and radius in the concentration bound. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [The three examples](#statement) | Obstructions for literal representations, cost and endpoint examples and positive conclusions for the stated arrays. |
| argument | [Computation for the first numerator](#argument) | Whole proof for all three numerators, including the scope of the failures. |
| support | [Changing one column](#shearexample) | Nineteen-letter numerator, the new small border and the rank-three coefficient. |
| support | [Actual solutions](#dynamic) | Vanishing first component with any fixed literal representations on the specified singular samples. |
| support | [Concentration endpoint](#threshold) | Isolation on infinitely many odd sizes with independent sampling. |
| support | [Diagonal](#largediagonal) | Small upper bound on the homogeneous coordinate from one large diagonal. |
| support | [Radius](#smallradius) | Cost for continuous off-diagonal entries with a vanishing typical scale. |
| support | [Relaxed sufficient conditions](#thinexample) | Omission of two colors and arbitrary growth at a diagonal, via two stable-ideal tests. |
| support | [Scope](#limits) | Restrictions to the indicated equations and slots. |
| support | [triangular arrays and Moore–Penrose convention](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular samples of the rational expressions in Axis B. |
| dependency | [single strict numerator conventions](Yin_C_F0661_v1.md#statement) | The single strict numerator, its phases and the weak limit. |
| dependency | [concentration hypothesis](Yin_C_F0659_v1.md#statement) | Reference concentration condition and convergence in the first array. |
| dependency | [the bordered identity, its physical pencil and the rank condition](Yin_C_F0660_v1.md#statement) | Triangular changes, physical pencil, rank test and sufficiency for convergence. |
| dependency | [the reduction (9)–(10)](Yin_C_F0643_v1.md#reduction) | Literal affine kernel representations, both projections and the extended system. |
| dependency | [the channel test](Yin_C_F0643_v1.md#actions) | Identity for each marked letter in the full action space. |
| dependency | [the auxiliary block calculation](Yin_C_F0643_v1.md#prescription) | Auxiliary block extraction of the stable ideal. |
| dependency | [the local kernel test](Yin_C_F0644_v1.md#statement) | Site condition on the two original kernels. |
| dependency | [selection by minors](Yin_C_F0657_v1.md#visibility) | Role of all sites in the transformed spread estimate. |
| dependency | [the earlier test (7)](Yin_C_F0643_v1.md#matching) | Full physical matching equations and desired norm of the restricted linear form. |
| dependency | [the square projection system](Yin_C_F0624_v1.md#pencil) | Input restrictions and auxiliary Gaussian equations for the probes. |
| dependency | [the slot construction](Yin_C_F0661_v1.md#slots) | Modified initial inverse and the combined tuple in the two orientations. |
| support | [averaged Lindeberg condition](../tasks/Yin_T_F0013_v2.md#input-model) | Independent normalized inputs and the Lindeberg assumption averaged over strict upper entries. |
| dependency | [the sublinear choice of its length](Yin_C_F0623_v1.md#certificates) | Allowing a fixed initial interval of sublinear length in the omissions. |
| dependency | [common equation \(\alpha_x Z_s f_{\rm full}=0\)](Yin_C_F0636_v1.md#statement) | Two common zero conditions, homogeneous matching and the role of the normalized coordinate. |
| dependency | [the other tests on the changed tuple](Yin_C_F0660_v1.md#options) | Using concentration and the original signed comparison after changing the border. |
| dependency | [conditions (2a) and (2b)](Yin_C_F0657_v1.md#partial) | Testing just the selected colors and the one-step expansion. |
| dependency | [the density argument](Yin_C_F0623_v1.md#active) | Separating the middle actions with the given signs. |
| dependency | [the ideal equality (2)](Yin_C_F0657_v1.md#forcing) | Equivalent span calculation with all colors. |

### Decision examples-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:31 |
| status | proved |
| reason | The independent review verifies the static identity obstruction, the dynamics on the full slots for each fixed representation, the norm and endpoint examples and the two positive tests. The matching implication is proved here and the attribution to Hall was checked directly on p. 27. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [The three examples](#statement) | Obstructions for literal representations, cost and endpoint examples and positive conclusions for the stated arrays. |
| argument | [Computation for the first numerator](#argument) | Whole proof for all three numerators, including the scope of the failures. |
| support | [Changing one column](#shearexample) | Nineteen-letter numerator, the new small border and the rank-three coefficient. |
| support | [Actual solutions](#dynamic) | Vanishing first component with any fixed literal representations on the specified singular samples. |
| support | [Concentration endpoint](#threshold) | Isolation on infinitely many odd sizes with independent sampling. |
| support | [Hall, Theorem 1](../literature/pdf/Hal35.pdf#page=2) | The distinct representatives criterion on p. 27, applied contrapositively to the neighborhoods. The argument here proves the needed implication. |
| support | [Diagonal](#largediagonal) | Small upper bound on the homogeneous coordinate from one large diagonal. |
| support | [Radius](#smallradius) | Cost for continuous off-diagonal entries with a vanishing typical scale. |
| support | [Relaxed sufficient conditions](#thinexample) | Omission of two colors and arbitrary growth at a diagonal, via two stable-ideal tests. |
| support | [Scope](#limits) | Restrictions to the indicated equations and slots. |
| support | [triangular arrays and Moore–Penrose convention](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular samples of the rational expressions in Axis B. |
| dependency | [single strict numerator conventions](Yin_C_F0661_v1.md#statement) | The single strict numerator, its phases and the weak limit. |
| dependency | [concentration hypothesis](Yin_C_F0659_v1.md#statement) | Reference concentration condition and convergence in the first array. |
| dependency | [the bordered identity, its physical pencil and the rank condition](Yin_C_F0660_v1.md#statement) | Triangular changes, physical pencil, rank test and sufficiency for convergence. |
| dependency | [the reduction (9)–(10)](Yin_C_F0643_v1.md#reduction) | Literal affine kernel representations, both projections and the extended system. |
| dependency | [the channel test](Yin_C_F0643_v1.md#actions) | Identity for each marked letter in the full action space. |
| dependency | [the auxiliary block calculation](Yin_C_F0643_v1.md#prescription) | Auxiliary block extraction of the stable ideal. |
| dependency | [the local kernel test](Yin_C_F0644_v1.md#statement) | Site condition on the two original kernels. |
| dependency | [selection by minors](Yin_C_F0657_v1.md#visibility) | Role of all sites in the transformed spread estimate. |
| dependency | [the earlier test (7)](Yin_C_F0643_v1.md#matching) | Full physical matching equations and desired norm of the restricted linear form. |
| dependency | [the square projection system](Yin_C_F0624_v1.md#pencil) | Input restrictions and auxiliary Gaussian equations for the probes. |
| dependency | [the slot construction](Yin_C_F0661_v1.md#slots) | Modified initial inverse and the combined tuple in the two orientations. |
| support | [averaged Lindeberg condition](../tasks/Yin_T_F0013_v2.md#input-model) | Independent normalized inputs and the Lindeberg assumption averaged over strict upper entries. |
| dependency | [the sublinear choice of its length](Yin_C_F0623_v1.md#certificates) | Allowing a fixed initial interval of sublinear length in the omissions. |
| dependency | [common equation \(\alpha_x Z_s f_{\rm full}=0\)](Yin_C_F0636_v1.md#statement) | Two common zero conditions, homogeneous matching and the role of the normalized coordinate. |
| dependency | [the other tests on the changed tuple](Yin_C_F0660_v1.md#options) | Using concentration and the original signed comparison after changing the border. |
| dependency | [conditions (2a) and (2b)](Yin_C_F0657_v1.md#partial) | Testing just the selected colors and the one-step expansion. |
| dependency | [the density argument](Yin_C_F0623_v1.md#active) | Separating the middle actions with the given signs. |
| dependency | [the ideal equality (2)](Yin_C_F0657_v1.md#forcing) | Equivalent span calculation with all colors. |
| review | [Independent review](../audits/reviews/Yin_R_F0667_v1.md#finding) | Independent review of the three matching obstructions, the changed border application and the concentration examples. |
