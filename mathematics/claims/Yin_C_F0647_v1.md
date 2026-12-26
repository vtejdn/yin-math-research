---
author: Yin
---

# Mixed derivatives and column norms for a joint determinant

<a id="statement"></a>
## Convergence for distinct nonconstant types

Consider [Axis B on singular samples](../tasks/Yin_T_F0012_v4.md#axis-b-operators) with the [independent Hermitian arrays and realizations](Yin_C_F0628_v1.md#statement).
In particular use (L-off), (D-trunc) and arbitrary couplings over sizes.
Write
\[
           M_z=\begin{pmatrix}D_{\rm out}-z&C\\ B&Q\end{pmatrix},
                      \qquad R=D_{\rm out}-C Q^\dagger B .
\]
Assume \(Q(s)\) injective at the free standard semicirculars.
Use the [flag with common matrix units](Yin_C_F0628_v1.md#units), with nonconstant strict types \(a\in\mathcal A\), diagonal tuples \(M^a\), orders \(p_a\) and multiplicities \(m_a\).
All algebraic conditions below are over the fixed finite extension of \(\mathbb C(z)\) of the flag.
The simple types equivalent to complex constants play no part in the following separation conditions.

* Use [separation (1) on the active colors](Yin_C_F0561_v1.md#statement) for every ordered pair \(a,b\), including \(a=b\).
  More precisely, for this test take the sign set to consist of all signings of \(M^a\) equivalent by two channel changes to \((M^b)^{\mathsf T}\), where signing preserves the drift and multiplies each noise by its own sign.
  Their active sets must coincide for this sign set to be nonempty.
  When it is nonempty require
  \[
       \liminf_n\min_{\sigma,\ |\lambda_i|=1}
         \frac1{n^2}\sum_{i\ne l,\,j\ {\rm active}}
          \left(1-\operatorname{Re}\big(\sigma_j\bar\lambda_i\lambda_l
                              n\mathbb E[(W_j)_{il}^2]\big)\right)>0.
  \]
  This coincides with the earlier condition for \(a=b\) by [the strict tuple test](Yin_C_F0424_v1.md#statement).
  In particular there is no cross-type requirement for pairs with no such signing.
* There are marked letters absent from \(Q\).
  Every \(a\) is active on at least one of them.
  For each such marked letter \(j\) assume
  \[
                \operatorname{rank} M_j
                    =\sum_{b\in\mathcal A} m_b
                                      \operatorname{rank} M^b_j .       \tag{1}
  \]
  Here \(M_j\) is the entire noise coefficient of \(M_z\).
  One common marked letter suffices if active on all the types.
  A [more general condition](#support) can replace (1).

If \(m_a=1\) for every \(a\), then almost surely
\[
              \mu_{R(W)}\Longrightarrow
                 \mu^{\rm Br}_{D_{\rm out}(s)-C(s)Q(s)^{-1}B(s)}.     \tag{2}
\]
The eigenvalue weights are \(1/(mn)\) for output order \(m\), with normalized free channel trace and affiliated inverse.
One can restrict to a deterministic subsequence for separation.
There is no bound required on the nullity beyond the one inherited from free injectivity.
The strict extensions may be nonsplit, and the Moore–Penrose convention can couple the types even when the uncompleted matrix has a triangular flag.
An [example below](#example) has two different simple types, one common marked letter and growing nullity.
We omit the empty list of types in the proof, since then the common maximum is one and (2) already follows from the common comparison.

With repetitions we obtain [a sufficient condition on prescribed input vectors](#frames).
The main estimate tests a prescribed input direction against **all** output directions in the multiplicity spaces.
It allows the initial column sizes at the same sample and level to differ by arbitrarily large factors.
This matters even with no repetitions.
A large block from type \(c\) to type \(a\) can be harmless when the opposite block is small enough.

<a id="probes"></a>
## The inverse and the metric on each multiplicity space

Use the [ordinary sites and initial spaces](Yin_C_F0632_v1.md#sources), with \(O=T^c,\ O_1=O\setminus A_{\rm res}\) and
\[
                       E_0=\mathbb C^T+\mathcal K+\mathcal L .
\]
Here \(\mathcal K,\mathcal L\) are the sums of physical channel images of \(K=\ker Q,\ L_0=\ker Q^*\).
Use \(m_n\ge n^{1/2}\) in that schedule by delaying the stages.
In particular \(k=\dim K=o(m_n)\) and the first \(\lfloor m_n/8\rfloor\) sites are omitted eventually almost surely.
Use the [oblique projections](Yin_C_F0639_v1.md#probes) \(P_X,P_Y\) on \(\mathbb C^{O_1}\) onto the orthogonal complement of the restriction of \(E_0\), along two independent Gaussian spans.
Each uses the first \(\dim(E_0|_{O_1})\) columns of its own list, drawn with \(\lfloor m_n/8\rfloor\) columns before restriction.
Repeat the same maps on all channels.
All Gaussian columns here and below are independent before specified reuse, centered complex circular with entry variance \(1/n\), and independent of the arrays.
The projections have polynomial norm eventually almost surely by [the Gaussian square estimate](Yin_C_F0624_v1.md#pencil).

Use the [upper triangular three-block system](Yin_C_F0628_v1.md#actions) with diagonal \(Q^*,M_z,Q^*\).
Write \(H\) for this pencil **after** the two upper triangular channel changes giving the common units, and \(d=m+3q\) for its channel order, with \(q\) the denominator order.
The [bordered system](Yin_C_F0621_v1.md#border) in the same order and coordinates is denoted by \(L\), with \(G=L^{-1}\), \(\Delta=\det L\).
Use the Gaussian border \(UV^*\) there, formed with the first \(k\) independent columns of two more full lists.
The border determinant before the channel changes is a nonzero multiple independent of \(z\) of the characteristic determinant by [the bordered inverse calculation](Yin_C_F0621_v1.md#border).
The channel changes contribute their determinants to the \(n\)-th power.
The determinant \(\Delta\) and the entries of \(G\Delta\) have polynomial expression degree \(O(n)\) on regular charts by column expansion.
Only levels with \(\Delta\ne0\) are used.

Write \(\mathscr F_a=(\mathbb C^{O_1})^{p_a}\), \(\mathscr F=\bigoplus_a\mathbb C^{m_a}\otimes\mathscr F_a\).
Let \(I\) extend the site lists by zero, and let \(J\) inject these channels into the indicated nonconstant positions of the middle group, on either side.
Use
\[
      \mathcal B=P_X^* I^* J^* G J I P_Y,\qquad
      T_a v=\operatorname{vec}\big(\mathcal B_{:,a}(v\otimes I_{\mathscr F_a})\big),
                    \qquad P_a=(T_a^*T_a)^{1/2}.                    \tag{3}
\]
The entries in \(\operatorname{vec}\) are all the matrix entries in the fixed coordinates.
The maps \(P_a\) need not be regular functions of the level.
We only use the entries of \(T_a\) in holomorphic tests.

This expression for \(\mathcal B\) is the oblique version of the completed inverse in the joint maximum.
Indeed, on undoing the channel changes the last component of the right side is zero and the first is in \(K^\perp\) by the support of \(I P_Y\).
The equation for the middle variable therefore imposes exactly the two constraints of [the middle solution calculation](Yin_C_F0628_v1.md#middle).
In the last equation projection onto \(K\) kills the border term by forcing its coefficient to vanish.
Upon extracting the changed middle input, the term from the last component is killed by \(P_X^*I^*\) since that component lies in \(L_0\).
The unitary kernel filling is killed too.
Consequently compression on both sides to copies of \(E^\perp\) for any
\[
                       E\supseteq E_0+\mathbb C^{A_{\rm res}}
\]
gives precisely the matrix \(Z\) of the [common perturbation comparison](Yin_C_F0628_v1.md#statement) with \(X_a=Y_a=E^{p_a}\).
The projections \(P_X,P_Y\) act as the identity on the corresponding test and source vectors.
All these raw source and test maps and the border are fixed across changes of one marked color on the ordinary cuts.

Almost surely eventually \(\mathcal B\) has rank \(\dim\mathscr F-o(n)\) at nonsingular regular levels.
Indeed the completed matrix in flag coordinates differs from the original triangular pencil by rank \(O(k)\).
The principal submatrix on the remaining constant types has nullity \(o(n)\) by triangularity and [the singular laws](Yin_C_F0397_v1.md#weak) with [free injectivity](Yin_C_F0385_v15.md#statement) of each constant strict tuple.
The same holds there for the completion by rank comparison.
A vector supported on the nonconstant channels whose inverse image has zero nonconstant component gives a vector in this kernel, injectively.
All further omissions and projections in (3) cost \(o(n)\) ranks.
Thus each \(P_a\) is positive definite, since a kernel vector would lose at least \(\dim\mathscr F_a\) ranks.

<a id="frames"></a>
## A bound for fixed input directions and its consequence

In each type \(c\) prescribe a bounded list \(\mathcal D_c\) of unit multiplicity vectors \(v\).
These can depend measurably on \(n\), on all the unmarked colors at this size, on the diagonals and on the Gaussian lists for the border and projections, independently of the fresh probes below.
Keep them fixed before exposing the off-diagonal entries in the marked colors and fixed across levels.
Write \(Z_{ac}\) for the corresponding block of the final orthogonal compression.
With
\[
                     g=n/(\log n)^6
\]
we obtain an enlargement \(E\) of dimension \(o(n)\), independent of the level, such that
\[
           \big\|(P_a\otimes I)Z_{ac}(v\otimes I)\big\|
                          \le e^{200g}\|P_c v\|
            \qquad (a,c\in\mathcal A,\ v\in\mathcal D_c).             \tag{4}
\]
This holds almost surely off area tending to zero on bounded disks, simultaneously on all sheets, on the Gaussian extension.
The probabilities and recovery spaces will be chosen for each fixed dimension and area allowance and then exhausted.

Suppose that, for each type \(c\), at the retained points one can select \(m_c\) vectors from \(\mathcal D_c\) such that the matrix with columns
\[
                              P_c v/\|P_c v\|                         \tag{5}
\]
has inverse norm \(e^{o(n)}\), uniformly up to a further exceptional area tending to zero almost surely.
The selections can depend on the level and the entire sample.
Then (2) follows by the [fixed cutoff](Yin_C_F0639_v1.md#statement).
Indeed with \(P=\bigoplus_a P_a\otimes I\), (4) gives \(\log^+\|P Z P^{-1}\|=o(n)\).
The similarity commutes with the common perturbations, of bounded total rank in that comparison.
Thus the logarithm of their determinant maximum is \(o(n)\), by bounding each nontrivial eigenvalue factor by \(1+\|P Z P^{-1}\|\).
One may take the sum of the two exceptional spaces because (4) persists under further common compressions, as does the fixed cutoff.
Use [the centered bounds and fixed exponent criterion](Yin_C_F0506_v1.md#limit) and the common perturbation comparison.
Explicitly the normalized log maximum has bounded local \(L^2\) norm after subtracting its unit disk mean, and convergence in area to zero forces that mean to tend to zero and gives local \(L^1\) convergence.
The conclusion for the original arrays follows on removing the supplementary randomness.

If the logarithm of the inverse norm in (5) is \(o(n/\log n)\), the [logarithmic cutoff](Yin_C_F0632_v1.md#statement) already suffices.
With distinct types occurring once we use just \(v=1\) and the matrix in (5) is the identity.
For repetitions the hypothesis on (5) is an extra condition on the **initial** inverse.
We have not proved that a prescribed list always works.

<a id="argument"></a>
<a id="support"></a>
## The marked coefficient and maps from output to input

Fix a marked letter and write \(A\) for its coefficient in \(H\).
In this argument use only the types \(b\) active on this letter, denoting that set by \(\mathcal A_*\).
The coefficient of the entire changed bordered system is also \(A\), since the letter is absent from \(Q\).
Use the [input and output channel algebras](Yin_C_F0628_v1.md#actions) \(\mathscr R,\mathscr L\) of \(H\) and a fixed substitution \(U_0\) of auxiliary order \(l\) invertible over the field.
Use \(E_b\) for the pure selector on all copies of type \(b\) on either side, and put
\[
          \mathscr I=\sum_{b\in\mathcal A_*}\mathscr R E_b\mathscr R,
            \qquad
          \mathscr J=\sum_{b\in\mathcal A_*}\mathscr L E_b\mathscr L .
\]
Products of spaces here mean linear spans of products.
The two ideals are in every power of the corresponding noise ideals.
They are conjugate after amplification by \(U_0\).
Indeed \(U_0(E_b\otimes I_l)U_0^{-1}\) and \(E_b\otimes I_l\) in the output algebra agree on the diagonal of the full flag.
In the quotient by the ideal generated by either, the image of the other is a nilpotent idempotent and hence zero.
This proves equality of the generated ideals.

Define \(\mathscr W\), consisting of maps from output to input, by
\[
  \mathscr W\otimes M_l
       =(\mathscr I\otimes M_l)U_0^{-1}=U_0^{-1}(\mathscr J\otimes M_l).
\]
The two auxiliary matrix actions give the tensor factorization.
In particular \(\mathscr R\mathscr W\mathscr L\subseteq\mathscr W\), \(\mathscr W A\subseteq\mathscr I\), \(A\mathscr W\subseteq\mathscr J\) by the normalized generators.
Both inclusions for \(\mathscr W A,A\mathscr W\) hold for any coefficient in place of \(A\).
The space \(\mathscr W\) includes every pure common unit from an output coordinate of \(b\in\mathcal A_*\) to an input coordinate of \(b\).
To see this take a noise coefficient containing a scalar invertible block \(C_0\) on the copies at two chosen coordinates of \(b\), as arranged in [the common-unit basis choice](Yin_C_F0628_v1.md#units).
This coefficient need not be the one currently marked.
Use common units on both sides of an auxiliary block of \(U_0^{-1}\) with a nonzero entry on that type.
This gives an element of \(\mathscr W\) supported between the corresponding coordinates in reverse order, with an upper triangular multiplicity matrix \(B_0\) having nonzero scalar diagonal.
Its product with the chosen coefficient restricted to those coordinates gives \(B_0 C_0\) in the input ideal.
Its inverse on that coordinate space belongs to the same corner by a finite geometric sum after subtracting the scalar diagonal.
Consequently \((B_0 C_0)^{-1}B_0=C_0^{-1}\) belongs to \(\mathscr W\) between the indicated coordinates.
Scalar multiplication and the other common units give the assertion.

Use the following condition in place of (1) if desired.
For each marked letter require maps
\[
             M\in\mathscr I,\qquad N\in\mathscr J,\qquad
                        A M=A=N A .                                  \tag{6}
\]
This permits, for example, arbitrary entries between the selected types if \(A\) is supported on just their rows and columns in the changed system.
To see why (1) suffices, select in every active diagonal block a full-rank minor of its own rank, using the same indices in each copy.
Write \(C_1\) for the inclusion of selected input coordinates, \(D_1\) for restriction to the selected output coordinates, and \(G_1=D_1 A C_1\).
This is invertible by triangularity.
Then \(W_0=C_1G_1^{-1}D_1\) belongs to \(\mathscr W\).
Indeed start with the inverses of the diagonal minors as a common block map in \(\mathscr W\).
Correct its product with \(A\) on the selected input coordinates by the inverse of a unit upper triangular matrix there, using pure selectors and a finite geometric sum in \(\mathscr R\).
This gives precisely \(W_0\).
As \(\operatorname{rank} A=\operatorname{rank}M_j\), (1) gives \(A W_0 A=A\) by the column basis \(A C_1\).
Take \(M=W_0 A,\ N=A W_0\).

<a id="prescription"></a>
## Both orientations for a selected set of types

We need the following extension of [the simultaneous prescription](Yin_C_F0631_v1.md#statement).
In its notation replace the physical pencil by \(H\), the drives by \(A,A^{\mathsf T}\), and the targets by
\[
                  \mathscr W A,\qquad
                              \mathscr W^{\mathsf T} A^{\mathsf T}.    \tag{7}
\]
Keep its sparse scalar drives with polynomial least stretch, common conditions, deleted axes, available sites, fixed Gaussian ranges and bounds on the number of sources.
For \(r_0\) common homogeneous conditions and \(m_0\) deletions take at least \(2d^2+r_0+m_0\) axes.
Then the same conclusion holds, with cost \(\exp(C(\log n)^3)\) on regular compact sets and with arbitrarily small fixed exceptional site fraction.
In particular, for primary edges giving a column change \(\beta(x)\) and row change \(\alpha(x)\) with coefficient \(A\), independently prescribe
\[
                    \pi_i G\beta(x)=W A,\qquad
                     \alpha(x)G I_i=A W' \quad(W,W'\in\mathscr W)     \tag{8}
\]
on the stated axes.
Here \(I_i,\pi_i\) are inclusion and extraction of all \(d\) site channels.
The cost in (8) multiplies the sum of the norms of the two targets.
The additional terms in the physical equations of these columns from the border are among the allowed full Gaussian columns on each side.

Here are the changes in the proof of that result.
They are needed since a prescription for just one simple numerator does not cover the extension.
In the positive orientation stack the columns of the drive as in [the one-sided algebra calculation](Yin_C_F0626_v1.md#algebra).
The input space on one axis is \(\mathscr T=\mathscr W A\) with the columns stacked.
It is invariant under the normalized input algebra.
It is generated as a module by the images of the \(E_b\) acting on it for \(b\in\mathcal A_*\).
Indeed the ideal \(\mathscr I\) satisfies \(\mathscr I^2=\mathscr I\) by its idempotent generators, whence \(\mathscr I\mathscr W=\mathscr W\) by the amplified formula.
With the same notation for the repeated coefficients, the output space is \(\sum_{j>0}H_j\mathscr T\), of equal dimension, and includes \(H_0\mathscr T\).
For this, the invertible substitution identifies the amplified input with the amplified span of all coefficient images, by invariance under the normalized generators and the reverse inclusion using the substitution itself.
The drift adds no new image by [the proof of (4)](Yin_C_F0626_v1.md#algebra), since the generating selectors are in the noise ideal.
Indeed for a row killing all the noise images, its drift action vanishes on the images of every noise generator on the amplified invariant space.
Applying a drift generator before that action only multiplies the resulting auxiliary rows by the corresponding matrix unit, using the identity expressing the normalized drift through the identity and the noise generators.
This gives vanishing on all words with a noise, whose images span the input space by the generating selectors.
The transposed substitution interchanges the algebras after transposition and gives the second target of (7).

For the [scalar estimate (5)](Yin_C_F0626_v1.md#linear) use the same minimal trace on \(d\) copies.
The surviving rows there can be taken from every input word combination in \(\mathscr I\otimes M_l\), by membership in every power of the noise ideal.
The corresponding output rows have the extra \(U_0^{-1}\) factor on the right.
Thus, for each axis and every fixed \(W\in\mathscr W\), the left side in (7) of that proof includes
\[
                  \left|\sum_\alpha \rho_{t\alpha} W A e_\alpha\right|.
\]
This follows by taking a single auxiliary block of \((\mathscr I\otimes M_l)U_0^{-1}\).
Taking a fixed basis now bounds the restriction norm on \(\mathscr T\) exactly as required there.
The sparse forcing and visibility estimates involve only the fixed minimal pair, the lower stretch of the drives and the separation of sparse sources from the omitted ranges.
Use the [Gaussian version](Yin_C_F0631_v1.md#gaussian) with the full border lists and the masked oblique lists.
This gives the same one-orientation estimate in either orientation.

For the joint scalar estimate the [generating-idempotent proof](Yin_C_F0631_v1.md#notation) now shows that every simple quotient of the restriction in the first orientation is **one of** the \(M^b\) with \(b\in\mathcal A_*\).
In fact some generating selector acts nontrivially on that quotient, which must be among the full flag types by the faithful representation argument there.
In the reversed orientation the possible quotients are their transposes.
All these facts hold after specializing outside finitely many levels by choosing bases of fixed word lists and excluding rank drops.
For [the balanced observation on the other side](Yin_C_F0631_v1.md#balanced) the possible limiting simple factors are now all the transposed types of the entire flag.
Its minimality, strict expansion on the kernel of the limiting row and [the localized inverse estimate](Yin_C_F0631_v1.md#observability) use no simplicity of the whole tuple.
The inverse repairs have tight singular laws by the invertible substitutions of these restrictions and limiting quotients just as there.
The [source transport](Yin_C_F0631_v1.md#transport) uses the one-orientation restriction estimate above and this localized inverse estimate.
The [input transport](Yin_C_F0631_v1.md#inputs) uses the same fixed dimensions, equal input and output pairs and coefficient spans.
Consequently [the argument on limiting site maps](Yin_C_F0631_v1.md#graph) produces a simple quotient of the first restriction equivalent after signing to a simple factor of the other side.
Indeed the dichotomy of zero and onto, common kernel and strictness of the quotient there precede identification of its type.
Constant factors are excluded by nonconstancy after excluding the finitely many extra levels in the linear intertwining tests.

For the last pseudovariance comparison use [the pairwise argument for two different types](Yin_C_F0643_v1.md#separation).
In its notation take \(P=M^b\) for the quotient and \(V=(M^{b'})^{\mathsf T}\) for the simple factor, after the fixed changes of representatives.
The quotient maps have bounded essential norms by the joint noise margins.
Use the finite site maps on fixed sections of the quotient, truncated beyond the limiting bounds.
Their mean squared errors tend to zero in the two equations with the same pseudovariances as there.
The good reference triangle and its reverse give the sign pattern of an equivalence between \(P\) and \(V\), and the common neighbor comparison gives the unit phases contradicting the lower bound in the statement.
Indeed the two limits \(U,L\) and \(U',L'\) of the site maps on a reference and another good site satisfy
\[
           V_j U' U^{-1}=v_j V_j=L' L^{-1} V_j,\qquad
                   V_0 U'U^{-1}=L'L^{-1}V_0
\]
for the same unit \(v_j\) on each side by reflection.
So the pair of endomorphisms of \(V\) is scalar by strict expansion.
This last argument needs no equality of \(b,b'\).
With orientations reversed the signed equivalences transpose and the minimizing site phases conjugate, so the same contradiction applies.

This proves the needed joint scalar estimate with these targets.
The [fresh row interpolation](Yin_C_F0631_v1.md#fresh) then uses their fixed bases and the coefficient images of those bases in the two output spaces.
Its count on the fresh rows uses just the joint scalar estimate for the phases in that proof and the drift inclusion.
The [common column lists](Yin_C_F0631_v1.md#pilot), [table derivatives](Yin_C_F0631_v1.md#tables) and [complementary equations](Yin_C_F0631_v1.md#rank) require equal dimensions, the two image inclusions and rank up to \(o(n)\) of the physical equations.
The latter follows by triangularity and the singular laws of all the strict factors, or by the common invertible substitution and free injectivity.
These are exactly the same finite-dimensional comparisons, with \(d^2\) rows per orientation and axis in the site maps.
Field elements replace rational functions by polynomial expressions in the fixed field generators on each chart, with the same bounded degrees in the free parameters and polynomial bounds in \(n\) for degrees in the fixed list.
One can include all the generators as a fixed number of further parameters when counting the monomials.
Thus the [explicit precision](Yin_C_F0631_v1.md#precision) and the permitted uniformity follow as well.
This proves (7) and (8).
We do not apply the prescription to equations with a separate postselected list of changed leaves at each center.

<a id="pivots"></a>
## Site observations on a prescribed source

Fix \(a,c,v\) in (4), and use a marked letter with \(a\in\mathcal A_*\).
Take \(u=2\max_b m_b+1\) independent Gaussian columns \(g_r^0\) on \(\mathscr F\), and an independent Gaussian \(f_0\) on \(\mathscr F_c\).
In the primary test use
\[
        f=JI P_Y(v\otimes f_0),\qquad
        g_r=(g_r^0)^*P_X^* I^*J^*,\qquad
         x_i=\pi_i G f,\qquad y_{r,i}=g_r G I_i .
\]
Extend by zero from the indicated type on the input side.
Thus \(y_{r,i}\) is a row, without conjugation of the level.
We will take a growing list of tests with these fixed \(u\) left probes and new \(f_0\)'s.

For each \(b\in\mathcal A_*\) take an input coordinate injection \(C_b:\mathbb C^{m_b}\to\mathbb C^d\) and an output coordinate extraction \(D_b:\mathbb C^d\to\mathbb C^{m_b}\) at an entry nonzero in the diagonal coefficient of that type.
Write \(C_{b,k},D_{b,k}\) for the corresponding maps for any single coordinate \(k\) in the appropriate block.
The multiplicity matrix \(D_b A C_b\) is invertible upper triangular.
We will use
\[
       s_{b,i}^+=D_b A x_i,\qquad
       s_{b,i}^-=(y_{1,i} A C_b,\ldots,y_{u,i} A C_b) .              \tag{9}
\]
Let \(S_b^\pm\) have rows \((s_{b,i}^+)^{\mathsf T}\), respectively \(s_{b,i}^-\), at \(i\in O\).

For each action \(R'\) in a fixed basis of \(\mathscr R\), consider the extra rows
\[
                   (C_{b,k}^{\mathsf T} R' x_i)^{\mathsf T}
                  \qquad(i\in O)
\]
of the same width as \(S_b^+\).
Likewise for a basis \(L'\) of \(\mathscr L\) use the rows
\[
                       (y_{r,i}L'D_{b,k}^{\mathsf T})_{1\le r\le u}
\]
of the width of \(S_b^-\).
For any sufficiently small fixed \(\eta_0>0\), almost surely eventually on regular compact sets, for every column \(\lambda\) of the appropriate width, at all but \(\eta_0 n\) available sites \(h\) we have
\[
       |(S_b^\pm\lambda)_h|
          \ \ge\ e^{-(\log n)^3}
             \max\left(\|S_b^\pm\lambda\|,
                          \max_{\rm extra\ rows\ }|{\rm row}\,\lambda|\right).
                                                                        \tag{10}
\]
For \(S_b^-\) one can include also
\[
          \left\|\sum_r (g_r^0)^*\mathcal B_{:,b}
                                      (\lambda_r\otimes I)\right\|
\]
in the maximum, writing \(\lambda\) in blocks \(\lambda_r\) of length \(m_b\).
The exceptional sites may vary with \(\lambda\).

For the algebra in (10), put \(B_b=D_b A C_b\).
The endomorphism \(C_b B_b^{-1} C_b^{\mathsf T}\) in its input corner belongs to \(\mathscr I\).
Indeed its inverse in that corner is
\((C_b D_b)A(C_b C_b^{\mathsf T})\), using the pure common unit in \(\mathscr W\).
Use the finite geometric sum and the analogous output corner.
Thus right multiplication of \(D_b A\) by input algebra elements belonging to all powers of the noise ideal gives every \(C_{b,k}^{\mathsf T} R'\).
Use \(C_b B_b^{-1} C_{b,k}^{\mathsf T}R'\) for this multiplication.
It gives \(D_b A\) itself by using \(C_b B_b^{-1}D_b A\) as multiplier.
On the other side left multiplication of \(A C_b\) by the output algebra gives the corresponding \(L'D_{b,k}^{\mathsf T}\) and \(A C_b\) itself with the same ideal property.

Take the [minimal trace system](Yin_C_F0622_v1.md#statement) on \(d\) copies with the scalar observation at \(h\) on the left of (10).
For instance on the minus side use the transpose system and insert in copy \(l'\) the sum of the \(u\) transpose solutions weighted by the \(l'\)-th component of \(A C_b\lambda_r\) for solution \(r\).
By [the passage to the last quotient](Yin_C_F0632_v1.md#observations) the preceding products are recovered by bounded maps from that quotient.
These are fixed maps acting on all the copies identically and never require selecting a single copy by the algebra.
The left probe expression follows by applying \(P_Y\) on the physical coordinates of the resulting rows on \(O_1\), at polynomial cost.
Use [the two-range visibility estimate](Yin_C_F0623_v1.md#spread) as in [the relative pivot argument](Yin_C_F0637_v1.md#relative).
Here the masked Gaussian source groups include all the scalar components of the fresh probes.
For a list of \(\lceil(\log n)^{22}\rceil\) tests this still fits the initial widths.
In the first exterior range the masked columns vanish and the unmasked columns use the full Gaussian estimate.
In the second range the mask costs \(o(n)\) rows, and for the vector estimate one omits \(A_{\rm res}\) too and uses independent columns at the initial omitted sites.
This is the [same allowed enlargement](Yin_C_F0631_v1.md#gaussian).
It works simultaneously with arbitrary coefficients on these columns.
If the maximum is nonzero, failure on \(\eta_0 n\) sites would give by the upper vector test and the recurrence back to zero a quotient norm at most
\(e^{-(\log n)^3+O((\log n)^2)}\) times the maximum, contradicting the preceding polynomial cost.
This proves (10).

<a id="sampling"></a>
## A fixed number of primary sites

The following choice of sites replaces the single primary site in [the one-block mixed derivative argument](Yin_C_F0637_v1.md#cube).
At a single good point \(z_*\) use
\[
                  H_* = u\max_b m_b
\]
successive primary sites \(h_1,\ldots,h_{H_*}\).
For any one of the matrices \(S=S_b^\pm\) of rank \(r_S\), choose at step \(h_j\), \(j\le r_S\), a column \(\lambda\) such that \(S\lambda\) has norm one and vanishes on the preceding sites.
Apply (10) at this step with that column.
If the previous choices were successful there is a new independent row whenever the rank has not been reached.
Write \(S=U_S V_S\), with \(U_S\) an isometry of width \(r_S\) and \(V_S\) of full row rank.
The row of \(U_S\) at \(h_j\) has distance at least \(e^{-(\log n)^3}\) from the span of the previous rows, by testing on \(V_S\lambda\).
The first \(r_S\) chosen rows of \(U_S\) therefore give a square matrix with determinant modulus at least \(e^{-r_S(\log n)^3}\) and norm at most one.
They span the rows of \(S\) in this normalization with inverse cost \(e^{r_S(\log n)^3}\).
The case of zero rank uses the empty list.

For regularity over levels use the following matrices, all made of rows of bounded width.
Let \(\widetilde S_b^\pm\) be \(S_b^\pm\) with the extra rows from (10) appended.
For a separate matrix \(D_b^-\) use all rows \(y_{r,i} A C_b\) of width \(m_b\), **separating** \(r\) again, and append all rows of \(T_b\).
Each row function multiplied by \(\Delta\) has polynomial expression degree \(O(n)\).
No individual size bound is required.

At a fixed regular level, except with probability \(O(e^{-w})\) conditionally on the previous data, where \(w=n^{1-1/1000}\), the left probes satisfy simultaneously
\[
            \max_r\|(g_r^0)^*\mathcal B_{:,b}(\lambda\otimes I)\|
                                      \ge e^{-w}\|T_b\lambda\|
                  \qquad(\lambda\in\mathbb C^{m_b},\ b\in\mathcal A). \tag{11}
\]
Indeed take a net of mesh \(e^{-2w}\) in the Hilbert–Schmidt unit sphere of the image of \(T_b\), of size at most \((1+2e^{2w})^{2m_b}\).
At a net point a matrix of Hilbert–Schmidt norm one has a column of norm at least \(1/\sqrt{p_b n}\).
Each independent Gaussian sees that column at threshold \(2e^{-w}\) except with probability \(O(n^2 e^{-2w})\).
Use the choice of \(u\), exclude Gaussian norms above \(n\) by the Gaussian tail, and extend by the mesh.

At \(z_*\) satisfying (10), (11), and the preceding site choices, every row of \(\widetilde S_b^\pm\) is a combination of the selected rows of \(S_b^\pm\) with cost \(e^{O((\log n)^3)}\).
Indeed (10) bounds the functional of each extra row on any column \(\lambda\) by \(e^{(\log n)^3}\|S_b^\pm\lambda\|\), by using just one good site for that column.
Factor the row through the image of \(S_b^\pm\) and then use the isometry calculation.
Likewise every row of \(D_b^-\) is a combination of the rows
\[
                        y_{r,h_j} A C_b\qquad(1\le r\le u,\ j\le H_*)
                                                                         \tag{12}
\]
with cost \(e^{2w}\).
For the \(T_b\) rows this follows from (11), (10) with only one nonzero block of \(\lambda\), and the same isometry calculation followed by separation of the components.
In particular (12) has full column rank.

Here is the analytic form of these assertions used below.
Use the disks \(D\) of radius \(n^{-1/200}\) and step one quarter of that radius from [the height construction](Yin_C_F0637_v1.md#heights), with \(8D\) in regular charts.
At \(z_*\in D\) require, for each of the matrices
\[
                      \widetilde S_b^\pm,\quad D_b^-,\quad T_b,
\]
that for its generic rank \(r\) the largest absolute \(r\)-minor after multiplying the matrix by \(\Delta\) is at least \(e^{-w}\) times its supremum on \(8D\).
Use the empty minor for rank zero.
One can test all orders up to the width, ignoring identically zero lists.
Then outside relative area \(O(w/g)\) on \(D\) every row of \(\widetilde S_b^\pm\) is a combination of the selected rows of \(S_b^\pm\) with cost \(e^{g/1000}\).
Every row of \(D_b^-\) is a combination of (12) with that cost too.
Moreover for each \(b\) there is one list of \(m_b\) row indices of \(T_b\), fixed throughout \(D\), giving all rows of \(T_b\) with the same cost.

To see this take a largest full-rank minor of the selected rows at \(z_*\), including the multiplier \(\Delta\), using all rows for the last assertion.
By expanding the rows of any competing minor at that point, this minor is within \(e^{O(w)}\) of the global supremum of all the minors on \(8D\).
The ranks of the selected and augmented matrices agree there, and the augmented rank on the disk is no larger.
The submean inequality for the log modulus on a disk centered at \(z_*\) containing \(D\) inside \(8D\) bounds the loss in log modulus by \(g/2000\) except on relative area \(O(w/g)\).
Use Cramer's rule with the other numerators bounded by the same supremum.
This reasoning needs no simultaneous lower bounds on the minors of all possible tuples of primary sites.

<a id="mixed"></a>
## Matching the responses with common equations

We give the deterministic calculation before selecting the successful cubes.
Use primary axes at the \(H_*\) sites, with \(p\) first axes and \(b_0\) second axes **at each site**.
The first variables are \(X=(X_1,\ldots,X_{H_*})\), the second \(Y=(Y_1,\ldots,Y_{H_*})\).
In this part \(b\) still denotes a type.
Write
\[
        E_h=(I_{h_1},\ldots,I_{h_{H_*}}),\qquad
        R_h=(\pi_{h_1}^{\mathsf T},\ldots,
                               \pi_{h_{H_*}}^{\mathsf T})^{\mathsf T}.
\]
The row \(\alpha_X\) of blocks in the primary change, viewed as a map into these \(dH_*\) coordinates, stacks the corresponding rows \(\alpha_{X_j}\).
The column map \(\beta_X\) concatenates the \(\beta_{X_j}\), and likewise for \(Y\).
Each row map uses the \(A\pi_l\) with the oriented edge differences as weights, and each column map the \(I_l A\) with conjugate weights.
All these maps are complex linear separately in their arguments.
Then \(E_h\alpha_X+\beta_X R_h\) is the sum of the primary increments.

For a secondary change from member \(s\) to \(t'\) at \(i\) use
\[
                E_i=I_i A,\quad R_i=A\pi_i,\quad
            u_i=\sum_l d_{il}\pi_l,\quad v_i=\sum_l\overline{d_{il}} I_l ,
\]
where \(d_{il}\) are the signed changes.
Pad \(E_i,R_i,u_i,v_i\) by zeros to channel width \(dH_*\) in their products so \(L_{t'}-L_s=E_i u_i+v_i R_i\).
Put
\[
                 \gamma_r=g_r G_s E_h,\qquad \delta=R_h G_s f .
\]
Apply [the mixed derivative (2)](Yin_C_F0636_v1.md#statement) for every \(r\), with the same positive bounds \(M_0,M_1\) for the normalized determinant and all the normalized cofactors on the Boolean cube at \(s\).
For all \(r\) combine the common equations at \(s\) and combine their lists, independently of \(i,t'\).
Take the kernel \(K_i(z)\) of all these equations on \(X\) together with
\[
      (R_i G_s\beta_X)\delta=\xi_0 R_i G_s f,\qquad
         \gamma_r(\alpha_X G_s E_i)=\xi_0 g_r G_s E_i
                                      \quad(1\le r\le u)               \tag{13}
\]
on \(\xi=(\xi_0,X)\).
The kernel is independent of the leaves exchanged at \(i\).
At each level one list choice works for all \(i\).
The equations have polynomial expression degree \(O(n)\) after clearing denominators on a disk with the bounds \(M_0,M_1\) fixed.
Indeed the proof by [actual columns of a derivative matrix](Yin_C_F0636_v1.md#choices) uses only bounded products of cofactors, determinants and their derivatives in the primary increments.
In our system all entries of the pencil are polynomial expressions of bounded degree in the fixed field generators as functions of the level.
Clearing any fixed poles on the regular chart, the same expansion gives the claimed degree, including for the products of (13).

On the first axes at each \(h_j\) use (8) with all the common equations restricted to those axes and one more arbitrary common row.
The number of common equations in the derivative result is bounded solely in terms of \(dH_*,u\), so first choose \(p\) at least \(2d^2\) plus that bound and one.
For the second axes combine the common conditions at \(t'\) and the permitted deletions for all \(r\).
Their counts are bounded in terms of \(dH_*,u,pH_*\), so choose \(b_0\) at least \(2d^2\) plus both count bounds next.
The same prescription then applies at \(t'\) to the second axes at each \(h_j\), after any permitted deletions.
The cost \(e^{C(\log n)^3}\) works on all but an arbitrarily small fixed fraction of sites for each indicated list and common constraint at its own member.
For the deletions take a finite union, with a proportionately smaller exception fraction.

Suppose the conclusions of [the minor comparison](#sampling) hold at the level for \(s\).
For every row \(\ell=(1,\ell')\) we claim
\[
               \sup_{\xi\in K_i(z),\,\|\xi\|\le1}|\ell\xi|
                            \ge e^{-g/20}                             \tag{14}
\]
where the prescriptions at \(s\) work for the additional row \(\ell'\) on the first axes.
To prove this choose \(\xi_0=1\).
By (6) write \(M\) as a fixed sum of terms \(R_1 C_{b,k} C_{b,k}^{\mathsf T}R_2\), \(R_1,R_2\in\mathscr R\).
The row recovery in \(\widetilde S_b^+\) expresses \(C_{b,k}^{\mathsf T}R_2 x_i\) as a linear combination of \(D_b A x_{h_j}\) of cost \(e^{g/1000}\) up to a fixed factor.
Thus there are \(W_j\in\mathscr W\) with
\[
                       M x_i=\sum_j W_j A x_{h_j},
\]
using maps \(R_1 C_{b,k}D_b\).
Their norms are at most \(e^{g/500}\) on the regular compact set for large \(n\).
Likewise write \(N\) as a sum of \(L_1 D_{b,k}^{\mathsf T}D_{b,k}L_2\), \(L_1,L_2\in\mathscr L\).
Recovery in \(\widetilde S_b^-\) gives \(W'_j\in\mathscr W\) of the same cost with
\[
                    y_{r,i}N=\sum_j y_{r,h_j}A W'_j
                                           \qquad(1\le r\le u)
\]
using \(C_b D_{b,k}L_2\).
It is crucial that these combinations are common to all the left probes.
Use (8) separately on each first group with \(W_j,W'_j\) and the restricted common conditions, including \(\ell'\).
Their direct sum satisfies the common conditions and \(\ell' X=0\).
The right expression on the left of (13) has unpadded part \(\sum_j A W_j A x_{h_j}=A M x_i=A x_i\).
The corresponding left expression is \(\sum_j y_{r,h_j}A W'_j A=y_{r,i}N A=y_{r,i}A\), proving (13).
The direction has norm at most \(e^{g/100}\).
Hence \(\ell(1,X)=1\) proves (14).

Now fix any row \(\theta(z)\) of \(T_a\) and prescribe second directions at \(t'\).
For a particular \(h_j\) use \(W=0,\ W'=C_a D_a\) in (8) at that primary site and zero axes at the others.
The two factors \(a,c\) in the mixed derivative result become the block \(A C_a D_a A\) in position \(j\) of the first factor and zero for the second.
Thus for each probe \(r\) and each \(j\) the mixed derivative bounds
\[
 \left| (y_{r,h_j}A C_a)
              \sum_l d_{il}D_a A\pi_l G_s(\xi_0 f-\beta_X\delta)\right|
             \le C e^{C(\log n)^3}
                        (M_1+|g_r G_s f|M_0)\|\xi\|
                          \qquad(\xi\in K_i(z)).                     \tag{15}
\]
The factor \(y_{r,h_j}\) is at \(s\), even though the direction was prescribed at \(t'\).
The cancellation in (13) has removed both unknown responses at the changed leaves.
By (12) one may replace that leading row by \(\theta(z)\), taking the maximum over \(r\) on the right and paying at most a further \(e^{g/500}\).

<a id="disk"></a>
## A test on one disk

Write
\[
         v_0=\log\sup_{8D}|\Delta|,\qquad
         v_1=\log\sup_{8D}\|\Delta T_c v\|_\infty,\qquad t=v_1-v_0 .
\]
Fix \(0<\epsilon<1\).
For a given \(f_0\) seek the following property on the disk, up to exceptional relative area \(\epsilon\).
For each retained point there should be \(m_a\) rows \(\theta\) of \(T_a\) representing all its rows with coefficient norms at most \(e^{g/100}\).
For each selected row there should be a pair \(J',V'\), with \(J'\subseteq O_1\) of at least \(\eta n\) leaves and \(V'\subseteq\mathbb C^{J'}\) of dimension at most \(n^{2/100}\), satisfying
\[
         \operatorname{dist}\left(
             \big(\theta D_a A\pi_l G f\big)_{l\in J'},V'\right)
                                 \le e^{20g+t},\qquad
                       e^t\le e^{2g}\|T_c v\| .                      \tag{16}
\]
Require at most \(n^{3/100}\) pairs in total on the disk, each fixed over its family of points.
We allow only the discrete pairs from [the grouping by ordered bases](Yin_C_F0635_v1.md#fixed).
They can be enumerated from the finite lists of eligible signed candidate weights before the \(f_0\)'s.
Indeed each leaf chooses one of polynomially many groups and a bounded number of coefficient lists from menus of polynomial size, with a common pool of at most \(n^{1/100}\) leaves.
This costs at most \(\exp(C n\log n)\) possibilities for an individual pair, including the set of leaves and the pool.
To enumerate before testing take all choices of centers as well at every leaf.
The coefficient vectors spanning the grouped space use the menu entries only.
None of the complex column multipliers from the proof of that result enters the space.
For this enumeration one may draw the candidate representations on the entire marked colors before the fresh probes.
Measurability of (16) with a list follows by rank tests, Cramer's rule or finite-dimensional real quantifiers at the points, then integration over the disk.

Call \(z_*\in D\) good for this member and probe if the following hold.

* The heights \(v_0,v_1\) and the exterior maxima of [the minor comparison](#sampling) have deficits at most \(w\) there.
  The determinant is nonzero and \(T_b\) have full column rank.
* The simultaneous site estimates (10) at the point and the left Gaussian comparison (11) hold, with \(\eta_0\) chosen below.
  The projection, transversality, Gaussian norm and availability tests are as in [the one-block disk argument](Yin_C_F0637_v1.md#heights).
  Use the available set of the prescription with the full and masked columns, omitting fewer than \(n/100\) sites in total.

Almost surely the areas failing goodness summed over the disks tend to zero.
This remains true on summing the area bounds for the \(\lceil(\log n)^{22}\rceil\) tested columns.
Indeed by [the local oscillation estimate (4)](Yin_C_F0500_v1.md#oscillation), each integrated upper deficit on the grid is \(O(n^{1-1/400})\), uniformly for the lists of degree \(O(n)\).
The ratio to \(w\) saves a power of \(n\).
The rank and projection tests hold eventually almost surely and (10) is simultaneous using all the Gaussian columns.
Use (11) by integration and summability before any mark selections.

At each specified \(z_*\in D\), the probability that (16) fails as a disk property, \(z_*\) is good, and the required simultaneous prescription tests hold on the member, is at most \(n^{-6}\) eventually.
The following proof works with arbitrary fixed area allowance and does not require the prescription tests themselves to have summable failures.

<a id="cubes"></a>
## Choosing the primary cubes with the required row spans

Use the [candidate representation](Yin_C_F0441_v1.md#statement) for the chosen letter and the [two disjoint cuts and exposure](Yin_C_F0633_v1.md#primary) on the available sites.
Before imposing success on any actual sample, the marks on the two cuts are still independent after this exposure.
The extra Gaussian columns for the visibility test can all be exposed, and the prescribed vector \(v\) is fixed.
Use \(m'=(p+b_0)L_1\) initial axes **per primary site** with \(L_1\) fixed sufficiently large as specified below.
Put
\[
        B_0=8,\qquad B_j=(B_{j-1}+4)2^{m'}\quad(1\le j\le H_*) .
\]
Use packet length \(k_j>4\cdot 2^{m'}(B_{j-1}+4)\) at step \(j\) in [the successful cube theorem](Yin_C_F0442_v1.md#statement).
These choices fix the support bounds of all primary axes.
Choose \(\eta_0\) in (10) so small that
\(2|\mathcal A|2^{m'H_*}\eta_0<1/100\).

Suppose the asserted probability bound is violated for some sufficiently large size.
Impose the same eligibility, incidence and degree estimates as in [the one-block cube proof](Yin_C_F0637_v1.md#cube), losing \(o(n^{-6})\).
In particular each cut has at least \(n/5\) centers with degree between \(b_n/50\) and \(2b_n\), where \(b_n/n\) is the mark probability.
We can also exclude degrees above \((\log n)^2\) by the binomial tail on the cuts.
One exposure leaves an event of probability at least \(n^{-B_0}\) on the two products.
The entire event, including the prescribed point, failed disk property and all the imposed estimates, is tested on each actual member.

At step \(j\) we have retained an event of probability at least \(n^{-B_{j-1}}\) in the product space on the stars outside the previous \(j-1\) primary sites.
Every configuration in it works for all \(2^{(j-1)m'}\) previous primary corners together.
At each such corner choose the functionals specified in [the site selection](#sampling) at \(z_*\) for each side and type still requiring rank.
Designate the marks at all remaining primary sites satisfying (10) for every one of these choices at its corresponding corner.
By the choice of \(\eta_0\) and the degree bounds there are at least \(10^{-3}n b_n\) designated marks, for large \(n\).
Within each site the axes will be disjoint.
One can avoid all previous primary neighbors in these designations at cost \(O((\log n)^4)\), using the degree bound also on the leaves.
Apply the successful cube theorem at this step to the remaining graph, including the independent secondary cut in the exterior.
It gives fixed primary data at \(h_j\) with an exterior event of probability at least \(n^{-B_j}\) on which all the enlarged corners work and have the desired designations.
This proves the induction.
The ranks and the functionals at an earlier step were always evaluated on each entire actual configuration, so the resulting row span estimates apply on every final corner.

At \(z_*\) group the axes at each site into \(p+b_0\) groups of length \(L_1\).
Apply [the simultaneous maximum argument](Yin_C_F0624_v1.md#selection) with the entire list of entries of \(T_c v\) as inverse probes.
These entries have fixed right and left maps across the primary cube.
The rank of a linear combination of all the primary changes is at most \(2dH_*\).
Thus after multiplying by \(\Delta\) the degree in primary variables is at most \(2dH_*\), by column expansion with one extra fixed rank-one variable.
In that argument take the total number of retained axes to be \(H_*(p+b_0)\), with the indicated grouping within sites.
The lower bound for successful corner density there is the reciprocal of a fixed polynomial in \(L_1\), whereas the collision probability of the two strings per group is \(O(2^{-L_1})\).
This justifies the required fixed choice of \(L_1\), independent of packet lengths or site tolerances.
On the resulting cube some base maximizes \(|\Delta|\) and has its cofactor maximum within a fixed factor of the maximum on the cube.
By fixing the remaining marks outside the secondary cut and using a finite pigeonhole for this base and grouping, retain an event \(\mathcal F\) of probability at least \(n^{-B_{H_*}-1}\) on the secondary product.
All primary axes are now fixed.
Their changes use disjoint nonempty sets within each group of axes at a site, with scalar least stretch at least \(1/(3n)\) by the candidate bounds.

For each member of \(\mathcal F\), the two heights at all primary corners are at most the corresponding base heights plus \(O(w)\), by the two deficits at \(z_*\) and the simultaneous maximum just obtained.
Use the submean inequality at the base for \(\Delta\) and for one maximizing entry of \(\Delta T_c v\) at \(z_*\).
Outside relative area \(O(w/g)\) on \(D\) the last comparison of (16) holds and the mixed derivative calculation can use
\[
                         M_0=e^{2g},\qquad M_1=e^{t+2g}.               \tag{17}
\]
Indeed at the retained points the deficits of the two base functions from the heights are at most \(g\), and the actual \(f_0,g_r^0\) have polynomial norms.
Also \(|g_r G_s f|\le M_1\) at the base.
On removing the other \(O(w/g)\) relative area of the minor comparison, (14) and (15) apply at the base whenever the indicated prescriptions are available.
There is no sign restriction on \(t\).

<a id="secondary"></a>
## The secondary cut and the prescribed coordinate

Apply [the ordered packet theorem](Yin_C_F0497_v1.md#statement) on the secondary product with exponent \(B_2'>B_{H_*}+4\), one part of one packet, constant scores and the two labels below.
Take \(\xi=1/100\) in that theorem and write \(k'\) for the resulting packet length.
Use [the prescribed-coordinate estimate](Yin_C_F0635_v1.md#statement) with
\[
        \vartheta=1/(10^5k'),\quad
        d'=1+pH_*,\quad A'=6,\quad \xi=\lambda'=1/100
\]
for its mark fraction, dimension, denominator exponent and two size exponents.
Use all the fixed polynomial choices of matrices from (13) with the common equations.
The menus use the signed changes at at most \(2k'\) other eligible edges divided by the distinguished weight, with the sign for subtraction.
These choices and the two constants \(\kappa,\eta\) of that estimate precede the further finite exclusions for the site and scalar recovery tests.

On each member \(t'\in\mathcal F\) form its own common conditions on the second axes as in the mixed calculation.
Use a positive label at center \(i\) if the prescriptions used for (15), for every \(j\) and every permitted deletion, are available there with cost at most \(e^{g/100}\) on relative area at least \(1-\epsilon_2\) of \(D\).
Count singular points as failures.
Require \(4\epsilon_2<\epsilon/2\).
The simultaneous tests imposed on each sample give these prescriptions off fewer than \(\epsilon_2 n/100\) sites for each level, by taking a sufficiently small site fraction in (8) for the finitely many groups and deletions.
Thus fewer than \(n/100\) sites have negative label, by integration.
This label uses no proposed replacement at \(i\).
The polynomial choices and all these pointwise tests are measurable by [the rank and kernel choices](Yin_C_F0636_v1.md#choices) or finite-dimensional real quantifiers.

There exists a base member \(s\in\mathcal F\) with the ordered packet conclusions and the simultaneous prescribed-coordinate estimate.
Indeed the first exceptional probability is less than \(n^{-B_2'}\), and the second is \(O(e^{-c' n b_n})\) for some \(c'>0\).
At least \(n/6\) positive centers have degrees in the displayed range, with at least \(b_n/(100 k')\) complete packets at each.
Consequently at least \(4\vartheta n b_n\) distinct distinguished marks have both alternatives in \(\mathcal F\) with positive label at the corresponding center, using one common pool of size at most \(n^{1/100}\).
The marks, pool and alternatives are fixed over \(D\).

For the first axes at \(s\) use the simultaneous site test with total exceptional fraction less than \(\kappa\) after summing over the groups, for each common row \(\ell'\) before counting exceptions.
This gives (14) on the indicated points for every such row, with the exceptional sites allowed to depend on the row.
The kernel at any point is common to all the marks of its center.
This is the first test of the prescribed-coordinate estimate.

Fix one of the \(m_a\) rows \(\theta(z)\) of \(T_a\) selected throughout the disk by the minor comparison for \(s\).
On each leaf \(l\) define the \(d'\)-column \(Y_l\) by
\[
             \xi^{\mathsf T}Y_l
                   =\theta D_a A\pi_l G_s(\xi_0 f-\beta_X\delta) .
\]
Use these columns on \(O_1\) and zero elsewhere.
They have a common denominator \(\Delta^3\) and polynomial expression degree \(O(n)\).
The selected rows may be different on different disks, but each row function here is fixed.
By (15) with its leading row replaced by \(\theta\), (17) and the positive label at an alternative,
\[
             \left|\sum_l d_{il}\,\xi^{\mathsf T}Y_l\right|
                       \le e^{t+7g}
                  \qquad(\xi\in K_i(z),\ \|\xi\|\le1)
\]
on the passing points for this alternative.
The factor \(e^{g/100}\) allowed in the label in place of \(e^{C(\log n)^3}\) fits in this bound.
Subtract these two inequalities as bounds on a difference of linear functionals, and divide by the nonzero distinguished edge weight of modulus at least \(1/(3n)\).
The remaining coefficients are a prescribed candidate on the common pool.
This gives the second test at threshold \(e^{t+9g}\), simultaneously for all the vectors in each kernel.
For each distinguished mark the additional exceptional relative area is at most \(2\epsilon_2\).
Outside relative area \(4\epsilon_2+O(w/g)\), at least half the distinguished marks therefore pass, by Markov's inequality.
This same set of points works before applying the prescribed-coordinate estimate for any of the selected rows.

Use \(-t-9g\) for the real parameter of that estimate.
It yields the first inequality in (16), even with \(19g\) instead of \(20g\), on \(O(n^{2/100})\) families, up to further relative area \(O(n^{-\rho})\) for some fixed \(\rho>0\).
Take the union of the lists and the intersection of the retained sets for the \(m_a\) rows.
Together with the other height and coefficient bounds this contradicts failure of (16) for large \(n\).
This proves the asserted probability bound.

<a id="transfer"></a>
## From a selected scalar row to a whole matrix

Take \(k_n=\lceil(\log n)^{22}\rceil\) independent right probes \(f_j^0\) in \(\mathscr F_c\) in place of \(f_0\).
The estimates on single disks imply the following on each fixed regular compact region.
Almost surely the disks on which any probe lacks the disk property (16) have total area tending to zero.
Indeed integrate the \(n^{-6}\) bound against the point of the disk, sum with weights the areas of the disks and take a union over the probes.
By Markov at threshold \(n^{-2}\), the areas where disk failure and goodness coexist with the simultaneous tests are summably controlled.
Use bounded overlap of the grid.
The tests hold eventually almost surely and the areas failing goodness tend to zero even summed over the probes.
This proves the assertion, for example by discarding disks with fewer than half their points good for some probe.
On each remaining disk use at most another \(2\epsilon\) relative area to ensure that **at least half** of the probes have (16) at each retained point.
This follows by integrating the number of failures over the disk.
The relative loss does not grow with \(k_n\).

At a fixed level put \(\sigma=\|T_c v\|\).
For a row \(\theta\) of \(T_a\) define the following operators on \(f'\in\mathscr F_c\), writing \(f(v,f')=JI P_Y(v\otimes f')\).
\[
     L_\theta f'=\sigma^{-1}
           \big(\theta D_a A\pi_l G f(v,f')\big)_{l\in O_1},\qquad
     Y_\theta f'=\sigma^{-1}(\theta\otimes I)
                                  \mathcal B_{ac}(v\otimes f').
\]
For each individual menu pair put \(L_{\theta,J',V'}=\pi_{(V')^\perp}\pi_{J'}L_\theta\).
On (16) for \(f_j^0\) we have
\[
                 \|L_{\theta,J',V'} f_j^0\|\le e^{22g}.
\]
Except with probability \(O(n^{-20})\) at the level, every such test also gives
\[
           s_{h_n}^\downarrow(L_{\theta,J',V'})\le e^{40g},
                    \qquad h_n=\lceil(\log n)^9\rceil .               \tag{18}
\]
Indeed condition on the data except the \(f_j^0\)'s.
For each of the polynomially many rows of \(T_a\) and each individual menu pair a violation requires the first \(h_n\) Gaussian singular coordinates to have modulus below \(e^{-18g}\).
The probability is at most \((n e^{-36g})^{h_n}\) for each probe.
This absorbs the \(\exp(C n\log n)\) enumeration since \(g h_n\ge n(\log n)^3\).
Use only the finite menu and the rows, before any choice by the disk test.
At undefined levels the implication is omitted.

For each such pair there is a physical space \(E(J',V')\subseteq\mathbb C^{O_1}\), independent of the level, \(\theta\) and the fresh vectors, for which (18) implies
\[
     \operatorname{dist}\big(Y_\theta f', E(J',V')^{p_a}\big)
          \le e^{60g}\big(\|f'\|+\|L_{\theta,J',V'} f'\|\big)
                                 \qquad(f'\in\mathscr F_c).           \tag{19}
\]
It consists of a common space \(E_{\rm c}\) of arbitrarily small fixed dimension fraction and at most \(C n^{1/10}\dim V'\) further dimensions.
We give the details to justify the relative factor \(\sigma^{-1}\), since \(\|\theta\|/\sigma\) can be arbitrarily large.

<a id="forcing"></a>
### The observation itself survives the noise quotients

Use \(m_a\) copies of the unbordered \(H\).
In copy \(\gamma\) take the column \((\theta_\gamma/\sigma)G f(v,f')\) and observe with row \(e_\gamma^{\mathsf T} D_a A\), summing the observations.
Take the [minimal equal row pair](Yin_C_F0622_v1.md#statement) for this fixed row on the copies, and pass to its final quotient by the successive common kernels of the noises.
Denote the input of that quotient on \(O\) by \(x'\), its fixed affine equation by \(H'\) and the order by \(d'\).
The scalar observation on \(O_1\) is \(L_\theta f'\).
It is a fixed row of this quotient in the sense of a fixed linear combination of its coordinates.
In fact in the calculation for (10) the common multiplier \(C_a B_a^{-1}D_a A\) is in every power of the noise ideal and fixes \(D_a A\) on the right.
The other multipliers there recover all the rows \(C_{a,k}^{\mathsf T}\), hence the coordinates of \(Y_\theta f'\) after restriction to \(O_1\) and application of \(P_X^*\).
The minimal-pair observation at each stage therefore annihilates each removed subspace, without an extra term polynomial in the raw source.
The induced row pair for the last observation is full.
Indeed the least pair for the original row inside its own minimal system is full, and a smaller equal pair on the final quotient would pull back as rows vanishing on the removed input and output spaces, contradicting minimality.

On \(O\) these equations give
\[
                     H'(W) x'=C' f' \pmod{\mathcal J^{d'}},           \tag{20}
\]
where \(C'\) is a sitewise channel map, \(f'\) is extended by zero, and \(\mathcal J\) comprises the ordinary omitted column ranges and the fixed Gaussian columns of the projection along \(P_Y\).
One may include the full border columns as well.
The latter are unnecessary since the border term vanishes on this source.
No tested \(f_j^0\) is an omitted column in (20).

We use [the sparse forcing argument](Yin_C_F0639_v1.md#forcing) with (18).
There is a subspace of codimension at most \(H_n=h_n+\dim V'\) on which \(\|\pi_{J'} L_\theta f'\|\le e^{40g}\|f'\|\), by also killing the projection of the observation on \(V'\).
On this subspace for \(f'\) supported on at most \(H_n+1\) sites we obtain
\[
                               \|x'\|\le e^{41g}\|f'\|.
\]
Indeed the [vector estimate and recurrence](Yin_C_F0623_v1.md#spread) used for (17) of that argument apply with the scalar observation just identified on \(J'\).
Omit the support in the upper vector test and use the sites there as exceptions on the output of the recurrence.
They miss \(A_{\rm res}\) and \(H_n+1=o(m_n)\), so they fit the two ranges.
The last quotient has its stacked noise maps bounded below on regular compacts.
The loss \(e^{O((\log n)^2)}\) fits the bound.

Choose \(H_n+1\) input coordinates in \(O_1\) on which the projection off \(\mathcal J\) on \(O\) has least stretch at least \(e^{-o(g)}\).
There are \(n-o(n)\) unit singular values on \(O_1\), so use Cauchy–Binet on the first \(H_n+1\) right singular vectors to get a square restriction of determinant modulus at least \(\binom{n}{H_n+1}^{-1/2}\).
Its norm is at most one, giving the stretch bound.
In each input channel this coordinate space meets the preceding subspace in a unit vector.
Project (20) for these vectors off \(\mathcal J\).
The channel columns of \(C'\) are then bounded by \(e^{42g}\) in norm, since the ordinary matrices have polynomial norm eventually almost surely by [the ordinary estimate](Yin_C_F0495_v1.md#exterior).
We have obtained this bound without any lower estimate on \(\sigma/\|\theta\|\).

Apply [the scalar reconstruction](Yin_C_F0622_v1.md#reconstruct) on the last quotient itself with \(T\cup A_{\rm res}\) omitted and observation space \(V'\) on \(J'\).
The additional Gaussian columns in (20) are allowed using independent column groups on the initial omitted sites, as in the sparse forcing argument.
Use exponent \(1/10\) for the extra dimensions.
The discrepancy of the equation is at most \(C e^{42g}\|f'\|\), and the observed discrepancy is \(\|L_{\theta,J',V'} f'\|\).
Keep all constant channel units acting on the recovered spaces, take the indicated output components, apply \(P_X^*\) and span their physical coordinates.
This costs fixed dimension factors and a precision factor \(e^{O((\log n)^2)}\) times polynomial projection norms.
It proves (19) with the asserted independence and dimensions.

<a id="assembly"></a>
## A common projection and the whole operator norm

For each possible menu pair choose (19) using the sample and fixed Gaussian lists before drawing the \(f_j^0\)'s.
One can use the [finite rank choices and measurable selection of the fixed cutoff](Yin_C_F0639_v1.md#return) with zero spaces as fallback if the common recovery requirements fail.
Impose those requirements only when applying (19).
Let \(E_*\) be the span of \(E_{\rm c}\) and the spaces of the selected lists for all tested disks and probes.
For a bounded region there are \(O(n^{1/100})\) disks on a fixed grid.
The dimension beyond \(E_{\rm c}\) is at most
\[
               O(k_n n^{1/100+3/100+1/10+2/100})=o(n).              \tag{21}
\]
Here and below use \(P_{V'}^\perp\) for the orthogonal projection off a physical space \(V'\), repeated on all the relevant output channels.

At each retained point consider the single matrix
\[
                Y=\sigma^{-1}(P_a\otimes I)
                                  \mathcal B_{ac}(v\otimes I) .
\]
It is independent of the tested probes.
For each successful probe \(j\) use the sum \(E_j\) of the \(m_a\) spaces for its rows in (16).
The estimates (18) and (19) imply
\[
       s_{1+m_a h_n}^\downarrow(P_{E_j}^\perp Y)\le e^{110g},
                    \qquad
           \|P_{E_j}^\perp Y f_j^0\|\le e^{110g}.                     \tag{22}
\]
In fact on the intersection of at most \(m_a\) subspaces from (18), of total codimension at most \(m_a h_n\), each of the selected rows of the output after projection has operator norm at most \(e^{101g}\).
On the tested vector use (16), (19) and \(\|f_j^0\|\le n\).
Now express all the polynomially many rows of \(T_a\) with the coefficient bound of (16) using this same set of rows.
The projected stacked matrix using \(T_a\) and the one using \(P_a\) have identical Gramians, since \(T_a^*T_a=P_a^2\) and the output projection acts only in the physical coordinates.
This proves (22).
The number of possible individual \(E_j\)'s is at most \(\exp(C' n\log n)\), independently of the size of the full selected list.

We give a direct version of [the many-probe argument](Yin_C_F0639_v1.md#many) for this common matrix.
For each possible \(E_j\) take an orthonormal frame of the first \(m_a h_n\) right singular vectors of \(P_{E_j}^\perp Y\), completing at zero as needed.
At each fixed level, except with probability \(O(n^{-20})\), for each of these frames the coordinate matrix of **any** subset of at least \(k_n/2\) probes in the frame has a right inverse of norm at most \(e^g\).
Indeed, on the event of probe norms at most \(n\), a failure gives a unit vector in the frame whose scalar evaluations have modulus at most \(e^{-g}\) on the subset.
Take a mesh \(e^{-2g}\) of its sphere with at most \((1+2e^{2g})^{2m_a h_n}\) elements.
At each mesh point the probability of moduli at most \(2e^{-g}\) is at most \((4n e^{-2g})^{k_n/2}\) for a fixed subset.
This absorbs the meshes, \(2^{k_n}\) subsets and \(\exp(C'n\log n)\) frames.
Condition only on data frozen before the probes, and exclude large probe norms by their Gaussian tails.

At the retained point take one successful \(j\) and use (22) for its tail bound.
Match the first \(m_a h_n\) coordinates of any unit input by a combination of the successful probes at cost \(e^g\).
The residual has norm at most \(1+n\sqrt{k_n}e^g\) and lies in the tail for this one \(E_j\).
Every successful probe has its own output bound in (22) after projection off \(E_*\), since \(E_j\subseteq E_*\) for every such \(j\).
Thus
\[
                    \|P_{E_*}^\perp Y\|\le e^{120g}.
\]
This step does not treat the final projection as independent of the tested columns.

The two \(O(n^{-20})\) probabilities at a level give summable area failures by Fubini and Markov at threshold \(n^{-2}\).
For a fixed outer disk first choose the area and dimension allowances.
Use a grid with bounded overlap on each sheet, retaining enlarged disks in regular charts outside neighborhoods of the finite exclusions.
The grid area sum is bounded in terms of the outer disk and covering degree alone, by choosing one local determination per sheet on each enlarged grid disk.
One can impose the finite further exclusions after fixing the site fractions and make their neighborhoods of arbitrarily small area.
All the remaining estimates use simultaneous almost sure events at each of countably many choices of these allowances.
Take the sums of the spaces for the finitely many ordered type pairs and prescribed vectors, taking the common dimension fractions proportionately small.
By (21) the total dimension beyond those common spaces is \(o(n)\).
On larger and larger disks with allowances decreasing to zero use [the exhaustion by stages](Yin_C_F0507_v1.md#columns) for the space
\[
                         E=E_0+\mathbb C^{A_{\rm res}}+E_* ,
\]
using the combined spaces in \(E_*\).
Restrict the inputs and compress the outputs to the indicated common complements, which commute with the multiplicity actions.
Equation (3) then gives (4), completing the proof of (2) in the stated cases.

<a id="example"></a>
## Examples on singular sizes

Take
\[
       Q=\begin{pmatrix}W_1&W_2\\0&W_1\end{pmatrix},\qquad C=B=I_2,
            \qquad D_{\rm out}=W_3 I_2+
                         \mathrm i\,\operatorname{diag}(W_4,W_5).
\]
The free denominator is injective by triangularity and the semicircle laws.
Interleave output and denominator channels in the numerator.
The two diagonal pencils have drift
\(\left(\begin{smallmatrix}-z&1\\1&0\end{smallmatrix}\right)\), noises \(E_{22}\) on letter 1, \(E_{11}\) on letter 3 and \(\mathrm i E_{11}\) on letter 4 or 5.
Each is strictly expanding, since a coordinate line has also its transverse drift image and a noncoordinate line has both noise images.
The two different active sets exclude a signed transpose between them.
Normalizing the sum of the two unit noises to the identity makes equivalence into similarity, and the trace of the drift is \(-z\), excluding constants.
The common marked letter 3 satisfies (1).
If its pseudovariances are zero, both types satisfy the required separation, so (2) holds.

For example use independent normalized GUE matrices for \(W_2,W_3,W_4,W_5\) and independently let \(W_1\) have zero diagonal and independent strict uppers equal to zero except with probability \(b_n/n\), when they are fair signs times \(b_n^{-1/2}\), with \(b_n=\log\log n\) for sufficiently large sizes.
This satisfies (L-off), (D-trunc).
Its kernel contains all isolated axes, of expected number \(n(1-b_n/n)^{n-1}\sim n/\log n\).
In fact there are at least \(n/(3\log n)\) isolated axes eventually almost surely.
Reveal edges one at a time for the conditional expectation of the number of isolated vertices.
The difference between its two possible values at each step is at most two, and the conditional variance is at most \(4b_n/n\).
For martingale increments \(X\) of this kind and \(0<\lambda\le1/2\), expand the exponential to obtain
\(\mathbb E(e^{-\lambda X}\mid{\rm past})\le \exp(2\lambda^2\mathbb E(X^2\mid{\rm past}))\).
Multiplication of these bounds and Markov's inequality with \(\lambda=c/(b_n\log n)\) for sufficiently small \(c>0\) give summable lower-tail probability \(\exp(-c'n/(b_n(\log n)^2))\).

Write \(K_1=\ker W_1\).
Conditionally on \(W_1\), the compression of \(W_2\) to \(K_1\) is invertible almost surely by absolute continuity on the Hermitian matrices there.
Then \(\ker Q=K_1\oplus0\), whereas the lower left block of \(Q^\dagger\) is nonzero whenever \(K_1\ne0\).
Indeed a right side \((f,0)\), \(0\ne f\in K_1\), has a preimage obtained by solving \(W_1 y=0,\ \pi_{K_1}W_2 y=f\), then \(W_1 x=f-W_2y\).
Its second coordinate \(y\) is unique and nonzero.
Thus triangularity of the algebraic numerator does not justify using the two strict diagonal problems separately at the singular samples.

<a id="spike"></a>
### The rotating spike

In the [two-copy example](Yin_C_F0627_v1.md#repetition) use its flag with denominator first and with the output equations corrected by \(U_*\) times the denominator equations.
In this example write \(T\) for \(T_a\) of the only nonconstant type when applied to a multiplicity vector.
The common marked letter is \(W_5\), a normalized GUE independent of the other letters.
Its coefficient has rank two and its off-diagonal pseudovariances vanish.
The pure selectors of the three-block system can be obtained without changing these middle coordinates.
Indeed substitute \(W_4=W_5=0,\ W_1=W_2=W_3=1\) in the pencil, with the indicated selfadjoint letters.
The substitution is invertible over the field and the middle diagonal matrix at this substitution is \(\operatorname{diag}(I_3,-z I_2)\).
Normalize the input and output noise generators for \(W_5\) by multiplying by \(-z\).
They are idempotents, since multiplying the coefficient on both sides of the inverse substitution gives \(-1/z\) times the coefficient.
On the middle block both selectors are already the pure active selector.
Passing to their image and complementary kernel bases by the upper triangular construction changes only entries between the three groups.
There is a single coordinate per active copy and the nonzero marked diagonal block is already the identity.

The [calculation of the active inverse](Yin_C_F0628_v1.md#example) therefore gives
\[
           \mathcal B=I_2\otimes H_1-u_t v_t\otimes S_1 ,
\]
where \(H_1=P_X^* I^*(W_5-z)^{-1}I P_Y\) in the single physical copy and \(S_1\) has rank at most \(\lfloor\sqrt n\rfloor\).
Take the orthonormal basis \(u,w\) with \(u\) along \(u_t\).
It is a prescribed list since \(t=1+(n\bmod 3)\).
In these coordinates \(T u\) has components \(H_1,0\), and \(T w\) has components a scalar multiple of \(S_1\) and \(H_1\), in vectorized notation.
The angle between these two vectors has sine bounded below by
\[
               \inf_{\operatorname{rank} F\le\sqrt n}
                      \frac{\|H_1-F\|_{\rm HS}}{\|H_1\|_{\rm HS}} .
\]
This follows by projecting \(T u\) onto the orthogonal complement of the line of \(T w\).
On compact sets off the real axis the denominator is polynomially bounded by the oblique norms and the selfadjoint resolvent bound.
The numerator is at least \(c\sqrt n\) eventually there, since the singular values of \((W_5-z)^{-1}\) have a fixed positive lower bound on \(n-o(n)\) dimensions by the semicircle law and the masks and projections change rank by \(o(n)\).
Thus (5) holds with polynomial cost, even for arbitrarily large spike strengths.
In particular (4) makes no assertion of an unweighted bound on the separate inverse blocks in a fixed flag.

<a id="limits"></a>
## What remains for arbitrary repetitions

The estimate (4) uses only a prescribed input list in the primary cofactor maximum.
In contrast the output metric is recovered in all directions by combining (15) over the left probes.
A polynomially large or uncountable menu of input directions chosen by optimizing over the entire marked configuration is not justified by this proof.
The successful primary cube has boundedly many axes and positive probability on an exterior event only after the actual test is specified.
Using a minimizing direction anew at each corner would change the inverse probes in the cofactor polynomial.
Even for two-dimensional multiplicity spaces the maximum of individual column norms in a fixed basis can exceed the norm on a cancelling linear combination by an arbitrarily large factor.
For instance for the unitary change with first column \((1,1)^{\mathsf T}/\sqrt2\) and second column \((1,-1)^{\mathsf T}/\sqrt2\), the positive matrix with these eigenvectors and eigenvalues \(1,H\) has both standard column norms of order \(H\) while its action on the first eigenvector has norm one.
This is a conditioning obstruction to the last inference from a fixed list alone, with no assertion that these matrices are produced by the arrays.
The general oscillation question with repetitions remains open here.

## Current assessment

[Selected decision](#decision-columns-reviewed)

## Assessment history

### Decision columns-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T18:31 |
| status | open |
| reason | The trace of a selected multiplicity row and a uniform bound on the weighted columns would control each block after a further projection. The enlarged simultaneous tests, moving projections and application to nonsplit flags await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Distinct nonconstant types](#statement) | All-size convergence (2), prescribed-direction estimate (4), criterion (5), action test (6) and examples. |
| argument | [Ideal and action](#argument) | Whole proof including the preliminary inverse, criteria and final compression. |
| support | [Projection and metric](#probes) | Coordinate and singular-rank statements for (3). |
| support | [Input lists](#frames) | Quantifiers for both bounds, the similarity and the reduction to the joint cutoff. |
| support | [Joint prescription](#prescription) | Target ideal, simultaneous directions in both orientations and the comparison of simple quotients. |
| support | [Observed rows](#pivots) | Scalar trace recovery and all possible linear combinations at the selected sites. |
| support | [Several centers](#sampling) | Full row span at one point and selection across a disk. |
| support | [Matched equations](#mixed) | Solutions of both matching equations under common linear restrictions. |
| support | [Disk argument](#disk) | Counts, choices and simultaneous row estimates. |
| support | [Projection](#assembly) | From finitely many observations to the operator norm after a projection chosen with the probes. |
| support | [Triangular example](#example) | Two distinct strict factors coupled by the singular evaluation. |
| support | [Repeated type](#spike) | Prescribed list in a rotating spike example. |
| support | [Axis B on singular samples](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | The given expression evaluated by the Moore–Penrose convention. |
| dependency | [common perturbation comparison](Yin_C_F0628_v1.md#statement) | Common perturbations, flag hypotheses and equivalence to centered comparison. |
| dependency | [the common-unit basis choice](Yin_C_F0628_v1.md#units) | Channel changes giving common units on the copies. |
| dependency | [separation (1) on the active colors](Yin_C_F0561_v1.md#statement) | Pairwise signed condition applied to the active simple types. |
| dependency | [the strict tuple test](Yin_C_F0424_v1.md#statement) | Self-equivalence sign and strict expansion. |
| dependency | [ordinary sites and initial spaces](Yin_C_F0632_v1.md#sources) | Site schedule and initial fixed spaces. |
| dependency | [oblique projections](Yin_C_F0639_v1.md#probes) | Choice of the physical oblique projections. |
| dependency | [the Gaussian square estimate](Yin_C_F0624_v1.md#pencil) | Polynomial cost for the oblique maps. |
| dependency | [input and output channel algebras](Yin_C_F0628_v1.md#actions) | Simultaneous simple types and normalized algebras. |
| dependency | [the bordered inverse calculation](Yin_C_F0621_v1.md#border) | Bordered inverse and projection onto the physical kernels. |
| dependency | [the middle solution calculation](Yin_C_F0628_v1.md#middle) | Unwinding the changed groups and recovering the projected inverse. |
| dependency | [the singular laws](Yin_C_F0397_v1.md#weak) | Small nullity of the selected constant blocks. |
| dependency | [free injectivity](Yin_C_F0385_v15.md#statement) | Strict constant factors and examples. |
| dependency | [fixed cutoff](Yin_C_F0639_v1.md#statement) | Fixed rank comparison at the final enlargement. |
| dependency | [the centered bounds and fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Centered oscillations from the estimated maxima. |
| dependency | [logarithmic cutoff](Yin_C_F0632_v1.md#statement) | Auxiliary comparison under the stronger inverse norm assumption. |
| dependency | [the simultaneous prescription](Yin_C_F0631_v1.md#statement) | Prescribing dual responses to the same sparse drives. |
| dependency | [the proof of (4)](Yin_C_F0626_v1.md#algebra) | Drift images on the selected submodule. |
| dependency | [scalar estimate (5)](Yin_C_F0626_v1.md#linear) | Input restrictions and actual sources in the trace quotient. |
| dependency | [same allowed enlargement](Yin_C_F0631_v1.md#gaussian) | Gaussian columns from the border, projections and masked probes. |
| dependency | [generating-idempotent proof](Yin_C_F0631_v1.md#notation) | Detecting the simple types on the generating idempotents. |
| dependency | [the balanced observation on the other side](Yin_C_F0631_v1.md#balanced) | Bounded realizations of the opposite observation. |
| dependency | [the localized inverse estimate](Yin_C_F0631_v1.md#observability) | Nonnegligible inverse action on a localized source list. |
| dependency | [source transport](Yin_C_F0631_v1.md#transport) | First map on the restricted system. |
| dependency | [input transport](Yin_C_F0631_v1.md#inputs) | Second system and site maps. |
| dependency | [the argument on limiting site maps](Yin_C_F0631_v1.md#graph) | Simple quotient from the limiting equations. |
| dependency | [the pairwise argument for two different types](Yin_C_F0643_v1.md#separation) | Three-site choice of common signs and physical phases for distinct types. |
| dependency | [fresh row interpolation](Yin_C_F0631_v1.md#fresh) | Fresh coefficient estimate for the enlarged targets. |
| dependency | [common column lists](Yin_C_F0631_v1.md#pilot) | Selecting the cross spans for simultaneous tests. |
| dependency | [table derivatives](Yin_C_F0631_v1.md#tables) | Uniform interpolation in the cross lists. |
| dependency | [complementary equations](Yin_C_F0631_v1.md#rank) | Remaining free parameters and old equations. |
| dependency | [explicit precision](Yin_C_F0631_v1.md#precision) | Precision at the cube of the logarithm. |
| dependency | [minimal equal row pair](Yin_C_F0622_v1.md#statement) | Minimal system for the fixed observation row. |
| dependency | [the passage to the last quotient](Yin_C_F0632_v1.md#observations) | Common units on the final quotient with the auxiliary groups. |
| dependency | [vector estimate and recurrence](Yin_C_F0623_v1.md#spread) | Visibility and masked columns in two ranges. |
| dependency | [the relative pivot argument](Yin_C_F0637_v1.md#relative) | Norm comparisons from a single scalar observation. |
| dependency | [the one-block cube proof](Yin_C_F0637_v1.md#cube) | Initial and repeated designation at the primary sites. |
| dependency | [the one-block disk argument](Yin_C_F0637_v1.md#heights) | Tests at a single point before changing any marks. |
| dependency | [the mixed derivative (2)](Yin_C_F0636_v1.md#statement) | Mixed cancellation and common directions. |
| dependency | [the rank and kernel choices](Yin_C_F0636_v1.md#choices) | Finite polynomial lists of the center equations. |
| dependency | [the grouping by ordered bases](Yin_C_F0635_v1.md#fixed) | Menu count per individual pair. |
| dependency | [the local oscillation estimate (4)](Yin_C_F0500_v1.md#oscillation) | Integrated bound on the deficit for the indicated minors. |
| dependency | [candidate representation](Yin_C_F0441_v1.md#statement) | Initial cut and incidence bounds. |
| dependency | [two disjoint cuts and exposure](Yin_C_F0633_v1.md#primary) | Exposure before selecting primary rows and normalization across corners. |
| dependency | [the successful cube theorem](Yin_C_F0442_v1.md#statement) | Induction over fixed rows with simultaneous designation on earlier corners. |
| dependency | [the simultaneous maximum argument](Yin_C_F0624_v1.md#selection) | Grouping of disjoint lists before choosing the base. |
| dependency | [the ordered packet theorem](Yin_C_F0497_v1.md#statement) | Two exchanges and the small common pool. |
| dependency | [the prescribed-coordinate estimate](Yin_C_F0635_v1.md#statement) | Normalized component of the original column on fixed sets. |
| dependency | [the sparse forcing argument](Yin_C_F0639_v1.md#forcing) | Sparse inputs in the uniform coefficient and forcing tests. |
| dependency | [the ordinary estimate](Yin_C_F0495_v1.md#exterior) | Norm on ordinary restrictions after removing large diagonals. |
| dependency | [the scalar reconstruction](Yin_C_F0622_v1.md#reconstruct) | Recovering the full inhomogeneous input in the surviving quotient. |
| dependency | [finite rank choices and measurable selection of the fixed cutoff](Yin_C_F0639_v1.md#return) | Choice of per-pair spaces before right probes. |
| dependency | [the many-probe argument](Yin_C_F0639_v1.md#many) | Restricting all outputs after drawing the probes. |
| dependency | [the exhaustion by stages](Yin_C_F0507_v1.md#columns) | One pathwise space for regular level exhaustions. |
| dependency | [two-copy example](Yin_C_F0627_v1.md#repetition) | Repeated example with triangular coupling. |
| dependency | [calculation of the active inverse](Yin_C_F0628_v1.md#example) | Structure of the active inverse in that example. |

### Decision columns-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T18:51 |
| status | proved |
| reason | The two prescriptions, recovery with the untested initial norm and the common projection yield the stated estimate for each prescribed input. The independent review verifies the action test and the convergence implications as well as both examples. The reference after (3) now names the last equation in the permuted order as checked there. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Distinct nonconstant types](#statement) | All-size convergence (2), prescribed-direction estimate (4), criterion (5), action test (6) and examples. |
| argument | [Ideal and action](#argument) | Whole proof including the preliminary inverse, criteria and final compression. |
| support | [Projection and metric](#probes) | Coordinate and singular-rank statements for (3). |
| support | [Input lists](#frames) | Quantifiers for both bounds, the similarity and the reduction to the joint cutoff. |
| support | [Joint prescription](#prescription) | Target ideal, simultaneous directions in both orientations and the comparison of simple quotients. |
| support | [Observed rows](#pivots) | Scalar trace recovery and all possible linear combinations at the selected sites. |
| support | [Several centers](#sampling) | Full row span at one point and selection across a disk. |
| support | [Matched equations](#mixed) | Solutions of both matching equations under common linear restrictions. |
| support | [Disk argument](#disk) | Counts, choices and simultaneous row estimates. |
| support | [Projection](#assembly) | From finitely many observations to the operator norm after a projection chosen with the probes. |
| support | [Triangular example](#example) | Two distinct strict factors coupled by the singular evaluation. |
| support | [Repeated type](#spike) | Prescribed list in a rotating spike example. |
| support | [Axis B on singular samples](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | The given expression evaluated by the Moore–Penrose convention. |
| dependency | [common perturbation comparison](Yin_C_F0628_v1.md#statement) | Common perturbations, flag hypotheses and equivalence to centered comparison. |
| dependency | [the common-unit basis choice](Yin_C_F0628_v1.md#units) | Channel changes giving common units on the copies. |
| dependency | [separation (1) on the active colors](Yin_C_F0561_v1.md#statement) | Pairwise signed condition applied to the active simple types. |
| dependency | [the strict tuple test](Yin_C_F0424_v1.md#statement) | Self-equivalence sign and strict expansion. |
| dependency | [ordinary sites and initial spaces](Yin_C_F0632_v1.md#sources) | Site schedule and initial fixed spaces. |
| dependency | [oblique projections](Yin_C_F0639_v1.md#probes) | Choice of the physical oblique projections. |
| dependency | [the Gaussian square estimate](Yin_C_F0624_v1.md#pencil) | Polynomial cost for the oblique maps. |
| dependency | [input and output channel algebras](Yin_C_F0628_v1.md#actions) | Simultaneous simple types and normalized algebras. |
| dependency | [the bordered inverse calculation](Yin_C_F0621_v1.md#border) | Bordered inverse and projection onto the physical kernels. |
| dependency | [the middle solution calculation](Yin_C_F0628_v1.md#middle) | Unwinding the changed groups and recovering the projected inverse. |
| dependency | [the singular laws](Yin_C_F0397_v1.md#weak) | Small nullity of the selected constant blocks. |
| dependency | [free injectivity](Yin_C_F0385_v15.md#statement) | Strict constant factors and examples. |
| dependency | [fixed cutoff](Yin_C_F0639_v1.md#statement) | Fixed rank comparison at the final enlargement. |
| dependency | [the centered bounds and fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Centered oscillations from the estimated maxima. |
| dependency | [logarithmic cutoff](Yin_C_F0632_v1.md#statement) | Auxiliary comparison under the stronger inverse norm assumption. |
| dependency | [the simultaneous prescription](Yin_C_F0631_v1.md#statement) | Prescribing dual responses to the same sparse drives. |
| dependency | [the proof of (4)](Yin_C_F0626_v1.md#algebra) | Drift images on the selected submodule. |
| dependency | [scalar estimate (5)](Yin_C_F0626_v1.md#linear) | Input restrictions and actual sources in the trace quotient. |
| dependency | [same allowed enlargement](Yin_C_F0631_v1.md#gaussian) | Gaussian columns from the border, projections and masked probes. |
| dependency | [generating-idempotent proof](Yin_C_F0631_v1.md#notation) | Detecting the simple types on the generating idempotents. |
| dependency | [the balanced observation on the other side](Yin_C_F0631_v1.md#balanced) | Bounded realizations of the opposite observation. |
| dependency | [the localized inverse estimate](Yin_C_F0631_v1.md#observability) | Nonnegligible inverse action on a localized source list. |
| dependency | [source transport](Yin_C_F0631_v1.md#transport) | First map on the restricted system. |
| dependency | [input transport](Yin_C_F0631_v1.md#inputs) | Second system and site maps. |
| dependency | [the argument on limiting site maps](Yin_C_F0631_v1.md#graph) | Simple quotient from the limiting equations. |
| dependency | [the pairwise argument for two different types](Yin_C_F0643_v1.md#separation) | Three-site choice of common signs and physical phases for distinct types. |
| dependency | [fresh row interpolation](Yin_C_F0631_v1.md#fresh) | Fresh coefficient estimate for the enlarged targets. |
| dependency | [common column lists](Yin_C_F0631_v1.md#pilot) | Selecting the cross spans for simultaneous tests. |
| dependency | [table derivatives](Yin_C_F0631_v1.md#tables) | Uniform interpolation in the cross lists. |
| dependency | [complementary equations](Yin_C_F0631_v1.md#rank) | Remaining free parameters and old equations. |
| dependency | [explicit precision](Yin_C_F0631_v1.md#precision) | Precision at the cube of the logarithm. |
| dependency | [minimal equal row pair](Yin_C_F0622_v1.md#statement) | Minimal system for the fixed observation row. |
| dependency | [the passage to the last quotient](Yin_C_F0632_v1.md#observations) | Common units on the final quotient with the auxiliary groups. |
| dependency | [vector estimate and recurrence](Yin_C_F0623_v1.md#spread) | Visibility and masked columns in two ranges. |
| dependency | [the relative pivot argument](Yin_C_F0637_v1.md#relative) | Norm comparisons from a single scalar observation. |
| dependency | [the one-block cube proof](Yin_C_F0637_v1.md#cube) | Initial and repeated designation at the primary sites. |
| dependency | [the one-block disk argument](Yin_C_F0637_v1.md#heights) | Tests at a single point before changing any marks. |
| dependency | [the mixed derivative (2)](Yin_C_F0636_v1.md#statement) | Mixed cancellation and common directions. |
| dependency | [the rank and kernel choices](Yin_C_F0636_v1.md#choices) | Finite polynomial lists of the center equations. |
| dependency | [the grouping by ordered bases](Yin_C_F0635_v1.md#fixed) | Menu count per individual pair. |
| dependency | [the local oscillation estimate (4)](Yin_C_F0500_v1.md#oscillation) | Integrated bound on the deficit for the indicated minors. |
| dependency | [candidate representation](Yin_C_F0441_v1.md#statement) | Initial cut and incidence bounds. |
| dependency | [two disjoint cuts and exposure](Yin_C_F0633_v1.md#primary) | Exposure before selecting primary rows and normalization across corners. |
| dependency | [the successful cube theorem](Yin_C_F0442_v1.md#statement) | Induction over fixed rows with simultaneous designation on earlier corners. |
| dependency | [the simultaneous maximum argument](Yin_C_F0624_v1.md#selection) | Grouping of disjoint lists before choosing the base. |
| dependency | [the ordered packet theorem](Yin_C_F0497_v1.md#statement) | Two exchanges and the small common pool. |
| dependency | [the prescribed-coordinate estimate](Yin_C_F0635_v1.md#statement) | Normalized component of the original column on fixed sets. |
| dependency | [the sparse forcing argument](Yin_C_F0639_v1.md#forcing) | Sparse inputs in the uniform coefficient and forcing tests. |
| dependency | [the ordinary estimate](Yin_C_F0495_v1.md#exterior) | Norm on ordinary restrictions after removing large diagonals. |
| dependency | [the scalar reconstruction](Yin_C_F0622_v1.md#reconstruct) | Recovering the full inhomogeneous input in the surviving quotient. |
| dependency | [finite rank choices and measurable selection of the fixed cutoff](Yin_C_F0639_v1.md#return) | Choice of per-pair spaces before right probes. |
| dependency | [the many-probe argument](Yin_C_F0639_v1.md#many) | Restricting all outputs after drawing the probes. |
| dependency | [the exhaustion by stages](Yin_C_F0507_v1.md#columns) | One pathwise space for regular level exhaustions. |
| dependency | [two-copy example](Yin_C_F0627_v1.md#repetition) | Repeated example with triangular coupling. |
| dependency | [calculation of the active inverse](Yin_C_F0628_v1.md#example) | Structure of the active inverse in that example. |
| review | [Independent review](../audits/reviews/Yin_R_F0651_v1.md#finding) | Independent review of the common column estimate, the action test and convergence for distinct types or prescribed frames. |
