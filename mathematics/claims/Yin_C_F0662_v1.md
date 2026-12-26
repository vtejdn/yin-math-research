---
author: Yin
---

# Coupling small secondary changes to an event of inverse polynomial probability

<a id="statement"></a>
<a id="scope"></a>
## What bounded rank leaves open

Consider the [two vanishing responses at a changed star](Yin_C_F0624_v1.md#derivative) in the approach to [singular evaluations in Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
The [counting obstruction](Yin_C_F0630_v1.md#obstruction) uses an abstract test of a pair.
Here the test uses the actual inverse of a fixed affine pencil on three independent Hermitian Wigner matrices.
The responses at the two members are related by the resolvent identity with a change of rank at most six.

For one fixed rank-one target, with the primary width and parameter bounds of [the prescribed assignment assertion](#menus), both vanishing conditions and both site prescriptions hold with polynomial cost at almost all centers for any prescribed support assignment.
One can even allow families with logarithm \(o(n\log n)\), subject to the independence condition [below](#menus).
Yet with probability tending to one over the data outside the secondary marks, there is an event on those marks of probability at least \(n^{-20b}\), where \(b\) is the fixed number of primary axes, such that every distinct pair in the event differing at one secondary star violates the prescription.
The lower bound for one unwanted entry, with the target attained, is \(2/n\).
This applies also to both orders of the [actual alternatives with a common pool](Yin_C_F0497_v1.md#statement).

The [same four response matrices occur on six channels of the bordered system](#singular) for a strictly expanding nonconstant numerator with a moving singular denominator at every odd size.
The target here is in a triangular block with constant diagonal and nilpotent noise ideal.
This tests the proposed inference from the two menu estimates, the bounded rank change and the affine inverse identities alone.
The [nonconstant targets](Yin_C_F0647_v1.md#prescription) have additional algebraic structure.
The example leaves open both their behavior on ordered alternatives and the Brown measure question.

<a id="argument"></a>
<a id="pencil"></a>
## The actual inverse and the four responses

Write \(E_{ab}\) for the matrix units in six channels numbered \(0,\ldots,5\).
Let
\[
 A=E_{10}+E_{43}+E_{54},\qquad B=E_{21},\qquad C=E_{32},\qquad
 L=I-A\otimes W-B\otimes U-C\otimes V,\qquad Z=L^{-1}.
\]
The inverse exists for every input by triangularity.
All three letters have zero diagonal, independent strict upper entries and Hermitian reflection, with independence also between letters.
Use real symmetric \(W\) with independent signs divided by \(\sqrt n\).
Use for \(U,V\) independent entries \(a_n(X+\mathrm iY)\), where \(X,Y\) are independent uniform integers in \([-n,n]\) and
\[
                       a_n=\sqrt{3/(2n^2(n+1))}.
\]
Indeed \(\mathbb E X^2=n(n+1)/3\), so all three strict upper laws are centered with second absolute moment \(1/n\).
Their entries are \(O(n^{-1/2})\), giving (L-off), and (D-trunc) holds identically.
For \(W\) take as first candidate an independent uniform sign divided by \(\sqrt n\), and as second its negative, using independent marks of probability \((\log n)/n\).
These are [eligible differences](Yin_C_F0441_v1.md#statement) on the complete graph.

Use disjoint sets of secondary centers \(\mathcal C\) and leaves \(\mathcal L\), each of size \(\lfloor n/4\rfloor\).
Choose a primary center \(h\) and \(b\) disjoint pairs of other primary sites outside both sets.
Use \(b\) changes at \(h\), one on each pair, exchanging a marked and an unmarked edge.
Write \(F\) for the real \(n\)-by-\(b\) matrix whose columns are their signed changes on the leaves and \(P\) for its row support.
Thus each column has two entries of modulus \(2/\sqrt n\).
There are enough marks for this choice with probability tending to one at a fixed \(h\), by the binomial mean and variance.
Choose using the primary marks and candidates alone.
The estimates for prescribed assignments below hold simultaneously for every such \(F\).

Use the inclusions \(I_i=I_6\otimes e_i\) and extractions \(\pi_i=I_i^{\mathsf T}\).
The primary increments are \(I_h\alpha(y)+\beta(y)\pi_h\), with
\[
       \alpha(y)=-A\otimes(Fy)^{\mathsf T},\qquad
       \beta(y)=-A\otimes(Fy),\qquad y\in\mathbb C^b .
\]
When configurations \(s,t\) differ only on edges from \(i\in\mathcal C\) to \(\mathcal L\), write \(W_t-W_s=e_i d^{\mathsf T}+d e_i^{\mathsf T}\).
Then
\[
 L_t-L_s=I_i u+v\pi_i,\qquad
          u=-A\otimes d^{\mathsf T},\quad v=-A\otimes d,\qquad
 Z_s-Z_t=Z_t(I_i u+v\pi_i)Z_s .
\]
Both differences have rank at most \(2\operatorname{rank} A=6\).
In particular this relation holds on every column of every primary drive, simultaneously.

Take the reversed orientation of [the derivative test](Yin_C_F0624_v1.md#paired), seeking
\[
      \pi_i Z_t\beta(y)=-E_{30},\qquad \alpha(y)Z_t I_i=0,\qquad
       u Z_t\beta(y)=0,\qquad \alpha(y)Z_t v=0 .                       \tag{1}
\]
The requested block is \(-E_{31}A\), and multiplication by \(A\) on the left gives \(-E_{40}\).
Write
\[
       D=UF,\qquad R=VD,\qquad S_t=W_tR,\qquad T_t=W_t^2R .
\]
Subscripts on these matrices other than \(s,t\) will indicate site rows.
On the channel \(0\) input column the successive site vectors of \(Z_t\beta(y)\) are
\[
                -\big(0,Fy,Dy,Ry,S_ty,T_ty\big).
\]
This follows by solving the six triangular equations in order.
The only other possibly nonzero input columns are \(3,4\), giving respectively \(-(Fy,W_tFy)\) in channels \(4,5\) and \(-Fy\) in channel \(5\).
In particular
\[
       (\pi_i Z_t\beta(y))_{30}=-R_i y,\qquad
                   (u Z_t\beta(y))_{50}=d^{\mathsf T} S_t y .         \tag{2}
\]

<a id="returns"></a>
## A polynomial observable constant on the event

Freeze everything except the marks on \(\mathcal C\times\mathcal L\).
Work on the exposures where the primary axes exist and \(R_{ij}\ne0\) for every \(i\in\mathcal C\), \(1\le j\le b\).
These have probability tending to one.
For example take any site \(q\) outside \(\mathcal C\cup P\).
Each \(D_{qj}\) is nonzero except with probability at most \((2n+1)^{-2}\), by fixing all but one contributing complex entry.
When they are all nonzero, condition on \(U,F\) and for each \(i\in\mathcal C\) leave \(V_{iq}\) free in computing \(R_{ij}\).
The same bound and a union over \(b|\mathcal C|\) choices suffice.

For \(1\le j\le b\) use the ordinary complex squares
\[
                     H_j(t)=\sum_{\ell\in\mathcal L}(S_t)_{\ell j}^2 .
\]
Each entry of \(S_t\) is \(2a_n^2/n\) times a Gaussian integer of modulus at most \(4n^4\), by the two entries of the column of \(F\), the two integer factors from \(U,V\) and the two free site sums.
Thus the number of possible vectors \(H(t)\) is at most \((C_0 n^{18})^b\).
Let \(\mathcal F\) be a most probable value class, using a fixed tie rule.
Its conditional probability is at least \(n^{-20b}\) for large \(n\).
Keeping \(F\) fixed, \(H\) is even unchanged by all primary switches, which miss the rows in \(\mathcal L\).

For \(s,t\in\mathcal F\) as in (1), the leaf rows satisfy \((S_s)_{\ell j}=(S_t)_{\ell j}-d_\ell R_{ij}\).
Subtracting the squares gives
\[
     0=H_j(t)-H_j(s)=2R_{ij}(d^{\mathsf T}S_t)_j-\|d\|^2 R_{ij}^2 .
\]
The entries of \(d\) are real.
Division by \(2R_{ij}\) gives the row identity
\[
                      d^{\mathsf T}S_t=\tfrac12\|d\|^2 R_i .           \tag{3}
\]
If \(k'\) edges change then \(\|d\|^2=4k'/n\).
Consequently prescribing the \((3,0)\) entry in (1) alone forces the \((5,0)\) entry of \(uZ_t\beta(y)\) to equal \(2k'/n\).
This precludes (1) whenever \(k'>0\), without imposing any common conditions, deleting any axes or bounding \(\|y\|\).
Even an error at most \(1/2\) in the prescribed entry forces modulus at least \(k'/n\) in the unwanted one.
The same argument interchanges \(s,t\).
The identity survives the [grouping of primary axes](Yin_C_F0624_v1.md#selection).
The primary switches do not alter \(R\) or the leaf rows of \(S_t\), and replacing \(F\) by \(F T\) for any common change of axes just multiplies both sides of (3) on the right by \(T\).

<a id="menus"></a>
## Prescribing changes before exposing a rectangle

Here is the quantitative distinction from an obstruction caused simply by a lack of responding directions.
Fix bounds \(s_0,m_0\) on the numbers of common homogeneous equations on \(y\) and deleted axes, and take \(b\ge144+s_0+m_0\).
Fix a support bound \(k\) after \(b\), and any \(\eta>0\).
At the realized \(t\), a support assignment gives one real vector \(d_i\) per center, supported on at most \(k\) leaves in \(\mathcal L\).
Use \(d_i\) in (1), allowing any weights including zero.
An actual change can use its signed candidate differences.

For an absolute \(\delta>0\) chosen [below](#frame), fix \(0<\lambda<\delta/4\).
Take \(J\) outside \(\mathcal C\cup P\), with \(\lambda n\le |J|\le\delta n/2\), and \(\mathcal I=[n]\setminus(J\cup P)\).
The assignments may use all \(W\) data, all \(U\) data and all \(V\) data except the rectangle \(\mathcal I\times J\) and its reflection.
For each choice of \(F,J\), specify a rule using these data for a family of assignments of cardinality \(\exp(o(n\log n))\), uniformly in those indices.
Independent auxiliary randomization is allowed.

Except on events of probability at most \(e^{-c n}\), simultaneously for these families and any common equations and deletions as above, (1) can be solved with
\[
                            \|y\|\le n^{2b+10}
\]
off fewer than \(\eta n\) centers for each assignment.
The common equations may use all data and the deletion sets can even vary by center.
On the common tests on \(W,U\) used below, the bound for any fixed assignment before the union over families is \(e^{-c' n\log n}\), conditionally on the permitted data.
In particular almost sure eventual conclusions hold under any coupling across sizes.
The same result includes \(d_i=0\) everywhere, which tests the two site responses alone.

The averaged assertion follows as well for any prescribed distributions of the changes using these exposed data.
Draw one change per center using independent auxiliary randomness.
If some common equations give average failure probability at least \(\eta\), counting centers with weight \(1/n\), with probability at least \(\eta/2\) at least \(\eta n/2\) failures are drawn for those equations.
The bound for one assignment with the smaller tolerance applies after averaging the randomness.
This includes the reverse exchange distribution in [the average test](Yin_C_F0630_v1.md#exchange).

<a id="frame"></a>
### A uniform estimate on small subsets

With failure at most \(e^{-c n}\), the matrix
\[
                     [\,I_D,\ W I_D,\ W^2 I_D\,]                       \tag{4}
\]
has least singular value bounded below by an absolute positive constant for every set \(D\) of at most \(\delta n\) sites.
Here \(I_D\) denotes the site inclusion, unrelated to the channel inclusions, and \(D\) in (4) denotes a set only.

For details, first impose \(\|W\|\le K\) for a sufficiently large absolute constant.
For a fixed real unit vector \(x\), the exponential moment of \(x^{\mathsf T}W x\) at \(t\) is at most \(\exp(t^2/n)\) by \(\cosh u\le\exp(u^2/2)\).
An exponential tail bound and a \(1/4\)-net of size at most \(9^n\) give the asserted cost, since approximation on that net loses at most \(\|W\|/2\).
The net sizes here and below follow by packing disjoint balls of half the mesh inside the ball of radius one plus half the mesh.

For a fixed nonempty \(D\), split its complement deterministically into two nearly equal sets \(G,H\).
Both \(W_{G,D}\) and \(W_{H,D}\) have least singular value bounded below by an absolute \(c_0>0\) on the norm event except at cost \(\exp(-c_1 n+C_1|D|)\).
Indeed a real signed sum \(X\) with coefficient norm \(a>0\) has \(\mathbb E X^2=a^2,\ \mathbb E X^4\le3a^4\), hence \(\mathbb P(|X|\ge a/\sqrt2)\ge1/12\) by Cauchy–Schwarz.
Even after any fixed real translation the latter probability is at least \(1/24\) by symmetry.
Apply the unshifted bound to the independent rows for each fixed real unit input, with \(a=1/\sqrt n\).
For a count of \(m\) independent tests with success probabilities at least \(p\), applying the exponential moment at \(-1\) bounds the probability of fewer than \(pm/2\) successes by \(\exp(-(1/2-e^{-1})pm)\).
Use a sufficiently fine fixed net in the input sphere and extend on the norm event.

Now let \(\|u\|^2+\|v\|^2=1\) in two copies of \(\mathbb R^D\).
On \(G\) the vector \(W I_D u+W^2 I_D v\) is
\[
          W_{G,D}(u+W_{D,D}v)+W_{G,G}W_{G,D}v+W_{G,H}W_{H,D}v .
\]
When \(\|v\|\) is below a sufficiently small fixed \(\theta>0\), the term \(W_{G,D}u\) dominates the contribution from \(W^2\) on the stated tests.
Otherwise expose all but \(W_{G,H}\) and its reflection, without conditioning on the norm event.
On \(\|W_{H,D}v\|\ge c_0\theta\), use the translated bound on independent rows with \(a\ge c_0\theta/\sqrt n\).
The preceding count gives a fixed positive lower norm except with exponentially small probability.
A fixed sufficiently fine net of the portion \(\|v\|\ge\theta\) suffices on the norm event, since the full map has norm at most \(K+K^2\).
All estimates then hold for complex inputs by separating real and imaginary parts.
The rows outside \(D\) thus control the last two inputs of (4), and subtracting their contributions controls the first.
The estimates for a fixed \(D\) cost \(\exp(-c_2 n+C_2 |D|)\) in addition to the norm test.
Choose \(\delta\) so small that the union over at most \(\sum_{j\le\delta n}\binom nj\) sets still costs \(e^{-c n}\).

<a id="rank"></a>
### Varying just the target entries

Return to \(D=UF\).
With failure \(e^{-c n\log n}\) every permitted \(J\) contains a set \(Q\) of \(b\) sites with \(D_Q\) invertible and \(\|D_Q^{-1}\|\le C_b n^{2b}\).
Indeed for fixed \(F\) the rows outside \(P\) are independent, and each lies in any fixed proper complex subspace with probability at most \((2n+1)^{-2}\), by testing a nonzero annihilating functional on one contributing complex entry.
For a failure take at most \(b-1\) rows spanning the failed set, condition on them and use this bound on all the other rows in that set.
There are at most \(2^n n^{O_b(1)}\) choices including \(F\).
The inverse bound follows from bounded entries and the determinant lower bound \((2a_n/\sqrt n)^b\) for a nonzero minor, since all its entries are Gaussian integer multiples of \(2a_n/\sqrt n\).

Condition on the permitted data with these two tests passed and fix one assignment.
Choose \(Q\) as above, and expose also the rest of \(V\) except \(z=V_{\mathcal I,Q}\) and its reflection.
For algebraic counting treat \(z,\bar z\) as independent complex variables, so the hidden block in the reverse orientation is \(\bar z^{\mathsf T}\).
At actual realizations the real and imaginary integer coordinates of \(z/a_n\) are independent uniform on \([-n,n]\).

Suppose there are at least \(\eta n\) failing centers for some common equations.
Choose a subset \(I\) of \(\lfloor\tau n\rfloor\) such centers, with fixed \(0<\tau<\eta\) so small that
\[
        D_* = I\cup\bigcup_{i\in I}\operatorname{supp}d_i\cup J\cup P
                    \quad\text{has size at most }\delta n .
\]
By transposing (4) on \(D_*\), there is a matrix \(M\) of bounded norm from \(\mathbb C^I\) to \(\mathbb C^n\) satisfying
\[
    M|_{D_*}=I_{I\to D_*},\qquad (WM)|_{D_*}=(W^2M)|_{D_*}=0 .
\]
Here restriction selects rows and \(I_{I\to D_*}\) is extension by zero.
Indeed the transpose is surjective with bounded right inverse since (4) is real.
In particular \(M\) vanishes outside \(\mathcal I\).

For arbitrary \(|I|\)-by-\(b\) matrix \(Y\), vary only \(z\), with \(\bar z\) fixed, by
\[
                        \delta z=M|_{\mathcal I}\,Y D_Q^{-1} .
\]
Then \(R\) changes by \(MY\).
The indicated rows of \(S_t,T_t\) on \(D_*\) do not change, and the rows of \(R\) there change only on \(I\), by \(Y\).
Thus for every \(i\in I\) the only change in the first two column-drive expressions \(\pi_i Z_t\beta\) and \(u Z_t\beta\) is in the row functional \(-R_i\) in (2), since the leaf sets are disjoint from the centers.
For the other orientation, the only dependence of \(\alpha Z_t\) on \(V\) is through \(F^{\mathsf T}V\) and \(F^{\mathsf T}W_t V\).
Indeed left multiplication by \(A\) reads rows \(0,3,4\) of the triangular inverse, and every path reaching \(V\) from those rows has preceding factor \(I\) or \(W_t\).
Neither displayed matrix changes since \(F^{\mathsf T}M=F^{\mathsf T}W_tM=0\).
This also fixes \(\alpha Z_t v\).
All four expressions are affine in the hidden variables because no path uses \(V\) twice.

<a id="count"></a>
### The grid count with unbounded coefficients

Write \(r=143+s_0+m_0\).
At each failed center \(i\), let \(B_i\) consist of all scalar rows of (1) other than the target entry, together with the common rows and the coordinate deletions, padded to \(r\) rows.
Failure of the cost bound implies
\[
                   \|R_i-\lambda_i B_i\|\le n^{-2b-10}                \tag{5}
\]
for some row \(\lambda_i\) of length \(r\).
Indeed the distance to the row span is the norm of the restriction of \(R_i\) to \(\ker B_i\), and a larger norm would give a solution by scaling.
The \(\lambda_i\) and the common rows need no norm bounds.
Choosing \(Y_i=\lambda_i B_i-R_i\) in the variation above gives exact relations after the change, keeping the chosen common rows and all the multipliers fixed.
This algebraic variation is used only for counting and need not be Hermitian.
In the complexification of the integer coordinates, namely \((z+\bar z)/(2a_n),(z-\bar z)/(2\mathrm i a_n)\), the change is at most \(C_b n^{-8}\) in each coordinate by the bound on \(D_Q^{-1}\) and \(\|Y\|_{\rm HS}\le\sqrt n\, n^{-2b-10}\).

Fix \(I\) and the deletion sets.
Put \(N=2|\mathcal I|b\).
In the complexified coordinates use the \(|I|b\) entries of \(R|_I\) as affine coordinates along the variation and complete them by coordinates on a complementary space.
This is possible since the variation changes \(R|_I\) by the identity.
All other rows of (1) are independent of these coordinates.
Solving \(R_i=\lambda_i B_i\) therefore gives a polynomial parametrization of degree at most two with
\[
                 N'=N-(b-r)|I|+s_0 b
\]
complex variables, counting the common rows only once.

For each integer grid point \(a\) admitting (5) on \(I\), take one adjusted point as above and use the polynomial
\[
                  p_a(x)=\prod_{j=1}^N
                    \prod_{l\in[-n,n]\cap\mathbb Z,\ l\ne a_j}(x_j-l).
\]
At the adjusted point for \(a\) its value is nonzero.
At this same point the absolute ratio of any other such polynomial to \(p_a\) is at most \((2C_b n^{-8})^h\), where \(h\) is Hamming distance, by canceling common factors in each coordinate.
Summing these ratios is bounded by \((1+4C_b n^{-7})^N-1=o(1)\).
Strict diagonal dominance gives linear independence after the parametrization.
The number of such grid points is therefore at most
\[
             \binom{4nN+N'}{N'}\le(C_b' n)^{N'},
\]
by counting monomials, since \(N'\) is comparable to \(N\).
Divide by \((2n+1)^N\).
As \(b-r\ge1\), this costs at most \(e^{-c' n\log n}\).
The choices of \(I\) and deletions cost \(e^{O_b(n)}\).
The union over families, \(F,J\) and the initial tests proves the [prescribed assignment assertion](#menus).
In fact one can include \(\lfloor\exp(c' n\log n/2)\rfloor\) assignments per family by decreasing \(c'\) to absorb the choices of \(I\) and deletions first.

<a id="ordered"></a>
## Ordered changes on the event

Fix a pool exponent \(0<\xi<1\) and use [the ordered grid theorem](Yin_C_F0497_v1.md#statement) on the conditional product from [the value class](#returns), with exponent \(20b+5\), any specified scores and any fixed number of parts.
Each packet length is fixed before \(n\).
Use a support bound \(k\) covering changes of the entire group, include the zero assignment and take \(\eta<1/100\) in the menu assertion.
Intersect the event with the menu assertion before applying the grid theorem.
Indeed its unconditional failure is exponentially small, so by Markov's inequality its conditional failure is below \(n^{-20b-2}\) on exposures of probability tending to one.
At each member choose any common equations by a rule on the unordered configuration.
Give a center a positive label if its two site prescriptions are available for those equations with the stated cost after every permitted deletion, before imposing the two vanishing conditions.
There are fewer than \(\eta n\) negative centers at each retained member, by the zero assignment with deletions allowed to vary by center.
Require this label to agree throughout each grid.
On the conditional product all but \(o(n)\) centers have between \((\log n)/10\) and \(2\log n\) marks outside a failure of probability smaller than any fixed inverse power, by binomial tails and independence of the rows.
For instance the probability per row of falling outside the bounds is at most \(n^{-c}\) for some \(c>0\), and one can sum over sets of \(\lceil n/\sqrt{\log n}\rceil\) exceptional rows.
Thus on a conditional mass at least \(n^{-20b}/2\) there are ordered alternatives on a positive fraction of the centers using one pool of size at most \(n^\xi\), all with positive label.
Every distinct comparison in these grids fails (1) by (3), including changes of bounded support with no score or dimension loss.
In particular no member of a prescribed family can select a nonempty failed comparison on \(\eta n\) centers on the good event of the menu estimate.
Choosing one such comparison per positive center with a complete group is possible after observing the array.
All possible genuine supports and signs of size at most \(k\) cost \(\exp(O_k(n\log n))\) assignments, of the same logarithmic order as the lower bound above.
The comparison to \(n^{-20b}\) concerns the mass needed after the primary choices.
It gives no nonsummability assertion for the original arrays.

<a id="singular"></a>
## The six channels in a singular realization

The triangular inverse above occurs without adding unused equations to a [bordered system](Yin_C_F0621_v1.md#border).
Let \(\Omega\) be independent with strict upper entries \(\mathrm i g/\sqrt n\) for independent real standard Gaussians \(g\), Hermitian reflection and zero diagonal.
This additional letter satisfies (L-off) by Gaussian integrability.
Put \(\Phi=W+U+V\) and use the following denominator and numerator, with the six coordinates of the triangular block still numbered \(0,\ldots,5\).
\[
 Q=L^*\oplus\begin{pmatrix}1&\Phi\\0&\Omega\end{pmatrix},\qquad
 M_z=\begin{pmatrix}
 W-z&(1+U)e_0^{\mathsf T}&V&1\\
 e_5(1+V)&L^*&0&0\\
 0&0&1&\Phi\\
 1&0&0&\Omega
 \end{pmatrix}.
\]
The row and column outside \(Q\) specify the actual Moore–Penrose realization.
The free denominator is injective by triangularity and the absence of an atom at zero in the semicircle law.
At each odd size \(\Omega\) has almost surely a one-dimensional kernel spanned by a vector \(k\) with all coordinates nonzero.
Indeed every principal minor deleting one site is nonzero almost surely, since the determinant polynomial is nonzero on a direct sum of invertible two-site alternating blocks.
The odd alternating matrix is singular, and a zero coordinate of a kernel vector would contradict the corresponding principal minor.
Consequently
\[
             \ker Q=\mathbb C(0,-\Phi k,k),\qquad
             \ker Q^*=\mathbb C(0,0,k).
\]
Changing a nonempty star of \(W\) at \(i\) changes the first kernel since the leaf part of the change in \(\Phi k\) is \(d k_i\).
Each of the \(W,U,V\) coefficients of \(Q\) sends the kernel vector at site \(i\) to \(k_i\) in the penultimate coordinate, and the \(\Omega\) coefficient sends it to \(k_i\) in the last coordinate.
Thus the [site condition (38)](Yin_C_F0649_v1.md#stable) fails for every mark.

To check the numerator, let \(M_{\rm d}\) be its drift with the level retained.
It sends \((x,r,y,t)\) to \((-zx+r_0+t,e_5x+r,y,x)\), so is invertible.
After multiplication on the left by \(M_{\rm d}^{-1}\), the four noise matrices act by
\[
\begin{aligned}
 N_W(x,r,y,t)&=(0,-A^{\mathsf T}r,t,x+r_1),\\
 N_U(x,r,y,t)&=(0,-B^{\mathsf T}r,t,r_0),\\
 N_V(x,r,y,t)&=(0,-C^{\mathsf T}r+e_5x,t,y),\\
 N_\Omega(x,r,y,t)&=(t,-e_5t,0,zt).
\end{aligned}
\]
For \(z\ne0\) every invariant subspace with some \(t\ne0\) contains \((1,-e_5,0,z)\).
Applying \(N_U\) and then taking the difference of the \(N_V\) and \(N_U\) images of this vector gives the \(y\) axis and the \(e_5\) axis.
Applying \(N_W\) to \(e_5\) gives \(-e_4\), and its image on the original vector then supplies the \(t\) axis after subtracting known components.
This recovers the \(x\) axis too.
Successive applications of \(N_W,N_V,N_U,N_W\) starting at \(e_4\) now give all remaining axes modulo those already recovered.
If instead every vector of an invariant subspace has \(t=0\), the last coordinate of each of the first three images gives \(x+r_1=r_0=y=0\).
Applying \(r_0=0\) to the \(N_W\) image forces \(r_1=0\) and hence \(x=0\).
Applying \(r_1=0\) to the \(N_U\) image, then \(r_2=0\) to the \(N_V\) image and \(r_3=r_4=0\) to the \(N_W\) image gives \(r=0\).
There is no nonzero proper invariant subspace.
Since the normalized drift is identity, the coefficient span strictly expands every nonzero proper subspace.
The trace of \(N_\Omega\) is \(z\), ruling out equivalence to a constant tuple since drift normalization turns two-sided equivalence into similarity.
The [signed separation bound](Yin_C_F0647_v1.md#statement) for this strict numerator holds since both \(U,V\) have vanishing off-diagonal pseudovariances.

At odd sizes take a common transverse rank-one border for all the finitely many configurations and a level off their finite spectra.
In the first \(Q^*\) group of the bordered system take arbitrary forcing supported in the first six channels and zero forcing elsewhere.
Projection of the first equation onto \(\ker Q\) kills the forcing and \(Q^*\).
It forces the border term to vanish by transversality.
Thus the first six coordinates of the solution in that group are obtained by applying \(L^{-1}\) to the forcing, because \(Q^*\) is block diagonal with first block \(L\).
This remains true in the [square projection equations](Yin_C_F0624_v1.md#pencil) at common dimension labels, since the added system solved before the bordered equations has zero right side.
The \(W\) coefficient on these six channels is \(-A\) and has no off-block entries connecting them to other channels.
Consequently restricting both channel indices in each of the four response matrices to these positions gives exactly the matrices in (1).
The polynomial prescription bound is for these restrictions only.
For comparing the square systems one may include the three dimensions as labels in the ordered grid, since their number of possible values is \(O(n^3)\).

<a id="limit"></a>
## The scope of the obstruction

In the six-channel block alone all normalized noise generators at the identity substitution are strictly lower triangular and products of length six vanish.
Its [stable ideal](Yin_C_F0643_v1.md#actions) is zero.
In the larger system the [lift from the nonconstant numerator](Yin_C_F0626_v1.md#algebra) has zero output in the first \(Q^*\) group.
Indeed the inclusion \(\iota\) there has zero first block, which the triangular normalized algebra preserves.
Thus the nonzero target in (1) is outside the required prescription in both interpretations.
The example excludes an argument using only polynomially accurate prescriptions on small menus and bounded rank of the inverse changes, even for one-sided vanishing and even when the small menus permit both orientations together.
It gives no failure for a target from the [selected ideal](Yin_C_F0647_v1.md#support).
To bypass [matching at the initial member](Yin_C_F0636_v1.md#cancellation) by direct vanishing, one still needs to use such target structure or a restriction on the event beyond its inverse polynomial mass.
In particular the example does not produce a large [relative polynomial derivative](Yin_C_F0648_v1.md#polynomials) of the kind required in [the common determinant comparison](Yin_C_F0650_v1.md#arrays).

## Current assessment

[Selected decision](#decision-menus-reviewed)

## Assessment history

### Decision menus-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:13 |
| status | open |
| reason | A quadratic invariant obstructs every return comparison at the selected target, even though prescribed changes before exposing a rectangle admit the two vanishing conditions. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A prescribed target](#statement) | Difference between tests for prescribed changes and simultaneous tests on all alternatives selected from a rare event. |
| argument | [The six-channel inverse](#argument) | Whole proof including the embedding and the restriction on the target. |
| support | [The event](#returns) | Probability and the forced response at both members. |
| support | [Prescribed changes](#menus) | Quantifiers and independence of the families before exposing the indicated rectangle. |
| support | [Small subsets](#frame) | Uniform lower bound on three consecutive powers. |
| support | [Variation](#rank) | Simultaneous freedom of the target entries. |
| support | [Grid count](#count) | Cost and probability without bounds on common equations. |
| support | [Ordered changes](#ordered) | Positive labels, pool and admissible choices. |
| support | [Singular system](#singular) | Embedding and checks of its hypotheses. |
| support | [Limitations](#limit) | The target lies outside the nonconstant prescription. |
| dependency | [two vanishing responses at a changed star](Yin_C_F0624_v1.md#derivative) | Site and leaf conditions at a pair of members. |
| support | [singular evaluations in Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation from singular rational evaluations. |
| support | [counting obstruction](Yin_C_F0630_v1.md#obstruction) | Earlier obstruction for an abstract test of a pair. |
| dependency | [the ordered grid theorem](Yin_C_F0497_v1.md#statement) | Alternative members of a conditional product on a common pool. |
| support | [nonconstant targets](Yin_C_F0647_v1.md#prescription) | Scope of the needed primary choices. |
| dependency | [eligible differences](Yin_C_F0441_v1.md#statement) | Primary marks and signed differences. |
| dependency | [the derivative test](Yin_C_F0624_v1.md#paired) | Two orientations of the derivative test. |
| dependency | [grouping of primary axes](Yin_C_F0624_v1.md#selection) | Survival of the relation after changes of axes. |
| support | [the average test](Yin_C_F0630_v1.md#exchange) | Distinguishing average and uniform failures at the members. |
| dependency | [bordered system](Yin_C_F0621_v1.md#border) | The three groups and transversality for the embedding. |
| dependency | [site condition (38)](Yin_C_F0649_v1.md#stable) | Local kernel restrictions in the moving example. |
| dependency | [signed separation bound](Yin_C_F0647_v1.md#statement) | Phase test for the nonconstant numerator. |
| dependency | [square projection equations](Yin_C_F0624_v1.md#pencil) | Agreement on the indicated input columns and labels. |
| dependency | [stable ideal](Yin_C_F0643_v1.md#actions) | Stable power of the noise ideal in the triangular block. |
| dependency | [lift from the nonconstant numerator](Yin_C_F0626_v1.md#algebra) | Location of the nonconstant input lift. |
| support | [selected ideal](Yin_C_F0647_v1.md#support) | Subspace on which the earlier prescription is required. |
| support | [matching at the initial member](Yin_C_F0636_v1.md#cancellation) | Use of the two unwanted responses in matching. |
| support | [relative polynomial derivative](Yin_C_F0648_v1.md#polynomials) | Scope of the polynomial derivative. |
| support | [the common determinant comparison](Yin_C_F0650_v1.md#arrays) | Role of the initial inverse derivative in the common comparison. |

### Decision menus-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:22 |
| status | proved |
| reason | The independent review verifies the invariant, the probability estimate with the prescribed information and the six-channel restriction inside a singular system. The target lies outside the nonconstant prescription. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A prescribed target](#statement) | Difference between tests for prescribed changes and simultaneous tests on all alternatives selected from a rare event. |
| argument | [The six-channel inverse](#argument) | Whole proof including the embedding and the restriction on the target. |
| support | [The event](#returns) | Probability and the forced response at both members. |
| support | [Prescribed changes](#menus) | Quantifiers and independence of the families before exposing the indicated rectangle. |
| support | [Small subsets](#frame) | Uniform lower bound on three consecutive powers. |
| support | [Variation](#rank) | Simultaneous freedom of the target entries. |
| support | [Grid count](#count) | Cost and probability without bounds on common equations. |
| support | [Ordered changes](#ordered) | Positive labels, pool and admissible choices. |
| support | [Singular system](#singular) | Embedding and checks of its hypotheses. |
| support | [Limitations](#limit) | The target lies outside the nonconstant prescription. |
| dependency | [two vanishing responses at a changed star](Yin_C_F0624_v1.md#derivative) | Site and leaf conditions at a pair of members. |
| support | [singular evaluations in Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation from singular rational evaluations. |
| support | [counting obstruction](Yin_C_F0630_v1.md#obstruction) | Earlier obstruction for an abstract test of a pair. |
| dependency | [the ordered grid theorem](Yin_C_F0497_v1.md#statement) | Alternative members of a conditional product on a common pool. |
| support | [nonconstant targets](Yin_C_F0647_v1.md#prescription) | Scope of the needed primary choices. |
| dependency | [eligible differences](Yin_C_F0441_v1.md#statement) | Primary marks and signed differences. |
| dependency | [the derivative test](Yin_C_F0624_v1.md#paired) | Two orientations of the derivative test. |
| dependency | [grouping of primary axes](Yin_C_F0624_v1.md#selection) | Survival of the relation after changes of axes. |
| support | [the average test](Yin_C_F0630_v1.md#exchange) | Distinguishing average and uniform failures at the members. |
| dependency | [bordered system](Yin_C_F0621_v1.md#border) | The three groups and transversality for the embedding. |
| dependency | [site condition (38)](Yin_C_F0649_v1.md#stable) | Local kernel restrictions in the moving example. |
| dependency | [signed separation bound](Yin_C_F0647_v1.md#statement) | Phase test for the nonconstant numerator. |
| dependency | [square projection equations](Yin_C_F0624_v1.md#pencil) | Agreement on the indicated input columns and labels. |
| dependency | [stable ideal](Yin_C_F0643_v1.md#actions) | Stable power of the noise ideal in the triangular block. |
| dependency | [lift from the nonconstant numerator](Yin_C_F0626_v1.md#algebra) | Location of the nonconstant input lift. |
| support | [selected ideal](Yin_C_F0647_v1.md#support) | Subspace on which the earlier prescription is required. |
| support | [matching at the initial member](Yin_C_F0636_v1.md#cancellation) | Use of the two unwanted responses in matching. |
| support | [relative polynomial derivative](Yin_C_F0648_v1.md#polynomials) | Scope of the polynomial derivative. |
| support | [the common determinant comparison](Yin_C_F0650_v1.md#arrays) | Role of the initial inverse derivative in the common comparison. |
| review | [Independent review](../audits/reviews/Yin_R_F0666_v1.md#finding) | Independent review of the quadratic obstruction to vanishing on adaptively chosen alternatives. |
