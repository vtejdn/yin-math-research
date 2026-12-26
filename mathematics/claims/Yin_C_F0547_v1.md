---
author: Yin
---

# Joint observations of scalar solutions with two different frozen matrices

<a id="statement"></a>
## A relative test for two systems with the same noise

Let \(X\) be the zero-diagonal part of one [Hermitian triangular array](../tasks/Yin_T_F0013_v2.md#input-model) with independent centered strict upper entries of second moment \(1/n\) in normalized units and (L-off).
The real and imaginary parts need not be independent.
Fix \(A<\infty\), positive integers \(h,D\) and \(0<\eta<1\).
There is a \(\delta>0\) depending only on these parameters such that for every fixed \(K\ge1\) the following holds with constants \(c,\gamma>0\).

Allow a list of at most \(\exp(An)\) choices of \(Q\subseteq[n]\) with \(|Q|\le\delta n\), specified independently of \(X\).
On each choice give two complex matrices \(C_1,C_2\) of order \(n\), of norm at most \(K\), and a subspace \(\mathcal S\subset\mathbb C^n\) of dimension at most \(\delta n\).
These three objects can use independent auxiliary data and all entries meeting \(Q\).
The list and all the auxiliary data are jointly independent of \(X\).
One may discard any entry of the list by a test using only its allowed data.

Except with probability at most \(e^{-\gamma n}\) for all sufficiently large \(n\), the conclusions below hold simultaneously for every list entry and every two matrices \(F,G\) of height \(n\) and total width at most \(h\) satisfying
\[
             \operatorname{ran}((X+C_1)F)\subseteq\mathcal S,\qquad
             \operatorname{ran}((X+C_2)G)\subseteq\mathcal S .           \tag{1}
\]
There is one \(E\supseteq Q\) with \(|E|\le\eta n\) such that, writing \(U=[F,G]\) and indexing rows by subscripts, we have both of the following.

1. For every homogeneous complex polynomial \(f\) of degree from one through \(D\) in the row variables,
\[
   \#\left\{i\notin E: |f(U_i)|
       < c n^{-\deg(f)/2}\max_{\|v\|\le1}|f(v^{\mathsf T}U_{E^c})|
                                                  \right\}<\eta n .    \tag{2}
\]
   In particular the assertion imposes no condition for an identically vanishing restriction.
2. With decreasing singular values padded by zeros put
   \(s=s_{\lfloor\eta n\rfloor+1}^\downarrow(C_2-C_1)\).
   For every pair of coefficient columns \(a,b\),
\[
        s\big(\|F_{E^c}a\|+\|G_{E^c}b\|\big)
                              \le c^{-1}\|F_{E^c}a+G_{E^c}b\|.         \tag{3}
\]

The constants do not involve the angle between the two solution spaces.
In particular the test is at the scale of a polynomial on their joint rows even if the two systems almost coincide.
The same result holds in almost-sure area on a bounded patch for measurable data with the stated bounds for each fixed point and sheet, allowing exceptional areas tending to zero.
Here the arrays may be coupled arbitrarily across sizes.
This is a test for the [planar almost-sure question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg), in particular when a scalar Schur system and its transposed equation can use the same noise.
No independence of \(F,G\) from \(X\) is required.

<a id="wedge"></a>
## Consequence for proportionality on individual sites

Take \(h\ge4,D\ge2\) here and suppose \(F,G\) each have width two and
\[
       |F_{i1}G_{i2}-F_{i2}G_{i1}|\le\epsilon
\]
on at least \(2\eta n\) sites, where \(\epsilon\ge0\).
If \(F_{E^c}\) has minimum stretch \(\lambda>0\), there is a scalar \(z\) with
\[
           \|G_{E^c}-zF_{E^c}\|\le C n\epsilon/\lambda .               \tag{4}
\]
If also \(G_{E^c}\) has minimum stretch \(\mu>0\), then
\[
                        s\le C n\epsilon/(\lambda\mu).                 \tag{5}
\]
The constants here and below can depend on the fixed parameters and \(K\).

Indeed (2) bounds the maximum of the quadratic on unit combinations by \(n\epsilon/c\).
For \(u\) of norm at most one with \(u^{\mathsf T}F_{E^c}=0\), polarize against two vectors of norm at most \(1/\lambda\) sent to the two coordinate rows.
This gives \(\|u^{\mathsf T}G_{E^c}\|\le Cn\epsilon/\lambda\).
Write \(G_{E^c}=F_{E^c}H+R\) by orthogonal projection, so \(\|R\|\) satisfies this bound.
To control the first term change both column pairs by the same unitary so \(F_{E^c}\) has orthogonal columns of lengths \(a_1\ge a_2=\lambda\).
The quadratic changes only by a unit factor.
On the span of the two conjugated unit columns the \(R\) term vanishes.
The quadratic in the unit coordinates \(u_1,u_2\) is
\[
       a_1^2 H_{12}u_1^2+
       a_1a_2(H_{22}-H_{11})u_1u_2-a_2^2 H_{21}u_2^2
\]
in the changed basis.
Each coefficient is at most \(C n\epsilon\) in modulus.
Taking \(z=H_{11}\) bounds both rows of \(\operatorname{diag}(a_1,a_2)(H-zI)\) as needed.
This proves (4), and (3) on the coefficient pair \((-z b,b)\) for any unit \(b\) proves (5).

<a id="argument"></a>
## Two probability estimates with frozen data

We detail the two uniform tests used in the proof.
All set counts and auxiliary projections below fit fixed exponential list sizes.
At each use one may condition on the independent data and on the entries meeting a prescribed set before testing fresh rows.
Conditional probability bounds are used for each fixed choice and then summed.
Common estimates on the whole array are imposed only once, without conditioning on their success.

For every fixed small \(\tau>0\), outside exponentially small probability,
\[
     \|(Xv)_{J^c}\|\le C_\tau\|v\|
                \quad\text{for some }|J|\le\tau n
                \quad\text{for every }v .                              \tag{6}
\]
This is the [uniform leakage estimate](Yin_C_F0399_v1.md#proof) with the exceptional set allowed to depend on \(v\).
Also for every fixed \(\tau>0\) there are fewer than \(\tau n\) singular values of \(X\) above three except with exponentially small probability.
Indeed the expected fraction tends to zero by the [weak singular law](Yin_C_F0397_v1.md#weak) and bounded convergence.
Exposing one strict upper row at a time gives independent groups, each affecting the count by at most two by rank comparison.
The bounded differences estimate gives the assertion.

**First test.**
Fix \(0<\xi<1\), \(L<\infty\) and a list exponent \(B_0<\infty\).
For each list entry let \(I\) be specified before seeing the array, and let \(H,\mathcal W,D_0\) be specified by the entries meeting \(I\) and independent data.
Assume \(\|H\|\le K\) and allow an arbitrary output matrix \(D_0\) with \(n\) columns.
Here \(\mathcal W\subset\mathbb C^n\) is a subspace.
With exponentially small failure, simultaneously on at most \(e^{B_0 n}\) such entries, whenever
\[
     (X+H)z\in\mathcal W,\qquad
       \|z_{I^c}\|=1,\quad \max_{i\notin I}|z_i|\le L/\sqrt n ,
\]
we have for \(l=\lceil |I|+\dim\mathcal W+\xi n\rceil\)
\[
                     \|D_0 z\|\ge c_0\,s_l^\downarrow(D_0),            \tag{7}
\]
where \(c_0>0\) is independent of \(D_0\).
There is no bound on \(z_I\).

Here are the changes to the [frozen subspace estimate](Yin_C_F0409_v1.md#test).
If \(l>n\) there is nothing to prove.
Let \(V\) be the orthogonal complement of the first \(l\) right singular vectors of \(D_0\).
For positive \(s_l^\downarrow\), violation would put \(z\) within \(c_0\) of \(V\).
Choose a cross set \(J\subset I^c\) with \(|J|\le2s_0 n\) and mass \(\|z_J\|^2\) between \(s_0/2\) and \(2s_0\) by independent sampling at a small fixed fraction \(s_0\), using the cap.
For fixed sets and old data on \(J^c\), on rows \(H_0=(I\cup J)^c\) project off
\[
      (X+H)_{H_0,J^c}\pi_{J^c}V,\qquad
                      \pi_{H_0}\mathcal W
\]
and the restrictions of the high left singular directions above three of \(X_{J^c,J^c}\).
Here \(\pi\) in a row restriction denotes the coordinate restriction.
Allow also deletion of up to \(3\tau n\) rows.
The common high count bounds the lost high dimension by \(\tau n\).
For sufficiently small \(\tau,s_0\) the projection rank is at least \(\xi n/2\) and the projected old operator norm at most \(3+K\).
The old term has projected norm at most \((3+K)c_0\).

Approximate \(z_J\) on a net of mesh \(d s_0\) inside its cap and mass tests.
By (6) and the norm bound on \(H\) the additional error off the corresponding deleted rows is at most \((C_\tau+K)d s_0\).
The [independent row comparison](Yin_C_F0409_v1.md#comparison) on each net center applies without changing the noise, since only \(X_{H_0,J}z_J\) is fresh.
The projected Gaussian with the same real covariances in the \(\sqrt n\) scaling has covariance norm \(O(s_0)\) and trace at least \(c\xi n s_0\).
The fixed translation from \(H_{H_0,J}\) applied to the center is allowed.
Indeed in a Gaussian eigenbasis the expectation of the negative exponential of the squared norm can only decrease on adding a translation, by completing squares in each real variable.
Thus for any fixed desired exponential rate there is a sufficiently small fixed multiple of \(\sqrt{n s_0}\) as a lower distance with that failure rate.
The row approximation error is below an arbitrarily small fixed multiple of this scale after deleting the failed rows, with any fixed exponential rate by (L-off) and the independent-row binomial bound in the comparison.
Choose the rate first to pay for the list and all set choices, take \(d\) fixed small, then \(s_0\) small so the net cost \((C/(d s_0))^{4s_0 n}\) fits and the mesh error is sufficiently small, and finally \(c_0\) small.
This proves (7).

<a id="exterior"></a>
## Large entries and the joint cap

**Second test.**
Fix \(0<\theta<1\) and a list exponent \(B_0\).
On \(Q\subseteq A_0\), \(|A_0|\le n/20\), allow an output space \(\mathcal V\subset\mathbb C^{A_0^c}\) given by entries meeting \(Q\) and independent data, with \(|A_0|+\dim\mathcal V\le n/10\).
Uniformly over at most \(e^{B_0 n}\) such choices, except with exponentially small probability, every vector \(v\) on \(A_0\setminus Q\) satisfies
\[
        \operatorname{dist}(X_{A_0^c,A_0\setminus Q}v,\mathcal V)
                             \ge c_1\sqrt n\,r_{\lfloor\theta n\rfloor}(v),
                                                                         \tag{8}
\]
where \(r_l\) is the \(l\)-th largest coordinate modulus with zero padding.
All sets in this test are prescribed before the fresh rectangle is exposed, with enumeration over all choices allowed in the list count.

For clarity fix an entry and condition on the data defining the test.
In dealing with (8) normalize the indicated order statistic to one.
The [row concentration bound (6)](Yin_C_F0398_v1.md#proof) gives arbitrarily small probability of a sufficiently small fixed disk on all but \(o(n)\) rows for every such input and every translation, uniformly.
Here the rectangle uses disjoint unordered entries on distinct rows and the exceptional positions in a good row are \(o(n)\).
If the distance is smaller than \(c_1\sqrt n\), some \(\lfloor n/2\rfloor\) good rows have residual modulus below \(3c_1\), for large \(n\).
Enumerate these rows.
Approximate the input and translation coefficients by countable dense choices, keeping the statistic at least \(1/2\) and both real components of each residual below \(4c_1\) in absolute value.
Use the [copied-row count](Yin_C_F0419_v1.md#direction), with \(L_0\) fresh copies and \(c_1\) chosen so each test at a fixed parameter has probability at most \(1/(4L_0)\).
On selecting a first witness, with conditional probability at least \(1/2\) the copies have at most \(\lfloor n/2\rfloor\) further successes.
Permuting versions independently in the chosen rows costs at most
\((2/(L_0+1))^{\lfloor n/2\rfloor}\) for each pattern.
The [hyperplane bound](Yin_C_F0401_v1.md#linear) uses real dimension at most \(n/5\) for the inputs and translations together, so at most
\(\sum_{j\le n/5}\binom{4(L_0+1)n}{j}\) patterns suffice.
Since \(1/5<1/2\), choosing \(L_0\) sufficiently large pays for all lists and subsets with exponential room.
This proves (8).

Choose \(0<\theta<\eta/(10^5(h+1)^2)\), \(0<\delta<\theta/10\), and set \(m=\lfloor\theta n\rfloor\).
Use (6) at tolerance \(\theta\), (7) with \(\xi=\theta\), and (8) with this \(\theta\).
Use all needed constant list exponents, allowing the original list and enumeration of up to ten further sets at each application, as well as finitely many choices of tests.
Put
\[
     D_0'=C_2-C_1,\qquad
     k=\lceil 20(h+1)\theta n\rceil,\qquad
     \sigma=s_{k+1}^\downarrow(D_0'),\qquad D_0'=D_{\rm hi}+D_{\rm lo},
\]
using the top \(k\) singular summands in the high part, with measurable ties.
In particular \(\|D_{\rm lo}\|=\sigma\).
All constants may now depend on \(\theta\).

Take any solutions \(f_1,f_2\) to their respective equations in (1), put \(w=f_1+f_2\) and take any
\[
              E\supseteq Q,\qquad |E|\le (h+2)\theta n.
\]
Write \(M_w=\|w_{E^c}\|\).
We claim the uniform bound
\[
                  r_m(w_{E\setminus Q})\le C M_w/\sqrt n .              \tag{9}
\]
Large or almost canceling solution columns are allowed.

Let \(J\) consist of \(m\) largest coordinates of \(f_2\) outside \(E\) and let \(I=E\cup J\).
First \(f_2\) has
\[
                  \max_{i\notin I}|(f_2)_i|
                                   \le C\|(f_2)_{I^c}\|/\sqrt n .
\]
Indeed project the equation of \(f_2\) on \(I^c\) off the restrictions of
\(\mathcal S+X\mathbb C^Q+C_2\mathbb C^I\) and off at most \(\theta n\) further coordinates from (6) for the input restricted to \(I^c\).
Here and below \(\mathbb C^I\) denotes a coordinate space extended by zero.
On that projection the contribution of the rectangle on \(I\setminus Q\) has norm at most \((C_\theta+K)\|(f_2)_{I^c}\|\).
The space removed is given by the permitted data of (8) for each fixed choice of index sets, including the additional ones.
Apply (8), using the \(m\) sites in \(J\).

Next use the equation
\[
                          (X+C_1)w+D_0' f_2\in\mathcal S .             \tag{10}
\]
Let \(\mathcal V_1=\mathcal S+(X+C_1)\mathbb C^E+\mathbb C^{J_1}\) where \(|J_1|\le\theta n\) comes from (6) for \(w\) restricted to \(E^c\).
Then
\[
           \|\pi_{\mathcal V_1^\perp}D_0'f_2\|\le(C_\theta+K)M_w .
\]
For each prescribed \(E,J,J_1\) the matrix in this test is fixed by the data meeting \(I\).
Apply (7) with \(H=C_2,\ \mathcal W=\mathcal S,\ D_0=\pi_{\mathcal V_1^\perp}D_0'\), after normalizing \(f_2\) by its norm off \(I\) if nonzero.
The corresponding singular value is at least \(\sigma\), since the index plus the lost rank \(\dim\mathcal V_1\) is at most \(k+1\).
Thus
\[
                         \sigma\|(f_2)_{I^c}\|\le C M_w.               \tag{11}
\]
This holds trivially for zero norm as well.
Hence \(D_0'f_2\) has norm at most \(C M_w\) modulo
\(\operatorname{ran}D_{\rm hi}+D_0'\mathbb C^I\).
Crucially this last space needs no entries outside the data meeting \(Q\) for a prescribed \(I\).
The intermediate \(\mathcal V_1\) has disappeared.

Return to (10) on \(E^c\) and remove the restriction of
\[
       \mathcal S+X\mathbb C^Q+C_1\mathbb C^E+
              \mathbb C^{J_1}+\operatorname{ran}D_{\rm hi}+D_0'\mathbb C^I .
\]
The remaining rectangular output of \(X\) on \(w_{E\setminus Q}\) has norm at most \(C M_w\).
The dimension cost plus \(|E|\) is below \(n/10\) by our choices, as it was for the first use of (8).
That estimate proves (9).
This step does not use independence after revealing the columns meeting \(E\), only the initial independence off \(Q\) and simultaneous tests for all prescribed sets.

<a id="frame"></a>
## Normalizing the joint rows

We select one erasure for the entire matrix \(U\).
Start with \(Q\).
Whenever a further set of at most \(m\) rows lowers the rank on the complement, add one such set.
After at most \(h\) strict drops there is a set \(E_0\) for which no such rank drop remains possible.
If the resulting rank is zero, include this case as follows.
On \(E_0^c\) both matrices vanish, so (2) and (3) are immediate with \(E=E_0\).
Otherwise take a basis matrix \(Y\) of \(p>0\) columns from \(U\) for its restricted column span.
Choose \(m\) further rows to minimize \(\det(Y_{E^c}^*Y_{E^c})\), where \(E\) is their union with \(E_0\).
It is positive by construction.
Set \(Z=Y(Y_{E^c}^*Y_{E^c})^{-1/2}\).
Then
\[
              Z_{E^c}^*Z_{E^c}=I_p,\qquad
                      \max_{i\notin E}\|Z_i\|\le C/\sqrt n.             \tag{12}
\]
For the cap, we spell out the order statistic needed for rows of several columns.
Use (9) with \(m'=\lfloor \theta n/(2h)\rfloor\) in place of \(m\) on its left.
The proof is unchanged, using this smaller fraction in the last application of (8) and the original \(m\) for \(J\).
Each column of \(Z\) is a sum of the two kinds of solutions.
Among the \(m\) additional rows some \(l\) therefore has every coordinate bounded by \(C/\sqrt n\), by the union bound on the \(p\) exceptional sets.
Swapping \(l\) with any \(i\notin E\) gives
\[
            1\le\det(I-Z_i^* Z_i+Z_l^* Z_l)
                          \le\exp(\|Z_l\|^2-\|Z_i\|^2),
\]
which proves (12).

For every \(f_1=F a,f_2=G b\), the restriction of each to \(E^c\) now has the cap in (12) times its own norm on that set.
Use (7) in the proof of (11) directly with \(I=E\), without \(J\).
This gives
\[
         \sigma\|(G b)_{E^c}\|\le C\|(F a+G b)_{E^c}\|                  \tag{13}
\]
for all \(a,b\), since the test is simultaneous.
Here use (7) also at the fixed cap in (12), which depends only on the already chosen constants.
The same conclusion for \(F a\) follows by the triangle inequality and \(\sigma\le 2K\).
Since \(k<\eta n\) this proves (3).

For the observation test write \(Z=F A_1+G A_2\) with the actual coefficients of these columns.
On \(E^c\) we have \((G A_2)_{E^c}=Z_{E^c}H_2\) for some \(p\)-square matrix with \(\sigma\|H_2\|\le C\) by (12) and (13).
Set \(D_1=D_{\rm lo}/\sigma\) and \(H_1=\sigma H_2\) for \(\sigma>0\), using zeros for both if \(\sigma=0\).
Extend \(Z_{E^c}\) by zero as \(Z^0\).
By (10), column by column,
\[
      (X+C_1)Z^0+D_1 Z^0 H_1
             \quad\text{has columns in}\quad
      \mathcal S+(X+C_1)\mathbb C^E+D_0'\mathbb C^E+
                                             \operatorname{ran}D_{\rm hi}.        \tag{14}
\]
Indeed the term with \(D_{\rm lo}\) on \(E^c\) gives the displayed product and the other terms are absorbed using \(D_0'\mathbb C^E\) and the high range.
Both matrices in the added product are bounded in norm.
The potentially large change of basis is gone.

<a id="tube"></a>
## Polynomial observations at the scale of the joint columns

We use the [Gaussian tube estimate](Yin_C_F0539_v1.md#volume), including [real covariances of arbitrary rank](Yin_C_F0539_v1.md#gaussian).
Here the covariance needed on the fresh columns follows directly from (12) in scalar site dimension.
We give the conditioning and approximation details for the two different matrices.

Write \(z_i=\sqrt n Z_i\) off \(E\) and zero elsewhere.
We claim that for every polynomial \(P\) of the stated degrees homogeneous in \(p\) variables with Euclidean coefficient norm one, fewer than \(\eta n\) of the sites off \(E\) have \(|P(z_i)|<c_2\), for a sufficiently small fixed \(c_2>0\).
Suppose the contrary.
Fix a small fraction \(s_0>0\).
By independent sampling at that fraction there is a cross set \(J\subseteq E^c\) with \(|J|\le 2s_0 n\) and
\[
           (s_0/2)I_p\preceq
                     n^{-1}\sum_{l\in J}z_l^*z_l
                                      \preceq 2s_0 I_p .                \tag{15}
\]
Indeed the expected covariance is \(s_0 I_p\) with expected squared Hilbert–Schmidt deviation \(O(1/n)\) by the cap.
Take a set \(S\) of \(\lfloor\eta n/2\rfloor\) small sites outside \(E\cup J\).
For these prescribed sets freeze the old submatrix on \(J^c\).
The right side space in (14) on the rows outside \(E\cup J\) is now known, including the columns of \(X\) meeting \(E\).
The same is true of \(C_1,D_1\) themselves, since \(Q\subset E\).
No test determining \(E\), \(Z\), or the actual choices of the sets is used to condition the fresh entries.

Use (14) scaled by \(\sqrt n\).
The fresh output on these old rows is
\[
                           \sum_{l\in J}X_{il} z_l .                    \tag{16}
\]
For \(H_1\) take a fixed mesh of accuracy \(u>0\) in its bounded ball, changing the output in norm by \(O(u\sqrt n)\).
Approximate the cross rows \(z_l\) by a net center inside (15) and the cap of mesh \(u\sqrt n\) in the joint Hilbert–Schmidt norm.
Its size is at most \((C/u)^{2p|J|}\).
On \(S\) replace each \(z_i\) by a zero of a single nonzero polynomial from a fixed finite list, moving at most \(u\) per site.
Indeed use a sufficiently fine coefficient net on the unit sphere for each degree \(d'\).
For each center there is a unit direction on which its modulus is bounded below uniformly, by compactness.
Restrict to the line through \(z_i\) in this direction.
The leading coefficient has that lower bound and the constant coefficient can be made smaller than this bound times \(u^{d'}\), by the net accuracy, the cap and the choice of \(c_2\).
A root within \(u\) follows from the product of root moduli.
All these mesh sizes and constants are fixed before increasing \(n\).

The two changes of input on the old and cross sides cost together at most \(C' u\sqrt n\) outside at most \(2\theta n\) rows by (6) on each column, using tolerance \(\theta/h\), and the fixed bounds on the other operators.
In particular no unbounded entry of the columns on \(E\) is approximated.
Allow a further \(\theta n\) rows for Gaussian coupling errors and denote the retained subset of \((E\cup J)^c\) by \(H_0\).
The old affine image on these rows has as free variables the \(p\) components at each old site off \(E\) and the translation coefficients for the right side space of (14).
A constant term uses the cross center through \(C_1,D_1\) with the fixed mesh choice for \(H_1\).
There is one polynomial zero constraint on each of the disjoint blocks in \(S\), including those whose output rows were discarded.
Thus for \(N=p|H_0|\) the number \(s'\) of complex variables is at most
\[
                p(n-|J|-|E|)+p(\delta n+2|E|+k).
\]
Consequently \(N\ge pn/2\), \(s'=O(N)\) and \(s'-|S|\le N-\eta n/4\) for large \(n\) and small enough \(s_0\).
This uses the choice of \(\theta\) before \(K\) and the caps.

For each fixed cross center (16) has independent rows conditional on the old data, with complex covariance between \(s_0 I_p/2\) and \(2s_0 I_p\) in the equivalent column convention.
As in the [cross comparison for polynomial zeros](Yin_C_F0539_v1.md#cross), the cap, independence and (L-off) give couplings to independent Gaussians of the same real covariances with errors below \(u\) on each row outside the allowed further deletions.
The probability that more rows are required has any prescribed fixed exponential rate for sufficiently large \(n\), by uniform row comparison off \(o(n)\) rows and the binomial bound.
This assertion is for each fixed test before the union.
A witness would therefore give a Gaussian within \(C''u\sqrt n\) of the negative old affine image with those zero constraints for one of the enumerated deletions.
After division by \(\sqrt{s_0}\) the Gaussian tube estimate applies with fixed covariance bounds and fixed dimension deficit, at any desired exponential rate for a sufficiently small fixed relative radius.
Choose that rate to pay for the original list, the subset choices and an extra factor \(e^{2n}\), take \(u=c_3s_0\) with \(c_3>0\) small enough and then \(s_0\) sufficiently small that the cross net costs less than \(e^n\).
The remaining polynomial and matrix meshes have constant cardinality.
This proves the claim with exponentially small failure, using (6) as a common test and without any conditional assertion after selection of the witnesses.

Finally \(U_{E^c}=Z_{E^c}H_0'\) for some matrix \(H_0'\).
The supremum in (2) equals that of \(P(z)=f(zH_0')\) on the unit ball since \(Z_{E^c}\) is an isometry.
For a nonzero such polynomial its coefficient norm is at least a constant times that supremum by the fixed dimensions.
The claim for \(z_i\) therefore proves (2) by homogeneity, including all coefficient choices simultaneously.

All probability assertions can be made on Borel events.
The final implications quantify only finite-dimensional real and complex data and finite sets and can be tested by [real quantifier elimination](../audits/literature/Cos00/readme.md#ordered-real-field), using range projections and matrix ranks.
Integration and Markov's inequality give the area conclusion with summable exceptions and the first Borel–Cantelli lemma handles arbitrary couplings.

## Current assessment

[Selected decision](#decision-joint-reviewed)

## Assessment history

### Decision joint-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T04:30 |
| status | open |
| reason | The uniform joint observation and rank estimates use exact equations and arbitrary solution columns. The treatment of the nearly dependent columns and the conditional estimates await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Relative observations](#statement) | Full finite list, adaptive solution matrices, scale in (2), and operator discrepancy in (3). |
| argument | [Probability estimates](#argument) | Leakage, high singular counts and a frozen test with general bounded drift. |
| support | [Wedge](#wedge) | Proportionality, conditioning and relative rank conclusion. |
| support | [Joint cap](#exterior) | Independent rectangle, new projection after testing the discrepancy, large entries. |
| support | [Frame](#frame) | Rank selection, common erasures and bounded representation after a change of basis. |
| support | [Tube argument](#tube) | Dimension loss, independence, nets and simultaneous probability and area assertions. |
| support | [Array model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling and off-diagonal tails. |
| support | [Planar problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Role of the two frozen matrices. |
| dependency | [Leakage](Yin_C_F0399_v1.md#proof) | Uniform bound up to the loss of a small number of coordinates. |
| dependency | [Weak input law](Yin_C_F0397_v1.md#weak) | Expected high singular fraction tends to zero. |
| dependency | [Frozen test](Yin_C_F0409_v1.md#test) | Cross group and old projection before changing the drift. |
| dependency | [Row comparison](Yin_C_F0409_v1.md#comparison) | Coupling and arbitrary fixed exponential rate. |
| dependency | [Row concentration](Yin_C_F0398_v1.md#proof) | Uniform disk bounds on many independent row summands. |
| dependency | [Copies](Yin_C_F0419_v1.md#direction) | Comparison to further independent rows and pattern counting. |
| dependency | [Hyperplane count](Yin_C_F0401_v1.md#linear) | Number of row tests of small modulus on copied samples. |
| dependency | [Gaussian tube](Yin_C_F0539_v1.md#volume) | Fixed deficit with homogeneous equations on disjoint blocks. |
| dependency | [Covariance](Yin_C_F0539_v1.md#gaussian) | Extension to arbitrary real rank. |
| dependency | [Cross rows](Yin_C_F0539_v1.md#cross) | Fresh Gaussian comparison, coupling errors and meshes. |
| dependency | [Real formulas](../audits/literature/Cos00/readme.md#ordered-real-field) | Finite-dimensional Borel tests. |

### Decision joint-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T04:36 |
| status | proved |
| reason | The independent review verifies the simultaneous rank estimate and homogeneous tests with one erasure, including the cap, transfer of the independent projection and Gaussian comparison. The wedge uses total width four and degree two. In freezing old data all previously exposed entries meeting the initial set remain given. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Relative observations](#statement) | Full finite list, adaptive solution matrices, scale in (2), and operator discrepancy in (3). |
| argument | [Probability estimates](#argument) | Leakage, high singular counts and a frozen test with general bounded drift. |
| support | [Wedge](#wedge) | Proportionality, conditioning and relative rank conclusion. |
| support | [Joint cap](#exterior) | Independent rectangle, new projection after testing the discrepancy, large entries. |
| support | [Frame](#frame) | Rank selection, common erasures and bounded representation after a change of basis. |
| support | [Tube argument](#tube) | Dimension loss, independence, nets and simultaneous probability and area assertions. |
| support | [Array model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling and off-diagonal tails. |
| support | [Planar problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Role of the two frozen matrices. |
| dependency | [Leakage](Yin_C_F0399_v1.md#proof) | Uniform bound up to the loss of a small number of coordinates. |
| dependency | [Weak input law](Yin_C_F0397_v1.md#weak) | Expected high singular fraction tends to zero. |
| dependency | [Frozen test](Yin_C_F0409_v1.md#test) | Cross group and old projection before changing the drift. |
| dependency | [Row comparison](Yin_C_F0409_v1.md#comparison) | Coupling and arbitrary fixed exponential rate. |
| dependency | [Row concentration](Yin_C_F0398_v1.md#proof) | Uniform disk bounds on many independent row summands. |
| dependency | [Copies](Yin_C_F0419_v1.md#direction) | Comparison to further independent rows and pattern counting. |
| dependency | [Hyperplane count](Yin_C_F0401_v1.md#linear) | Number of row tests of small modulus on copied samples. |
| dependency | [Gaussian tube](Yin_C_F0539_v1.md#volume) | Fixed deficit with homogeneous equations on disjoint blocks. |
| dependency | [Covariance](Yin_C_F0539_v1.md#gaussian) | Extension to arbitrary real rank. |
| dependency | [Cross rows](Yin_C_F0539_v1.md#cross) | Fresh Gaussian comparison, coupling errors and meshes. |
| dependency | [Real formulas](../audits/literature/Cos00/readme.md#ordered-real-field) | Finite-dimensional Borel tests. |
| review | [Independent review](../audits/reviews/Yin_R_F0550_v1.md#finding) | Independent review of joint scalar observations for two frozen matrices sharing the same noise. |
