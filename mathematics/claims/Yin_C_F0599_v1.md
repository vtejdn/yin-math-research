---
author: Yin
---

# Moore–Penrose evaluation by separating a fixed odd block

We consider the [rational Brown measure question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) under the fixed laws below.
The argument uses the ordinary logarithms of two affine determinants.
In both determinants one may replace the entries incident to a fixed number of sites by a deterministic disconnected block for a lower bound at cost \(o(n)\) in logarithm.
The remaining even principal matrix retains the original normalization \(n^{-1/2}\).
The [prefix argument](#prefix) checks this point, and [the comparison of the two logarithms](#limits) includes the case where a transpose obstruction makes the original denominator singular in every odd dimension.

<a id="statement"></a>
## Input and conclusion

Within each size \(n\) take independent Hermitian Wigner matrices \(W_1,\ldots,W_g\) with zero diagonals, with all strict upper entries independent, and with arbitrary coupling across sizes.
In color \(j\) each strict upper entry has law \(\xi_j/\sqrt n\) for a fixed centered complex variable with \(\mathbb E|\xi_j|^2=1\).
Use either of the following laws in each color.

* On any line \(\gamma_j\mathbb R\) through zero, write \(\xi_j=\gamma_j X_j\), with \(|\gamma_j|=1\) and \(X_j\) real.
  Assume \(\sup_t\mathbb P(|X_j-t|\le r)\le C r^\alpha\) for \(0<r<1\), with some \(C,\alpha>0\).
* On the plane allow a bounded joint density of the two real coordinates, or independent real coordinates each satisfying the preceding concentration bound.

In particular there is no boundedness hypothesis on the variables.
Write \(V_j\) for the corresponding real line or plane.
In an algebraic substitution of size \(l\) the inputs are Hermitian, have zero diagonals and have each upper entry in \(V_j\).
This allows arbitrary values in \(V_j\), even outside the probabilistic support.

Take fixed compatible affine blocks \(D,C,B,Q\) in these selfadjoint letters, with \(D,Q\) square of orders \(m,q\ge1\).
Use a free standard semicircular tuple \(s\) in a finite von Neumann algebra with faithful normal tracial state \(\tau\).
Assume \(Q(s)\) injective and write
\[
     R_n=D(W)-C(W)Q(W)^\dagger B(W),\qquad
     R=D(s)-C(s)Q(s)^{-1}B(s),\qquad
     M_z=\begin{pmatrix}D-z&C\\ B&Q\end{pmatrix}.
\]
The finite inverse is Moore–Penrose and the free inverse is affiliated.
Let \(\ell(A)\) denote the free logarithmic determinant with normalized matrix trace on the given channel space and trace \(\tau\) on the algebra.
Write \(\mu\) for the Brown measure of \(R\).
Then the full-sequence conclusions, on one probability-one event for this realization, are
\[
 \begin{split}
     \frac1{mn}\log|\det(R_n-z)|
          &\longrightarrow U_\mu(z)=\ell(R-z)
          \quad\text{for almost every }z
                \text{ and in every finite }L^v_{\rm loc},\quad v\ge1,\\
      \frac1{mn}\sum_{a=1}^{mn}\delta_{\lambda_a(R_n)}
          &\Longrightarrow\mu ,
 \end{split}                                                         \tag{1}
\]
where eigenvalues carry algebraic multiplicity.
The mean probabilities then converge weakly by bounded convergence.
The [affiliated Schur identity](Yin_C_F0394_v1.md#proof) gives finite \(\ell(Q(s))\), a Brown probability with finite positive log moment and
\[
                 m U_\mu(z)=(m+q)\ell(M_z(s))-q\,\ell(Q(s)).           \tag{2}
\]
The almost-everywhere qualification matters at prescribed levels, treated below.

<a id="argument"></a>
<a id="prefix"></a>
## Even principal matrices at the ambient normalization

We need the following variant of the [fixed-law theorem](Yin_C_F0385_v17.md#statement).
For any fixed integer \(d\ge0\), use all \(N>d\) with \(b=N-d\) even.
For a fixed affine pencil \(A\) of order \(a\) whose coefficient tuple including the drift has no shrunk subspace, the needed assertion is
\[
     \frac1{a b}\log\big|\det A(W^{(N)}_{[b],[b]})\big|
                                  \longrightarrow\ell(A(s))
                              \qquad\text{almost surely}.             \tag{3}
\]
Here and below matrix restrictions act on sites in every color.
The result is needed only for a fixed pencil at a time.
We verify the shift of the terminal size in the proof of that theorem.
Closeness of the two normalizations alone would be insufficient for ordinary logarithms.

For clipped comparisons, at a prefix of size \(l\) write \(\rho_l=\sqrt{l/N}\).
The matrix at the ambient normalization has the law, with its actual inherited coupling, of \(\rho_l\) times the pencil on native inputs with drift \(A_0/\rho_l\).
If \(\rho_l\to\rho>0\), replacing the divided drift by \(A_0/\rho\) costs \(o(1)\) in operator norm.
Each singular value changes by at most this amount.
One can first clip below at a fixed positive number and then use the native weak singular laws and positive log tails.
In detail the [weak singular limit](Yin_C_F0397_v1.md#weak) applies since the fixed second moments give (L-off) and the diagonals vanish.
The [sample power bound](Yin_C_F0393_v1.md#paths) at exponent \(1/2\) and [the singular value transfer](Yin_C_F0393_v1.md#proof) give uniformly integrable positive logarithms, also after bounded drift changes and bounded dilation.
For an index sequence \(l(N)\) of bounded multiplicity, split it into finitely many injective subsequences and fill in missing native sizes with their fixed laws.
These results allow each inherited coupling.
In particular \(l=b\) gives the upper bound in (3) by taking a countable sequence of lower clips down to zero.

<a id="trims"></a>
### The two old products

Use the [tight-subspace decomposition](Yin_C_F0385_v15.md#blocks) and its [free weights](Yin_C_F0385_v15.md#coupling).
A shrunk subspace means that the span of all its coefficient images has smaller dimension than the subspace.
In the absence of one, the fixed square diagonal factors are nonzero constants or strictly expanding with at least one active noise, including nonconstant scalar factors.
Consider one noisy block of order \(r\), after the fixed changes of channel bases in the [block proof](Yin_C_F0385_v17.md#proof), and let \(l_0\) be its free normalized log.
Write \(L_j\) for this block on the first \(j\) sites at the ambient normalization.
Use
\[
             H=\lceil\log^2(N+3)\rceil,\qquad
             K=40(4H+4),\qquad a_0=b-K .
\]
Thus \(a_0\) and \(b\) are even, irrespective of the parity of \(N\).
With \(s_i\) the increasing singular values of \(L_{a_0}\), the two old products and count used there still give
\[
 \begin{split}
   \frac1{r a_0}\sum_{i>h}\log s_i&\longrightarrow l_0
                                           \qquad(h=H,2H),\\
       H\log^-s_{2H+1}&=o(N),\\
       \#\{i:s_i<a_0^{-\nu}\}&=o(a_0/\log a_0)\quad(\nu>0)
 \end{split}                                                         \tag{4}
\]
almost surely.
Here \(\log^-x=\max(0,-\log x)\).
The following checks give the needed version of the [all-size trims](Yin_C_F0186_v46.md#trims) for this possibly nonmonic block.

The positive dilations \(\rho\in[1/2,1]\) preserve every combined coefficient image dimension.
The free pencils have no kernel by [the nonshrunk case](Yin_C_F0385_v17.md#statement).
After division by \(\rho\), the drifts vary on a compact segment, so the [free semialgebraic estimate](Yin_C_F0195_v2.md#argument) gives mass at most \(C u^\kappa\) below \(u\) uniformly on the segment and continuity of the free log by clipping.
Only the free estimate is used.
Fix a small \(u>0\), put \(\beta=u^{\kappa/2}\), \(h_N=\lfloor\beta N\rfloor\) and start at \(a_0-h_N\).
Both this size and \(a_0\) have bounded multiplicity, since, up to bounded rounding errors, their defining functions have derivatives tending to \(1-\beta\) and \(1\), respectively.
Their native scalars tend to \(\sqrt{1-\beta}\) and \(1\).
The clipped argument above at the first size bounds the count below \(u\) by less than \(r h_N\) eventually, using a continuous upper test supported below \(2u\) and \(u^\kappa=o(\beta)\).
Discarding \(r h_N+h\) bottom values there costs \(O(\beta(1+|\log u|)+u^\kappa)\) in the normalized comparison with the free log at the starting scale, since a fixed bulk quantile is bounded.

The [mixed-domain estimate](Yin_C_F0385_v11.md#statement) and [low-space observations](Yin_C_F0385_v12.md#low) apply on every prefix between \(N/2\) and \(N\) at the actual normalization.
At \(r=1\) one active coefficient gives the projected variance, and the [sparse-vector proof](Yin_C_F0396_v1.md#spread) used in the block proof supplies the puncture for the initial step.
Its off-support rows have the same fixed lower probability since \(a_0/N\to1\), and a sufficiently small fixed residual is absorbed in the norm lower bound there.
The [row restriction](Yin_C_F0385_v11.md#regularization) on the ambient inputs restricts to all these prefixes by using a smaller initial fraction.
Thus the [paired principal-volume chain](Yin_C_F0385_v9.md#trim) from \(a_0-h_N\) to \(a_0\) uses the same cost \(O_r(1+|\log u|+\log(N/t))\) per step at deficit \(t\ge H\).
It uses both projections of the same true reflected border.
The deficit decreases by \(r\) at each step, so the conditional failures on the old tests sum to \(O(e^{-cH})\), and the total log loss divided by \(N\) has upper limit \(O_r(\beta(1+|\log u|+\log(1/\beta)))\).
The fixed-clipping upper comparison at \(a_0\) and passage down countably many cuts give both sums in (4).
Subtract them for the adjacent log bound by monotonicity.
Comparing the second sum with the sum clipped below at a fixed \(v>0\) charges every retained \(s_i<a_0^{-\nu}\) at least \(\nu\log a_0+\log v\).
The normalized discrepancy tends to zero as \(v\downarrow0\) after taking the size limit.
Adding the discarded \(2H\) indices proves the count, first for positive rational \(\nu\), then by monotonicity.

<a id="completion"></a>
### Completing the even prefix

Apply the [border tests](Yin_C_F0385_v17.md#targets), [initial groups](Yin_C_F0385_v17.md#start) and [regular steps](Yin_C_F0385_v17.md#regular) with their ambient \(N\) unchanged, their common old size replaced by \(a_0\) and their terminal list replaced by the \(K\) sites from \(a_0+1\) to \(b\).
The last \(d\) sites of the original array are never used.
We give the interfaces since a change of actual parity at the terminal step could invalidate this application.

* After a deterministic selection of already added sites and ordering them naturally, each incoming matrix is on \(m'\) ordered sites with \(m'/N\to1\), \(N-m'\le K+d\).
  Its native scalar tends to one.
  The [nonaxial matrix-base test](Yin_C_F0385_v12.md#terminal) and [ordered panel comparison](Yin_C_F0385_v5.md#return) use the limit at this scalar and fixed-height approximations before the rank losses.
  At fixed height the divided drift error is \(o(1)\), and a sufficiently small fixed singular value cutoff permits an arbitrarily small rank loss since the free operator is injective.
  For instance the bounded regularized inverse is an off-diagonal block of the resolvent of the Hermitization at imaginary height, so the fixed-height drift perturbation costs \(o(1)\) by the resolvent identity.
  The fixed-accuracy failures in the border tests are exponentially small over the \(O(K)\) deterministic prefixes, and the panel deletions still cost only \(O(K+d)=o(N)\) labels.
  All links within the last \(K\) used sites may be observed in advance, with the original upper orientation from the first \(a_0\) sites to each fresh site.
* For axial inputs the zero diagonals give the [exact forms](Yin_C_F0385_v14.md#forms).
  The [one-site tests](Yin_C_F0385_v14.md#one-site) retain the paired omissions in the quaternionic case.
  In the [alternating two-site test](Yin_C_F0385_v14.md#two-sites), the required even dimensions are \(r a_0\) and \(r b\), and the successive pairs preserve evenness.
  The target with identity off-diagonal block and its negative transpose, and the complementary target with one coordinate deleted at each site, are unchanged.
  No parity condition on the unused ambient dimension is involved.
* With the largest strict gap \(s_j<N^{-A H}s_{j+1}\) at \(j\le2H\), or \(j=0\) if absent, the old product above it has log at least
\[
           \sum_{i>2H}\log s_i-2H\log^-s_{2H+1}-O(AH^3\log N)
\]
  by multiplying the remaining adjacent bounds.
  The [simultaneous initial construction](Yin_C_F0385_v17.md#start) uses the same forty groups of \(4H+4\) sites, starting with \(j\) physical sites in the ordinary or alternating case and \(j/2\) in the quaternionic case.
  In the two paired cases the strict gap index is even by the paired singular multiplicities, including the zero multiplicity.
  The number of disjoint alternatives is \(\lfloor a_0^{1/8}\rfloor\), their \(O_r((H a_0^{1/8})^2)\) exclusions fit the puncture bounds and the normalization is \(N^{-r}\) per physical site in the top determinant.
  The \(N^2\) norm bound used for the old gap has summable failures by the ambient Frobenius second moment.
  Thus the initial log cost is \(O(H^2\log N)\) on success.
  The forty failures cost \(a_0^{-5/2+o(1)}\) jointly on the old tests since the cross edges are conditionally independent between groups.
* Adding any subset of the \(K\) sites changes the padded count in (4) by \(O_r(K)\), enough for every required fixed exponent after halving it.
  The [inverse-block small interval estimate](Yin_C_F0396_v1.md#statement) explicitly takes \(m'/N\to1\) with entries divided by \(\sqrt N\).
  Its row condition follows by restricting the ambient rows as above and its raw diagonal condition is automatic.
  In the regular step with \(e\) new channel coordinates use \(2e\) disjoint periodic panels in the first \(a_0\) sites of total size at most \(\alpha m'\) as in that proof.
  The source vectors are earlier fresh differences independent of the old matrix, the last panel misses \(O(K)\) old labels, and the unprojected last coefficient has the required inverse-block form.
  Thus the regular argument with exponent \(4\cdot 2^{2e}\) still gives failure \(O(N^{-4})\) and log cost \(O(\log N)\) per step.
  The scaling in its alternating difference is exactly \(2^e N^{-e}\).
  The exceptional probability is charged jointly before imposing success, and the union over the forty orders and \(O(K)\) steps is taken before selecting the successful group.

All the stated exceptional bounds are summable or use the common almost-sure old estimates.
The [final lower comparison](Yin_C_F0385_v17.md#return) is therefore
\[
 \log|\det L_b|
    \ge\sum_{i>2H}\log s_i-2H\log^-s_{2H+1}
                       -O(H^3\log N+K\log N)
     = r b\,l_0+o(N).
\]
Together with the clipped upper bound and the finite block weights this proves (3).
In particular no ordinary logarithm has been transferred by a small norm perturbation of a potentially singular matrix.

<a id="substitution"></a>
## The cost of a disconnected substitution

Take a prescribed set of \(d\) sites at size \(n\), with \(d\) fixed.
Keep all variables off the stars meeting these sites fixed and call the remaining raw upper coordinates \(t\), using one real coordinate on a line and two on the plane.
For any nonzero polynomial \(f(t)\) of bounded total degree \(D_0\) write \(M_f\) for the maximum modulus of its coefficients.
For every fixed \(B_0>0\) there is a constant \(A\) independent of the conditioned coefficients such that
\[
           \mathbb P_t\{ |f(t)|\le n^{-A}M_f\}\le n^{-B_0}            \tag{5}
\]
for all sufficiently large \(n\).
In particular there is no restriction on the magnitudes of entries in the exposed principal matrix.

For independent scalar coordinates this is the [product sublevel estimate](Yin_C_F0186_v31.md#product-polynomial-sublevel) with \(O(n)\) coordinates, finite first absolute moments, concentration at most \(C r^\alpha\) and logarithmic parameter \(A\log n\).
We detail its extension to the planar density option.
For one planar variable with bounded density, truncate the two raw coordinates to the box \([-T,T]^2\) for this estimate, at cost \(O(T^{-2})\) in probability by the second moment.
With \(T=e^{\delta u}\), the probability inside the box of \(|f|\le M_f e^{-u}\) is bounded by \(C T^2\) times the probability for two independent uniforms on \([-1,1]\) after substituting \(T x\).
The new maximum coefficient is at least \(M_f\).
The same scalar estimate gives a bound \(C T^2 e^{-c u}\), so choosing \(\delta<c/2\) gives exponential decay in \(u\) for the whole probability.
Thus each single edge, in one or two real coordinates, has this property.

For completeness, normalize \(M_f=1\) and induct on the fixed degree to get the bound \(C n e^{-c u}\) at \(u\ge C'\log n\), allowing the constants to change with the degree.
The constant case is immediate.
If some nonconstant monomial has coefficient of modulus at least \(e^{-u/4}\), take a block of variables from one edge occurring in that monomial.
The coefficient of its positive-degree multi-index is a polynomial in the other blocks of smaller total degree, of maximum coefficient at least \(e^{-u/4}\).
By induction with parameter \(u/4\) this coefficient has modulus above \(e^{-u/2}\) off the stated failure.
Condition there on the remaining blocks and apply the one-edge estimate at \(u/2\).
In the other case the constant coefficient has modulus one.
On the box of coordinate radius \(e^{u/(8D_0)}\) the sum of all nonconstant terms has modulus at most \(C n^{D_0}e^{-u/8}<1/2\) for sufficiently large \(C'\).
The box failure is at most \(C n e^{-u/(8D_0)}\) by the first moments.
This proves (5), and the same induction at fixed size with \(u\to\infty\) gives zero probability of a zero for any nonzero polynomial at that size.

For an affine pencil of channel order \(r\), even with a fixed added matrix independent of the star variables, the determinant has degree at most \(2rd\) in \(t\).
Every varying entry lies in one of \(rd\) rows or \(rd\) columns, so each determinant term uses at most this many rows plus this many columns.
Consider the substitution \(t_*\) setting all cross edges to zero and the entries on the \(d\) sites to a fixed algebraic substitution \(Y\) in **normalized** coordinates.
The corresponding raw coordinates have size \(O(\sqrt n)\).
There are only polynomially many monomials at this fixed degree, so \(|f(t_*)|\le n^{C}M_f\).
Consequently for a determinant of this kind,
\[
                   |f(t)|\ \ge\ n^{-C'} |f(t_*)|                      \tag{6}
\]
except with conditional probability at most \(n^{-B_0}\).
This includes identically zero conditional polynomials.
The estimate evaluates a polynomial at \(t_*\) and does not require the random coordinates to approach that point.

<a id="border"></a>
## One border for all sufficiently large odd sizes

Let \(k\) be the smallest nullity of \(Q\) among all algebraic substitutions of all positive odd sizes.
This minimum of nonnegative integers is attained at a fixed odd size \(d\) and a fixed tuple \(Y\).
The [fixed-law theorem](Yin_C_F0385_v17.md#statement) for \(Q\) gives an invertible algebraic substitution of each sufficiently large even size by eventual almost-sure invertibility, since \(Q(s)\) is injective.
Thus the minimum at each sufficiently large odd size \(n\) equals \(k\) by direct sum on the first \(n-d\) and last \(d\) sites.
This argument includes \(k=0\).

Choose isometries from \(\mathbb C^k\) onto \(\ker Q(Y)\) and \(\ker Q(Y)^*\) respectively and extend them by zero to the first \(n-d\) sites.
Call these \(U,V\), with \(E=UV^*\), and write \(E_Y\) for the corresponding unpadded map.
On even sizes take \(E=0\).
Use the following two matrices, suppressing the argument \(W\) in the blocks,
\[
       A_E=\begin{pmatrix}Q^*&0&E\\-I&Q&0\\0&-I&Q^*\end{pmatrix},
       \qquad
       H_E(z)=\begin{pmatrix}
          Q^*&0&0&E\\
          0&D-z&C&0\\
          -I&B&Q&0\\
          0&0&-I&Q^*
       \end{pmatrix}.
\]
Moving the first row group of \(A_E\) past two of the same size and eliminating the two negative identities gives
\[
                      \det A_E=\det(Q^* Q Q^*+E).                     \tag{7}
\]
This affine representation is important for applying the degree bound in (6).

For a finite \(Q\) let \(K=\ker Q,\ L=\ker Q^*\).
The map \(Q^* Q Q^*\) has kernel \(L\) and takes \(L^\perp\) bijectively to \(K^\perp\) with the positive singular values of \(Q\) cubed, by singular value decomposition.
Thus at \(Y\) the determinant in (7) is nonzero.
At each large odd size the direct sum just constructed makes \(\det A_E\ne0\).
It is a polynomial in the real upper coordinates, so it is nonzero almost surely by the fixed-size consequence of (5).
This holds simultaneously at all such sizes.
The same argument for \(Q\) gives exactness at every sufficiently large even size almost surely.

On these odd sizes \(\dim K=\dim L=k\), since a rank \(k\) addition can repair at most \(k\) missing dimensions and \(k\) is the minimum.
With \(\pi_K\) the orthogonal projection onto \(K\), the maps \(\pi_K U\) and \(V^*|_L\) are isomorphisms by surjectivity and injectivity of \(Q^* Q Q^*+E\), respectively.
For a right side \(Q^* b\), projecting the equation \((Q^* Q Q^*+E)v=Q^* b\) onto \(K\) forces \(V^*v=0\).
The component in \(L^\perp\) is therefore fixed by the cubic map alone, and \(Q^*\) kills the component in \(L\).
In the singular bases the two outer factors cancel two of the three reciprocal powers, giving
\[
                   Q^*(Q^* Q Q^*+E)^{-1}Q^*=Q^\dagger .
\]
For zero sources outside the second row group of \(H_E(z)\), the unknowns \((r,x,y,v)\) satisfy \(y=Q^*v,\ r=Bx+Qy\) and \((Q^* Q Q^*+E)v=-Q^*Bx\).
Thus eliminating \(A_E\) gives
\[
                   \det H_E(z)=\det A_E\,\det(R_n-z) .               \tag{8}
\]
The row and column permutations moving the second group first have the same sign.
The same identities hold at \(Y\) with \(E_Y\), and at all exact even sizes with \(E=0\).

<a id="limits"></a>
## Matching the ordinary determinant limits

Fix \(z\) for which \(M_z\) has no shrunk subspace and
\(\det(H_{E_Y}(z;Y))\ne0\).
The exceptions form a finite set.
Indeed at any one fixed invertible algebraic substitution for \(Q\) the numerator determinant is a nonzero polynomial in \(z\), and a shrunk subspace would force it to vanish.
The condition at \(Y\) excludes just the eigenvalues of its Moore–Penrose output by (8).

For clarity put \(\lambda_Q=\ell(Q(s))\) and \(\lambda_z=\ell(M_z(s))\).
The two unbordered affine pencils \(A_0,H_0(z)\) are block lower triangular with respective diagonal blocks \(Q^*,Q,Q^*\) and \(Q^*,M_z,Q^*\).
Their channel-weighted free logs are respectively \(3q\lambda_Q\) and \(2q\lambda_Q+(m+q)\lambda_z\).
For example these identities follow by applying the [fixed-law theorem](Yin_C_F0385_v17.md#statement) to all diagonal blocks and both triangular pencils on the common even dimensions and using the finite products.
The finite diagonal limits exclude any shrunk subspace of the triangular pencils, and adjoints have the same determinant modulus.

The same weighted free logs are almost-sure upper bounds for the limsups of the bordered logs divided by \(n\).
Indeed the added matrices have norm at most one and rank at most \(k\).
They leave the [weak singular limits](Yin_C_F0397_v1.md#weak) unchanged by interlacing.
The [positive log tail bound](Yin_C_F0393_v1.md#paths) transferred [to affine pencils](Yin_C_F0393_v1.md#proof) is preserved since the singular values increase by at most one.
Thus upper-bound the logs by clipping below at a fixed positive level, pass to the weak limits with these tails and then let the clip decrease to zero.
This handles the original unbounded entries directly.

On odd sizes apply (6) to both determinants with the last \(d\) sites as the stars, taking \(B_0=4\).
The two inequalities hold simultaneously almost surely eventually after removing the conditioning and summing the failure probabilities.
At the disconnected substitution write \(Q_b,M_{z,b}\) for the two evaluations on the first \(b=n-d\) sites of the original sample.
The two determinant moduli there are
\[
       |\det A_{E_Y}(Y)|\,|\det Q_b|^3,\qquad
       |\det H_{E_Y}(z;Y)|\,|\det Q_b|^2\,|\det M_{z,b}|.
\]
Indeed the links vanish and the border acts only on the last block.
The two fixed factors are nonzero.
Using (3) on \(Q_b,M_{z,b}\), with \(b/n\to1\), the logarithmic costs \(O(\log n)\) in (6) disappear after division by \(n\).
This proves the matching lower bounds.
On the even sizes the same limits follow by direct factorization without a border.
We have obtained
\[
 \begin{split}
  n^{-1}\log|\det A_E|&\longrightarrow 3q\lambda_Q,\\
  n^{-1}\log|\det H_E(z)|&\longrightarrow 2q\lambda_Q+(m+q)\lambda_z .
 \end{split}                                                         \tag{9}
\]
By (8), subtracting and dividing by \(m\) gives the limit \(((m+q)\lambda_z-q\lambda_Q)/m=U_\mu(z)\) from (2).
The auxiliary limit is independent of \(z\).

In fact on the odd sizes
\[
              \frac1n\sum_{\sigma_j(Q)>0}\log\sigma_j(Q)
                                  \longrightarrow q\lambda_Q .
\]
In singular bases the modulus in (7) is the product of the positive singular values cubed times
\(|\det(U_K^* U)|\,|\det(V^* U_L)|\), where \(U_K,U_L\) are isometries onto \(K,L\).
Indeed arrange the cubic map as an invertible block and a zero \(k\)-square block, with last bases \(U_K,U_L\) on the target and source respectively.
The lower right block contributed by the border is \((U_K^*U)(V^*U_L)\).
Its Schur elimination cancels the top left contribution of the border exactly since the two factors are invertible.
Both additional moduli are at most one, so (9) gives the lower bound.
The upper bound follows by the same clipped comparison for \(Q\) since omitting \(k\) zeros costs only \(k|\log t|/n\) at fixed lower clip \(0<t<1\).
Thus the logarithms of both projected volume factors are \(o(n)\) as well.

<a id="planar"></a>
## Levels and coupling

The proof of (9) holds almost surely for each fixed allowed \(z\).
Fubini on integer disks gives the conclusion at almost every level on one event for each coupling.
The functions are measurable by finite rank strata and the free clipped logarithms.
Apply [the centered exponential estimate](Yin_C_F0506_v1.md#statement) to the nonzero characteristic polynomial of \(R_n\) in its affine matrix form \(R_n-z\), with entries constant or linear in \(z\) and arbitrary sample coefficients.
The [fixed exponent criterion](Yin_C_F0506_v1.md#limit) upgrades convergence in area measure to every finite local \(L^v\), \(v\ge1\).
The same argument applies to the second logarithm in (9) on all sufficiently large sizes.
The distributional Laplacian divided by \(2\pi\) now gives vague convergence of the normalized eigenvalue measures by (1), and the [compact cutoff argument](Yin_C_F0510_v1.md#centering) gives weak convergence because \(\mu\) is a probability.
No independence between sizes was used.

For an individual exceptional level the proof also specifies when the odd-size lower bound can fail.
If \(M_z\) has no shrunk subspace, it suffices that **some** algebraic odd-size substitution attaining nullity \(k\) have Moore–Penrose output avoiding \(z\).
Repeat the argument at that level with this choice of \(d,Y,E_Y\).
The log of the output is independent of that choice by (8), and the original bordered log then follows from the original auxiliary limit.
If there is no such substitution, the finite logarithm of the output at \(z\) is \(-\infty\) on every sufficiently large odd size almost surely by the attained nullity.
At even sizes its limit is finite in this case by the ordinary determinant theorem and (2).
If \(M_z\) has a shrunk subspace, it loses at least \(n\) ranks at every size by the [dimension argument](Yin_C_F0385_v15.md#blocks).
The rank of \(H_0(z)\) is at most \(2qn+\operatorname{rank} M_z\) by removing its first column group and last row group.
Adding the border cannot repair the loss when \(n>k\), so (8) gives the extended value \(-\infty\) eventually, agreeing with (2).
These statements at fixed levels impose no uniform almost-sure convergence over all complex shifts.

## Current assessment

[Selected decision](#decision-mp-reviewed)

## Assessment history

### Decision mp-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T12:21 |
| status | open |
| reason | The proposed comparison uses a fixed disconnected evaluation on odd dimensions and lower bounds on two bordered determinants. Independent mathematical inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Moore–Penrose convergence](#statement) | Fixed laws with the indicated concentration bounds and zero diagonals, all sizes and arbitrary couplings, including the individual level qualifications below. |
| argument | [Ambient comparison](#argument) | Whole proof, beginning with even principal matrices at the ambient normalization. |
| support | [Old products](#trims) | Bounded multiplicity, ambient trimming and singular counts. |
| support | [True borders](#completion) | Inherited tests, initial events, regular extensions and parity at the terminal prefix. |
| support | [Disconnected evaluation](#substitution) | Conditional polynomial estimate on a fixed set of stars, including planar coordinates. |
| support | [Exact border](#border) | Odd minimum, transversality, inverse identity and characteristic polynomial. |
| support | [Two logarithms](#limits) | Matching lower and upper comparisons and logarithms of positive singular values. |
| support | [Levels](#planar) | Planar conclusion and precise qualifications at a prescribed level. |
| support | [rational Brown measure question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation and range of the inverse problem. |
| dependency | [affiliated Schur identity](Yin_C_F0394_v1.md#proof) | Affiliated inverse, Brown probability and Schur identity with channel weights. |
| dependency | [fixed-law theorem](Yin_C_F0385_v17.md#statement) | Exact determinant law on even sizes and freeness of the nonshrunk pencils from kernels. |
| dependency | [weak singular limits](Yin_C_F0397_v1.md#weak) | Weak comparison at a fixed prefix scale and for the unbordered pencils. |
| dependency | [positive log tail bound](Yin_C_F0393_v1.md#paths) | Positive log tails for the inputs. |
| dependency | [to affine pencils](Yin_C_F0393_v1.md#proof) | Singular transfer to affine pencils. |
| dependency | [dimension argument](Yin_C_F0385_v15.md#blocks) | Strict triangular form and rank loss from a shrunk subspace. |
| dependency | [free weights](Yin_C_F0385_v15.md#coupling) | Weighted free logarithms of diagonal blocks. |
| dependency | [block proof](Yin_C_F0385_v17.md#proof) | Fixed changes of channel bases in the even-size argument. |
| dependency | [all-size trims](Yin_C_F0186_v46.md#trims) | Use of the two lower comparisons at neighboring trim indices. |
| dependency | [free semialgebraic estimate](Yin_C_F0195_v2.md#argument) | Free mass bound on a compact segment of scaled drifts. |
| dependency | [mixed-domain estimate](Yin_C_F0385_v11.md#statement) | Mixed-domain tests with the original ambient normalizer. |
| dependency | [low-space observations](Yin_C_F0385_v12.md#low) | Low singular space tests at that normalizer. |
| dependency | [sparse-vector proof](Yin_C_F0396_v1.md#spread) | Sparse exclusion at channel order one. |
| dependency | [row restriction](Yin_C_F0385_v11.md#regularization) | Simultaneous restriction of the ambient row condition. |
| dependency | [paired principal-volume chain](Yin_C_F0385_v9.md#trim) | Conditional volume estimates between two principal sizes. |
| dependency | [border tests](Yin_C_F0385_v17.md#targets) | Choice of terminal targets and paired multiplicities. |
| dependency | [simultaneous initial construction](Yin_C_F0385_v17.md#start) | Groups of alternatives and strict gap costs. |
| dependency | [regular steps](Yin_C_F0385_v17.md#regular) | Inverse-block regular steps with the ambient size unchanged. |
| dependency | [nonaxial matrix-base test](Yin_C_F0385_v12.md#terminal) | Tests for matrices with nonaxial laws. |
| dependency | [ordered panel comparison](Yin_C_F0385_v5.md#return) | Panel estimates under a bounded change of terminal size. |
| dependency | [exact forms](Yin_C_F0385_v14.md#forms) | Axial forms at zero diagonal. |
| dependency | [one-site tests](Yin_C_F0385_v14.md#one-site) | Axial one-site tests and paired omissions. |
| dependency | [alternating two-site test](Yin_C_F0385_v14.md#two-sites) | Two-site tests at even physical endpoint sizes. |
| dependency | [inverse-block small interval estimate](Yin_C_F0396_v1.md#statement) | Inverse-block concentration with the actual normalization. |
| dependency | [final lower comparison](Yin_C_F0385_v17.md#return) | Regular extension to the terminal size and final product comparison. |
| dependency | [product sublevel estimate](Yin_C_F0186_v31.md#product-polynomial-sublevel) | Real scalar and product polynomial sublevel bounds. |
| dependency | [the centered exponential estimate](Yin_C_F0506_v1.md#statement) | Uniform local estimates for centered affine logarithms. |
| dependency | [fixed exponent criterion](Yin_C_F0506_v1.md#limit) | From convergence in area to every finite local exponent. |
| dependency | [compact cutoff argument](Yin_C_F0510_v1.md#centering) | Probability limit from convergence against compact tests. |

### Decision mp-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T12:30 |
| status | proved |
| reason | The independent inspection checks the even principal matrices with the ambient scale, the two eliminations with their signs, the projection volumes and each level qualification. The conclusion is for each fixed realization under the stated concentration and diagonal hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Moore–Penrose convergence](#statement) | Fixed laws with the indicated concentration bounds and zero diagonals, all sizes and arbitrary couplings, including the individual level qualifications below. |
| argument | [Ambient comparison](#argument) | Whole proof, beginning with even principal matrices at the ambient normalization. |
| support | [Old products](#trims) | Bounded multiplicity, ambient trimming and singular counts. |
| support | [True borders](#completion) | Inherited tests, initial events, regular extensions and parity at the terminal prefix. |
| support | [Disconnected evaluation](#substitution) | Conditional polynomial estimate on a fixed set of stars, including planar coordinates. |
| support | [Exact border](#border) | Odd minimum, transversality, inverse identity and characteristic polynomial. |
| support | [Two logarithms](#limits) | Matching lower and upper comparisons and logarithms of positive singular values. |
| support | [Levels](#planar) | Planar conclusion and precise qualifications at a prescribed level. |
| support | [rational Brown measure question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation and range of the inverse problem. |
| dependency | [affiliated Schur identity](Yin_C_F0394_v1.md#proof) | Affiliated inverse, Brown probability and Schur identity with channel weights. |
| dependency | [fixed-law theorem](Yin_C_F0385_v17.md#statement) | Exact determinant law on even sizes and freeness of the nonshrunk pencils from kernels. |
| dependency | [weak singular limits](Yin_C_F0397_v1.md#weak) | Weak comparison at a fixed prefix scale and for the unbordered pencils. |
| dependency | [positive log tail bound](Yin_C_F0393_v1.md#paths) | Positive log tails for the inputs. |
| dependency | [to affine pencils](Yin_C_F0393_v1.md#proof) | Singular transfer to affine pencils. |
| dependency | [dimension argument](Yin_C_F0385_v15.md#blocks) | Strict triangular form and rank loss from a shrunk subspace. |
| dependency | [free weights](Yin_C_F0385_v15.md#coupling) | Weighted free logarithms of diagonal blocks. |
| dependency | [block proof](Yin_C_F0385_v17.md#proof) | Fixed changes of channel bases in the even-size argument. |
| dependency | [all-size trims](Yin_C_F0186_v46.md#trims) | Use of the two lower comparisons at neighboring trim indices. |
| dependency | [free semialgebraic estimate](Yin_C_F0195_v2.md#argument) | Free mass bound on a compact segment of scaled drifts. |
| dependency | [mixed-domain estimate](Yin_C_F0385_v11.md#statement) | Mixed-domain tests with the original ambient normalizer. |
| dependency | [low-space observations](Yin_C_F0385_v12.md#low) | Low singular space tests at that normalizer. |
| dependency | [sparse-vector proof](Yin_C_F0396_v1.md#spread) | Sparse exclusion at channel order one. |
| dependency | [row restriction](Yin_C_F0385_v11.md#regularization) | Simultaneous restriction of the ambient row condition. |
| dependency | [paired principal-volume chain](Yin_C_F0385_v9.md#trim) | Conditional volume estimates between two principal sizes. |
| dependency | [border tests](Yin_C_F0385_v17.md#targets) | Choice of terminal targets and paired multiplicities. |
| dependency | [simultaneous initial construction](Yin_C_F0385_v17.md#start) | Groups of alternatives and strict gap costs. |
| dependency | [regular steps](Yin_C_F0385_v17.md#regular) | Inverse-block regular steps with the ambient size unchanged. |
| dependency | [nonaxial matrix-base test](Yin_C_F0385_v12.md#terminal) | Tests for matrices with nonaxial laws. |
| dependency | [ordered panel comparison](Yin_C_F0385_v5.md#return) | Panel estimates under a bounded change of terminal size. |
| dependency | [exact forms](Yin_C_F0385_v14.md#forms) | Axial forms at zero diagonal. |
| dependency | [one-site tests](Yin_C_F0385_v14.md#one-site) | Axial one-site tests and paired omissions. |
| dependency | [alternating two-site test](Yin_C_F0385_v14.md#two-sites) | Two-site tests at even physical endpoint sizes. |
| dependency | [inverse-block small interval estimate](Yin_C_F0396_v1.md#statement) | Inverse-block concentration with the actual normalization. |
| dependency | [final lower comparison](Yin_C_F0385_v17.md#return) | Regular extension to the terminal size and final product comparison. |
| dependency | [product sublevel estimate](Yin_C_F0186_v31.md#product-polynomial-sublevel) | Real scalar and product polynomial sublevel bounds. |
| dependency | [the centered exponential estimate](Yin_C_F0506_v1.md#statement) | Uniform local estimates for centered affine logarithms. |
| dependency | [fixed exponent criterion](Yin_C_F0506_v1.md#limit) | From convergence in area to every finite local exponent. |
| dependency | [compact cutoff argument](Yin_C_F0510_v1.md#centering) | Probability limit from convergence against compact tests. |
| review | [Independent review](../audits/reviews/Yin_R_F0603_v1.md#finding) | Moore–Penrose spectra on all dimensions for the indicated fixed line or plane laws and zero diagonals. |
