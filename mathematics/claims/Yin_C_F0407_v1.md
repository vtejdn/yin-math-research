---
author: Yin
---

# Restoring pairs of sites with arbitrary complex directions in a Wigner pencil

<a id="statement"></a>
## A possible single exceptional direction

Use the deterministic old matrices \(M\) of the [one-site result](Yin_C_F0405_v1.md#statement), with \(n\) sites and \(q\) channels at each site.
Assume its old singular gap (1) at a fixed \(k\ge0\), the norm bound \(\|M\|\le e^{o(n)}\), the joint spread hypothesis (2) for \(M,M^*\), and the bounded coefficients \(B_j\) satisfying (3).
Take \(2r\) new sites for a fixed \(r\ge\max(1,k-1)\).
From each new site \(a\), take independent fresh entries \(w_{aji}\) to the old sites as in (4) there.
They have mean zero and second absolute moment \(1/n\).
Use independence also across new sites and the same cutoff for these finitely many rows.
There is **no** condition on the pseudovariances.
Form
\[
 \widehat M=\begin{pmatrix}M&C\\R&D\end{pmatrix},\qquad
     R_{ai}=\sum_j w_{aji}B_j,\qquad C_{ia}=\sum_j\overline{w_{aji}}B_j ,
\]
where \(D\) is any deterministic \(2rq\)-square block with \(\|D\|\le e^{o(n)}\).
For every \(b>0\),
\[
                    \mathbb P\{s_2(\widehat M)\le e^{-bn}\}\to0 .       \tag{1}
\]
The same holds with \(s_1\) when \(k=0\), or when \(k\) is even and \(r\ge3k\).
The stronger conclusion for \(k=0\) needs only one pair.

Here is also a necessary condition for failure at \(s_1\) when \(k=1\).
Let \(Y,W\) be the old right and left bottom unit vectors with \(MY=s_1(M)W\), \(M^*W=s_1(M)Y\), taking either unit choice on each side at a zero singular value.
At site \(a\), select \(i\) uniformly from the old sites good for (4) of the one-site result in every new row and color, and \(j\) uniformly among colors.
Use an independent difference at this position with the weighted direction law of [the sign test](Yin_C_F0405_v1.md#signs).
Thus for two independent copies and \(\Delta=w'_{aji}-w_{aji}\), sample \(\theta=\Delta/|\Delta|\) with weight proportional to
\[
                    |\Delta|^2\mathbf1_{\{1/n\le|\Delta|\le2\eta_n\}} .
\]
A probe on this site has observations
\[
           P=\bar\theta W_i^*B_j,\qquad Q=\theta B_jY_i .                \tag{2}
\]
Call \(V_a=\binom{P^{\mathsf T}}{Q}\) the column of length \(2q\) obtained by stacking the two \(q\)-columns \(P^{\mathsf T},Q\).
If for some \(b>0\) the probability of \(s_1(\widehat M)\le e^{-bn}\) stays bounded below positively along a subsequence, there is \(c>0\) on that subsequence such that **for every new site** \(a\), \(q+1\) independent probes satisfy
\[
              \mathbb P\{s_{\min}([V_a^{(1)},\ldots,V_a^{(q+1)}])
                                         \ge e^{-cn}\}\to0 .            \tag{3}
\]
For a tall matrix the minimum is over unit input vectors.
Here and below ordinary transpose and adjoint are distinguished.

<a id="experiment"></a>
## The top coefficients that would have to vanish

Write \(m=2rq\) and \(h=2m\).
Use singular isometries \(W,Y\) of width \(k\), with small singular diagonal \(S\), and \(G\) the inverse on the complementary singular spaces extended by zero, so that
\[
               MG=I-WW^*,\qquad GM=I-YY^*,\qquad \|G\|\le e^{o(n)} .
\]
As in the [old-space reduction](Yin_C_F0405_v1.md#reduction), the remaining block is
\[
                     T=\begin{pmatrix}
                       S&W^*C\\ RY&D-RG C
                     \end{pmatrix}.                                     \tag{4}
\]
Outside probability tending to zero all norms of this block, the eliminating maps and their inverses are at most \(e^{o(n)}\), by \(\|R\|+\|C\|\le n\) there.
The discarded block has inverse norm at most \(e^{o(n)}\).
Use \(t=k\) for an assertion at \(s_1\), \(t=k-1\) for (1) if \(k\ge1\).
For \(k=0\) use just the stronger assertion.
Choose any sets of \(t\) old row and \(t\) old column indices, retaining **all** new indices.
If the corresponding assertion fails along a subsequence with lower probability \(p>0\), the determinant of this minor of (4) is bounded by \(e^{-bn+o(n)}\) with probability at least \(p-o(1)\).
Indeed one or two small singular values transfer to (4), respectively, and the smallest singular value of the minor is bounded by the corresponding singular value by restriction and projection.

Let \(F_t\) denote the minor determinant with \(S=0,D=0\).
It is homogeneous of degree \(h\) in the fresh edges and their conjugates, including the possibility that it vanishes identically.
Each last row contributes one row variable, and each last column one column variable.
In the original determinant any term using \(D\) has smaller degree, and terms of degree \(h\) using \(S\) contribute at most \(e^{-a_0 n+o(n)}\) to any given coefficient by the old gap at \(a_0>0\).
Use arbitrary \(a_0>0\) for \(k=0\).

For any \(k\), sample probes as for (2), allowing repetitions of the specified new sites.
A probe \(u\) supplies one block \(\theta B_j\) at \(i\) in its row \(R(u)\) and \(\bar\theta B_j\) in its column \(C(u)\).
Add rows and columns with the **same formal coefficient** and embed them at the specified new sites.
Let
\[
                  f(u_1,\ldots,u_h)
                =[z_1\cdots z_h]F_t\left(\sum_{\ell=1}^h z_\ell u_\ell\right)
\]
denote the indicated coefficient using these embeddings.
For independent probes at any prescribed new sites, along the failing subsequence,
\[
      \mathbb P\{|f(u_1,\ldots,u_h)|\ge e^{-c_0 n}\}\to0,\qquad
                         c_0=\tfrac14\min(a_0,b).                       \tag{5}
\]

To verify this, sampling coincident old sites among these probes costs \(O(1/n)\).
If (5) fails, a positive fraction in the joint experiment of colors, distinct old sites and weighted directions gives modulus at least the stated bound.
As in the [one-site probability proof](Yin_C_F0405_v1.md#signs), use independent pairs of copies and independent signs at every fresh position, thinning only positions at the jointly good old sites.
Each such position is accepted with probability \(p_n=1/(8n\eta_n^2)\), and \(np_n\to\infty\).
For a fully accepted list with the stated bound, the coefficient of the \(h\) corresponding signs, after reducing squares to one, has modulus at least
\(2^{-h-1}n^{-h}e^{-c_0 n}\).
Indeed the directions after acceptance have the given law, the differences supply the factors \(|\Delta|/2\), and the errors from \(S\) are smaller even after accounting for the bounded number of orientations.
At degree \(h\) these signs require one position each.
The expected number of successful lists is at least a fixed positive multiple of \((np_n)^h\).
Pairs sharing \(l\) old sites cost at most \(O((np_n)^{2h-l})\) in the second moment sum for \(1\le l\le h\), since the number of distinct positions is at least \(2h-l\).
Disjoint lists are independent.
With probability tending to one a positive fraction of this expected lower count survives and only \(O(np_n)\) positions are accepted.
A greedy matching of disjoint positions then has size at least a constant times \(np_n\).
The real or imaginary part keeps at least half that count at the coefficient threshold divided by \(\sqrt2\).
Conditional on all copies and thinnings, [Meka, Nguyen and Vu, Theorem 1.6](../audits/literature/MNV16/Yin_U001.md#matching-rank), journal PDF p. 3, gives a probability tending to zero on any interval of this width after scaling to unit width.
The original disk of radius \(e^{-bn+o(n)}\) has smaller projected diameter.
This contradicts the lower probability for (4), proving (5).
This use takes the recorded theorem at its statement.

<a id="witnesses"></a>
## Finite lists with arbitrarily small exponential losses

Use the local observations and ordered returns
\[
     P_a(u)=W^*C(u),\qquad Q_a(u)=R(u)Y,\qquad
                     K_{ab}(u,v)=R(u)G C(v) .                           \tag{6}
\]
The first two have sizes \(k\)-by-\(q\) and \(q\)-by-\(k\).
All variables in (6) will be combined **linearly** over a field, with no additional conjugations.
The original phases are already present in the probes.

We need two kinds of finite lists, all with distinct old sites.
For any fixed \(\epsilon>0\) the following tests hold with probabilities bounded below positively for large \(n\), using independent probes.
The bounds may depend on \(\epsilon\) and the test, but the numbers of probes in a given test do not depend on \(\epsilon\).

* At each new site and for \(k>0\), a list of \(qk\) probes gives a basis of \(P\)-values with inverse coordinate norm at most \(e^{\epsilon n}\).
  Another such list works for \(Q\).
  This follows from the [basis selection](Yin_C_F0405_v1.md#linear) on \(W,Y\) with empty forcing at sufficiently small positive exponent.
  The phases are unit scalars in each separate test, and choosing the needed colors uniformly costs at most a constant factor.
* For each ordered pair \(a\ne b\) and any fixed \(l\ge1\), one can form \(l\) linear combinations \(v_1,\ldots,v_l\) at site \(b\) and \(l q^2\) probes \(u\) at \(a\) so that the lists
\[
                   (K_{ab}(u,v_1),\ldots,K_{ab}(u,v_l))
\]
  form a basis of \(M_q(\mathbb C)^l\).
  The coefficients of all combinations and the inverse coordinate norm are bounded by \(e^{\epsilon n}\).

Here are details of the second assertion.
At \(b\) take \(l\) disjoint groups each of \(g+qk\) probes, where \(g\) is the number of colors.
In each use one block \(B_j\) per color on its own site, compensating the unit phase, and adjust on a separate \(P\)-basis to make \(W^* C(v_\nu)=0\).
This gives \(C_0=[C(v_1),\ldots,C(v_l)]\) with \(s_{\min}(C_0)\ge\sqrt c\) by (3) of the old hypotheses, using disjoint groups.
There is no adjustment when \(k=0\).
The total list has a fixed positive fraction of choices for any small fixed basis exponent.
We may therefore require joint spread on its site set for \(d=lq\), by choosing the exceptional fraction after this lower probability is known.
All input restrictions discard only \(o(n)\) old sites.

Now \(M G C_0=C_0\), so \(Z'=G C_0\) has least singular value at least \(e^{-o(n)}\).
Its polar frame has residual supported on the chosen sites.
Apply the row basis selection to that frame on \(lq^2\) separate probes of \(a\), then transfer to \(Z'\) by the right Gram factor whose inverse norm is at most \(e^{o(n)}\).
This gives the required basis with positive conditional probability uniformly in the first lists.
Taking both basis exponents small compared with \(\epsilon\) gives the asserted cost.
The argument uses no restriction on the reverse observations of the chosen combinations.

<a id="field"></a>
## Passing to exact finite-dimensional identities

Take countably many disjoint lists for the first test, infinitely many for each site and orientation, and one for each ordered pair and \(l\) in the second test.
If disproving (3), failure for every \(c>0\) yields a fixed site after passing to a subsequence of tolerances decreasing to zero, by finiteness.
At arbitrarily small positive tolerances the event in (3) for this site then has positive limsup probability along the failing sizes.
Add infinitely many lists for that site testing \(q+1\) columns at those thresholds.
For each \(\epsilon>0\) the test at \(e^{-\epsilon n}\) has probability bounded below positively on arbitrarily large sizes.

At stage \(j\) choose a size on the failing subsequence and realize the first \(j\) lists at \(\epsilon=1/j\), with distinct old sites across all of them.
These finitely many tests have positive joint probability bounded below on arbitrarily large sizes by independence of the sampled probes at fixed old data, before excluding collisions.
The collisions have probability tending to zero.
By (5) we may impose \(|f|<e^{-c_0 n}\) on every choice of \(h\) distinct labels from these lists and every indicated minor simultaneously.
Choose the sizes strictly increasing.
Each label is used from the stage when it first appears.
In particular all the witness bounds eventually have cost \(e^{o(n)}\).

For clarity we describe the field used to record this selection.
Take the countably many scalar sequences of entries in (6) for all labels and pairs of labels, the witnessing coefficients and inverse coordinate maps, and any left inverses from the optional extra tests.
Unspecified initial entries may be set to zero.
All are bounded in modulus by \(e^{o(n)}\).
Include rational constants.
Take a diagonal subsequence so that for every polynomial in these sequences with rational coefficients the limit of \(n^{-1}\log|\cdot|\) exists in \([-\infty,0]\), using \(\log 0=-\infty\).
In this countable ring of polynomial expressions, sequences with strictly negative limit form a proper prime ideal.
Indeed sums preserve strict negativity and the exponential rates add under products.
Pass to the quotient and its fraction field \(\mathbb F\).
It is infinite of characteristic zero.
All witness inverses still work by the polynomial identities, and (5) gives zero for each selected distinct-label coefficient.
The field construction uses only scalar entries and bounded-size operations, never a matrix inverse with a growing number of indices inside the field.

Let \(H_a\) be the space of finite formal linear combinations over \(\mathbb F\) of the probe labels for site \(a\).
Use (6) by linear and bilinear extension.
Write \(\mathcal A_a\) for the eventual span of \((P_a,Q_a)\) after arbitrary finite deletions of labels.
Precisely, choose a finite deletion minimizing the dimension of the remaining span.
Further finite deletions leave that span unchanged, and any other cofinite set of labels contains it in its span.
The two projections of \(\mathcal A_a\) are onto by the repeated first test.
For an extra test at \(k=1\), we have \(\dim\mathcal A_a\ge q+1\) at its site.
Every prescribed element of \(\mathcal A_a\) may be realized repeatedly with mutually disjoint finite supports.

For \(a\ne b\), let \(\mathcal B_{ab}\) be the span of
\[
                  (K_{ab}(u,v),K_{ba}(v,u))                             \tag{7}
\]
after restricting \(H_a,H_b\) to subspaces of finite codimension minimizing the dimension of this span.
Again it is stable under any further finite-codimension restrictions by minimality.
Both projections are onto \(M_q(\mathbb F)\).
Indeed for any nonzero linear functional \(A\) on \(M_q(\mathbb F)\), the scalar bilinear form \(A K_{ab}\) has infinite rank.
For every \(l\) the second test gives \(l\) independent functionals on \(H_a\) by evaluation on the \(v_\nu\).
This follows since the tuples of \(K\)-values span the full product and \(A\ne0\).
A form zero on a product of subspaces of finite codimension has finite rank, bounded by the sum of the codimensions by choosing complements.
Thus no such \(A\) annihilates the first projection, and the reverse ordered test gives the other.
We may arrange that all these minimizing restrictions are in force simultaneously by intersection for the finitely many pairs.

<a id="polarization"></a>
## A determinant with independently prescribed linear and quadratic entries

Pair the new sites arbitrarily.
For each pair \(a,b\) choose \( (U_{ab},U_{ba})\in\mathcal B_{ab}\), putting these two blocks into positions \(ab,ba\) of an \(m\)-square matrix \(U\) and zero elsewhere.
Choose \((P_a,Q_a)\in\mathcal A_a\) at every site, concatenating horizontally into \(P\) and vertically into \(Q\).
For every choice of \(t\) old row indices \(I\) and \(t\) old column indices \(J\), (5) implies the identity
\[
                    \det\begin{pmatrix}
                          0&P_{I,:}\\ Q_{:,J}&-U
                        \end{pmatrix}=0                                \tag{8}
\]
over \(\mathbb F\).

Here is the precise polarization argument.
Use \(2t\) early arguments and \(m-t\) pairs of late arguments, giving \(2m=h\) arguments in all.
We have \(m\ge k\) for the stated \(r\).
Each early argument realizes the whole chosen tuple of observations at all sites by summing over sites, using disjoint labels across arguments.
Every late argument has zero observations.
Give a late pair one argument at site \(a\), one at \(b\) in a matched pair, keeping both in the minimizing subspaces.
Force all ordered returns between a late argument and any earlier argument outside its own pair to vanish, in both orders, and avoid all their labels.
These are finite-codimension linear restrictions at each step.
The possible joint returns still span \(\mathcal B_{ab}\).
The two arguments within a pair have disjoint labels since \(a\ne b\).
The coefficient \(f\) on these \(h\) arguments is zero by multilinearity and pairwise disjointness of their label supports.

In every contributing product the old rows and columns need \(2t\) linear observations.
They must use every early argument, since the late ones have zero observations.
Each quadratic entry therefore uses a matched late pair and its two ordered returns.
No pairing from earlier to later remains.
By linearity in the joint return of the **last** pair, we may substitute any prescribed member of its entire span, while preserving the zero identity.
We may sum also over different matched site pairs.
This allows the whole target \(U\) as the contribution of that pair.
Proceed backwards through the late pairs, since the substituted value no longer depends on earlier arguments.
Every late pair can thus supply \(U\).
After substitution, the coefficient is \((2t)!(m-t)!\) times the determinant in (8).
Indeed every term there has \(2t\) observations and \(m-t\) quadratic slots, and the two orders in a late pair occupy different blocks.
This proves (8) without treating reflected entries as independently sampled.

<a id="rank"></a>
## The effect of one pair on the remaining rank

Inside each \(\mathcal B_{ab}\) there is a member with both matrices invertible.
The product of the determinant polynomials is nonzero since both projections are onto, and the field is infinite.
This holds on a set spanning \(\mathcal B_{ab}\), since a nonzero linear functional cannot vanish wherever that product is nonzero.
Thus \(U\) can be invertible.
For \(k=0\) this already contradicts (8).
In general the Schur complement in (8) says that all \(t\)-square minors vanish in every sum, one term per pair, of the following \(k\)-square matrices
\[
          T_{ab}=P_a U_{ba}^{-1}Q_b+P_b U_{ab}^{-1}Q_a .                 \tag{9}
\]
The observed pairs \((P_a,Q_a),(P_b,Q_b)\) can be chosen independently in their spaces.
The two invertible blocks in (9) vary jointly in \(\mathcal B_{ab}\).
Each summand can be scaled by any scalar by scaling both observations at one site.
A zero-size minor is one.

For a given pair and nonzero \(x,y\in\mathbb F^k\), suppose
\[
                           x^{\mathsf T} T_{ab} y=0                       \tag{10}
\]
for every choice.
If \(P_a^{\mathsf T}x=0\), varying \(P_b\) freely shows \(Q_a y=0\).
Both maps \((P_a,Q_a)\mapsto P_a^{\mathsf T}x,Q_a y\) are onto \(\mathbb F^q\).
They therefore have the same kernel.
Likewise at \(b\), so there are invertible matrices \(C_a,C_b\) such that
\[
    Q_a y=C_a P_a^{\mathsf T}x,\qquad Q_b y=C_b P_b^{\mathsf T}x,\qquad
                     U_{ba}=-C_b U_{ab}^{\mathsf T} C_a^{-\mathsf T}.    \tag{11}
\]
The last relation comes from substituting the first two in (10) and using both free projections of \(P_a,P_b\).
It holds throughout \(\mathcal B_{ab}\) by the spanning observation.
In particular for fixed \(y\ne0\), the vectors \(T_{ab}y\) span a space of dimension at least \(k-1\).
Two independent annihilators \(x\) would give two different kernels for \(P_a^{\mathsf T}x\) by surjectivity onto all \(P_a\).
At \(k=1\), (10) forces each \(\mathcal A\) in that pair to be the graph of an invertible map from the \(P^{\mathsf T}\) coordinates to the \(Q\) coordinates.
This contradicts the extra test of dimension at least \(q+1\) at the designated site and proves (3).

Start with a sum of rank zero.
At any current sum \(A\) of rank less than \(k-1\), take a nonzero \(y\) in its kernel.
One unused pair can supply \(T_{ab}y\) outside its range by the dimension bound.
For some scalar \(s\), \(A+s T_{ab}\) has larger rank.
Indeed in bases reducing \(A\) to an identity and zeros, a minor one size larger has nonzero linear coefficient from this test on the kernel and cokernel.
After at most \(k-1\) pairs we reach rank at least \(k-1\).
This contradicts (8) at \(t=k-1\) and proves (1).

<a id="parity"></a>
## The remaining obstruction forces odd dimension

Suppose \(k\ge2\), \(r\ge3k\) and no sum (9) is invertible.
Reach a rank \(k-1\) matrix \(A\) with at most \(k-1\) pairs as just proved.
Fix right and transpose null vectors \(y_0,x_0\) of \(A\).
For every unused pair, \(x_0^{\mathsf T}T_{ab}y_0=0\) by the linear coefficient of \(\det(A+sT_{ab})\).
Its vectors \(T_{ab}y_0\) thus span exactly the range of \(A\).
Choose another \(k-1\) pairs successively, each supplying one matrix \(T_j\) so these \(k-1\) vectors form a basis of that range.
Let
\[
                          A(s)=A+\sum_{j=1}^{k-1}s_j T_j .
\]
Its determinant vanishes identically and a fixed \((k-1)\)-square minor is nonzero at zero.
Use rational right and transpose null vectors \(y(s),x(s)\) near zero, normalized by fixed linear functionals to have value one under those functionals.
One can take columns and rows of the adjugate divided by the chosen evaluations, rescaling the initial vectors.
The \(k\) vectors \(y(0),\partial_1 y(0),\ldots,\partial_{k-1}y(0)\) form a basis, since
\[
                       A\partial_j y(0)=-T_j y(0).
\]
All derivatives here are formal rational derivatives with denominators nonzero at zero.

Use each of the remaining pairs in turn, over the rational function field in the \(s_j\).
Equation (10) holds with \(x(s),y(s)\) by the same determinant coefficient, hence (11) holds there.
This field extension is legitimate since the tested identities after clearing the invertible determinants are polynomial identities on vector spaces over an infinite field.
For each pair the two matrices in (11) at \(s\) must be a common scalar multiple of their values at zero.
Indeed the last equation gives
\[
              C_b(0)^{-1} C_b(s) V= V C_a(0)^{-\mathsf T} C_a(s)^{\mathsf T}
\]
for every \(q\)-square \(V\), by surjectivity onto \(U_{ab}\).
Taking \(V=I\) and then matrix units proves the assertion.
Write \(z(s)\) for \(x(s)\) times that scalar.
Then \(Q_a y(s)=C_a(0)P_a^{\mathsf T}z(s)\) and the same identity holds at \(b\).

For this pair \(z(s)=F y(s)\) for a constant \(k\)-square matrix \(F\).
Indeed choose \(P_a\)'s so the first component of \(P_a^{\mathsf T} z\) gives each coordinate of \(z\) in turn and use the corresponding \(C_a(0)^{-1}Q_a y\).
Since \(y(0)\) and its derivatives span, the identities become
\[
            Q_a=C_a(0)P_a^{\mathsf T}F,\qquad
            Q_b=C_b(0)P_b^{\mathsf T}F .
\]
Here \(F\) is invertible by surjectivity onto \(Q_a\).
Any two such matrices \(F,F'\) are proportional.
Indeed \(F^{-1} F' y(s)=\lambda(s)y(s)\) for a rational scalar, since both images are proportional to \(x(s)\).
This scalar is constant, being a root of a fixed characteristic polynomial.
For instance, factor the polynomial over a splitting field and use that rational functions form a field there.
The spanning derivatives now give \(F^{-1}F'=\lambda I\).
Absorb these constant multiples into the two \(C\)'s of each pair to use a single \(F\) for all the remaining pairs.

By (11) each such pair gives all matrices
\[
                       (P_a J P_b^{\mathsf T}
                             -P_b J^{\mathsf T}P_a^{\mathsf T}) F ,
                        \qquad J=U_{ba}^{-1}C_b ,
\]
for a fixed invertible \(J\) in that pair and freely chosen \(P_a,P_b\).
These include \((u v^{\mathsf T}-v u^{\mathsf T})F\) for arbitrary vectors \(u,v\), by taking two rank-one matrices using row factors with pairing one through \(J\).
If \(k\) is even, \(k/2\) remaining pairs suffice for an invertible sum by using consecutive pairs of coordinate vectors.
All earlier pairs may now be set to zero.
There are at least \(r-2(k-1)\) remaining pairs.
The contradiction proves the claimed stronger bound for even \(k\).

The determinant identities used here concern only the leading coefficients on distinct old sites.
In particular the proof does not derive a symmetry of the entire old array from (11), and it does not decide whether one exceptional direction persists at odd \(k\).

## Current assessment

[Selected decision](#decision-pairs-reviewed)

## Assessment history

### Decision pairs-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T15:09 |
| status | open |
| reason | Tests on finitely supported solutions give separate surjectivity for the two ordered products even after imposing finitely many linear constraints. The candidate uses disjoint probes to pass to the resulting finite-dimensional determinant and identify the parity restriction. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Pair restoration](#statement) | Deterministic hypotheses, second and first singular conclusions and the necessary test at a single old direction. |
| argument | [Experiment](#experiment) | Entire proof from the old singular decomposition and sign coefficients through the parity step. |
| support | [Witnesses](#witnesses) | Positive fractions of lists for each observation and every finite rank test on an ordered product. |
| support | [Field](#field) | Simultaneous selection, scalar sequences, finite deletions and finite-codimension restrictions. |
| support | [Polarization](#polarization) | Recovering the determinant by backwards replacement of matched pairs on disjoint supports. |
| support | [Rank](#rank) | Projection arguments, single-direction graphs and rank increase to all but one dimension. |
| support | [Parity](#parity) | Rational kernels, common right factor and even-dimensional contradiction. |
| dependency | [One-site hypotheses](Yin_C_F0405_v1.md#statement) | Old gap, joint spread, coefficients, cutoff, centering and independence for each new site. |
| dependency | [Thinning](Yin_C_F0405_v1.md#signs) | Weighted directions, copies and sign matching, using (5) here in place of a two-dimensional covariance bound. |
| dependency | [Bases](Yin_C_F0405_v1.md#linear) | Quantitative disjoint basis selection and exceptional fractions. |
| dependency | [Reduction](Yin_C_F0405_v1.md#reduction) | Old singular bases, elimination maps and norm estimates. |
| dependency | [Matching theorem](../audits/literature/MNV16/Yin_U001.md#matching-rank) | Meka, Nguyen and Vu, Theorem 1.6, journal PDF p. 3, for the real projection at fixed degree \(4rq\). |

### Decision pairs-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T15:14 |
| status | proved |
| reason | Two ordered returns can be tested on disjoint old sites even if the positions have just one real direction. Independent review verifies the simultaneous choice, determinant identity, rank increase and even-dimensional conclusion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Pair restoration](#statement) | Deterministic hypotheses, second and first singular conclusions and the necessary test at a single old direction. |
| argument | [Experiment](#experiment) | Entire proof from the old singular decomposition and sign coefficients through the parity step. |
| support | [Witnesses](#witnesses) | Positive fractions of lists for each observation and every finite rank test on an ordered product. |
| support | [Field](#field) | Simultaneous selection, scalar sequences, finite deletions and finite-codimension restrictions. |
| support | [Polarization](#polarization) | Recovering the determinant by backwards replacement of matched pairs on disjoint supports. |
| support | [Rank](#rank) | Projection arguments, single-direction graphs and rank increase to all but one dimension. |
| support | [Parity](#parity) | Rational kernels, common right factor and even-dimensional contradiction. |
| dependency | [One-site hypotheses](Yin_C_F0405_v1.md#statement) | Old gap, joint spread, coefficients, cutoff, centering and independence for each new site. |
| dependency | [Thinning](Yin_C_F0405_v1.md#signs) | Weighted directions, copies and sign matching, using (5) here in place of a two-dimensional covariance bound. |
| dependency | [Bases](Yin_C_F0405_v1.md#linear) | Quantitative disjoint basis selection and exceptional fractions. |
| dependency | [Reduction](Yin_C_F0405_v1.md#reduction) | Old singular bases, elimination maps and norm estimates. |
| dependency | [Matching theorem](../audits/literature/MNV16/Yin_U001.md#matching-rank) | Meka, Nguyen and Vu, Theorem 1.6, journal PDF p. 3, for the real projection at fixed degree \(4rq\). |
| review | [Independent review](../audits/reviews/Yin_R_F0411_v1.md#finding) | All deterministic hypotheses, probabilities and algebraic arguments including the necessary condition for a single old exceptional direction. |
