---
author: Yin
---

# Prescribing responses of an affine pencil and its transpose on the same axes

For [the derivative test (3)](Yin_C_F0624_v1.md#derivative) we prove the following simultaneous version of the [one-orientation argument](Yin_C_F0626_v1.md#statement).
It uses [separation from the signed transposes](Yin_C_F0561_v1.md#statement) for the nonconstant strict numerator.
There is no separation requirement for the auxiliary factors of \(Q\).
There are two new steps.

* A cancellation of two scalar observations on most sites would give an inclusion of the images of inverse columns supported on **every** small positive fraction.
  To see this, expose randomness in only one equation and leave every solution of the other equation on the old rows available.
  [Transporting the sources](#transport) and then [the inputs](#inputs) forces a signed equivalence on a simple quotient.
* In the joint interpolation the actual rank of the fresh directions can depend on the row, and nuisance coordinates may be poorly conditioned or arbitrarily large.
  I [sample a bounded set of columns](#pilot) for the relevant spans and take the intensity of the Bernoulli marks between two support thresholds.
  The interpolation uses only the actual ranks, with derivatives tested on the requested subspaces.

The [scope of the extra constraints](#changes) retains the menu restriction on postselected changes.

<a id="statement"></a>
## The two prescriptions

Use the [Hermitian arrays and realizations](Yin_C_F0621_v1.md#statement), including (L-off), (D-trunc), arbitrary coupling and \(Q(s)\) injective.
Let \(M_z\) be the \(p\)-square numerator there, strictly expanding at generic levels, with active noise and inequivalent to a constant tuple over \(F=\mathbb C(z)\).
Suppose the active colors of \(M_z\) satisfy [condition (1)](Yin_C_F0561_v1.md#statement), with the signs of \(M_z\) at generic evaluations.
It suffices to work on a deterministic subsequence with that condition.
The estimates hold on compact sets of regular levels, with the [finite further exclusions](#transport) for a fixed initial compact set.

Take \(A\) to be the [physical pencil](Yin_C_F0624_v1.md#pencil) \(\mathcal H=H_0\oplus Q_b^*\oplus Q_b^*\), of order \(a=D_0\), or the analogous pencil with a fixed number of the extra copies.
The two orientations use \(A_j^+=A_j\) on \(W_j\) and \(A_j^-=A_j^{\mathsf T}\) on \(W_j^{\mathsf T}=\overline{W_j}\), with the drift transposed too.
Use the [ordinary sites and available sources](Yin_C_F0626_v1.md#statement) of that argument, with \(T\) omitted, \(O=T^c\) and \(V_0\subseteq O\setminus A_{\rm res}\) available.
Write \(\mathcal J_+=\sum_j\operatorname{ran}W_{j,O,T}\), \(\mathcal J_-=\overline{\mathcal J_+}\), with the [Gaussian enlargement](#gaussian) when using the full projection system.
Take fixed drive matrices \(B_\pm\) over \(F\) of height \(a\), widths \(h_\pm\ge1\), and the same \(b\) primary axes.
Use two lists of solutions of (1) in the cited argument.
Explicitly with \(W^+=W,\ W^-=\bar W\), the equations for \(1\le t\le b,\ 1\le\alpha\le h_\pm\) are
\[
        A^\pm(W^\pm)_{O,O}x^{\pm,t\alpha}
            \in f_t^\pm\otimes B_\pm e_\alpha+
                       (\mathcal J_\pm+\mathbb C^{S_\pm})^a .
\]
Here \(S_\pm\subseteq V_0\) are bounded missing sets, disjoint from the supports in the respective lists.
Each scalar list has bounded total support in the available sites and least stretch at least \(n^{-C}\) for fixed \(C\).
In particular use \(f_t,\bar f_t\) on the two sides for the **same** changing Hermitian edges.
The coefficient of axis \(t\) in the two linear maps is the same complex scalar, without conjugation of that scalar.
Only the entries of the increments are conjugated in the second list.
The two lists of sparse sources may even be chosen separately.
Write
\[
  X_i^\pm:\mathbb C^b\longrightarrow M_{a,h_\pm}(\mathbb C),\qquad
  d_\pm=a h_\pm
\]
for the corresponding site maps.
On each side take the space \(\mathcal T_\pm\) of [the algebraic construction (3)](Yin_C_F0626_v1.md#algebra).
It contains the lifted matrices \(v w^{\mathsf T}B_+\) on the first side and \(w v^{\mathsf T} B_-\) on the second, with compatible lifts as there.

For \(s_0\) arbitrary common homogeneous linear scalar conditions and at most \(m_0\) deleted axes take
\[
                          b\ge d_++d_-+s_0+m_0 .
\]
Then for any fixed \(\epsilon,\eta>0\), almost surely eventually on each of the regular compact sets, the simultaneous map \((X_i^+,X_i^-)\) restricted to the surviving directions admits a right inverse on \(\mathcal T_+\oplus\mathcal T_-\) of norm at most \(e^{\epsilon n}\) off fewer than \(\eta n\) sites.
The [explicit precision](#precision) below also permits \(\exp(2^{20}(\log n)^3)\).
The quantifiers are uniform in the same data as in the one-orientation test.
The exceptional sites may depend on the member, level, lists and common conditions.
A fixed finite number of eligible menus of common conditions or deletions can be tested on the same sites by decreasing \(\eta\).
No assumption on the norms of the auxiliary coordinates or on the rate of \(k/n\rightarrow0\) is used.

For example, take one marked letter \(d\) on the primary axes and \(B_+=A_d,\ B_-=A_d^{\mathsf T}\) with \(h_+=h_-=a\).
In site order the increment maps on the physical channels are
\[
        \beta(y)=\sum_{\ell=1}^b y_\ell f_\ell\otimes A_d,\qquad
        \alpha(y)=\sum_{\ell=1}^b y_\ell\bar f_\ell^{\mathsf T}\otimes A_d .
\]
Disjoint nonempty groups of changing edges with the [candidate differences (2)](Yin_C_F0441_v1.md#statement) on available sites give least stretch at least \(1/(3n)\) for these scalar lists when each changed edge is used once with sign \(1\) or \(-1\).
For the full inverse responses to the primary changes, the two outputs on a second site are
\[
     \pi_i Z_t\beta(y),\qquad \big(\alpha(y)Z_t I_i\big)^{\mathsf T}
\]
in [the notation of the derivative test](Yin_C_F0624_v1.md#derivative), where \(t\) there denotes the chosen member.
One may prescribe the first output zero and the second \(w v^{\mathsf T}A_d^{\mathsf T}\), so
\[
                          \alpha(y)Z_t I_i=(A_d v) w^{\mathsf T}.        \tag{1}
\]
One may also prescribe the first \(v w^{\mathsf T} A_d\) and the second zero.
This includes all linear combinations on the respective lifted targets.
The pairing \(w^{\mathsf T}A_dv=w_c^{\mathsf T}M_d v_c\) from [the one-sided lifts](Yin_C_F0626_v1.md#statement) shows that the targets include nonzero responses for every active \(M_d\).
It does not prescribe arbitrary matrices on the auxiliary square.

<a id="argument"></a>
<a id="notation"></a>
## Notation for the proof

In each orientation stack all columns on each site into \(x_i^\pm\in\mathbb C^{D_\pm}\), \(D_\pm=b d_\pm\), and let \(H^\pm\) be the corresponding repeated tuple with coefficients \(H_j^\pm\).
Write
\[
    \mathcal P_\pm=\mathcal T_\pm^b,\qquad
    \mathcal Q_\pm=\sum_{j>0}H_j^\pm\mathcal P_\pm .
\]
The two spaces in each pair have equal dimension and \(H_0^\pm\mathcal P_\pm\subseteq\mathcal Q_\pm\).
For the drift use [the noise span calculation (4)](Yin_C_F0626_v1.md#algebra).
For equality of dimensions the amplified input space in (3) there is invariant under the normalized algebra and the image at the invertible substitution is precisely the amplified span of all coefficients there.
Indeed the matrix units in [the normalized generators (11)](Yin_C_F0623_v1.md#active) give one inclusion, and the substitution itself gives the other.
Take the corresponding copies and action row space in that calculation.
Use fixed bases for these pairs with bounded changes on the chosen compact set.
If both targets are zero, the assertion is vacuous.

An important extra property is that **every simple quotient of the restriction** \(H_j^+:\mathcal P_+\to\mathcal Q_+\) is equivalent by two channel changes to \(M_z\).
Here a simple quotient means a strict diagonal tuple arising by taking an equal-dimension invariant pair as kernel.
Use the [amplified algebra](Yin_C_F0424_v1.md#flag) at a common substitution.
The input module of the restriction is generated by the range of the idempotent selecting the nonconstant factor, by construction of \(\mathcal V\) in [the one-sided test](Yin_C_F0626_v1.md#algebra).
Its image on a nonzero quotient cannot vanish.
The other simple factors come from constant blocks on which that idempotent acts by zero.
For an explicit justification of the use of simple types, an irreducible representation of the finite-dimensional image algebra must occur in the original flag.
Otherwise [simultaneous density](Yin_C_F0490_v1.md#density) would give an element acting by identity there and by zero on every original simple type.
A sufficiently high power would vanish in the original faithful representation, a contradiction.
Isomorphism of normalized simple representations is two-sided equivalence of the tuples by [the matrix unit argument](Yin_C_F0623_v1.md#active).
All these assertions specialize off finitely many levels by choosing bases of words, excluding drops in the finite ranks and keeping the corresponding identities.
On the other orientation the distinguished simple type is \(M_z^{\mathsf T}\).

In the following limit arguments write \(L\simeq L'\) for matrices of dimensions \(O(n)\) whose difference has rank \(o(n)\) up to an operator norm error \(e^{-c n}\) for some fixed \(c>0\).
The positive exponent can decrease finitely many times, as specified by taking fractions of the preceding exponent.
The estimates apply along sequences of putative violations.
A matrix is called tight in singular values when
\[
       \lim_{K\to\infty}\limsup_n
               n^{-1}\#\{j:s_j^\downarrow>K\}=0 .
\]
Sums and products of fixed length preserve tightness by singular value inequalities.
Any tight sequence can be cut at \(n\), changing rank by \(o(n)\).
Thus these operations on tight matrices respect \(\simeq\), even without a norm bound on the discarded parts.
When inverse singular laws are tight as well, use inverse repairs, raising singular values below \(1/n\) to \(1/n\), with arbitrary singular bases at zero.
Changing any such repair costs rank \(o(n)\).
All assertions in this notation can be read by first testing for a fixed positive fraction of exceptional singular values and then decreasing the fraction countably.
We use this convention also for conclusions simultaneous over sublists and subsets.

<a id="row"></a>
## The joint scalar test

We first show that for every fixed \(a_1>0\) and any prescribed polynomial-size list of sequences \((p_i)_{i=1}^n\) of unit phases, there is a fixed \(\beta>0\) such that, almost surely eventually, for every pair of rows \(\rho,\sigma\),
\[
 \#\left\{i\in O:
          |\rho x_i^+ +p_i\sigma x_i^-|
        \ge e^{-a_1 n}
           \max(\|\rho|_{\mathcal P_+}\|,\|\sigma|_{\mathcal P_-}\|)\right\}
                                      \ \ge\ \beta n .                 \tag{2}
\]
The list may also use independent data, or for each of its entries the data incident to one prescribed site.
For the latter option use independent records on the unordered pairs carrying the original entries, allowing independent additional data.
The latter case will only require one sequence per site and color.
The event concerns actual samples of the original laws.
The proof gives a uniform eventually positive lower fraction along any sequence being tested in the argument below.
If only the resulting pathwise positive fraction is used, one can take all the subsequent statistical tests at countably many fixed lower fractions.

Suppose along a subsequence that the displayed count is \(o(n)\).
Normalize the maximum to one and take the first restriction norm equal to one, exchanging the orientations if necessary.
In particular \(\mathcal P_+\ne0\).
The [single orientation scalar bound (5)](Yin_C_F0626_v1.md#linear) handles \(\sigma=0\).
Let \(P\) be the tuple \(H^+\) restricted from \(\mathcal P_+\) to \(\mathcal Q_+\), with a fixed choice of bases.
Write \(s\) for the row of \(\rho\) on this input space.
It has norm above and below by positive constants after the basis change.
The key is to transfer **sources in this restricted tuple** into **arbitrary sources for the full second tuple**.
Neither \(\rho\) on the rest of the first space nor \(\sigma\) on the second is required to be bounded.

<a id="balanced"></a>
### A normalized realization on the second side

For the second tuple with nonzero row \(\sigma\), take the smallest equal row pair containing that observation on its input side, as in [the row pair calculation](Yin_C_F0622_v1.md#statement).
Here work numerically at the given level and take bases depending on \(\sigma\).
Write \(V_j\) for the induced square tuple of some order \(v\), and \(t\) for the resulting scalar row.
We can keep \(V_j,t\), the substitution and its inverse bounded uniformly in the level and the observation.
Every limit of these choices is still minimal with respect to the limiting row.

To verify this let \(U\) denote an invertible substitution of auxiliary order \(l_0\) for the full second tuple and use all normalized generators \(U^{-1}(H_j^-\otimes E_{kl})\).
Use the transposed substitution when appropriate.
The algebra contains all \(I\otimes E_{kl}\).
The span of the orbit of \(\sigma\) under the blocks of these words is precisely the input row space of the smallest pair.
Indeed amplifying an equal pair identifies its output row space with the input row space multiplied by \(U^{-1}\).
Conversely an invariant amplified row space splits over the matrix units, and its product with \(U^{-1}\) splits too.
For the latter assertion, if \(V'\) denotes the unamplified input row space, then a row \(y\in(V'\otimes\mathbb C^{1\times l_0})U^{-1}\) has \(y(H_j^-\otimes E_{kl})\) in the amplified input space for all \(j,k,l\).
This says precisely that each component belongs to the single row preimage under all coefficients.
The converse follows by multiplying by the substitution.
Thus the orbit describes the pair.

Choose the input basis by maximum absolute volume among the block rows of the orbit of \(\sigma\) through a fixed list of words spanning the algebra.
Include the empty word.
Each candidate has coordinates bounded by one and the row \(t\) has bounded coordinates.
Words times one more generator, also with an intervening \(I\otimes E_{kl}\) to multiply specified blocks, are bounded combinations of the list by a fixed algebra basis over the field and the finite exclusions.
Hence the normalized generators on the new amplified input coordinates are bounded.
For the output row basis take a maximum-volume subset of the component rows obtained by applying \(U^{-1}\) to the amplified input basis.
Then the inverse substitution on the new coordinates is bounded.
So are the coefficient matrices, since applying any coefficient to those component rows gives bounded coordinates by the generator bounds.
This bounds the substitution too.
After passing to fixed dimensions and fixed pivot choices, the finite orbit of \(t\) still includes every coordinate row by the very choice of input basis.
This holds in the limit because the inverse substitution and the generators converge.
Hence the limiting tuple is observable in the sense that no nonzero proper equal pair of input and output subspaces has its input part contained in the kernel of \(t\).
Indeed a pair of this kind would give an invariant amplified input space annihilated by every orbit row.
The full input is excluded too, since \(t\ne0\).
Equivalently the coefficient images of every nonzero subspace of \(\ker t\) span a space of strictly larger dimension.

Each simple factor of a limiting \(V\) belongs to the list of simple types of the full second tuple at the limiting regular level.
Indeed every word relation of the original image algebra at that level extends to relations at nearby levels by expressing the finitely many words involved in a fixed independent word basis.
These relations hold on the induced representations and pass to the limit.
Apply the faithful representation argument above.
Thus these types are either constant or the strict transpose \(M_z^{\mathsf T}\).

<a id="observability"></a>
### Testing the observed inverse on localized sources

Write \(P(W)\) for the first restricted pencil and \(V(\bar W)\) for the second induced pencil, using bars on the input entries alone.
Both have tight singular laws and inverse repairs with tight singular laws, also on a fixed finite collection of deterministic principal complements with sizes of positive limiting fraction.
We may cut diagonal values of modulus above one to zero, at rank cost \(o(n)\).
For the assertions use [weak singular convergence](Yin_C_F0397_v1.md#weak) and [free injectivity for nonshrunk tuples](Yin_C_F0385_v15.md#statement).
Every limiting tuple has an invertible substitution, and rescaling all noises by a fixed nonzero common factor preserves that property.
Uniformity over the compact closures at each fixed order follows by restricting inputs off the singular directions of the zero-diagonal matrices above three and using finite coefficient nets.
The lost ranks are \(o(n)\) by the same convergence.
Equivalently pass to convergent coefficient subsequences and use the singular comparison there, imposing the tests at a countable dense list first.
The discarded diagonal and high ranges work also when selecting the coefficients using the sample.

Write \(G_+,G_-\) for inverse repairs on the two full matrices.
For all sets \(H\) of at most \(\lambda_0 n\) sites, with fixed sufficiently small \(0<\lambda_0<1/(2D_-)\), the maps
\[
                         t (G_-)_{:,H}                                 \tag{3}
\]
have at most \(o(n)\) column singular values below any positive threshold tending to zero.
Here \(t\) operates independently at all sites.
Equivalently the right inverses of their adjoints on all but \(o(n)\) directions can be chosen tight, in the singular value convention above.
To be precise, at each fixed positive rank allowance there is a fixed positive lower threshold, uniformly eventually.

Here are details for this assertion.
The stacked noise maps of \(V\) together with \(t\) are jointly bounded below, by strict expansion on \(\ker t\) in every limit.
For any sufficiently small fixed \(\xi>0\) the horizontal concatenation
\[
                 [\,\bar W_{j,F_1^c,F_1}\,]_{j=1}^g
                     \quad (|F_1|\le\xi n)
\]
has tight inverse singular values on its column side, uniformly over \(F_1\).
Use the [multiple-copy rectangle argument](Yin_C_F0583_v1.md#source) on its adjoint.
The fixed threshold at each rank allowance follows by taking that allowance fixed in the copied row estimate there.

If (3) fails, take the indicated small singular subspace and map it by \((G_-)_{:,H}\).
After losing \(o(n)\) repair directions and restricting away from the high directions of the inputs we obtain an isometry \(Y\) of width at least \(\delta n\), \(\delta>0\), with
\[
   \|(V Y)_{H^c}\|+\|tY\|=o(1).
\]
Here and below equations use the input arrays suppressed from the notation for the pencils.
In obtaining this isometry, restrict also off a sufficiently small fixed fraction of singular directions where the map \(G_-\) has stretch too small.
This leaves a fixed positive fraction with a fixed lower bound before orthonormalization.
Pass to a limiting tuple and row on the compact family.
The isometry can be projected into copies of the limiting \(\ker t\) with an \(o(1)\) error and the same residual at the limiting tuple.
Indeed the high directions of all inputs have been excluded in every channel, also after a constant channel map.
The limit passage uses these bounds.

For fixed small \(\xi\), all but \(\xi n/2\) ordinary site blocks of this isometry off \(H\) have Hilbert–Schmidt norm \(o(1)\), in the sense that the \(\lceil\xi n/2\rceil\)-th largest tends to zero.
Use the [two-type vector test](Yin_C_F0494_v1.md#statement) on the limiting \(\ker t\) with the observation there zero, both types identical and all output rows retained off \(H\).
Its strict inequalities hold by the strict expansion just proved on this domain, and the noise has zero joint kernel there.
Use [the extra erased columns](Yin_C_F0495_v1.md#omissions) on \(H\), also omitting the \(o(n)\) large diagonal sites if necessary.
Take the observation fraction in that vector test to be any fixed positive fraction, and its detected site count sufficiently small in terms of \(\xi\).
This fixes a positive allowance for \(|H|/n\).
The vector test on the retained rows, before the inverse-row bound, applies directly.
If a positive fixed lower bound on that many site norms persisted, a standard complex Gaussian combination of the columns would exceed half that lower bound in vector norm at a fixed positive fraction of sites with positive probability, by the second and fourth moment argument of [the vector test](Yin_C_F0623_v1.md#spread).
The expected squared residual is \(o(n)\), a contradiction by Markov and that test.
To use deterministic vector tests for a sample-dependent limit, take successively finer finite nets on the compact limits in each dimension and apply the tests at their centers.
Take \(t\) as part of the compact data and project \(Y\) to the kernel at the net center before restricting to retained rows.
The projections depend continuously on the nonvanishing rows.
The resulting perturbations of the maps on the high-direction complements change the residual on unit combinations by at most a constant times the perturbation.
Indeed every site-coordinate column of \(Y\) in a fixed channel lies in the retained right singular spaces of every input, and channel combinations preserve these linear conditions.
In particular one can make the squared Hilbert–Schmidt cost divided by \(n\) arbitrarily small for each fixed lower bound being tested on the site norms.
For the erasure allowance specifically one needs uniformity before choosing the lower bound on the site norms.
The input count in the vector test is a fixed fraction and the test is homogeneous.
The compact argument for fixed positive tolerances can use the same erasure fraction by the uniform rank margins on \(\ker t\) in [the cap and rank proof](Yin_C_F0494_v1.md#cap).
In detail the stacked noise lower bound on \(\ker t\) is uniform, and the smallest required nonzero singular value of the horizontal concatenation of the coefficient images on any fixed-dimensional isometry in \(\ker t\) is uniformly positive at the required strictly larger rank by compactness.
Those are the coefficient margins in the fixed-dimensional cap reduction and projected rank bound.
One may therefore fix the erasure allowance first and use successively finer finite nets afterward.

Keep \(F_1\) consisting of these exceptional sites, the omitted diagonal sites and \(H\), of size below \(\xi n\) after choosing \(\lambda_0\) small.
The squared mass of \(Y\) off \(F_1\) is \(o(n)\).
Apply the tall rectangle to the stacked noise images of \(Y_{F_1}\).
Their squared mass is bounded below by a positive multiple of \(n\) by the joint lower bound and the observation estimate, and their operator norm is bounded.
Thus the squared output mass off \(F_1\) is bounded below by a positive multiple of \(n\), even after discarding \(o(n)\) output dimensions.
Indeed the low singular directions of the rectangle can cost an arbitrarily small fixed fraction of the input mass by the operator bound.
But one may discard the high left directions of all the inputs restricted to \(F_1^c\), so the output there has norm \(o(\sqrt n)\) in Hilbert–Schmidt norm by the residual and the small mass off \(F_1\).
This contradiction proves (3).
The case \(\ker t=0\) needs only its direct lower bound.

<a id="transport"></a>
### Transporting sources by exposing rows of just the first equation

Fix a small lower fraction \(\lambda>0\) below \(\lambda_0/20\).
Use the [one-orientation proof of (5)](Yin_C_F0626_v1.md#linear) with \(\lambda/4\) in place of its observed fraction.
This gives the lower threshold there with fewer than \(\lambda n/3\) exceptions, uniformly for each row nonzero on \(\mathcal P_+\).
Indeed if there are this many small sites one uses a subset of the specified observed fraction in the vector test there.
For precision about exceptional levels, start with a compact region for the algebra and (3), take \(\lambda\) small in terms of its constants and use compact subsets excluding also the finite exceptions from this test at that fraction.
Compare [the allowed dependence on the fraction](Yin_C_F0622_v1.md#statement).
Countable exhaustion gives full planar measure.
Take \(\lambda\) small enough for the deterministic partition used below, which requires only \(\lambda_0\).

For every \(H\) of size between \(\lambda n\) and \(\lambda_0 n\) we claim
\[
           s(G_+)_{:,H}\simeq \mathsf p\,t(G_-)_{:,H} D_H,\qquad
                   \mathsf p=\operatorname{diag}(p_i),                \tag{4}
\]
with \(D_H\) tight.
If the phases use one site we first work with \(H\) missing that site.
Discarding its rows and columns elsewhere costs bounded rank.
Write \(u\) for the order of \(P\).

Extend both solutions to \([n]\) by zero.
Form the subspace \(\mathcal L_H\) of scalar vectors as follows.

* Take every \(\mathsf p\,\sigma x^-\) subject to the second equation only outside \(H\cup T\) and the bounded sparse supports and missing equations.
  Allow arbitrary omitted range corrections on the retained rows.
  The input on \(H\) is free apart from the retained equations, and its observation on \(H\) is **kept**.
* Add the axes on \(T\) and on the \(o(n)\) exceptional sites in the failure of (2).

This subspace is specified without entries internal to \(H\), given the sets and the fixed number of channel and observation parameters.
Its orthogonal complement projection \(E_H\) is rational in the real and imaginary parts of these parameters with degrees polynomial in \(n\), on polynomially many rank strata.
For example represent the allowed inputs and correction coefficients by the kernel projection for the retained equations and then project onto the range of its observed columns and the extra axes.
Use \(I-L^\dagger L\) for the kernel projection and the analogous range projection.
For rational \(L\) with common denominator, use the leading coefficients in the positive regularization formula for \(L^\dagger\) by adjugates and the rank of \(L\).
The number of such operations is bounded.
None of these expressions requires a lower bound for a nonzero minor.
Moreover,
\[
   \mathcal L_H \ \subseteq\
       \operatorname{ran}(\mathsf p\,t(G_-)_{:,H})
                         +\text{a space of dimension }o(n).             \tag{5}
\]
Indeed applying the row pair maps gives exact equations for \(V\) with sources on \(H\), plus sources in at most \(O(1+|T|)\) dimensions.
Inverse repairs add at most \(o(n)\) more dimensions and include the free kernels.
The use of large channel changes here is purely algebraic.

The failure of (2) implies \(\|E_H\rho x^+\|\le\sqrt n e^{-a_1 n}\).
I claim that
\[
                             E_H s(G_+)_{:,H}\simeq0 .                  \tag{6}
\]
Suppose at least \(\gamma n\) singular values exceed \(e^{-a_1 n/8}\), for some fixed \(\gamma>0\).
Choose \(J_1\subseteq H\cap O\) of size at most \(\lambda' n\), where \(\lambda'\) is a sufficiently small fixed fraction chosen after the interpolation degree.
It avoids all bounded sources and missing sites.
Choose it as in [the fresh column selection](Yin_C_F0626_v1.md#rectangle), now sampling only inside this \(H\).
The strengthened scalar test above and the noise span give at least a fixed positive multiple of \(n\) eligible sites in \(H\) for each row in the test (8) there.
Thus the same sampling and deletion argument gives a span
\[
      \mathcal B=\sum_{l\in J_1,j>0}\mathbb C H_j^+x_l^+
              \supseteq\mathcal Q_+,\qquad r=\dim\mathcal B>0 ,
\]
with both count conditions of [the independent row test](Yin_C_F0626_v1.md#fresh) in an isomorphic coordinate projection \(\pi\) on this span.
Use the coefficient images of the basis of \(\mathcal P_+\), including drift, for the derivative list.
For fixed sets expose everything except the rectangle from \(I=(H\cap O)\setminus J_1\) to \(J_1\) and its reflections.
The directions of the fresh entries in the first equation are just the indicated first-orientation list.
There is no conditioning on success of any of the preceding tests.

Retain the first equations off \(H\cup T\) in full and those on \(I\) after multiplication by a full rank \(N\) with kernel \(\mathcal B\).
Allow arbitrary sources on the bounded sites and omitted range coefficients as before.
Use no equations on \(J_1\).
In the projected equations drop the fresh term, which vanishes for this witness.
The retained system is old, with \(N\) a fixed number of parameters.
Its solution space in all input and source variables has dimension at most
\[
                              r |I|+O(D_+|J_1|)+o(n).
\]
In fact the first full matrix has nullity \(o(n)\) as in [the variable count](Yin_C_F0626_v1.md#variables).
Deleting the columns on \(J_1\) for the rank estimate costs \(D_+|J_1|\), after which the retained rows are the indicated projections of the actual rows.
Omitted ranges and sites and bounded supports cost \(o(n)\).

In this old solution space, with zero variation on \(J_1\), we have the following directions.
Apply \((G_+)_{:,H}\) in the restricted system and embed the result in the copies of \(\mathcal P_+\).
Restrict the source off the repair error, losing \(o(n)\) dimensions, and require vanishing of the result on \(T\cup J_1\), losing at most \(u(|T|+|J_1|)\).
These directions solve the old equations homogeneously.
Indeed they give zero outputs off \(H\), and their outputs on \(I\) belong to \(\mathcal Q_+\) and are killed by \(N\).
The image under \(E_H\rho\) still has at least \(\gamma n/2\) singular values above \(e^{-a_1 n/8}\) in the source parameters.
Choose \(m=\lfloor\gamma n/3\rfloor\) coordinate rows of this observation with a right inverse costing at most \(e^{a_1 n/6}\) in those parameters.
To see this take a maximum absolute determinant on \(m\) rows of the isometry of the first \(m\) left singular vectors.
Every other row has coordinates bounded by one in them by Cramer's rule, so the stretch of the selected square is at least \(1/n\).
Use the \(m\) selected singular directions to obtain the asserted inverse.

Set these \(m\) equations on \(E_H\rho x^+\) exactly to zero.
This costs at most \(e^{-a_1 n/2}\) in the lifted input, since the repaired inverse costs at most \(n\), with bounded channel embeddings.
The fresh columns are unchanged.
In particular the projected outputs on \(I\) in coordinates \(\pi\) still agree with the fresh sums up to combinations of the designated derivative directions with coefficients at most \(e^{-a_1 n/3}\).
This follows either from the restricted output or from the polynomial ordinary norm bound.
No application of the unrestricted row to an approximate solution is needed after making this exact adjustment.

These \(m\) equations are independent on the old solution space by their right inverse.
Use one pivot minor in all the old equations including these rows.
The coefficients after elimination are rational of polynomial degree in a fixed number of parameters, including \(\rho,\sigma,N\) and their conjugates as necessary, and **linear** in the remaining complex input and source variables.
There are at most \(r|I|-\gamma n/4\) such variables for small enough \(\lambda'\).
One can duplicate the \(J_1\) variables in the fresh lists and count them with conjugates separately.

Apply [the simultaneous table bound](Yin_C_F0626_v1.md#adaptive) and [the interpolation rank comparison](Yin_C_F0626_v1.md#rank) with \(\kappa=a_1/32\).
For clarity the word lower bound on log rank is
\((|I|-3\delta n)\log\binom{L+r}{r}-C n\)
and the upper bound is
\((r|I|-\gamma n/4)\log L+C' n+O_L(\log n)\).
The changed polynomial degrees in the fixed parameters cost only the last term.
The fixed constants \(C,C'\) are independent of \(L\) once \(\lambda'\) is chosen sufficiently small after \(L\).
All set choices and scalar pivots cost at most \(e^{C'' n}\), independently of \(L\), and the list of phases costs a polynomial.
Choose \(3\delta D_+<\gamma/8\) and the fixed conditional probability exponent larger than \(C''+2\), then \(L\) large and \(\lambda'\) small.
The bounds contradict each other, excluding the witnesses almost surely eventually.
Use any fixed positive rational \(\gamma\).
In particular the exponent of (6) does not depend on \(\gamma\).
This proves (6).

By (5) and (6) we may project \(s(G_+)_{:,H}\) onto the range on the right in (5) up to \(\simeq\).
For this inference project first off that range and note that the image of \(\mathcal L_H\) then has dimension \(o(n)\).
Use (3) and the inverse with singular values cut below \(1/n\) to get (4), with tight \(D_H\).
Finally use [the subset comparison after (9)](Yin_C_F0583_v1.md#transfer).
Partition the sites into finitely many nearly equal deterministic cells of fraction between \(10\lambda\) and \(\lambda_0/2\).
Comparison of (4) on a cell and any subset of size at least \(\lambda n\) by (3) makes every disjoint off-diagonal cut of \(D_H\) negligible up to \(\simeq\).
Smaller column sets can be enlarged disjointly after splitting the row set into halves.
The [disjoint pivot estimate](Yin_C_F0414_v2.md#pivot), also for rectangular blocks as in that comparison, gives one site diagonal tight \(D\) with
\[
                         sG_+\simeq\mathsf p\,tG_- D .                 \tag{7}
\]
Tightness of a diagonal replacement follows by singular comparison with the original matrix.
All discarded ranks are sublinear, with fixed positive exponents left in the norm estimates.

<a id="inputs"></a>
### Transporting inputs

Use [the Schur lifts](Yin_C_F0583_v1.md#lifts) on each cell and pair of cells \(H\).
Deleting one phase site from these deterministic choices costs bounded rank and leaves that site's entries available in the exposed data.
With \(I=H^c\), put
\[
  U_P=\binom{-J_P P_{I,H}}{I_H},\qquad
             P_e=P_{H,H}-P_{H,I}J_P P_{I,H},
\]
where \(J_P\) is the inverse repair on \(I\) and \(I_H\) denotes the identity.
Use the same notation for \(V\).
Write \(A_e,B_e\) for the inverse repairs of \(P_e,V_e\).
These are tight along with the Schur matrices since the full and complementary matrices and their inverse repairs are tight.
Indeed block elimination after the complementary repair is by tight matrices with tight inverses, and all repairs cost rank \(o(n)\).
Thus \(G_{+,:,H}\) agrees with \(U_P A_e\) up to rank \(o(n)\), and likewise \(G_{-,:,H}\) with \(U_V B_e\).
Setting \(R_H=B_e(D|_H)A_e^{-1}\) gives a tight matrix with
\[
      sU_P\simeq \mathsf p\,t U_V R_H,\qquad V_e R_H\simeq (D|_H)P_e .  \tag{8}
\]

Here there is a direct way to prescribe a family for \(R_H\) independent of the inside entries.
Put \(F=\mathsf p\,tU_V\).
By (3) and the lift formula, \(F\) has tight left inverses modulo rank \(o(n)\).
Thus for sufficiently small \(c>0\) the first equation of (8) gives
\[
                 R_H \simeq
          (F^*F+e^{-cn}I)^{-1}F^*sU_P=:\widehat R_H .                  \tag{9}
\]
Indeed the filter on the right costs at most \(e^{cn/2}\), and its product with \(F\) differs from the identity by at most \(n^2 e^{-cn}\) on singular values above \(1/n\).
Use \(c\) smaller than half the exponent in (8).
Now replace the complementary inverse repairs by the actual Moore–Penrose inverses in this expression and in the two Schur matrices.
This changes each of the results by rank \(o(n)\) by the rank inequality for products and the inverse difference formula, regardless of the norms on the changed directions.
Use the same symbol \(\widehat R_H\) for the result.
The second equation of (8) therefore holds with this choice and with the new Schur matrices.
For clarity, multiplying an exponentially small error by any of these matrices is harmless in \(\simeq\), as each differs from a matrix of norm at most a polynomial by rank \(o(n)\).
The formula is now rational of polynomial degree in a fixed number of parameters on polynomially many rank strata.
One may even take \(P_j,V_j,s,t\) themselves as parameters.

We give details on the disjoint cuts because the induced tuple can have a common noise kernel.
Suppose a disjoint cut has at least \(\gamma n\) singular values of \(\widehat R_H\) above \(e^{-c' n}\) for fixed \(\gamma>0\) and \(c'>0\) sufficiently small compared with the exponents now available in (8), (9).
By [the three-set selection](Yin_C_F0583_v1.md#diagonal) there are disjoint \(J,K,L\subseteq H\) with the \(J,K\) cut retaining a fixed positive fraction of this count above a constant times that threshold, and \(L\) of a small fixed positive fraction with \(u|L|\) below one quarter of the retained count.
This selection is deterministic by existence of a successful mask.
For fixed sets let \(\Pi\) be the orthogonal projection off the row space of \((P_e)_{L,K}\).
On \(L,K\) multiply the second equation of (8) by \(\Pi\) on the right, removing the arbitrary \(D|_H\).
With \(Y=(\widehat R_H)_{J,K}\Pi\) one gets
\[
              \left(\sum_{j>0}\overline W_{j,L,J}\otimes V_j\right)Y
                              +J_0\simeq0 .                           \tag{10}
\]
All of \(Y,J_0,\Pi\) are specified as rational families in the above parameters independently of this rectangle and its reflections.
The term \(J_0\) contains the Schur translations and the terms on columns outside \(J\).
No reflection is in those rows.
The projection uses only \(L,K\) and the complementary data.

The rows in \(H\) of the first equation of (8) give \(tY\simeq0\) because \(J,K\) are disjoint.
Since the stack of \(t,V_j\) for \(j>0\) is bounded below, the vertical stack of the noise images of \(Y\) must still have a fixed positive fraction above \(e^{-2c'n}\).
For some output channel the corresponding vertical stack over the colors has such a count above \(e^{-3c'n}\), reducing the fraction by a fixed factor.
This follows by stacking rank approximations if every channel failed.
Use [the independent rectangle bound (13)](Yin_C_F0583_v1.md#random) on this channel in (10), with loss \(c'\).
Here \(4c'\) is smaller than the available error exponents.
The same proof applies to the present rational families.
After the two filters there, all entries have polynomial degree in \(n\) in a fixed number of real parameters, with denominators nonzero on the relevant rank strata.
For the sign count one can work on each rational expression where its denominators are nonzero and enlarge the domain to that open set, since the two filters enforce the needed bounds there.
The mesh \(e^{-2c'n}\) thus still costs \(e^{O(n)}\) representatives.
The row distance failure \(2^n o(1)^{c_0 n}\) for fixed \(c_0>0\) pays also for every set choice and the phase lists.
The norm test on off-diagonal rectangles follows almost surely from the total second moments and Markov's inequality at \(n^3\).
This contradicts (10) at every fixed positive fraction.
All exponents can be fixed independently of those fractions.

Consequently [the disjoint pivot argument and assembly (15)–(16)](Yin_C_F0583_v1.md#diagonal) give a tight site diagonal \(R\).
In detail the diagonal replacement \(R^{[H]}\) obeys
\[
           (G_-)_{H,H}(D|_H)\simeq R^{[H]}(G_+)_{H,H}.
\]
Restriction from a pair to either cell and multiplication by the repaired inverse of the rightmost square identifies the diagonal replacements up to \(\simeq\).
The off-diagonal blocks of the same identity on the pairs now give \(G_-D\simeq R G_+\).
Using the full inverse repairs and (7) gives
\[
                  V(\bar W) R\simeq D P(W),\qquad
                         s\simeq\mathsf p\, t R .                       \tag{11}
\]

<a id="graph"></a>
### What the limiting site maps imply on a simple quotient

Pass to convergent coefficient subsequences.
Use the limiting empirical distribution of the tight \(R_i,D_i,p_i\), and also the joint limit at three distinct uniformly sampled sites with the ordered pseudovariances \(\rho_{il,j}=n\mathbb E W_{j,il}^2\) for their edges.
The three site data have product marginal law, since sampling without replacement differs from independent sampling by \(O(1/n)\).
The edge data need not be independent.
In the following equations the symbols for coefficients and site values denote their limits.
Equation (11) gives almost surely
\[
 \begin{split}
       V_0 R_i&=D_i P_0,\qquad s=p_i t R_i,\\
       V_j R_l&=\rho_{il,j}D_i P_j,\qquad
                 (1-|\rho_{il,j}|^2)\|D_iP_j\|^2=0
                                    \quad(j>0).                        \tag{12}
 \end{split}
\]

Here is justification of the use of squared errors in (12).
Restrict both the domain and range of (11) to the sites on which both maps are bounded by a fixed continuity cutoff.
Use [the truncation and concentration proof (8)](Yin_C_F0561_v1.md#old) for the off-diagonal inputs.
After a rank \(o(n)\) change their squared singular values are uniformly integrable for the empirical measures along the chosen sequence.
Indeed the truncated normalized squared Hilbert–Schmidt norms tend to one by that concentration with identity maps and the discarded expectation bound.
The weak singular laws still converge to the absolute semicircle law, which has second moment one.
The diagonal after removing entries above one has squared mass \(o(n)\) by (D-trunc) and bounded concentration.
Bounded products and finite sums preserve this uniform integrability, by singular value inequalities.
Thus \(\simeq0\) on the restricted difference implies squared Hilbert–Schmidt norm \(o(n)\).
For the off-diagonal squared norms apply the same concentration proof with bounded site maps on either side and with both orientations of each edge.
The two-sided Bernstein estimate uses exactly the same bound on each unordered pair and variance sum there.
Fixed-accuracy nets also cover these maps and the coefficient matrices with \(e^{O(n)}\) elements, allowing arbitrary selection and site masks.
The untruncated expectation for each ordered edge, multiplied by \(n\), is
\[
      \sum_{j>0}\left(\|V_j R_l-\rho_{il,j}D_iP_j\|_{\rm HS}^2+
                          (1-|\rho_{il,j}|^2)\|D_iP_j\|_{\rm HS}^2\right).
\]
Here the conjugate letter occurs on the left.
Independence and centering across colors give the sum.
Passing through continuity cutoffs tending to infinity proves (12).

Take a block upper triangular strict flag of the limiting \(V\) and the last diagonal block for which the corresponding components of \(R_i,D_i\) are nonzero with positive probability.
Such a block exists since \(s\ne0\).
Use \(C_j\) for this strict tuple and \(R_i',D_i'\) for these components.
They satisfy the drift and noise equations of (12) with \(C_j\) on the left.
For almost every pair of site maps,
\[
       P_j\ker R_l'\subseteq\ker D_i',\qquad
             C_j\operatorname{ran}R_l'\subseteq\operatorname{ran}D_i'
                          \quad (j>0).
\]
Indeed when the modulus of the pseudovariance is below one both matrix products vanish.
These inclusions involve only the maps, so the pair law for them is product.
For each fixed typical \(i\) the inclusions therefore hold on the essential spans over \(l\) of the kernels and of the ranges.
Those deterministic spans contain the corresponding subspaces at almost every \(i\) as well.
Equivalently define an essential span by the range of the expectation of the orthogonal projection.
Thus the inclusions hold also with \(l=i\), and for the drift directly by (12).

Since \(P\) has an invertible substitution, dimension comparison on \(\ker R_i'\) gives \(\operatorname{rank}D_i'\le\operatorname{rank}R_i'\).
Strict expansion of \(C\) on the image gives the reverse inequality, with strictness if the image is nonzero and proper.
Both maps therefore vanish or both are onto.
If \(C\) has no noise then \(D_i' P_j=0\) for every \(j>0\), impossible because the noise images span the full output of \(P\).
Otherwise a nonzero noise of \(C\) and a positive probability of surjective \(R_l'\) force \(D_i'\), hence both maps, onto almost surely.

For almost every pair the row space of \(R_l'\) equals the span of the rows of \(D_i'P_j\) over \(j>0\).
Indeed the noise of \(C\) has zero joint kernel by [strict expansion](Yin_C_F0424_v1.md#pairs), and each pair of corresponding products is either proportional by a unit scalar or both zero.
Product law now makes the kernel of \(R_l'\) a fixed space \(E\).
The coefficient span \(P E\) including drift lies in \(\ker D_i'\), of the same dimension as \(E\).
Hence \(P E=\ker D_i'\) is fixed too.
On the quotient we have invertible maps into the two spaces of \(C\).
The quotient is strict.
Otherwise take a nonzero proper equal subpair there and restrict the maps to it.
The same essential-span argument on the restricted ranges with the drift equation gives an image of its input of strictly larger required output dimension under \(C\), contradicting the equal dimensions.
By [the generating idempotent](#notation), the quotient is equivalent to \(M_z\) at the limiting regular level.

The following distinction is needed because \(V\) may have constant factors.
Write \(A'_j\) for the quotient, \(U_i,L_i\) for the invertible maps after quotienting.
For each active color the equations are \(C_j U_l=\rho_{il,j}L_i A'_j\), with unit phases, and inactive sets coincide.
Apply [the three-edge calculation](Yin_C_F0424_v1.md#triangles) to the limiting triple \(r,a,b\).
It gives
\[
      C_j U_r=\rho_{ar,j}\bar\rho_{ab,j}\rho_{rb,j} L_r A'_j.
\]
Reversing \(a,b\) conjugates the product, so it is a sign.
Together with the drift this gives equivalence to a signed \(M_z\).
This excludes a constant simple type of \(V\).
Indeed each such type and each pattern of signs can agree only at finitely many levels, excluded at the start.
For strict tuples of the same order the intertwining equations are linear and every nonzero pair is invertible.
If all the requisite rank minors vanished identically, a nonzero rational pair would give equivalence to a constant tuple over \(F\), contrary to hypothesis.
A constant type here comes from a strict flag of a fixed complex constant tuple, so it has a fixed complex representative.

Consequently \(C\) is equivalent to \(M_z^{\mathsf T}\).
The quotient maps have bounded essential norms, since fixing one typical \(L_i\) bounds all \(U_l\) almost surely by the joint noise lower bound of \(C\), and fixing one \(U_l\) bounds the \(L_i\) by the full noise image span of \(A'\).
Use the fixed limiting block and quotient coordinates, taking any sections on the input and output quotient, on the finite site maps.
After changing to the two stated representatives, cut the resulting maps to zero beyond a bound strictly above the limiting essential bounds.
Their mean squared errors in [condition (3)](Yin_C_F0424_v1.md#statement) tend to zero by the limiting pair law and (12), and the mean squared output map norm has positive limit.
Use \(M_z^{\mathsf T}\) as coefficient tuple in that condition, and \(\bar\rho\) as the pseudovariances.
Transpose has the same compatible signs by inverting the intertwining pair and conjugating the phases in the minimum preserves the distance.
Thus (4) there contradicts the assumed separation.
The argument with orientations exchanged gives the same contradiction.

This proves (2).
For the deterministic positive fraction in (2), one may use [the selection of violating sequences](Yin_C_F0561_v1.md#dictionary).
If no fixed lower fraction works eventually almost surely, select at successively larger sizes violations at fractions decreasing to zero with a growing finite list of the preceding full-probability estimates at fixed rational tolerances.
Each selection is possible by positive probability of infinitely many failures at that fraction.
The sequence then satisfies exactly the estimates just used.
The fraction may be chosen before specifying the laws of the extra one-site phase data.
Otherwise do this selection across those choices, since the conditional tests were uniform in the exposed phases and their failures are summable for each such choice.
Every existence test with the stated finite-dimensional parameters can use [the real quantifier elimination convention](Yin_C_F0583_v1.md#convention).

<a id="fresh"></a>
## Fresh rows for both orientations

Put \(D_*=D_++D_-\), \(d_*=d_++d_-\) in this proof only, and use the simultaneous targets
\[
             \mathscr T=\mathcal P_+\oplus\mathcal P_-,\qquad
             \mathscr U=\mathcal Q_+\oplus\mathcal Q_- .
\]
Let \(\mathcal U_0\) be the fixed list of coefficient images of the individual basis vectors of the two target spaces in \(\mathscr T\), including the drift, acting in their respective orientations.
Use the union of the two bases padded by zero.
Each coefficient image lies in \(\mathscr U\).
Use \(\kappa=\epsilon/16\) and take \(0<a_1<\kappa/16\) in (2).

The following selectors are internal to the proof of the prescription.
The prescribed changes in the derivative test may use a different mark construction.
We need independent marks in **each** color and nonzero candidate differences on all but \(o(n^2)\) positions.
Here are details allowing the intensity to be chosen arbitrarily large but fixed.

Take the good positions and the weighted pair \((U,V)\) of [the squared difference sampling (5)](Yin_C_F0441_v1.md#sampling), separately for every color.
For the normalized entry law \(\mu\), let \(K(y,\cdot)\) select the farther of \(U,V\) from \(y\), resolving ties measurably.
Its distance is at least \(1/(2n)\) and \(K(y,\cdot)\le C n u_n^2\mu\) uniformly in \(y\), by the two endpoint bounds there.
For fixed \(\Lambda_*>0\) and \(p_*=\Lambda_*/n\) we may choose a probability law \(\nu\) solving
\[
                         (1-p_*)\nu+p_*\nu K=\mu .
\]
Indeed use the convergent signed series
\((1-p_*)^{-1}\sum_{a\ge0}(-p_* /(1-p_*))^a\mu K^a\).
It has mass one and the absolute sum of the positive-order terms is bounded by \(O(\Lambda_* u_n^2)\mu\), giving positivity for large \(n\).
Choose candidates \(y,y'\) by \(\nu,K(y,\cdot)\) and use the second with probability \(p_*\), independently.
For each of a finite list \(0<\Lambda\le\Lambda_*\) we may realize this same mark as the union of a Bernoulli selector of probability \(\Lambda/n\) and an independent forced mark of probability
\((p_*-\Lambda/n)/(1-\Lambda/n)\).
For simultaneous use, condition each such pair on its union being the common mark.
Only the marginal construction with one chosen intensity will be used in a probability bound.
At each such intensity almost surely eventually the forced marks use \(o(n)\) positions per row uniformly, by binomial tails.
All constructions are independent between distinct unordered pairs and colors, respecting reflection.
At discarded positions retain the original value and use zero increment.
Auxiliary records of an actual edge experiment can be coupled by their conditional laws at the original realized entries, independently between edges.
Only records away from the fresh rectangle will be needed.

Let \(d_{il,j}\) denote the second candidate minus the first, conjugated in the reverse orientation.
Use (2) for the at most \(gn\) lists \(p_l=\bar d_{il,j}/d_{il,j}\), setting phases arbitrarily to one at missing positions.
These depend on only one site's data.
On all but \(o(n)\) rows each color has only \(o(n)\) missing positions.
For these rows define, with \(x_l=(x_l^+,x_l^-)\),
\[
             b_{il,j}=
             (d_{il,j}H_j^+x_l^+,\ \bar d_{il,j} H_j^-x_l^-).
\]
For every output row \(\lambda=(\lambda_+,\lambda_-)\) we have
\[
    \#\{l\in O:\max_{j>0}|\lambda b_{il,j}|
             \ge e^{-2a_1 n}\max_{u\in\mathcal U_0}|\lambda u|\}
                                                    \ge \beta_1 n       \tag{13}
\]
for a fixed \(\beta_1>0\).
Indeed apply (2) to \((\lambda_+H_j^+,\lambda_-H_j^-)\) for a maximizing noise in restriction norm, then use \(|d_{il,j}|\ge1/(2n)\) and the bounded comparison with the drift from (4) of [the one-sided algebra](Yin_C_F0626_v1.md#algebra).
One can take \(\beta_1\) before the intensities.

Suppose at least \(\eta n\) sites violate the proposed right inverse bound.
As in [the exact correction argument (13)–(14)](Yin_C_F0626_v1.md#failure) take a common matrix \(C_0\) of \(s=s_0+m_0\) rows including the deletions and use \(X_i=(X_i^+,X_i^-)\).
On a chosen set \(S_1\) of \(\lfloor\tau n\rfloor\) such sites we can change \(X_i\) by quantities of norm at most \(C e^{-\epsilon n}\) in the target separately on each axis so that
\[
                            \rho_i X_i'=t_i C_0 .                       \tag{14}
\]
Here \(\rho_i\) equals one on a selected target basis vector \(v_i\).
The row \(\rho_i\) and the multipliers \(t_i\) can be arbitrarily large.
Choose \(\tau\) fixed sufficiently small compared with \(\beta_1,\eta\), excluding the bounded supports.
For sufficiently small fixed \(\lambda_1>0\), select \(J_1\) of size \(\lfloor\lambda_1 n\rfloor\) disjoint from \(S_1\), the bounded supports and \(T\).
The sampling in [the fresh column selection](Yin_C_F0626_v1.md#rectangle) works simultaneously for the \(n\) rows in (13) where it applies, at a further polynomial cost in the hyperplane count.
Thus a fixed positive fraction \(\alpha_0 n\) of sites in \(J_1\) still pass (13) for every row functional, with threshold divided by two.
Here the fraction \(\alpha_0\) may depend on \(\lambda_1\).
Every choice of index sets will be covered by the probability estimate.

<a id="pilot"></a>
### Testing the spans using a common sample of columns

Unlike a single orientation, the lists \(b_{il,j}\) have different spans at different rows.
For \(i\in I=O\setminus J_1\) satisfying the preceding test let \(r_i(\alpha)\) be the minimum dimension of their span on the columns \(l\in J_1\) remaining after deleting at most \(\lfloor\alpha n\rfloor\) sites.
Use all colors in the definition and the actual candidate differences before any forced marks are fixed.
Choose \(\delta>0\) sufficiently small compared with \(\tau/D_*\).
Take \(N_1>D_*/\delta\) consecutive intervals of decreasing fixed fractions
\[
               \alpha_0/4>\alpha_1>\alpha_2>\cdots>\alpha_{N_1+1}>0 ,
\]
where each \(\alpha_{a+1}\) can be made arbitrarily small after \(\alpha_a\).
For at least one adjacent pair \(\alpha=\alpha_a,\ \alpha'=\alpha_{a+1}\), all but \(\delta n\) of the tested rows have \(r_i(\alpha)=r_i(\alpha')\).
Indeed the telescoping sum of the increments is at most \(D_*\) per row.
For each such row take a minimizing deletion at \(\alpha'\) and denote the remaining span by \(\mathcal B_i\), of dimension \(r_i\).
It contains \(\mathscr U\) by (13) on the sample and annihilators.
Every row functional nonzero on \(\mathcal B_i\) is nonzero on these remaining coefficients at more than \(\lfloor\alpha n\rfloor-\lfloor\alpha'n\rfloor\) sites.
Otherwise further deletion would lower \(r_i(\alpha)\).
Use \(\alpha'<\alpha/4\).

There is one ordered sample of \(K_0\) columns of \(J_1\), with \(K_0\) fixed, that spans exactly \(\mathcal B_i\) in all but another \(\delta n\) rows among these.
For this take independent uniform draws.
For one row the probability of hitting its deleted set is at most \(2K_0\alpha'/\lambda_1\).
Until that event or full span, the chance of increasing dimension is at least \(\alpha/3\), by a functional annihilating the current proper span.
For example divide the trials into \(D_*\) consecutive groups and require an increase in each group as long as needed.
The chance of failure without hitting a deleted site is at most \(D_*(1-\alpha/3)^{\lfloor K_0/D_*\rfloor}\).
Choose \(K_0\) first to make this less than \(\delta/4\), then \(\alpha'\) small enough.
Expectation proves the assertion.
There are only \(n^{K_0}\) sample choices.
There is no enumeration of the deleted sites per row.

Let \(I_1\) denote the retained rows, so \(|I\setminus I_1|\le3\delta n\) for large \(n\).
For \(i\in I_1\) take a coordinate projection \(\pi_i\) isomorphic on \(\mathcal B_i\).
If \(B_i^0\) has all the sampled columns and colors, then
\[
                L_i=B_i^0(\pi_i B_i^0)^\dagger,\qquad
                N_i=\pi_i^\perp (I-L_i\pi_i)
\]
give the graph map and a full row rank annihilator of \(\mathcal B_i\).
Here \(\pi_i^\perp\) extracts the complementary coordinates.
In these formulas \(I\) inside parentheses is the identity.
Use the full row rank inverse formula for \((\pi_i B_i^0)^\dagger\).
These maps are rational in the level, the \(K_0\) common input columns \(x_l\) and their conjugates, with bounded degrees depending only on the fixed channel dimensions and coefficient charts.
In particular no choice of \(r_i\) individual columns at **each** row is needed.
The lists \(r_i,\pi_i\) cost \(e^{O(n)}\) with exponent independent of \(K_0\) and the interpolation degree.

<a id="tables"></a>
### Interpolation for fixed lists and for adaptive lists

For the selected interval use one intensity \(\Lambda\) large in terms of \(\alpha\) and the fixed interpolation requirements, before making \(\alpha'\) small.
Use the largest of the finitely many intensities as \(\Lambda_*\).
Expose all candidates and the forced marks for this intensity on \(I\) to \(J_1\), leaving the independent selectors.
Write \(\mathcal F_i\) for the unforced good pairs \((l,j)\) there.
For fixed sets the other entries of the arrays are exposed, apart from the reflections of the selectors.
Form the projected fresh sum
\[
                 Z_i=\sum_{(l,j)\in\mathcal F_i}
                         \chi_{il,j}\,\pi_i b_{il,j} ,
                   \qquad \mathbb P(\chi_{il,j}=1)=\Lambda/n .          \tag{15}
\]
The two count requirements in [the independent row proof](Yin_C_F0626_v1.md#fresh) hold for this list and \(\pi_i\mathcal U_0\), with count fraction at least \(\alpha/3\) for large sizes and threshold \(e^{-2a_1n}/2\).
They follow from the preceding span test, (13) on \(J_1\), and loss of \(o(n)\) forced positions.
At most \(g\alpha'n\) terms in (15) have \(b_{il,j}\notin\mathcal B_i\).
We require the latter terms to be absent in every copy used at a good interpolation row.

Fix \(L\) and \(M_i=\binom{L+r_i}{r_i}\).
For fixed lists take \(M_i\) independent copies in (15), the determinant \(\Delta_i\) of the monomial rows through degree \(L\), and the derivatives in the indicated directions separately at each copy.
For every fixed \(q_0>0\) choose \(\Lambda\) large and \(\alpha'\) small so that the probability of the following event at any such row is at least \(1-q_0\).
\[
 \Delta_i\ne0,\qquad
 |\partial^\nu\Delta_i|
     \le e^{(\kappa/2)n|\nu|}|\Delta_i|
                        \quad(0<|\nu|\le L M_i),\qquad
 \chi_{il,j} N_i b_{il,j}=0
                  \ \text{in all copies at all unforced positions}.   \tag{16}
\]
In this display the restrictions are the ones before using any entries of the fresh selectors.

To check this, run the cube proof of [the two polynomial estimates (9)](Yin_C_F0626_v1.md#fresh) with exponent \(\kappa/2\).
For a frozen row functional and group there are at least \(c_\alpha n\) qualifying coefficients except with probability \(o(1)\), by the same uniform grouping.
For a nonzero test take the minimum modulus among the qualifying nonzero coefficients.
For a derivative test the lower threshold is the one above times the modulus of that functional on the derivative direction.
Among the qualifying coefficients a quarter have the same real or imaginary signed component above half the indicated modulus bound.
Condition on all others.
For an interval shorter than this half-bound in that component the sets of selectors giving the event form an antichain, since changing a strict subset to a superset increases that component by at least the half-bound.
The conditional probability is at most the maximum point mass of a binomial with at least \(c_\alpha n/4\) trials of probability \(\Lambda/n\).
Indeed conditioning on the count gives a uniform subset of that size, and a uniform permutation chain meets an antichain at most once.
The maximum is \(O((c_\alpha\Lambda)^{-1/2})\) for large \(n\) by the binomial formula and Stirling's bound.
The zero and derivative comparisons use such intervals since \(2a_1<\kappa/2\).
The number of groups, all cube powers and subsequent inductions on degree and on the number of copies are fixed.
Thus the failure probabilities for the first two tests in (16) can be made smaller than \(q_0/2\).
The last costs at most \(M_i g\alpha'\Lambda\) by a union bound, giving the assertion.

We need the uniform version for lists depending on the selectors.
For any prescribed \(A_*>0\) the probability is at most \(e^{-A_* n}\) that for some admissible lists at least \(\delta n\) rows fail (16) with exponent \(\kappa\) in place of \(\kappa/2\).
Here \(L,\delta,A_*\) are fixed before a sufficiently small upper bound on \(\lambda_1\).
The two thresholds \(\alpha,\alpha'\), \(K_0\) and the intensity can be chosen afterwards.

In detail apply [the separated polynomial products](Yin_C_F0626_v1.md#adaptive) with a large fixed number \(R_0\) of independent tables per indicated bad row.
Keep the same lower count of words designating a bad table at each chosen row, with the exponent \(A_*+1\) after the row set choice.
Select each witness using just the designated tables.
The chance that all remaining tables satisfy (16) for this witness is at least \((1-q_0)^{R_0 n}\), which we take above \(e^{-n}\) by choosing \(q_0\) small after \(R_0\).
Take \(R_0\) sufficiently large first for the resulting word packing to have at least \(e^{2n}\) words at mutual distance at least \(\lfloor\delta n\rfloor/4\).
The comparison polynomials of that argument are
\[
   P_i=|\Delta_i|^2,\qquad
   Q_i=\mu+\sum_{0<|\nu|\le LM_i}
              e^{-3\kappa n|\nu|/2}|\partial^\nu\Delta_i|^2
         +\mu'\sum_{\text{copies},(l,j)\in\mathcal F_i}
                                    \|\chi_{il,j}N_i b_{il,j}\|^2 .
\]
Use positive real variables \(\mu,\mu'\).
For each word witness take \(\mu\) sufficiently small and \(\mu'\) sufficiently large to make \(Q_i\le e^{-\kappa n/3}P_i\) on the other tables and \(P_i\le e^{-\kappa n/2} Q_i\) on the designated ones.
Only finitely many strict positive residuals need to be covered in the latter comparison.
Clear the same positive denominators in both expressions.
Multiplying \(Q_i\) on designated tables and \(P_i\) on all other tables gives independent polynomials for the retained words by the diagonal dominance comparison there.
The number of real parameters outside the fixed list is \(O(D_*\lambda_1 n)\) from \(x_l\) and their conjugates in \(J_1\).
The total degree in those parameters is \(C_{L,R_0}n\), independently of the intensities and the two thresholds.
The graph denominators involve only the fixed list, as the sampled columns can be counted separately among those fixed parameters.
Their total degree is polynomial in \(n\), contributing \(O_{K_0,L,R_0}(\log n)\) to the log count.
The binomial bound for the other parameters gives log count below \(n\) for sufficiently small \(\lambda_1\).
This contradiction proves the uniform version.
In particular no factor exponential in \(n K_0\) has been used.

<a id="rank"></a>
### Exact complementary equations and rank comparison

For each fixed choice of the sets, intensity, sample indices, \(r_i,\pi_i\) and \(I_1\), expose the old data as above.
These discrete choices cost at most \(e^{C_1 n+o(n)}\), where \(C_1\) is independent of \(L\) and of the intensities.
Let \(\mathbb H\) denote the stacked full pencil of both orientations.
Write \(\mathbb H^0_{I,J_1}\) for its cross coefficients using the first candidates except for forced marks, and the unchanged entries where there are no selectors.
Then at each \(i\in I_1\) the old quantity is
\[
           z_i^0=\big(F_*-\mathbb H_{I,I}x_I
                              -\mathbb H^0_{I,J_1}x_{J_1}\big)_i ,     \tag{17}
\]
where \(F_*\) allows arbitrary coefficients on the omitted columns in both orientations and arbitrary values on the bounded sites.
For a true solution this is \(\sum_{\mathcal F_i}\chi_{il,j}b_{il,j}\).
The relaxation will require this equality on \(I_1\), the count and span conditions, the availability of the correction (14), and the rank bounds below from old data.
We need not require equations on \(I\setminus I_1\) or \(J_1\).

Suppose for some old data the conditional probability of these witnesses including the ordinary norm and rank tests is at least \(e^{-A n}\), with \(A>C_1+3\) fixed.
Sample \(M_i\) copies of the fresh selectors independently per row of \(I_1\).
Every word selecting one copy per row has the same success probability.
The [uniform estimate](#tables) with \(A_*=A+2\) gives a table having that estimate and at least \(e^{-(A+1)n}\prod_{i\in I_1}M_i\) successful words.
For each such word and one witness keep the good interpolation rows \(I_0\subseteq I_1\).
They omit at most \(\delta n\) further rows.
At these rows (16) with exponent \(\kappa\) implies exactly
\[
                  N_i z_i^0=0,\qquad \pi_i z_i^0=Z_i .                 \tag{18}
\]
The first equations still hold after changing \(x_I\) in (14) since \(N_i\) kills all the coefficient images of \(\mathscr T\), including the drift, separately on both sides.
The second then hold up to sums of the directions in \(\pi_i\mathcal U_0\) with coefficients at most \(e^{-\epsilon n/2}\) in modulus.
Only \(\mathbb H_{I,I}\) is applied to the changes, so [the ordinary polynomial bound](Yin_C_F0523_v1.md#proof) suffices.
No graph inverse is applied to an error.

Count old complex variables using the first equations in (18).
Their coefficient matrix on \(x_I\) has rank at least
\[
          \sum_{i\in I_0}(D_*-r_i)
                         -D_*(|T|+|J_1|)-o(n).
\]
Indeed the full pencil has nullity \(o(n)\) by the same uniform weak singular comparison used in [the one-sided rank bound](Yin_C_F0626_v1.md#variables).
Delete the indicated input sites and apply the surjective row projections \(N_i\) on the retained rows.
For the conditional event impose these rank bounds with a sufficiently small fixed multiple of \(n\) in place of \(o(n)\), for every required subset of \(I_1\).
They involve the exposed \(\mathbb H_{I,I}\) and witness parameters alone.
Use a rank minor, dropping any further equations.
All its columns avoid the target coordinates in the adapted input basis.
In the resulting expressions for pivot variables none of the local target coordinates occurs.
Now solve (14) for the \(b\) coordinates along \(v_i\) at each changed site, introducing \(d_*-1+s\) variables there.
In addition to the fresh columns and the fixed list of parameters, this leaves at most
\[
       \sum_{i\in I_0}r_i+D_*|I\setminus I_0|+D_*|J_1|
               +o(n)-(b-d_*+1-s)|S_1|
                          \ \le\ \sum_{i\in I_0}r_i-\tfrac12\tau n      \tag{19}
\]
old complex variables, using \(b-d_*+1-s\ge1\).
In (19) we used the actual \(o(n)\) rank and omitted source losses.
For the conditional argument the total loss in their place can be bounded by \(\tau n/16\) at sufficiently small fixed allowances.
Use \(4D_*\delta<\tau/16\) and then \(D_*\lambda_1<\tau/16\).
Cramer's rule with the graph denominators cleared gives rational expressions in the fixed list of polynomial degree in \(n\), of bounded degree independent of \(L\) in the old variables, without their conjugates.
The cross columns are counted separately also where they occur in (17).
This elimination remains linear before (14) because the graph maps depend only on the fixed sample parameters.

Keep a common choice of \(I_0\), the pivots and basis directions among the successful words at cost \(e^{C_2 n}\), with \(C_2\) independent of \(L\).
The minor uses subsets of rows and columns in lists of length \(O(n)\).
Pass to distinct restrictions on \(I_0\), losing at most \(\prod_{i\in I_1\setminus I_0}M_i\), and then to distance at least \(\delta n\) at cost at most \(2^n(\max_i M_i)^{\lceil\delta n\rceil}\).
The log count left is at least
\[
              \left(\sum_{i\in I_0} r_i-2D_*\delta n\right)\log L-C_3 n
\]
for large \(n\), with \(C_3\) independent of \(L\).
Use [the weighted cardinal polynomials (12)](Yin_C_F0626_v1.md#weights) for the table in each row with its own dimension \(r_i\), evaluated at \(\pi_i z_i^0\) after correction.
Take the product for the labels of each retained word and clear the common denominators.
By (18) and the directional errors, the same comparison (11) there gives nonzero diagonal and off-diagonal ratios at most \(e^{-4\kappa\delta n^2}\) in the evaluation matrix on the witnesses.
It has full rank.

The three monomial counts of [the one-orientation proof](Yin_C_F0626_v1.md#rank) apply.
The old complex variables of (19) occur through degree at most \(C_4 L n\) with \(C_4\) independent of \(L\), by the complex squares in the interpolation formulas.
The \(O(D_*\lambda_1 n)\) cross variables and conjugates occur through degree \(C_L n\), with \(C_L\) independent of the later choice of the sample size \(K_0\).
The \(K_0\) sample columns themselves can be counted in the fixed list, along with the common constraints and chart data.
Their degrees after all denominators are cleared are polynomial in \(n\).
The log rank is therefore at most
\[
           \left(\sum_{i\in I_0}r_i-\tfrac12\tau n\right)\log L+
                      C_5 n+O_{K_0,L}(\log n)
\]
for \(C_5\) independent of \(L\) once \(\lambda_1\) is sufficiently small after \(L\).
This contradicts the lower bound.

To summarize the order, fix \(\tau,\delta,A\) and the rank allowance, then \(L\), then \(\lambda_1\) for the two monomial comparisons.
Afterwards take the support fractions, sample sizes and intensities as in [the common sample](#pilot) and [the row bounds](#tables).
The uniform comparison with \(R_0\) extra tables only needs \(R_0\) in terms of \(\delta,A_*\), so its probability requirement on \(q_0\) can be fixed in advance.
The union over choices against \(e^{-A n}\) is summable.
The common input estimates hold eventually almost surely and require no specified rate in this union.
For a given coupling across sizes extend by the per-size samplings conditionally at the given original data.
The asserted prescription concerns the original data alone, so it follows under that coupling.
This proves the [simultaneous target assertion](#statement) subject to the preceding inputs.

<a id="precision"></a>
### A fixed subexponential precision

Put \(h_n=(\log n)^3\).
The argument permits \(\epsilon n=2^{20}h_n,\ \kappa n=2^{16}h_n,\ a_1 n=2^{10}h_n\).
Use norm error \(e^{-c h_n}\) with fixed \(c>0\) throughout \(\simeq\).
Every product there costs at most polynomial factors after dropping rank \(o(n)\), so a fixed fraction of a positive exponent still suffices.
In (6) the fresh derivative exponent becomes \(32h_n\), sufficient even after halving for the [one-sided threshold](Yin_C_F0626_v1.md#precision) \(e^{-2h_n}\).
The disjoint pivot estimates cost polynomial factors by the determinant test in [the source comparison](Yin_C_F0583_v1.md#transfer).
In (9) use regularization \(e^{-c h_n}\) with the same fractional choice of exponent.
In (10) the [independent rectangle proof](Yin_C_F0583_v1.md#random) now has mesh \(e^{-2c'h_n}\), still costing at most \(e^{O(n)}\), and the volume upper bound is \(\exp(-c_1 n h_n+O(n\log n))\) for some \(c_1>0\).
In (16) the derivative comparison has \(2a_1n<\kappa n/2\) with gap tending to infinity.
Each of the interpolation rank tests and their adaptive versions has off-diagonal ratios at most \(e^{-c_2 n h_n}\) for some \(c_2>0\), sufficient against all the fixed exponential counts.
No list length, degree or intensity needs to grow with \(n\).

<a id="changes"></a>
## Prescribed changes at the second sites

The extension [for additional vanishing conditions (21)](Yin_C_F0626_v1.md#changes) works for the combined \(X_i\).
Take \(L_i'\subseteq O\setminus\{i\}\), \(|L_i'|\le k_1\) fixed, using primes to distinguish these sets from the graph maps.
Require in addition
\[
           Y_i y=0,\qquad
           Y_i=\sum_{\ell\in L_i'}D_{i\ell} X_\ell,
            \qquad b\ge d_*+s_0+m_0+s_1,                              \tag{20}
\]
where the displayed maps \(D_{i\ell}\) have \(s_1\) rows.
The support bound can be fixed after the width.
Allow prescribed families of assignments \(i\mapsto L_i'\) of cardinality at most \(e^{C_6 n}\) for a fixed \(C_6\), using fixed weights or data on the chosen edges, and fixed channel maps over the field.
It suffices that these coefficients for the selected rows be known in the exposed data when \(J_1\) avoids the supports, with rational dependence of bounded degree on the fixed chart parameters.
In particular candidate data on the chosen edges can be used, with full edge records independent across unordered pairs.
The assignment family must be prescribed before the fresh experiment, or covered by such a prescribed family.
The old data and any further frozen data must be jointly independent of the fresh entries.

Indeed choose \(S_1\) avoiding its own union of supports as in that proof, by an independent set in the directed neighbor graph ignoring orientation.
Every induced subgraph has average degree at most \(2k_1\), so keeping a vertex of degree at most \(2k_1\) and discarding its neighbors repeatedly gives a fixed positive fraction.
Reduce \(\tau\) so the union of \(S_1\) and its supports costs fewer than \(\beta_1 n/2\) sites and choose \(J_1\) outside that union.
In (14) add \(t_i' Y_i\) on the right, with \(s_1\) extra complex variables per changed site.
All \(Y_i\) are unchanged by the target correction.
After the linear elimination their expressions do not involve any of the solved target coordinates since those are confined to \(S_1\).
The gain per site in (19) is now \(b-d_*+1-s-s_1\ge1\), with unchanged degree bounds up to absolute factors for the fixed dimensions.
The log assignment cost \(C_6 n\) enters before choosing \(A,L\).
This proves (20).
The same averaging proof as for [the single orientation](Yin_C_F0626_v1.md#changes) gives the version with a fixed positive mass of failed alternatives under prescribed distributions independent of the arrays and candidate records.

In the notation of [the derivative test (3)](Yin_C_F0624_v1.md#derivative), let the change at \(i\) have row blocks \(u_\ell\) and column blocks \(v_{0,\ell}\) at \(\ell\in L_i'\), supported on the physical channels.
For the two marked drives in the statement, use the entries of
\[
               \sum_\ell u_\ell X_\ell^+ y,\qquad
               \sum_\ell v_{0,\ell}^{\mathsf T} X_\ell^- y
\]
as the rows of (20), with at most \(2a^2\) additional rows.
These are exactly \(u Z_t \beta(y)\) and \((\alpha(y) Z_t v_0)^{\mathsf T}\).
Thus (1) with zero first output gives all four requirements of (3) there, and interchanging orientations gives its transpose.
For a marked change of one color each nonzero block here is the corresponding coefficient times the oriented scalar difference.
The common constraints can include the forms \(\Gamma_t\) there and those for the transpose, even if they depend on the whole sample.
A single test is at one fixed member's solution list, with its own common constraints.
The conclusion allows the exceptional sites to vary with that member.

<a id="gaussian"></a>
### Applying the equations with the fixed Gaussian probes

For [the square system (1)](Yin_C_F0624_v1.md#pencil) take \(O_1=O\) or \(O_1=O\setminus A_{\rm res}\).
Use [the deterministic omitted interval and ordinary schedule](Yin_C_F0623_v1.md#certificates), with \(s_n=o(n)\) dominating \(pqk\) by a factor tending to infinity almost surely.
At every label with all widths at most \(s_n\), use initial columns of fixed independent full Gaussian arrays of width \(s_n\).
There are a bounded number of groups after separating the physical channels.
Keep \(U,V,S_w,S_\xi,T_w,T_\xi\) unmasked and restrict \(G_X,G_Y\) to \(O_1\).
Thus the required widths can be selected without a change of the pools.
All pools are independent of the original arrays.
Enlarge \(\mathcal J\) by their individual scalar columns on \(O\), extending the restricted columns by zero.
On the transpose side use \(\overline{\mathcal J}\) for the conjugate of this enlarged space.
Choose \(V_0\subseteq O\setminus A_{\rm res}\) using [the projection test](Yin_C_F0523_v1.md#proof) with this enlargement.
Indeed its dimension is \(o(n)\), so for \(r_n\) increasing sufficiently slowly the sum of the squared projection lengths excludes only \(o(n)\) coordinate vectors at threshold \(1/(2\sqrt{r_n})\).
Every vector supported on at most \(r_n\) remaining sites has projection norm at most half its norm.

Here are the changes in the proofs with this enlargement.

* In the stronger single-orientation observation used for (6) use [the Gaussian extension of the exterior and vector tests](Yin_C_F0623_v1.md#spread).
  In its first exterior range the masked columns vanish on the tested rows if \(O_1=O\setminus A_{\rm res}\), and only the unmasked columns need to be considered.
  In the second range the Gaussian columns on \(I\) there have the form \(G_1\) and \(P_{\rm mask}G_2\), where \(P_{\rm mask}\) removes at most \(|A_{\rm res}|=o(n)\) coordinates.
  For each unit vector of coefficients the resulting Gaussian has covariance at least \(P_{\rm mask}/n\) and at most \(I_I/n\).
  The projected operator \(\pi_{\mathcal E^\perp} P_I\) in that proof still has a fixed positive fraction of its singular values bounded below after this coordinate removal, by rank comparison.
  Thus the two Gaussian tail bounds on each net vector hold uniformly by comparison of the covariance eigenvalues, and the same net and set counts apply.
  For the upper vector test one may omit \(A_{\rm res}\) too, treating the Gaussian columns on the remaining rows as in the omitted-column argument there.
  The extra missing rows have size \(o(n)\) and the masked and unmasked columns now have identical laws on the tested rows.
  These adjustments preserve the recurrence and the extraction of the sparse forces in [the one-sided proof](Yin_C_F0626_v1.md#linear).
* In (5), (6), (17) and (19) the enlarged correction spaces use only \(O(s_n)=o(n)\) more variables or dimensions.
  With the site sets prescribed, the columns are exposed independently of the fresh entries.
  In particular the row-pair argument takes their channel images exactly, with no bound needed on the multipliers.
  The observability estimate (3) and the limiting calculation of (12) use the original full pencils and need no supplementary columns.

For a physical force \(\beta(e_\ell)\) supported on the available sites and corresponding to one primary axis, the physical coordinates of \(Z_t\beta(e_\ell)\) therefore obey the stated source equations on \(O\).
Here the inverse subscript refers to the member, and we take each column of that increment map.
Omitting the input sites \(T\) contributes the original omitted columns of the appropriate orientation.
The upper border \(UV^*\) contributes columns of \(U\), and the other supplementary inputs contribute columns of \(G_Y,S_w,S_\xi\) and fixed channel images thereof.
For the transposed response the corresponding forces are columns of \(\alpha^{\mathsf T}\), and the supplementary columns come from \(\bar V,\bar G_X,\bar T_w,\bar T_\xi\).
This follows by reading the physical equations of the square system and its ordinary transpose.
Thus the two products in (1) and (20) concern precisely those physical coordinates, with zero padding of the increments on the supplementary coordinates.
This assertion requires existence of the specified inverses and the sparse drive hypotheses at the tested member.
No bound on any inverse or on a singular rank stratum has been inserted.

<a id="example"></a>
### A check on the need for separation

Take real symmetric arrays with independent normalized Rademacher strict uppers, zero diagonals, and
\[
               Q=I,\qquad
               M_z=\begin{pmatrix} W_1-z & W_2\\ W_2 & I\end{pmatrix}.
\]
The numerator is strict because on a line with nonzero first coordinate the two noises give independent images, and on the second coordinate line the second noise and the drift do.
It is inequivalent to constants since the determinant of \(M_2^{-1}M_0\) is \(z\), with \(M_j\) denoting the coefficients.
Condition (1) of [the separation test](Yin_C_F0561_v1.md#statement) fails with both signs positive and all phases one.
Use real sparse drives and \(B_\pm=A_1^\pm\).
At a nonreal level the full physical pencil is invertible since \(W_1-W_2^2\) is selfadjoint.
Take the full solutions and restrict to the ordinary sites, absorbing the omitted columns in the permitted ranges.
The two outputs on the first middle row and first middle action column agree for every primary combination, since the middle inverse \(M_z^{-1}\) equals its ordinary transpose and the forcing in that column is identical.
The prescription in (1) with \(v_c=w_c=e_1\) would give one on this entry and zero in the opposite orientation.
Thus even with \(k=0\) a conclusion dispensing with separation would fail for these full solution lists.

<a id="limits"></a>
## Scope of the conclusion

The simultaneous prescription gives the two oriented versions of [the derivative hypotheses](Yin_C_F0624_v1.md#derivative) on the same primary axes, subject to the separation of the strict numerator and the stated support menus.
The interpolation estimates use [the single-orientation result](Yin_C_F0626_v1.md#weights), including its weighted cardinal polynomial argument.

The allowed logarithm of the number of support assignments is \(O(n)\).
Arbitrary postselection of \(k_1\) neighbors separately at each of a positive fraction of sites can instead cost order \(n\log n\).
The present argument does not bound that cost, nor does it choose the same exceptional set for unrelated solution lists at the different members of a second-star experiment.
It also gives no claim when the separation fails.
Passing from the conditional derivative estimates to the first inverse terms and the [singular-size convergence question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) remains separate.

## Current assessment

[Selected decision](#decision-joint-reviewed)

## Assessment history

### Decision joint-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T16:17 |
| status | open |
| reason | The two-orientation prescription, its transfer argument and the conditional interpolation estimates await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Simultaneous responses](#statement) | Both prescribed orientations using the same scalar coefficients under separation, including the precision, extensions and example. |
| argument | [Normalized actions and transfer](#argument) | Whole proof, from the two target spaces through the simultaneous interpolation and applications. |
| support | [Scalar observation](#row) | Transfer through the normalized row pair and the obstruction from a signed strict quotient. |
| support | [Varying spans](#pilot) | A bounded sample of columns and the count with independent selectors. |
| support | [Extra rows](#changes) | Prescribed assignments, weighted estimate and application to the square projection system. |
| dependency | [the derivative hypotheses](Yin_C_F0624_v1.md#derivative) | Use of both targets on common primary axes. |
| dependency | [the one-sided lifts](Yin_C_F0626_v1.md#statement) | Equations, available sites, input lists and earlier prescription. |
| dependency | [the separation test](Yin_C_F0561_v1.md#statement) | The precise two-sign separation for the nonconstant numerator. |
| dependency | [Hermitian arrays and realizations](Yin_C_F0621_v1.md#statement) | Model and meaning of the singular evaluation. |
| dependency | [the square system (1)](Yin_C_F0624_v1.md#pencil) | Physical coefficients, source slots and changes with three fixed dimensions. |
| dependency | [the one-sided algebra](Yin_C_F0626_v1.md#algebra) | Lifted targets, transpose conventions and drift inclusion. |
| dependency | [candidate differences (2)](Yin_C_F0441_v1.md#statement) | Sparse primary difference bound. |
| dependency | [the matrix unit argument](Yin_C_F0623_v1.md#active) | Matrix-unit argument and type of the selected factor. |
| dependency | [amplified algebra](Yin_C_F0424_v1.md#flag) | Amplified invariant spaces and irreducibility. |
| dependency | [simultaneous density](Yin_C_F0490_v1.md#density) | Simultaneous prescription of inequivalent simple factors. |
| dependency | [the one-sided proof](Yin_C_F0626_v1.md#linear) | Sparse source estimate and version with a fixed smaller positive observation fraction. |
| dependency | [the allowed dependence on the fraction](Yin_C_F0622_v1.md#statement) | Minimal equal pairs and finite exclusions for a fixed fraction. |
| dependency | [weak singular convergence](Yin_C_F0397_v1.md#weak) | Uniform singular estimates after finite nets. |
| dependency | [free injectivity for nonshrunk tuples](Yin_C_F0385_v15.md#statement) | Free kernel criterion only. |
| dependency | [multiple-copy rectangle argument](Yin_C_F0583_v1.md#source) | Tall rectangles on small fractions and tight restrictions. |
| dependency | [two-type vector test](Yin_C_F0494_v1.md#statement) | Vector estimate with strict expansion on the kernel of an observation. |
| dependency | [the extra erased columns](Yin_C_F0495_v1.md#omissions) | Free columns on erased sites. |
| dependency | [the Gaussian extension of the exterior and vector tests](Yin_C_F0623_v1.md#spread) | Gaussian columns, site visibility and recurrence. |
| dependency | [the cap and rank proof](Yin_C_F0494_v1.md#cap) | Uniform margins and choice of the erasure fraction. |
| dependency | [the fresh column selection](Yin_C_F0626_v1.md#rectangle) | Choice of cross sites and retained directions. |
| dependency | [the two polynomial estimates (9)](Yin_C_F0626_v1.md#fresh) | Zero and directional estimates on a resampled row. |
| dependency | [the one-sided rank bound](Yin_C_F0626_v1.md#variables) | Dimension and uniform rank estimates. |
| dependency | [the separated polynomial products](Yin_C_F0626_v1.md#adaptive) | Simultaneity in the cross lists by table comparison. |
| dependency | [the one-orientation proof](Yin_C_F0626_v1.md#rank) | Interpolation, elimination and monomial estimates. |
| dependency | [the source comparison](Yin_C_F0583_v1.md#transfer) | Subset comparison giving diagonal source maps. |
| dependency | [disjoint pivot estimate](Yin_C_F0414_v2.md#pivot) | Rectangular disjoint cuts and polynomial losses. |
| dependency | [the Schur lifts](Yin_C_F0583_v1.md#lifts) | Schur lifts off the exposed sites. |
| dependency | [the disjoint pivot argument and assembly (15)–(16)](Yin_C_F0583_v1.md#diagonal) | Three-set selection and assembly of a diagonal map. |
| dependency | [independent rectangle proof](Yin_C_F0583_v1.md#random) | Independent rectangle bounds with algebraic parameters. |
| dependency | [the truncation and concentration proof (8)](Yin_C_F0561_v1.md#old) | Uniform squared concentration after small-rank changes. |
| dependency | [strict expansion](Yin_C_F0424_v1.md#pairs) | Full span and common noise kernel on a strict factor. |
| dependency | [the three-edge calculation](Yin_C_F0424_v1.md#triangles) | The sign from three ordered edges. |
| dependency | [condition (3)](Yin_C_F0424_v1.md#statement) | Conversion of the site comparison to a signed equivalence. |
| dependency | [the selection of violating sequences](Yin_C_F0561_v1.md#dictionary) | Deterministic choice of positive fractions. |
| dependency | [the real quantifier elimination convention](Yin_C_F0583_v1.md#convention) | Quantifiers and sets of witnesses. |
| dependency | [the squared difference sampling (5)](Yin_C_F0441_v1.md#sampling) | Endpoint density bounds and difference size for the candidate kernel. |
| dependency | [the exact correction argument (13)–(14)](Yin_C_F0626_v1.md#failure) | Correction only in target coordinates. |
| dependency | [the projection test](Yin_C_F0523_v1.md#proof) | Small projection on sparse vectors and the ordinary norm bound. |
| dependency | [the single-orientation result](Yin_C_F0626_v1.md#weights) | Weighted cardinal polynomials with directional derivatives only. |
| dependency | [one-sided threshold](Yin_C_F0626_v1.md#precision) | Precision in the original single-orientation test. |
| dependency | [the single orientation](Yin_C_F0626_v1.md#changes) | Extra homogeneous rows, counting and averaging. |
| dependency | [the deterministic omitted interval and ordinary schedule](Yin_C_F0623_v1.md#certificates) | Initial interval, widths and additional Gaussian choices. |
| support | [singular-size convergence question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of applications on singular samples. |

### Decision joint-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T16:33 |
| status | proved |
| reason | The transfer of sources followed by the transfer of inputs would yield a signed strict quotient under a failed scalar test. The uniform interpolation selects only a bounded common list for the changing spans. Independent inspection verified both steps, including the precision, prescribed assignments and Gaussian source lists. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Simultaneous responses](#statement) | Both prescribed orientations using the same scalar coefficients under separation, including the precision, extensions and example. |
| argument | [Normalized actions and transfer](#argument) | Whole proof, from the two target spaces through the simultaneous interpolation and applications. |
| support | [Scalar observation](#row) | Transfer through the normalized row pair and the obstruction from a signed strict quotient. |
| support | [Varying spans](#pilot) | A bounded sample of columns and the count with independent selectors. |
| support | [Extra rows](#changes) | Prescribed assignments, weighted estimate and application to the square projection system. |
| dependency | [the derivative hypotheses](Yin_C_F0624_v1.md#derivative) | Use of both targets on common primary axes. |
| dependency | [the one-sided lifts](Yin_C_F0626_v1.md#statement) | Equations, available sites, input lists and earlier prescription. |
| dependency | [the separation test](Yin_C_F0561_v1.md#statement) | The precise two-sign separation for the nonconstant numerator. |
| dependency | [Hermitian arrays and realizations](Yin_C_F0621_v1.md#statement) | Model and meaning of the singular evaluation. |
| dependency | [the square system (1)](Yin_C_F0624_v1.md#pencil) | Physical coefficients, source slots and changes with three fixed dimensions. |
| dependency | [the one-sided algebra](Yin_C_F0626_v1.md#algebra) | Lifted targets, transpose conventions and drift inclusion. |
| dependency | [candidate differences (2)](Yin_C_F0441_v1.md#statement) | Sparse primary difference bound. |
| dependency | [the matrix unit argument](Yin_C_F0623_v1.md#active) | Matrix-unit argument and type of the selected factor. |
| dependency | [amplified algebra](Yin_C_F0424_v1.md#flag) | Amplified invariant spaces and irreducibility. |
| dependency | [simultaneous density](Yin_C_F0490_v1.md#density) | Simultaneous prescription of inequivalent simple factors. |
| dependency | [the one-sided proof](Yin_C_F0626_v1.md#linear) | Sparse source estimate and version with a fixed smaller positive observation fraction. |
| dependency | [the allowed dependence on the fraction](Yin_C_F0622_v1.md#statement) | Minimal equal pairs and finite exclusions for a fixed fraction. |
| dependency | [weak singular convergence](Yin_C_F0397_v1.md#weak) | Uniform singular estimates after finite nets. |
| dependency | [free injectivity for nonshrunk tuples](Yin_C_F0385_v15.md#statement) | Free kernel criterion only. |
| dependency | [multiple-copy rectangle argument](Yin_C_F0583_v1.md#source) | Tall rectangles on small fractions and tight restrictions. |
| dependency | [two-type vector test](Yin_C_F0494_v1.md#statement) | Vector estimate with strict expansion on the kernel of an observation. |
| dependency | [the extra erased columns](Yin_C_F0495_v1.md#omissions) | Free columns on erased sites. |
| dependency | [the Gaussian extension of the exterior and vector tests](Yin_C_F0623_v1.md#spread) | Gaussian columns, site visibility and recurrence. |
| dependency | [the cap and rank proof](Yin_C_F0494_v1.md#cap) | Uniform margins and choice of the erasure fraction. |
| dependency | [the fresh column selection](Yin_C_F0626_v1.md#rectangle) | Choice of cross sites and retained directions. |
| dependency | [the two polynomial estimates (9)](Yin_C_F0626_v1.md#fresh) | Zero and directional estimates on a resampled row. |
| dependency | [the one-sided rank bound](Yin_C_F0626_v1.md#variables) | Dimension and uniform rank estimates. |
| dependency | [the separated polynomial products](Yin_C_F0626_v1.md#adaptive) | Simultaneity in the cross lists by table comparison. |
| dependency | [the one-orientation proof](Yin_C_F0626_v1.md#rank) | Interpolation, elimination and monomial estimates. |
| dependency | [the source comparison](Yin_C_F0583_v1.md#transfer) | Subset comparison giving diagonal source maps. |
| dependency | [disjoint pivot estimate](Yin_C_F0414_v2.md#pivot) | Rectangular disjoint cuts and polynomial losses. |
| dependency | [the Schur lifts](Yin_C_F0583_v1.md#lifts) | Schur lifts off the exposed sites. |
| dependency | [the disjoint pivot argument and assembly (15)–(16)](Yin_C_F0583_v1.md#diagonal) | Three-set selection and assembly of a diagonal map. |
| dependency | [independent rectangle proof](Yin_C_F0583_v1.md#random) | Independent rectangle bounds with algebraic parameters. |
| dependency | [the truncation and concentration proof (8)](Yin_C_F0561_v1.md#old) | Uniform squared concentration after small-rank changes. |
| dependency | [strict expansion](Yin_C_F0424_v1.md#pairs) | Full span and common noise kernel on a strict factor. |
| dependency | [the three-edge calculation](Yin_C_F0424_v1.md#triangles) | The sign from three ordered edges. |
| dependency | [condition (3)](Yin_C_F0424_v1.md#statement) | Conversion of the site comparison to a signed equivalence. |
| dependency | [the selection of violating sequences](Yin_C_F0561_v1.md#dictionary) | Deterministic choice of positive fractions. |
| dependency | [the real quantifier elimination convention](Yin_C_F0583_v1.md#convention) | Quantifiers and sets of witnesses. |
| dependency | [the squared difference sampling (5)](Yin_C_F0441_v1.md#sampling) | Endpoint density bounds and difference size for the candidate kernel. |
| dependency | [the exact correction argument (13)–(14)](Yin_C_F0626_v1.md#failure) | Correction only in target coordinates. |
| dependency | [the projection test](Yin_C_F0523_v1.md#proof) | Small projection on sparse vectors and the ordinary norm bound. |
| dependency | [the single-orientation result](Yin_C_F0626_v1.md#weights) | Weighted cardinal polynomials with directional derivatives only. |
| dependency | [one-sided threshold](Yin_C_F0626_v1.md#precision) | Precision in the original single-orientation test. |
| dependency | [the single orientation](Yin_C_F0626_v1.md#changes) | Extra homogeneous rows, counting and averaging. |
| dependency | [the deterministic omitted interval and ordinary schedule](Yin_C_F0623_v1.md#certificates) | Initial interval, widths and additional Gaussian choices. |
| support | [singular-size convergence question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of applications on singular samples. |
| review | [Independent review](../audits/reviews/Yin_R_F0635_v1.md#finding) | Independent review of simultaneous responses on the same primary coefficients under signed separation. |
