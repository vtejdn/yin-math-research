---
author: Yin
---

# Response matrices with large auxiliary coordinates in a strict numerator

For the [singular-size question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) we prove the following one-orientation version of [the second-site prescription](Yin_C_F0571_v1.md#surjection).
It allows arbitrarily large auxiliary components, arbitrary common homogeneous constraints of bounded number and any fixed number of axis deletions.
The output is a matrix on the [lifted channels](Yin_C_F0623_v1.md#active).
Every component outside the prescribed matrix is killed exactly.
The hypothesis on the drives is stated below.

The [polynomial site test](Yin_C_F0539_v1.md#statement) suggests treating failed prescriptions as polynomial constraints on many rows.
Here normalizing all auxiliary coordinates by a common Gram matrix would require a cap in directions that can be arbitrarily poorly conditioned.
We use independent copies of each fresh row.
The [weighted interpolation argument](#weights) keeps the rank count valid even when Lagrange polynomials have very large derivatives at the other nodes.
Only derivatives along the requested output directions require estimates.
The [scope at the end](#limits) separates common constraints from changes chosen separately at each site.

<a id="statement"></a>
## Responses on the original arrays

Use the [independent Hermitian arrays](Yin_C_F0592_v1.md#statement) of size \(n\), (L-off), (D-trunc) and any coupling across sizes.
Let
\[
  M_z=\begin{pmatrix}D_{\rm out}-z&C\\ B_0&Q\end{pmatrix},\qquad
  H=\begin{pmatrix}Q^*&0&0\\-J&M_z&0\\0&-P&Q^*\end{pmatrix}
\]
be the [middle equations](Yin_C_F0623_v1.md#statement), writing \(B_0\) here for the lower left of the numerator.
Use its hypotheses of injectivity of \(Q(s)\), a generically strictly expanding numerator of order \(p\) with active noise, and inequivalence of that numerator to a constant tuple by two channel changes over \(F=\mathbb C(z)\).
Take \(A\) equal to \(H\), optionally with a fixed number of additional direct summands \(Q^*\).
Write \(A_j\), \(0\le j\le g\), for its coefficient matrices of order \(a\), including the drift \(A_0\).
The letters are selfadjoint.
All algebraic maps below are fixed over \(F\), with bounded evaluations on compact sets off finitely many levels.

Use the [ordinary sites](Yin_C_F0502_v1.md#ordinary) with omitted set \(T\), ordinary set \(O=T^c\), reserved interval \(A_{\rm res}\) and
\[
                   \mathcal J=\sum_{j=1}^g\operatorname{ran}W_{j,O,T}.
\]
Choose the [available sites](Yin_C_F0523_v1.md#proof) \(V_0\subseteq O\setminus A_{\rm res}\), missing \(o(n)\) sites.
On vectors supported at a bounded number of these sites, projection onto \(\mathcal J\) costs at most half the norm.
This holds eventually for every fixed support bound and in each channel.

Take an \(a\)-by-\(h\) drive matrix \(B\) over \(F\).
Use \(b\) scalar sources \(f_t\in\mathbb C^O\), \(1\le t\le b\), supported on a bounded number of sites in \(V_0\), with
\[
                        s_{\min}([f_1\ \cdots\ f_b])\ge n^{-C_1}
\]
for a fixed \(C_1\).
In particular disjoint packet sources with the [candidate weights](Yin_C_F0441_v1.md#statement) qualify.
They can depend on the entire sample and the level.
Let \(S\subset V_0\) have bounded size and be disjoint from the source supports.
For each \(t,\alpha\), \(1\le\alpha\le h\), take a column \(x^{t\alpha}\) on \(O\) satisfying
\[
    A(W)_{O,O} x^{t\alpha}
                \in f_t\otimes B e_\alpha+
                   (\mathcal J+\mathbb C^S)^a .                         \tag{1}
\]
The term on \(S\) allows arbitrary missing equations there, including a deleted primary site with the column extended by zero.
If a border or correction has its range in \(\mathcal J^a\), (1) allows it without a bound on its norm.
The statement is conditional only in the sense of an implication for any such solutions.
There is no conditioning of the arrays on the existence of solutions or on a rank event.

Set \(d=ah\) and define
\[
         X_i:\mathbb C^b\longrightarrow M_{a,h}(\mathbb C),\qquad
         X_i y=\left[\sum_t y_t x_i^{t\alpha}\right]_{\alpha=1}^h .
\]
Identify this matrix space with \(\mathbb C^d\), using the Hilbert–Schmidt norm.
The [construction below](#algebra) supplies lifts \(v=(0,v_c,v_u)\) and \(w=(w_r,w_c,0)\), zero on extra summands, linear in arbitrary \(p\)-columns \(v_c,w_c\).
For \(s_0\) common scalar homogeneous constraints and at most \(M_0\) deleted axes take
\[
                             b\ge d+s_0+M_0 .
\]
Fix \(\eta,\epsilon>0\) and a regular compact set.
Almost surely eventually, simultaneously on that set for every such choice of data and every permitted common subspace of coefficients, at all but fewer than \(\eta n\) sites \(i\) the restriction of \(X_i\) has a right inverse on
\[
           \operatorname{span}\{v w^{\mathsf T} B:
                       v_c,w_c\in\mathbb C^p\}                          \tag{2}
\]
of norm at most \(e^{\epsilon n}\).
Here and below the target is evaluated at the indicated level.
The right inverse can depend on the site.
The exceptional sites can depend on the solutions, the level and the common constraints.
For simultaneous tests of a fixed finite menu, including all sublists after at most \(M_0\) deletions, use the result at a correspondingly smaller \(\eta\).
In fact [the same estimates](#precision) give \(e^{128(\log n)^3}\).
The number of constraints and axes precedes the choice of the tolerated fraction.
The auxiliary columns can have arbitrary norm.
The denominator nullity \(k=\dim\ker Q(W)\) can grow with any almost surely sublinear bound.
The [additional restrictions](#changes) for a prescribed family of changes, the [explicit precision](#precision), the [two examples](#example) and the [failure with arbitrary adaptive weights](#limits) are included.

For middle drives \(B=\begin{pmatrix}0\\B_{\rm mid}\\0\end{pmatrix}\), padded with zeros on extra summands, full column rank of \(B_{\rm mid}\) gives the entire space of lifted middle columns, independently for each action slot.
For a marked coefficient \(A_\diamond=B C_\diamond\) one may postcompose by \(C_\diamond\).
The corresponding output includes the rank-one matrices
\[
                   (C_\diamond v)(w^{\mathsf T}B).
\]
In particular \(w^{\mathsf T} A_\diamond v=w_c^{\mathsf T}M_\diamond v_c\), where \(M_\diamond\) is the marked coefficient of \(M_z\).
This identifies which marked directions are present.
It does not assert surjectivity on arbitrary full auxiliary matrices.
For one orientation of an inverse trial with forces of type (1), one can prescribe every matrix in (2) as an exact equality on the whole indicated site block.
If the prescribed block is taken after a fixed channel map, choose a bounded linear lifting on its image by excluding rank drops of that fixed field map.

<a id="argument"></a>
<a id="algebra"></a>
## A space of directions reached from the nonconstant block

Here is the algebraic part of the proof.
Use a finite invertible substitution of order \(l\) and the [algebra of amplified matrices](Yin_C_F0623_v1.md#active)
\[
      U=\sum_{j=0}^g A_j\otimes U_j,\qquad U_0=I_l,\qquad
      L_{j,rs}=U^{-1}(A_j\otimes E_{rs}),\qquad
      \mathscr A=\operatorname{alg}_F\{L_{j,rs}\} .
\]
Write \(M(U)=\sum M_j\otimes U_j\) on the middle block.
Use the idempotent \(e=\iota\pi\) from that argument, zero on extra summands, with
\[
               \iota=\begin{pmatrix}0\\I\\F_u\end{pmatrix},
               \qquad \pi=(F_r,I,0),\qquad \pi\iota=I .
\]
The proof there gives \(\iota C\pi\in\mathscr A\) for any middle matrix \(C\).
These elements can be expressed using words each containing arbitrarily many noise generators.
The same is true of \(D'\iota C\pi D''\) for every \(D',D''\in\mathscr A\).
All uses refer to a fixed finite collection of matrices.

Define a subspace \(\mathcal V\subset F^a\) and a row space \(\mathcal R\subset F^{1\times h}\) by
\[
 \begin{split}
         \mathcal V\otimes F^l&=\mathscr A\operatorname{ran}\iota,\\
         \mathcal R&=\sum_{D''\in\mathscr A,\ 1\le s\le l}
                \operatorname{row}\big(\pi D'' U^{-1}(B\otimes e_s)\big).
 \end{split}                                                          \tag{3}
\]
Here \(B\otimes e_s\) maps \(\gamma\) to \(B\gamma\otimes e_s\).
The first equality is possible because \(\mathscr A\) contains \(I_a\otimes M_l(F)\).
Take \(v\) to be the first auxiliary coordinate of \(\iota(v_c\otimes e_1)\), and set
\[
         w^{\mathsf T}=(w_c^{\mathsf T}\otimes e_1^{\mathsf T})
                         M(U)\pi U^{-1}(I_a\otimes e_1).
\]
These have the stated middle, upper and lower components by triangularity.
For example \(\pi U^{-1}\) on a middle right side is \(M(U)^{-1}\).
Also \(v\in\mathcal V\), \(w^{\mathsf T} B\in\mathcal R\).
The transpose lift uses the idempotent \((UeU^{-1})^{\mathsf T}\) for the transposed substitution, since transposing reverses the order of the words after this conjugation.
Its inclusion matrix is \((\pi U^{-1})^{\mathsf T} M(U)^{\mathsf T}\).
Thus these choices are compatible with the [two lifts and the pairing](Yin_C_F0623_v1.md#active).

In fact we will prescribe all of
\[
                 \mathcal T=\operatorname{span}\{v r:
                              v\in\mathcal V,\ r\in\mathcal R\}
                                       \subset F^{a\times h}.
\]
The case \(\mathcal T=0\) is vacuous.
The drift contributes no new output direction on this space, since
\[
                        A_0\mathcal V\subseteq
                      \sum_{j>0} A_j\mathcal V .                        \tag{4}
\]
To see this take a row \(\lambda\) annihilating the right side.
On \(\mathcal V\otimes F^l\), \((\lambda\otimes I_l) U\) equals \(\lambda A_0\otimes I_l\).
It follows that \(\lambda A_0\otimes I_l\) vanishes on the image there of each noise generator.
On applying a drift generator it is multiplied on the left by the corresponding matrix unit, using
\[
   U^{-1}(A_0\otimes E)
          = I_a\otimes E-\sum_{j>0}U^{-1}(A_j\otimes U_j E).
\]
It therefore vanishes on every word containing a noise generator applied to this invariant space.
Since \(e\) fixes \(\operatorname{ran}\iota\) and is a sum of such words, it vanishes on the whole space in (3).
This proves (4).

<a id="linear"></a>
## What one fixed row sees on any positive fraction

Stack all \(b h\) columns on each ordinary site, writing \(x_i\in\mathbb C^D\), \(D=d b\), equivalently the vector of all entries of \(X_i\).
Write \(\mathbb A_j\) for the direct sum action of \(A_j\), and set
\[
            \mathscr T=\mathcal T^b,\qquad
            \mathscr U=\sum_{j>0}\mathbb A_j\mathscr T.
\]
Use any fixed field bases of these spaces and ordinary Euclidean norms at evaluation.
The following claim concerns one row \(\rho\in\mathbb C^{1\times D}\) used on every site.
Almost surely eventually, simultaneously in that row and the solutions of (1),
\[
    \#\{i\in O:|\rho x_i|\ge e^{-(\log n)^3}
                           \|\rho|_{\mathscr T}\|\}\ge n/2 .            \tag{5}
\]
The norm on the right is the operator norm of the restriction.
There is no comparison with \(\|\rho\|\).
An estimate of this kind on its own would still allow a new bad row for each site.

Here are the details giving (5) with the actual forcing in (1).
Write \(\rho_{t\alpha}\) for the \(a\)-entry rows of \(\rho\).
Use the [minimal row pair](Yin_C_F0622_v1.md#argument) with the trace on \(a\) copies of the input tuple \(A\).
In copy \(j\) insert the column
\[
                         \sum_{t,\alpha}(\rho_{t\alpha})_j x^{t\alpha}.
\]
The trace observation is \(\rho x_i\).
Take the final quotient of the minimal pair after [removing common kernels](Yin_C_F0622_v1.md#reconstruct), and denote its channel vector by \(Y\) on \(O\).
The stacked noise maps of this quotient have a common lower bound on the regular compact set.
The detected rows in (7) below show that the quotient is nonempty when \(\mathcal T\ne0\).

Suppose the restriction norm in (5) is one and (5) fails.
On at least \(n/3\) sites the observation then has modulus at most \(e^{-(\log n)^3}\).
Off the source sites and \(S\) the copied equations have zero residual modulo the omitted ranges, irrespective of the coefficient sizes.
Apply [the two-type test](Yin_C_F0494_v1.md#statement) in [the form (18) for the final quotient](Yin_C_F0623_v1.md#spread) with a fixed observed fraction below \(1/3\).
Omit also the bounded source sites and \(S\) in this application.
It gives \(\|Y_i\|\le C e^{-(\log n)^3}\) except on an arbitrarily small fixed fraction of sites, by applying the vector estimate to this one combination.
Use the [ordinary recurrence](Yin_C_F0502_v1.md#spread) on all of \(O\), with the sources kept as extra exceptions in its *output*.
Indeed all those sites miss \(A_{\rm res}\) in the first range and can be added to the tested set of sites in the second range.
On the tested rows only the omitted column terms remain on the right side.
The stacked noise maps are bounded below on this quotient and the drift and ordinary diagonal terms are bounded.
Thus (15) of [the visibility proof](Yin_C_F0623_v1.md#spread) with zero residual gives
\[
                        \|Y\|\le e^{-(\log n)^3+C(\log n)^2}.           \tag{6}
\]
In detail take the small exceptional fraction below the endpoint of the second range, bound the squared mass beyond that endpoint by \(C n e^{-2(\log n)^3}\), and iterate the recurrence back to index zero.
The factor \(1+c_\sigma^{-1}=O(\log n)\) there suffices.

The output of this quotient applied to \(Y\) has norm at most \(n^C\|Y\|\) by [the ordinary norm bound](Yin_C_F0523_v1.md#proof).
The exact quotient equations express it as the image of the copied right sides under a fixed channel map.
The image of their sparse part, supported on the sources and \(S\), thus has norm at most \(2n^C\|Y\|\).
Indeed the remaining part lies in copies of \(\mathcal J\), and projection onto these copies has norm at most \(1/2\) on the sparse part by the choice of \(V_0\).
In particular one can test the actual source values separately from the other exceptions.

We spell out the algebraic consequences for the sparse right sides.
In the [row construction for the lifted observation](Yin_C_F0623_v1.md#active), the amplified input row space of the final quotient contains the trace row in any auxiliary coordinate multiplied on each copy by
\[
                               D'\iota C\pi D'' .
\]
Indeed these words have sufficiently many noise generators to survive every common-kernel removal.
The corresponding amplified **output** row space contains the same row multiplied further on the right by \(U^{-1}\), since the two equal spaces are identified by the invertible substitution, also after the removals.
The coefficients expressing these fixed rows in the quotient bases are bounded on regular compact sets.
Testing at auxiliary input coordinate \(s\) of each source, auxiliary row coordinate \(r\) of the trace and testing the source list using its least stretch now gives for each \(t\)
\[
    \left|\sum_\alpha(\rho_{t\alpha}\otimes e_r^{\mathsf T})
                      D'\iota C\pi D'' U^{-1}(B e_\alpha\otimes e_s)\right|
                                       \le 2n^{C+C_1}\|Y\| .            \tag{7}
\]
It suffices to take fixed bases for \(D',D''\) and \(C\).
In particular take matrix units for \(C\).
The first column factors of (7) span \(\mathcal V\) by (3), and the row factors span \(\mathcal R\).
All these choices are independent.
Thus (7) bounds \(\|\rho|_{\mathscr T}\|\) by \(C' n^{C+C_1}\|Y\|\), by fixed changes of basis and finite rank exclusions.
This contradicts (6).
The proof uses the separation of the actual sources from the omitted ranges.
A lower bound on the norms of the sparse sources alone would not justify (7) for arbitrary corrections.

By (4), for a fixed sufficiently small \(\beta>0\) and \(b_n=e^{-2(\log n)^3}\), (5) implies
\[
  \#\{l\in O:\max_{j>0}|\lambda\mathbb A_j x_l|
                  \ge b_n\max_{u\in\mathcal U_0}|\lambda u|\}
                              \ \ge\ 2\beta n                           \tag{8}
\]
for all rows \(\lambda\) on the stacked output.
Here \(\mathcal U_0\) is the fixed list of \(\mathbb A_j\)-images of the chosen basis of \(\mathscr T\), including \(j=0\).
Indeed the maximum over the noises controls the drift up to a fixed constant by (4), and one applies (5) to a maximizing noise row.
The notation \(b_n\) in this proof refers only to the threshold in (8).

<a id="fresh"></a>
## Independent copies of a row

The next estimates are for a fresh rectangle from \(I\) to \(J_1\) on disjoint site sets.
Use good rows of the [linear concentration estimate (6)](Yin_C_F0398_v1.md#proof) for every color in the relevant orientation.
At most \(o(n)\) deterministic row indices are excluded.
Fix \(1\le r\le D\).
For a prescribed list of vectors \(a_{jl}\in\mathbb C^r\) on \(J_1\), put
\[
                        Z_i=\sum_{j>0,\,l\in J_1} W_{j,il}a_{jl}.
\]
The following conditions involve a further list \(\mathcal U\subset\mathbb C^r\) of bounded length and a fixed \(\alpha>0\).

* For every nonzero row \(\lambda\) on \(\mathbb C^r\), at least \(\alpha n\) sites \(l\) have \(\lambda a_{jl}\ne0\) for some \(j\).
* For every such row and \(u\in\mathcal U\), at least \(\alpha n\) sites \(l\) have \(\max_j|\lambda a_{jl}|\ge (b_n/2)|\lambda u|\).

There is no upper bound on the vectors.
In this section probabilities are uniform for every **fixed** choice of the lists satisfying the conditions.
A [simultaneous estimate](#adaptive) will handle the dependence of the actual lists on the rows.

For a polynomial \(P\) of bounded degree \(L\) on \(\mathbb C^r\), any \(u\in\mathcal U\) and fixed \(\kappa>0\), we obtain
\[
 \begin{split}
 \mathbb P\{P(Z_i)=0\}&=o(1)\qquad(P\not\equiv0),\\
 \mathbb P\{|D_u P(Z_i)|>e^{\kappa n}|P(Z_i)|\}&=o(1).                 \tag{9}
 \end{split}
\]
To prove the second bound take a fixed number \(m\) of disjoint random groups of \(\lfloor\alpha n/(4m)\rfloor\) sites from \(J_1\).
Use \(m\) greater than the deletion count in [the Boolean derivative estimate](Yin_C_F0570_v1.md#statement) for \(r\) linear forms, degree \(L\) and no quadratics or prior deletions.
Resample the entries on each group with independent copies.
If the bad event has probability \(p_0\), it holds at all \(2^m\) corners with probability at least \(p_0^{2^m}\) by repeated Cauchy–Schwarz as in [the row test](Yin_C_F0623_v1.md#row).
At a corner maximizing \(|P|\) put \(\lambda=DP(Z_i)\).
The Boolean estimate from that corner gives some group increment \(\Delta Z_i\) with
\[
                   |\lambda\Delta Z_i|
                 \le C_{L,r,m}|P(Z_i)|
                 < C_{L,r,m} e^{-\kappa n}|\lambda u|.
\]
For a specified orientation the corner itself has the original row law, independently of the grouping.
Freeze it first.
The uniform group contains a fixed positive fraction of the required large coefficients except with probability \(o(1)\), by the variance of a hypergeometric count.
One color retains a fixed positive fraction.
The unused copies are independent, with the frozen term just a translation.
Thus (6) of the cited linear estimate gives \(o(1)\) since \(e^{-\kappa n}/b_n\rightarrow0\).
Union over the fixed groups and orientations.
For the first bound of (9) first treat the event \(P(Z_i)=0,\ DP(Z_i)\ne0\) by the same cube proof.
Now \(\lambda\Delta Z_i=0\).
Use the first count condition and the smallest modulus of the indicated nonzero coefficients after freezing the base and grouping.
Let the radius go to zero at this size in the linear estimate.
If \(DP(Z_i)=0\) use induction on the degree with a nonzero partial derivative, starting with nonzero constants.
This proves (9).

In the interpolation argument use \(z\) for the variable of a polynomial on \(\mathbb C^r\), independently of the spectral level.
Write
\[
        L\ge1,\qquad M=\binom{L+r}{r},\qquad
        m(z)=(z^\nu)_{|\nu|\le L}
\]
for the polynomial degree, interpolation count and monomial row, respectively.
At site \(i\) take \(M\) independent copies \(z_c\) of \(Z_i\) and let \(V\) have rows \(m(z_c)\).
Use \(\Delta=\det V\) in this section.
For fixed lists, with probability \(1-o(1)\) this determinant is nonzero and
\[
         |\partial^\gamma\Delta|\le e^{\kappa n|\gamma|}|\Delta|
                           \qquad(0<|\gamma|\le LM).                   \tag{10}
\]
The partial derivatives here are products of the directional derivatives in the list \(\mathcal U\), separately in each of the \(M\) rows.
The determinant polynomial is nonzero because the monomials are independent, so their evaluation vectors span.
Apply the first part of (9) successively in the independent rows, keeping a nonzero coefficient polynomial at each induction step.
For each derivative in (10), apply the second part of (9) to the successive differentiated polynomials, conditioning on the other rows in each application.
There are only a fixed number of tests.
The second part of (9) also applies to an identically zero specialization.

<a id="weights"></a>
## Stable interpolation without a bound on the other coordinates

This is a deterministic consequence of (10).
Denote the cardinal polynomials by \(\ell_c(z)=(m(z)V^{-1})_c\).
There are weights \(w_c>0\) with the following property.
If \(z=z_a+\sum_{u\in\mathcal U} t_u u\), with \(\max_u |t_u|\le e^{-4\kappa n}\), then
\[
 \begin{split}
            |\ell_a(z)-1|&\le C e^{-3\kappa n},\\
            w_c|\ell_c(z)|^2&\le C e^{-6\kappa n} w_a
                                                       \quad(c\ne a).   \tag{11}
 \end{split}
\]
Up to one common positive multiplier the weights are polynomials of bounded degree in the real and imaginary parts of the lists and the copies.
No bound on those data is needed.

To see this form the matrices
\[
             D^\nu_{ac}=e^{-\kappa n|\nu|}(\partial^\nu\ell_c)(z_a),
                                     \qquad 1\le|\nu|\le L ,
\]
where \(\partial^\nu\) runs through the indicated directional derivatives in one row.
Every principal minor, even using a different choice \(\nu\) in each of its rows, has modulus at most one.
In fact replace the corresponding rows of \(V\) by the differentiated monomial rows and retain the other rows.
The new determinant is the indicated mixed derivative of \(\Delta\), since each differentiated variable acts only in its own row.
Multiplying on the right by \(V^{-1}\) and expanding in the unchanged rows gives the principal minor before the exponential factors, so (10) applies.

Every cycle product of \(\max_\nu|D^\nu_{ac}|\), with edges from \(c\) to \(a\), is bounded by \(C^j\) for a cycle of length \(j\).
Otherwise take a sequence where the maximum cycle geometric mean \(R\) tends to infinity.
The maximum is attained on a simple cycle.
Divide all entries by \(R\) and rescale by one positive diagonal similarity so the entries have modulus at most one.
Indeed let \(d_a\) be the largest product of the divided moduli on paths ending at \(a\), including the empty path.
One can erase cycles without decreasing the product, so the maximum is finite.
Multiply each divided entry by \(d_c/d_a\).
Some cycle has modulus one on every edge.
Pass to a limit of the finite lists of matrices.
All the mixed principal minors vanish there, but there is a directed cycle of nonzero entries.
Take a shortest such cycle and choose the derivative in each row giving its indicated edge.
There is no other nonzero edge among these vertices, as it would give a shorter cycle, with loops included.
The principal determinant is the signed cycle product, a contradiction.

For a polynomial choice of weights up to denominators, set \(w_a\) equal to the sum over paths ending at \(a\) of length at most \(M-1\), allowing repetitions, of the products of \(\sum_\nu |D^\nu_{jk}|^2\) along the path.
Include the empty path.
Then \(|D^\nu_{ac}|^2 w_c\le C' w_a\) by appending an edge and erasing a cycle if the length reaches \(M\), using the cycle bound and the fixed number of terms.
Multiplying the weights by \(|\Delta|^{2(M-1)}\) gives the polynomial representation.
Taylor expansion at \(z_a\) now gives (11).
The need for weights comes from the off-diagonal derivatives of the cardinal polynomials.
A large absolute derivative there need not contradict (10).

For the rank argument take the following polynomials, of degree at most \(2L\) in the evaluation variable \(z\),
\[
          p_c(z)=|\Delta|^{2(M-1)}w_c\big(\Delta\ell_c(z)\big)^2 .       \tag{12}
\]
Use the ordinary complex square in this formula.
Thus the coefficients are polynomial in the lists and their conjugates, and **no conjugate of the evaluation variable** occurs.
In (11) the value \(p_a(z)\) is nonzero, and \(|p_c(z)|\le e^{-4\kappa n}|p_a(z)|\) for \(c\ne a\) at all sufficiently large sizes.

<a id="adaptive"></a>
## Uniformity in the cross coefficients

For any prescribed \(A_*>0\) and \(0<\delta<1\), there is \(\lambda_*>0\) such that for \(|J_1|\le\lambda_* n\), except with probability at most \(e^{-A_* n}\) in the full tables of \(M\) copies per good row, fewer than \(\delta n\) rows fail (10) or have zero determinant, simultaneously over the lists satisfying the two count conditions.
Here \(\lambda_*\) can be chosen before the positive constant \(\alpha\) in those conditions.
The size at which the bound starts can depend on \(\alpha\).
Fix all the dimensions, \(\kappa\), the bound on list length and \(L\) before choosing \(\lambda_*\).
Uniformity allows arbitrary magnitudes and any dependence on the sampled entries.

Here is a [separated polynomial product argument](Yin_C_F0491_v1.md#rank) for this assertion.
If it fails at arbitrarily large sizes, keep one prescribed set of \(h_0=\lfloor\delta n\rfloor\) bad rows at cost at most \(2^n\) in probability.
Thus a witness making these rows bad exists with probability at least \(e^{-(A_*+1)n}\).
For each of those rows sample \(R_0\) independent tables, \(R_0\) a sufficiently large fixed integer to be chosen.
Consider words in \([R_0]^{h_0}\) designating one table per row.
For each word the probability of a witness on the designated tables is the same.
Choose that witness using only those tables.
By (9)–(10), the conditional probability that every remaining table has nonzero determinant and satisfies (10) with exponent \(\kappa/2\) is at least \(e^{-o(n)}\).
Here independence of the unused tables and fixed \(R_0\) are essential.
The actual comparisons with the smaller exponent are stronger bounds on the derivatives.
Averaging supplies a deterministic collection of tables on which at least \(R_0^{h_0} e^{-(A_*+2)n}\) words have both properties.

Form two polynomials per table in the real parameters of the lists and one further real variable \(\mu>0\),
\[
       P_0=|\Delta|^2,\qquad
       Q_0=\mu+\sum_{0<|\gamma|\le LM}
                         e^{-3\kappa n|\gamma|/2}|\partial^\gamma\Delta|^2 .
\]
For a selected word choose \(\mu\) so small that at every one of its non-designated tables \(Q_0\le e^{-\kappa n/3} P_0\).
There \(P_0>0\).
At its designated tables \(P_0\le e^{-\kappa n/2}Q_0\), including when \(\Delta=0\).
Retain words with pairwise Hamming distances at least \(h_0/4\) by greedy deletion of at most \(2^{h_0} R_0^{h_0/4}\) words per choice.
Choose \(R_0\) large enough for at least \(e^{2n}\) retained words.

Use the product of \(Q_0\) at the designated tables and \(P_0\) elsewhere as the polynomial for a word.
The evaluation matrix at the corresponding witnesses has nonzero diagonal, and after row normalization all its off-diagonal entries are bounded by \(e^{-c n^2}\).
It has full rank by the largest coordinate argument.
The products have degree at most \(C n\) in at most \(C'|J_1|+O(1)\) real parameters.
The constants can depend on the fixed dimensions and \(R_0,L\), but no degree depends on \(\alpha\).
For sufficiently small \(\lambda_*\) the monomial count is below \(e^n\), since the log count is at most \(p_0(1+\log(1+C n/p_0))\) for \(p_0\) parameters.
This contradicts full rank.
The finite tests here, including the universal count conditions on rows of coefficients, are real polynomial conditions with quantifiers.
They are measurable and allow selections for a finite set of dimensions by [the real quantifier elimination convention](Yin_C_F0583_v1.md#convention).
For example choose a witness by decomposing its semialgebraic fibers one coordinate at a time into points and intervals and choosing a point in one such piece.

<a id="failure"></a>
## Changing only the target coordinates to obtain exact relations

Let \(C_0\) be an arbitrary matrix of \(s=s_0+M_0\) rows on \(\mathbb C^b\), incorporating the deleted coordinates and padded with zeros if necessary.
For prescribed \(i\), a right inverse of norm at most \(e^{\epsilon n}\) on \(\mathcal T\) with image in \(\ker C_0\) exists if
\[
           \|\rho|_{\mathcal T}\|\le e^{\epsilon n}
                              \|\rho X_i|_{\ker C_0}\|
                            \quad\text{for all rows }\rho .             \tag{13}
\]
Indeed the map on adjoints sending \((X_i|_{\ker C_0})^*u\) to \(\pi_{\mathcal T}u\) is then well defined and bounded by \(e^{\epsilon n}\).
Extend it by zero on the orthogonal complement and take its adjoint.
The converse follows immediately by composition.
Thus failure at \(i\) gives a row with \(\|\rho_i|_{\mathcal T}\|=1\) and a row of multipliers \(t_i\) with
\[
                    \|\rho_i X_i-t_i C_0\|< e^{-\epsilon n},
\]
by orthogonal projection onto the row space.
Choose a fixed basis of \(\mathcal T\) over \(F\) extended to a basis of \(F^d\).
On the compact chart one of its target basis vectors \(v_i\) has \(|\rho_i v_i|\ge c>0\).
Rescale the two rows to make \(\rho_i v_i=1\).
Change \(X_i\) by \(v_i(t_i C_0-\rho_i X_i)\).
The changed variables satisfy
\[
                           \rho_i X_i'=t_i C_0                          \tag{14}
\]
exactly, and the change in the stacked site vector is in \(\mathscr T\) with norm \(O(e^{-\epsilon n})\).
In the adapted basis, (14) solves for all \(b\) coordinates along \(v_i\) at the cost of \(d-1+s\) scalar variables, the other entries of \(\rho_i\) and the entries of \(t_i\).
The \(s b\) entries of \(C_0\) are common and count only once.
No bound on any of these parameters is needed.

<a id="rectangle"></a>
## Choosing the fresh columns and their effective span

It suffices to rule out failures at a set \(S_1\) of \(\lfloor\tau n\rfloor\) sites, where \(\tau>0\) is fixed sufficiently small compared with \(\eta,\beta\).
We may choose them outside all bounded sources and \(T\).
The size of \(\tau\) will remain independent of the interpolation degree.
Choose a sufficiently small fixed \(\lambda_0>0\) later.
On each failure with the linear tests (8) there is a cross set \(J_1\subset O\), disjoint from \(S_1\) and the bounded sources, of size at most \(\lambda_0 n\) with the following properties.
Put
\[
             \mathcal B=\operatorname{span}\{\mathbb A_j x_l:
                                      j>0,\ l\in J_1\}\subset\mathbb C^D .
\]
Then \(\mathscr U\subseteq\mathcal B\).
For this argument let \(\pi:\mathbb C^D\rightarrow\mathbb C^r\) be a coordinate projection isomorphic on \(\mathcal B\), with \(r=\dim\mathcal B\).
It is independent of the earlier notation for the channel map in (3).
The lists
\[
       a_{jl}=\pi\mathbb A_j x_l\quad(l\in J_1),\qquad
                   \mathcal U=\pi\mathcal U_0                           \tag{15}
\]
satisfy both [fresh row conditions](#fresh), with a positive \(\alpha\) depending on the fixed fractions and dimensions.
The number \(r\) is positive for a nonzero target, by (4) and the invertible substitution.
No norm bound on the inverse of \(\pi\) is required.

To obtain \(J_1\), first sample \(\lfloor\lambda_0 n\rfloor\) columns from the allowed sites.
One may keep a fixed positive multiple of \(\beta\lambda_0 n\) of the large entries of (8) for every row, with the factor \(1/2\) in the threshold.
In detail normalize the positive maximum on the right of (8) to one, and use the sites where some real or imaginary component of a tested value has absolute value at least \(b_n/2\).
They include the original large sites.
Their patterns as the row varies number at most a polynomial in \(n\) by the [linear hyperplane count](Yin_C_F0398_v1.md#spread) in fixed real dimension, or [the polynomial sign bound](Yin_C_F0409_v2.md#signs) with thresholds slightly relaxed between \(b_n/\sqrt2\) and \(b_n/2\).
For each pattern the lower count after sampling fails with exponentially small probability by sampling concentration.
Equivalently use independent selectors of the appropriate mean, exponential Markov for the lower tails and condition on the chosen size, whose probability is at least \(1/(n+1)\) when its mean is that integer.
This proves existence simultaneously for the rows.
The selection here only supplies a witness for a later union over all possible sets.

If some functional nonzero on the current span is nonzero on fewer than \(\alpha n\) sites of the list, delete those sites.
Each step drops the dimension, so at most \(D\) steps occur.
Choose \(\alpha\) sufficiently small compared with the lower count fraction divided by \(D+1\).
For every row nonzero on \(\mathscr U\) the lower count still holds on at least \(\alpha n\) sites after these deletions.
This gives the containment by annihilators and then both count conditions for (15).

Put \(I=O\setminus J_1\).
For a fixed choice of index sets, expose the entries on \(I\) and those between \(I\) and \(T\).
The rows from \(I\) to \(J_1\) are independent with the original laws.
One does not condition on the choices of \(T,J_1\) or any successful tests.
There will be a union over all choices.
On the rows in \(I\) the equations (1) read
\[
       \sum_{j>0,\,l\in J_1} W_{j,il}\mathbb A_j x_l
             = F_i-(\mathbb A(W)_{I,I}x_I)_i=:Z_i^{\rm old}(x_I,F_*) .  \tag{16}
\]
Here \(\mathbb A(W)\) acts on the \(D\) coordinates.
The old right side \(F_*\) uses arbitrary values at the bounded source sites and arbitrary linear combinations of \(W_{j,I,T}\) in each channel, at a total cost of \(Dg|T|+O(1)\) scalar parameters.
This relaxation does not require the corrections to be independent of the fresh entries.
Define \(N\) to be any full row rank \((D-r)\)-by-\(D\) matrix with kernel \(\mathcal B\).
It is a fixed number of additional scalar parameters.
The complementary equations are
\[
                         N Z_i^{\rm old}=0,\qquad i\in I .             \tag{17}
\]
They hold exactly both before and after the changes (14).
In fact \(N\) annihilates every \(\mathbb A_j\mathscr T\) including the drift by (4).
Thus they have no coefficients on the local target variables at any site.

The values \(\pi Z_i^{\rm old}(x_I',F_*)\) after the change differ from the projected left sides in (16) by linear combinations of the vectors in \(\mathcal U\) with coefficients at most \(e^{-\epsilon n/2}\) in modulus.
Indeed the changes use the chosen target basis with coefficients \(O(e^{-\epsilon n})\).
Only the old entries and drift are applied to them.
The [ordinary polynomial norm bound](Yin_C_F0523_v1.md#proof) suffices even after summing over all the changed sites.
In particular these changes need no control in poorly conditioned coordinates of the entire fresh span.
Take \(\kappa=\epsilon/16\) in (10)–(12).

<a id="variables"></a>
## Number of variables in the old equations

Almost surely, uniformly on the regular compact set, the nullity of \(\mathbb A(W)\) is \(o(n)\).
For a fixed level the [weak singular laws](Yin_C_F0397_v1.md#weak) apply and the limiting matrix is injective by triangularity, the hypothesis on \(Q\), and [free injectivity of the strict block](Yin_C_F0385_v15.md#statement).
For any fixed small fraction, around each deterministic level choose a neighborhood with radius smaller than a singular threshold giving limiting mass below that fraction, divided by twice the fixed Lipschitz bound in the level.
One may use a continuity threshold.
The variational principle and a finite subcover give the uniform conclusion, decreasing the fraction countably.
The level dependence of the original pencil is only in the drift.

Consequently, for a small fixed \(\delta_1>0\), on an almost sure eventual event the coefficient matrix on \(x_I\) in (17) has rank at least
\[
       k_0=\max\{0,\lfloor (D-r)|I|-D(|T|+|J_1|)-\delta_1 n\rfloor\}.
\]
Indeed removing columns outside \(I\) can leave at most \(D(|T|+|J_1|)+\delta_1 n\) dimensions missing from the full output space.
Restrict to the rows in \(I\) and apply \(N\) there, which is surjective onto \((D-r)|I|\) coordinates.
The rank condition in use is a condition on the old data and witness parameters themselves.

Choose any invertible submatrix of order \(k_0\) in those equations in the adapted input basis.
All the pivot columns are outside \(\mathscr T\).
Parameterize their coordinates by Cramer's rule, dropping all remaining equations in (17).
The denominator and the matrix of coefficients involve only a fixed number of parameters, namely \(N\), the level and the fixed channel maps, together with the exposed entries.
The expressions are affine in the remaining input and correction coordinates.
In the fixed number of parameters their rational degrees are \(O(n)\) by clearing the fixed chart denominators before elimination.
The representation uses a common denominator nonzero on the chosen witnesses.

Now solve (14) at \(i\in S_1\) for the \(b\) designated variables there.
No previously eliminated variable depends on any of these.
Introduce the remaining \(d-1+s\) parameters per changed site in the adapted basis, with the designated coefficient exactly one.
The old projected value at each row is thus rational in a fixed number of parameters and polynomial in the remaining old scalar variables.
The degrees in the latter are bounded by a fixed constant independent of \(L\), and a common denominator of degree \(O(n)\) in the former still suffices.
All the old variables are complex, without their conjugates.
Their number apart from a fixed count is at most
\[
   D|I|+Dg|T|-k_0-(b-d+1-s)|S_1|
                               \le r|I|-\tfrac34\tau n                 \tag{18}
\]
for sufficiently small \(\delta_1,\lambda_0\), restricting \(|T|\) to a sufficiently small fixed fraction.
This uses \(b-d+1-s\ge1\).
Any \(O(1)\) costs can be absorbed by leaving strict room in the choice of fractions.
The parameter count and degrees are unaffected by arbitrarily small pivot determinants.

<a id="rank"></a>
## Contradiction by interpolation at the fresh rows

Here is the probability and degree accounting.
Before the fresh row experiment fix the site sets, including the bounded supports, and choose \(r,\pi\) from their finite possibilities.
The number of these choices is at most \(e^{C_2 n}\), independently of the interpolation degree.
For any prescribed \(A> C_2+2\) we will bound the probability of the indicated witnesses for fixed choices by \(e^{-A n}\), with the ordinary tests and the rank requirement imposed.
Showing this bound conditionally on the old entries for the relaxed system suffices.
The relaxed system asks for the two counts on (15), the containment and rank tests, (14), (17), and the specified directional errors in (16).
All choices affecting the old coefficient table can be included as parameters in these tests.
For clarity we retain the unmodified \(x_l\) on \(J_1\) only in the lists (15) and allow their projected coefficients there to be free parameters.

Suppose along a subsequence some old data allow this event with conditional probability at least \(e^{-A n}\).
Take a table of \(M\) independent copies of the fresh entries at each row of \(I\).
For each word in \([M]^{|I|}\), selecting one copy per row gives the original fresh law.
Hence the expected number of words with witnesses is at least \(M^{|I|}e^{-A n}\).
Use [uniformity in the cross coefficients](#adaptive) with \(A_*=A+2\) and a sufficiently small fixed \(\delta\).
The tables failing that assertion cost less than half this lower bound, even counting all their words.
Thus some table has the uniform assertion and at least \(M^{|I|}e^{-(A+1)n}\) successful words.

For each successful word choose one witness, including the cross lists, adapted pivot choices at the sites and a rank submatrix for (17).
Keep one common choice of all discrete pivots, and one common set \(I_0\) of good interpolation rows for those witnesses, losing a factor at most \(e^{C_3 n}\) with \(C_3\) independent of \(L\).
In fact the site choices use a fixed alphabet and the minor and retained rows use subsets of fixed multiples of \(n\) indices.
There are at most \(2\delta n\) excluded rows, including the \(o(n)\) deterministic exceptions to the row concentration estimate.
Pass to distinct restrictions to \(I_0\), losing at most \(M^{2\delta n}\).
Choose a subcollection with mutual Hamming distances on \(I_0\) at least \(\delta n\), by deletion of at most \(2^n M^{\delta n}\) words at each step.
The log size is at least
\[
                   (|I|-3\delta n)\log M-C_4 n .                       \tag{19}
\]

For each retained word \(\omega\) use the product over \(i\in I_0\) of the polynomial (12) for its label \(\omega_i\).
In that polynomial use the nodes from the table at row \(i\) formed with the variable coefficients of the cross lists.
For the evaluation variable use the projected old value after the substitutions (17), (14).
Clear denominators by one common nonzero row factor at each witness, taking the same power for all words.
The resulting expressions are polynomials in the parameters.
Clearing a denominator from the evaluation variable is harmless because its degree there is at most \(2L\).
The table determinants were already cleared in (12).

Evaluate these word polynomials as columns at the parameters of the corresponding witnesses as rows.
By (11)–(12) and the error bound following (17) the diagonal entries are nonzero and the off-diagonal entries after row normalization have modulus at most \(e^{-4\kappa\delta n^2}\).
Indeed all the polynomial comparisons in one row use that row's own lists, regardless of the lists selected for other words.
The number of words is at most \(M^n\), so the evaluation matrix has full rank.

To count its monomials, separate the variables into three lists.

1. The old complex variables counted in (18) occur to total degree at most \(C_5 L n\), with \(C_5\) independent of \(L\).
   No realification doubles their number, since (12) uses the complex square of the evaluation polynomial.
2. The cross lists can be counted with their conjugates as free variables, at most \(C_6\lambda_0 n+O(1)\) in total.
   Their degree is at most \(C_L n\), possibly with very large fixed \(C_L\).
   The derivative lists \(\mathcal U\) themselves add only a fixed number of variables.
3. The fixed number of parameters in the old rational expressions have degree at most \(C_L n^2\) after the products and clearing of denominators.
   The log cost for their monomials is \(O_L(\log n)\).

For sufficiently small \(\lambda_0\) after \(L\), the second log cost is below \(n\), by the same binomial estimate as in the simultaneous test.
By (18) and the monomial count for the first list, the log rank is therefore at most
\[
                 (r|I|-\tfrac34\tau n)\log L+C_7 n+O_L(\log n)         \tag{20}
\]
with \(C_7\) independent of \(L\).
For example for \(p_0\) old variables use \(p_0(1+\log(1+C_5 L n/p_0))\) and the boundedness of \(x\log(1+1/x)\) on bounded intervals.
Choose \(3\delta D<\tau/4\).
Since \(\log M\ge r\log L-\log(r!)\), (19) exceeds (20) for \(L\) sufficiently large, a contradiction.

The choices are compatible.
Fix \(\tau,\delta,\delta_1,A\) first, then the degree \(L\), uniformly over the finitely many values of \(r\).
Next take \(\lambda_0\) small for (18), (20) and the simultaneous estimate.
Only then choose the positive count fraction \(\alpha\) for (15) and go to large sizes.
The \(e^{C_2 n}\) union is summable against \(e^{-A n}\).
Every common input estimate needed for the implication holds eventually almost surely, and no rate of decay for those almost sure statements has been used.
Use countable exhaustion for regular compact sets and tolerances.
All arguments allow any cross-size coupling.
This proves the prescription at the specified exponential loss.

<a id="precision"></a>
### A deterministic choice of precision

The same proof gives the explicit bound in the statement.
Throughout (9)–(20) replace \(\epsilon n\) by \(128(\log n)^3\) and \(\kappa n\) by \(8(\log n)^3\).
Even at half this latter exponent the concentration argument in (9) uses a ratio at most \(e^{-2(\log n)^3}\) times a fixed constant.
Both full-rank tests now use off-diagonal bounds \(e^{-c n(\log n)^3}\), still sufficient against the respective fixed exponential counts.
The polynomial factors in the perturbation of (16) are absorbed as before.
No interpolation degree or count of variables needs to increase.

<a id="changes"></a>
## Additional rows for a prescribed change of a second star

The argument permits a version of [the extra vanishing conditions (3)](Yin_C_F0624_v1.md#derivative) in the same orientation.
For each tested site \(i\), require in addition that
\[
           Y_i y=0,\qquad
           Y_i=\sum_{\ell\in L_i} D_{i\ell} X_\ell ,                   \tag{21}
\]
where \(L_i\subseteq O\setminus\{i\}\), \(|L_i|\le k_1\) and \(D_{i\ell}\) has \(s_1\) rows and \(d\) columns.
Use
\[
                            b\ge d+s_0+M_0+s_1 .
\]
The support bound \(k_1\) can be fixed after \(b\).
For this assertion use a prescribed support assignment \(i\mapsto L_i\) or any family with at most \(e^{C_8 n}\) assignments at size \(n\), with \(C_8\) fixed.
A fixed finite menu at each site qualifies, including arbitrary choices separately at each site from those menus.
The \(D_{i\ell}\) may use fixed coefficients or data on the respective edges, such as the two-candidate differences.
They may also include fixed channel maps over the field.
More generally, once the assignment and chosen changed sites are fixed, it suffices that the needed coefficients are available in the old data of (16) with the cross set avoiding the selected supports.
The old data and any extra data frozen with them must be jointly independent of the fresh entries.
This condition does not hold just from having a small number of assignments selected using those fresh entries.
For a postselected list it suffices to cover all possibilities by a prescribed family as stated above.

Indeed if at least \(\eta n\) sites fail, select from them \(\lfloor\tau n\rfloor\) sites \(S_1\) disjoint from the union of their own \(L_i\).
The graph on the failing sites joining each to its listed neighbors has average degree at most \(2k_1\) on every induced subgraph.
Repeatedly keep a vertex of degree at most \(2k_1\) and remove it and its neighbors.
Ignore the bounded sources and take \(\tau\) sufficiently small so also the union of \(S_1\) and its lists uses fewer than \(\beta n/2\) sites.
Exclude that union when choosing \(J_1\).
The proof of (8) and the sampling from its large sites permit this smaller pool.
The coefficients in (21) are then fixed for the interpolation experiment.
For candidate data on the chosen edges this follows by independence of the full entry and candidate data from edge to edge, without conditioning on candidates on the fresh rectangle.

Replace (14) by \(\rho_i X_i'=t_i C_0+t'_i Y_i\), using \(s_1\) more row parameters per site.
The selected \(X_\ell\) in (21) are all unmodified.
In particular no bound on \(t'_i\) or on \(D_{i\ell}\) is needed when changing the target coordinates to obtain the exact equations.
In the old system the substitution still uses bounded degree in the old unknowns, since these rows do not involve other selected target variables.
The dimension gain in (18) per selected site becomes \(b-d+1-s-s_1\ge1\).
The extra discrete cost \(C_8 n\) in the logarithm is absorbed by taking \(A\) larger before the degree in (19)–(20).
This proves the extension with the stated order of quantifiers.

There is an averaged version for a longer menu.
For example assign a distribution on the sets of at most \(k_1\) other sites for each \(i\), chosen independently of the arrays.
Use any fixed rule for weights from the candidate data on the selected edges.
Invalid choices, such as a leaf outside \(O\), can be ignored in the unconditioned mass.
For each fixed \(\eta>0\), almost surely eventually, for all admissible data, fewer than \(\eta n\) sites have mass at least \(\eta\) of valid choices at which the additional prescription fails.
Indeed sample one choice at each site independently of the arrays and candidate data.
Conditionally on the array and candidate data at any witness to failure of this averaged statement, the expected number of bad selected sites is at least \(\eta^2 n\).
With probability at least \(\eta^2/2\) there are at least \(\eta^2 n/2\) such sites.
The single assignment probability bound at this smaller fraction, averaged over the independent choices, is summable on the common input tests.
Thus so is the original probability with those tests imposed.
The common tests hold eventually almost surely and the conclusion follows.
This estimate concerns the fraction of alternatives under the chosen distributions and allows exceptional alternatives.

For a prescribed primary trial the equations with the [border \(H_E\)](Yin_C_F0621_v1.md#border) are of form (1) when the ordinary part of the border range lies in \(\mathcal J^a\).
For both orientations one can arrange this for the two ranges by using the [extra independent arrays and omitted columns](Yin_C_F0623_v1.md#spread).
In this application include the independent arrays with coefficient zero in the ordinary site construction, and enlarge \(\mathcal J\) and the available-site test accordingly.
The additional colors are harmless in (8)–(20) since their ordinary coefficients are zero and their omitted columns cost \(o(n)\) variables.
The assumption on the omitted interval is possible for arbitrary \(k=o(n)\) almost surely by deterministic stages.
A deletion of only some of the primary channels can be padded by zero at those input slots and by free sources at the primary site.
These statements concern the equations when solutions exist.
They do not require the deleted unbordered matrix to be invertible.

For \(A_\diamond=B C_\diamond\) and changed edges with increments \(w_{i\ell}\), the row expression \(u_0 f_t^+\) for this orientation in [the derivative formula (5)](Yin_C_F0570_v1.md#response) is obtained from the matrices \(\sum_{\ell\in L_i} w_{i\ell} C_\diamond X_\ell\) by using their entries as rows on the axes.
One may use \(s_1=h\,\operatorname{rows}(C_\diamond)\) in (21).
For the opposite orientation taken alone transpose all matrices and reverse the weights.
The transposed arrays satisfy the same assumptions, with the conjugated omitted ranges.
Common forms \(\Gamma_t\) in the derivative formula are permitted even when they depend on all the entries.

<a id="example"></a>
## Testing the concrete four-channel requirement

For \(Q=W_1+W_2,\ D_{\rm out}=W_1+\mathrm i W_2,\ B_0=C=1\), the four channels in order are \(r,x,y,u\), the noises are \(I_4,\operatorname{diag}(1,\mathrm i,1,1)\), and the drift is
\[
                 A_0=
                 \begin{pmatrix}
                   0&0&0&0\\0&-z&1&0\\-1&1&0&0\\0&0&-1&0
                 \end{pmatrix}.
\]
The middle tuple is strict, by the two coordinate lines for the two middle noises and the off-diagonal entries of its drift.
It is inequivalent to a constant tuple since its first noise is identity and the trace of the drift is \(-z\).
Use the scalar substitution \(U=A_0+2I_4\), invertible over \(F\).
The algebra in (3) contains \(U^{-1}\), hence \(U\) by the characteristic polynomial, and consequently both \(A_0\) and the projection \(E_{xx}\) onto channel \(x\).
Here \(B=I_4\).

The space \(\mathcal V\) contains \(e_x\) by applying \(E_{xx}\) to the lifted middle inputs.
It contains \(e_y\) and \(e_u\) by applying \(A_0\) to \(e_x\) and then to \(e_y\), since the respective results are \(-z e_x+e_y\) and \(e_x-e_u\).
It is contained in the span of these three vectors by triangularity.
Likewise \(\mathcal R\) is the row space generated by the rows of \(\pi\) under this algebra, since \(U,U^{-1}\) both belong to it.
Thus \(e_x^{\mathsf T}\) lies there by the same projection, followed by \(e_y^{\mathsf T}\) and \(e_r^{\mathsf T}\) using the rows of the drift.
Triangularity excludes \(e_u^{\mathsf T}\).
The resulting target \(\mathcal T\) is the full block on rows \(x,y,u\) and columns \(r,x,y\), extended by zero.
In particular every pure middle \(2\)-square with every other entry zero is covered, in this one orientation, whenever the indicated source and omission hypotheses hold.
The calculation of the target does not use a density or an inverse norm bound, or a particular value of the nullity.

In general the lifts cannot simply be dropped.
For instance with denominator \(Q=1\), scalar \(D_{\rm out}=W_1,\ C=W_2,\ B_0=W_3\), the three matrix units \(E_{11}, E_{12}, E_{21}\) together with the drift give strict expansion of the numerator.
The drift is \(-z E_{11}+E_{22}\), and a two-sided change preserving the three noises fixes \(E_{11}\) and \(E_{22}\) separately.
Hence this tuple is also inequivalent to constants.
For a purely middle force with the outer equations unmodified, the last equation of \(H\) gives \(u=y\) everywhere, with \(y\) the denominator input inside the middle.
A raw middle prescription with \(y\ne0,\ u=0\) is impossible.

<a id="limits"></a>
## Limits of this argument

The [one-orientation assertion](#statement) is simultaneous in all common forms and bounded source deletions.
The [extra vanishing assertion](#changes) allows one change per site and the specified menus.
Allowing all \(n^{O(k_1)}\) choices separately at every site in (21) would raise the total log count to \(O(n\log n)\).
The proof of (19)–(20) pays for \(O(n)\) at each fixed degree.
The use of an arbitrarily large fixed constant there provides no degree growing with \(n\) under qualitative (L-off).
The smallness of an individual changed support does not resolve this issue.

One cannot remove the restriction by simply treating the leaf weights and supports as unrestricted functions of the responses.
For example choose a fixed row \(\rho\) nonzero on \(\mathcal T\).
For each \(i\) the rows \(\rho X_\ell\), \(\ell\ne i\), span \(\mathbb C^{1\times b}\) by (5), since a nontrivial annihilating column would contradict (5) for its combination of that row over the \(b\) drives.
Hence using at most \(b\) other sites and arbitrary adaptive weights one can force \(\sum_\ell w_{i\ell}\rho X_\ell=\rho X_i\).
Requiring this additional row to vanish precludes the prescription at every site.
This observation does not address the actual finite candidate differences.

Separate applications to the two orientations do not give independent prescriptions on a common collection of axes.
The joint comparison and passage to the first inverse direction remain open here.
All results above concern site restrictions and their probability estimates.
They do not establish weak Brown convergence on singular sizes.

## Current assessment

[Selected decision](#decision-lifting-reviewed)

## Assessment history

### Decision lifting-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T15:15 |
| status | open |
| reason | The weighted interpolation on independent copies, including the stated scope of additional rows and the final dimension contradiction, awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Prescriptions](#statement) | The single orientation, all common constraints, the specified additional vanishing tests, precision and examples. |
| argument | [Accessible space](#argument) | Whole argument starting with the matrix directions seen by the nonconstant block. |
| support | [One scalar](#linear) | Lower count in the quotient and its consequences for the sources. |
| support | [Fresh rows](#fresh) | Exact zeros and directional derivatives at independent copies. |
| support | [Weights](#weights) | Principal minors of derivative matrices and stable interpolation with common denominators. |
| support | [Adaptive list](#adaptive) | Uniformity over all admissible lists on the fresh rectangle. |
| support | [Failure](#failure) | Changing only the target coordinates to obtain a polynomial relation. |
| support | [Rectangle](#rectangle) | A spanning cross list that detects the specified directions. |
| support | [Parameter count](#variables) | Old system and common rational parameters. |
| support | [Interpolation](#rank) | Product polynomials at many rows and the rank contradiction. |
| support | [Deterministic precision](#precision) | Logarithmic cube scale. |
| support | [Extra rows](#changes) | Bounded changes with at most exponentially many support assignments. |
| support | [Examples](#example) | An obtainable square and a case requiring the lifted channels. |
| support | [Adaptive weights](#limits) | Failure without restrictions on site-dependent choices. |
| support | [singular-size question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for a singular denominator. |
| support | [the second-site prescription](Yin_C_F0571_v1.md#surjection) | Comparison with full prescriptions in a strict block. |
| dependency | [row construction for the lifted observation](Yin_C_F0623_v1.md#active) | Algebra of the two systems, selector, observation and amplified row spaces. |
| support | [polynomial site test](Yin_C_F0539_v1.md#statement) | Earlier homogeneous test with a bounded frame. |
| dependency | [independent Hermitian arrays](Yin_C_F0592_v1.md#statement) | Array model and independence. |
| dependency | [middle equations](Yin_C_F0623_v1.md#statement) | Strict nonconstant numerator and amplified equations. |
| dependency | [ordinary sites](Yin_C_F0502_v1.md#ordinary) | Two ranges with summable exceptions. |
| dependency | [ordinary polynomial norm bound](Yin_C_F0523_v1.md#proof) | Sparse sources on available sites and polynomial norm bounds. |
| dependency | [candidate weights](Yin_C_F0441_v1.md#statement) | Sizes of the candidate drives and edgewise independence. |
| dependency | [minimal row pair](Yin_C_F0622_v1.md#argument) | Final equal pair for the trace on the indicated copies. |
| dependency | [removing common kernels](Yin_C_F0622_v1.md#reconstruct) | Iteration on the common noise kernel and the projected coordinates. |
| dependency | [the two-type test](Yin_C_F0494_v1.md#statement) | Vector estimate for a fixed positive observed fraction. |
| dependency | [extra independent arrays and omitted columns](Yin_C_F0623_v1.md#spread) | Enlarged system, recurrence, vector test (18) and the extra array construction. |
| dependency | [ordinary recurrence](Yin_C_F0502_v1.md#spread) | Uniform recurrence on the ordinary part. |
| dependency | [linear concentration estimate (6)](Yin_C_F0398_v1.md#proof) | Good rows and one-dimensional anti-concentration. |
| dependency | [the Boolean derivative estimate](Yin_C_F0570_v1.md#statement) | A surviving group for any of the fixed-degree derivative tests. |
| dependency | [the row test](Yin_C_F0623_v1.md#row) | Resampling independently with the conditional translation. |
| dependency | [separated polynomial product argument](Yin_C_F0491_v1.md#rank) | Independent word selection and dimension argument. |
| dependency | [the real quantifier elimination convention](Yin_C_F0583_v1.md#convention) | Quantified finite systems and selection of witnesses. |
| dependency | [linear hyperplane count](Yin_C_F0398_v1.md#spread) | Sampling column supports for all scalar tests. |
| dependency | [the polynomial sign bound](Yin_C_F0409_v2.md#signs) | Count of the relevant patterns in fixed real dimension. |
| dependency | [weak singular laws](Yin_C_F0397_v1.md#weak) | Uniform small rank deficit by finite covers. |
| dependency | [free injectivity of the strict block](Yin_C_F0385_v15.md#statement) | Free kernel test on the regular chart. |
| support | [the extra vanishing conditions (3)](Yin_C_F0624_v1.md#derivative) | Comparison with the constraints on the responses. |
| dependency | [border \(H_E\)](Yin_C_F0621_v1.md#border) | Affine systems with transverse borders. |
| dependency | [the derivative formula (5)](Yin_C_F0570_v1.md#response) | Interpreting the extra rows for a changed marked star. |

### Decision lifting-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T15:31 |
| status | proved |
| reason | The lifted target follows from the sparse forcing and fixed selector. Interpolation after directional changes gives a rank contradiction with no bound on auxiliary coordinates. The extra rows use prescribed assignments and joint independence of all frozen data from the fresh rectangle. The isolated review checked the two counts, degree budgets and precision. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Prescriptions](#statement) | The single orientation, all common constraints, the specified additional vanishing tests, precision and examples. |
| argument | [Accessible space](#argument) | Whole argument starting with the matrix directions seen by the nonconstant block. |
| support | [One scalar](#linear) | Lower count in the quotient and its consequences for the sources. |
| support | [Fresh rows](#fresh) | Exact zeros and directional derivatives at independent copies. |
| support | [Weights](#weights) | Principal minors of derivative matrices and stable interpolation with common denominators. |
| support | [Adaptive list](#adaptive) | Uniformity over all admissible lists on the fresh rectangle. |
| support | [Failure](#failure) | Changing only the target coordinates to obtain a polynomial relation. |
| support | [Rectangle](#rectangle) | A spanning cross list that detects the specified directions. |
| support | [Parameter count](#variables) | Old system and common rational parameters. |
| support | [Interpolation](#rank) | Product polynomials at many rows and the rank contradiction. |
| support | [Deterministic precision](#precision) | Logarithmic cube scale. |
| support | [Extra rows](#changes) | Bounded changes with at most exponentially many support assignments. |
| support | [Examples](#example) | An obtainable square and a case requiring the lifted channels. |
| support | [Adaptive weights](#limits) | Failure without restrictions on site-dependent choices. |
| support | [singular-size question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for a singular denominator. |
| support | [the second-site prescription](Yin_C_F0571_v1.md#surjection) | Comparison with full prescriptions in a strict block. |
| dependency | [row construction for the lifted observation](Yin_C_F0623_v1.md#active) | Algebra of the two systems, selector, observation and amplified row spaces. |
| support | [polynomial site test](Yin_C_F0539_v1.md#statement) | Earlier homogeneous test with a bounded frame. |
| dependency | [independent Hermitian arrays](Yin_C_F0592_v1.md#statement) | Array model and independence. |
| dependency | [middle equations](Yin_C_F0623_v1.md#statement) | Strict nonconstant numerator and amplified equations. |
| dependency | [ordinary sites](Yin_C_F0502_v1.md#ordinary) | Two ranges with summable exceptions. |
| dependency | [ordinary polynomial norm bound](Yin_C_F0523_v1.md#proof) | Sparse sources on available sites and polynomial norm bounds. |
| dependency | [candidate weights](Yin_C_F0441_v1.md#statement) | Sizes of the candidate drives and edgewise independence. |
| dependency | [minimal row pair](Yin_C_F0622_v1.md#argument) | Final equal pair for the trace on the indicated copies. |
| dependency | [removing common kernels](Yin_C_F0622_v1.md#reconstruct) | Iteration on the common noise kernel and the projected coordinates. |
| dependency | [the two-type test](Yin_C_F0494_v1.md#statement) | Vector estimate for a fixed positive observed fraction. |
| dependency | [extra independent arrays and omitted columns](Yin_C_F0623_v1.md#spread) | Enlarged system, recurrence, vector test (18) and the extra array construction. |
| dependency | [ordinary recurrence](Yin_C_F0502_v1.md#spread) | Uniform recurrence on the ordinary part. |
| dependency | [linear concentration estimate (6)](Yin_C_F0398_v1.md#proof) | Good rows and one-dimensional anti-concentration. |
| dependency | [the Boolean derivative estimate](Yin_C_F0570_v1.md#statement) | A surviving group for any of the fixed-degree derivative tests. |
| dependency | [the row test](Yin_C_F0623_v1.md#row) | Resampling independently with the conditional translation. |
| dependency | [separated polynomial product argument](Yin_C_F0491_v1.md#rank) | Independent word selection and dimension argument. |
| dependency | [the real quantifier elimination convention](Yin_C_F0583_v1.md#convention) | Quantified finite systems and selection of witnesses. |
| dependency | [linear hyperplane count](Yin_C_F0398_v1.md#spread) | Sampling column supports for all scalar tests. |
| dependency | [the polynomial sign bound](Yin_C_F0409_v2.md#signs) | Count of the relevant patterns in fixed real dimension. |
| dependency | [weak singular laws](Yin_C_F0397_v1.md#weak) | Uniform small rank deficit by finite covers. |
| dependency | [free injectivity of the strict block](Yin_C_F0385_v15.md#statement) | Free kernel test on the regular chart. |
| support | [the extra vanishing conditions (3)](Yin_C_F0624_v1.md#derivative) | Comparison with the constraints on the responses. |
| dependency | [border \(H_E\)](Yin_C_F0621_v1.md#border) | Affine systems with transverse borders. |
| dependency | [the derivative formula (5)](Yin_C_F0570_v1.md#response) | Interpreting the extra rows for a changed marked star. |
| review | [Independent review](../audits/reviews/Yin_R_F0630_v1.md#finding) | Independent review of the single-orientation prescription with arbitrarily large auxiliary components, including its directional interpolation bound and prescribed extra rows. |
