---
author: Yin
---

# Polynomial separation of projected integer rows and exponential growth in every modular error power

On 28 December 2026 UTC I developed this deduction for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
The distance between the ends of the central binomial enters the [cost estimate of C642](Yin_C_A0642_v1.md#cost-of-the-fixed-right-factor).
Here the estimate counts only cosets of the central cyclic subgroup and allows a short central polynomial.
I use the different right factors of [C1358](Yin_C_A1358_v1.md#integral-lifts-and-their-ranks) without appending extra factors to them.
The point is that on these complexes a small output set confines the whole inverse problem, with a bound also for approximate solutions.

## Statement

### A projection and finite sets of labels

Take either point set in [C1358](Yin_C_A1358_v1.md#points-lines-and-groups), the finitely presented torsion-free central extension \(H=\widetilde G\), and \(Z_0=\langle\zeta\rangle\) infinite cyclic in its center.
Use \(k=\mathbb F_q\), \(q=p^a\), \(m\) points, \(r\) marks, \(t=aqr\), \(b=am\), so \(t>b\).
Use the integral right factor \(V=\mathcal D_1\) of size \(b\times t\) in [C1358 (4)](Yin_C_A1358_v1.md#integral-lifts-and-their-ranks).
Choose any realization satisfying the entrywise Gram estimate after projection and the whole matrix estimate (8) there for the transposed block array, as [specified below](#the-oriented-incidences).
These are simultaneous events of probability tending to one in that construction.
There is an integral \(t\times b\) matrix \(U\) with
\[
                        UV\equiv(1-\zeta)I_t\pmod p .
\]
In the assertions below one can use **any** integral \(U\) over \(H\) satisfying this congruence.

Let \(\Gamma\) be any discrete overgroup of \(H\).
Use left convolution, regular trace summed on matrix diagonals, and \(P=\pi_{\ker V}\).
For rows, use right multiplication and the coefficient Hilbert norm \(\|\cdot\|_2\).
Count the left cosets \(x Z_0\) meeting the collected support of a row or matrix \(f\) by \(N(f)\), taking the union over entries.
All constants \(C\ge1\) below can be enlarged and depend only on the fixed right factor and incidence data.

For every row \(f\in(\mathbb Z\Gamma)^{1\times t}\),
\[
                fP\ne0\quad\Longrightarrow\quad
                \boxed{\ \|fP\|_2\ge C^{-1}(1+N(f))^{-C}\ }.          \tag{1}
\]
The bound is independent of all coefficient heights.
If \(fP=0\) then \(f=xV\) for a unique square-summable row \(x\).
It has finite support, \(N(x)\le C N(f)\), and a common positive integer denominator at most \(C(1+N(f))^C\).

For any finite list of such integer rows \(f_i\), write \(n\) for the number of **individual group labels** in the union of their supports.
Let \(K\) be the ordinary complex Gram matrix of the vectors \(f_iP\) in the coefficient Hilbert space.
Then
\[
                         \prod_{\lambda_j(K)>0}\lambda_j(K)
                                      \ \ge\ \exp(-Cn).               \tag{2}
\]
This is a finite Gram determinant estimate.
It does not give the same estimate per site for an infinite family of translates.

### All multipliers and all positive powers

For each integer \(h\ge1\) let \(Y_h\in\mathbb Z[\zeta^{\pm1}]\) be nonzero with \(1\)-norm \(\exp(o(h))\) as \(h\) tends to infinity.
For any integral \(t\)-square matrix \(T_h\) over \(\Gamma\),
\[
              T_hP=p^{-h}Y_hP
             \quad\Longrightarrow\quad N(T_h)\ge \exp(c h)            \tag{3}
\]
for a fixed \(c>0\) and all sufficiently large \(h\).
Here and below the same estimates apply when the overgroup varies.
In particular **every** solution of
\[
                      M_h V=Y_h I_t\pmod{p^h}
\]
has \(N(M_h)\ge \exp(c' h)\) after collection even in the residue ring, for some \(c'>0\).

Put \(D=((1-\zeta)I_t-UV)/p\).
Then for all sufficiently large \(h\),
\[
                              N(D^h)\ge \exp(c h).                     \tag{4}
\]
Both the projection equation and the congruence are attainable with polynomials of degree \(O(h^2\log(2+h))\) and coefficients in \(\{0,1,-1\}\).
Their exponents need not be far apart on an exponential scale.
These conclusions obstruct the small-support route through [C564 (2)](Yin_C_A0564_v1.md#a-determinant-from-an-increase-in-rank) on these fixed right factors.
They leave open the lower bounds of the Task.

## Argument

### The oriented incidences

The factor \(V\) is the lifted right leg matrix \(\widehat D\) in C1358 followed by a fixed invertible numerical block matrix and a signed monomial permutation.
We retain those last operations for the integral equations.
For norm estimates we can remove them at a fixed bounded cost.
The right leg at a point \(z\) and a tip of type \(W_v\) uses the group label \(g_{r_{z,v}}\).
Its row block consists of the lifted multiplication matrices of the coefficients \(c_j(z)\), \(j\) running through the marks.
On transposing the coefficient vectors to columns, denote the resulting \(ar\times a\) block by \(L_z\).
Set \(L=[L_z]_z\).

Apply the output projection and normalization of [C1358](Yin_C_A1358_v1.md#random-coefficient-matrices) to \(L\), writing the result \(F=[F_z]_z\).
The projection kills the common mean, and the normalization is division by \(\nu\sqrt{ar}\) with \(\nu=\sqrt{(p^2-1)/12}\).
We require the [entrywise bound](Yin_C_A1358_v1.md#lower-bounds-on-the-lines) \(|(F^*F-I)_{ij}|\le\epsilon+\epsilon^2\) with \(\epsilon=1/(8aq)\) and the [whole matrix bound](Yin_C_A1358_v1.md#an-upper-bound-on-the-whole-matrix) \(\|F\|^2<q/8\).
The [conditioning estimate](Yin_C_A1358_v1.md#conditioning-and-the-uniform-gap) gives the asserted probability.
On any set \(J\) of at most \(2q\) points, the absolute row sums of the Gram error are at most \(2aq(\epsilon+\epsilon^2)<1/2\).
Thus
\[
            \|F_J w\|\ge 2^{-1/2}\|w\|,\qquad
            L_J\text{ has full column rank}.                          \tag{5}
\]
The second statement also holds after including the invertible numerical operation on a tip.
The modular factorization and \(t>b\) are the [same as in C1358](Yin_C_A1358_v1.md#the-product-on-the-marked-incidences).

Use one copy of the universal cover of the full triangle complex for each coset \(xH\) in \(\Gamma\), choosing one representative.
For a row input to \(V\), group its coefficients into sites \((z,yZ_0)\), each consisting of \(a\) coordinates along the cyclic coset.
For the output before the signed permutation use sites \((v,yZ_0)\) with \(ar\) coordinates along the coset.
The leg sends \(y\) to \(y g_{r_{z,v}}\).
Within \(xH\) this identifies the projected sites with the lifted apexes and tips using paths \(\bar g p_B\) for \(y=xg\), where \(\bar g\) is the image in \(H/Z_0\) and \(p_B\) the based path to the given vertex.
Indeed appending the leg multiplies the index by its based word on the right.
On each cyclic fiber this map is a permutation because \(\zeta\) is central in \(H\).
A tip receives one block per point.
Use the same description also for **single labels** \(y\) as sites in place of \(yZ_0\), pulling back all incidences and choices of direction.
Every leg is still a bijection on its labels.

In each cover choose a root and call a leg retained when its apex is strictly closer than its tip to the root.
The [geometric argument of C1358](Yin_C_A1358_v1.md#orienting-the-legs-in-the-universal-cover) gives the following counts for either choice of sites.

* From each apex at least \(q-1\) of its \(q\) legs are retained.
* At any tip at most \(q\) legs are retained, since their points lie on one line.

In particular on all inputs the retained part of the normalized map has lower bound \(\sqrt{(q-1)/2}\) by (5).
The other part has norm at most \(\sqrt{q/8}\), since each apex contributes there at most once.
The estimates sum over the cyclic coordinates as well, since the incident permutations can be applied before the coefficient matrices.
Consequently \(V\) on rows is bounded below, with closed range.
The projection onto its orthogonal complement acts on rows by right multiplication by \(P=I-V^*(VV^*)^{-1}V\).

### Confining the unknown rows by the output set

Fix a finite set \(S\) of output sites before the signed permutation.
We construct a finite set \(A\) of input sites, initially empty.
Declare a tip exceptional if it belongs to \(S\) or has more than \(q\) discarded incidences from \(A\).
Whenever an apex outside \(A\) has at least \(q/3\) retained incidences at exceptional tips, add it to \(A\) and update the exceptional set.

At every finite stage there are at most \(|S|+|A|/(q+1)\) exceptional tips, since each apex has at most one discarded incidence.
The exceptional set only grows, so counting the retained incidences that justified the additions gives
\[
           (q/3)|A|\le q\big(|S|+|A|/(q+1)\big),\qquad |A|\le 4|S|.
\]
Here \(q\) exceeds \(12\) by the choice in C1358.
Thus the procedure terminates and each outside apex has at least \(q/2\) retained incidences at nonexceptional tips.

For any square-summable input \(x\), at a nonexceptional tip use the retained contributions from **all** apexes together with the discarded contributions from \(A\).
Their point set has size at most \(2q\).
By (5) the combined normalized output over nonexceptional tips has norm at least \(\sqrt{q/4}\|x_{A^c}\|_2\).
The remaining discarded terms have norm at most \(\sqrt{q/8}\|x_{A^c}\|_2\).
Since these tips are outside \(S\), undoing the normalization and the numerical operation gives
\[
                \|x_{A^c}\|_2\le C\|xV-f\|_2                          \tag{6}
\]
whenever \(f\) after undoing the signed permutation is supported in \(S\).
Restriction to a tip commutes with the numerical operation.
The proof first applies to finitely supported inputs and then by continuity.

Let \(P_A\) denote the orthogonal projection in the output Hilbert space onto the complement of the image of rows supported on \(A\).
This image is closed by the lower bound for \(V\).
Take the minimizing row \(x=f V^*(VV^*)^{-1}\), so \(f-xV=fP\).
Using \(x_A\) as a competitor and (6) gives
\[
                     \|fP\|_2\le \|P_A f\|_2\le C\|fP\|_2 .           \tag{7}
\]
The same \(A\) works on the whole indicated output subspace.

### Recovering the input in logarithmically many steps

On any nonempty finite set \(B\) of input sites, call a tip usable if it has at most \(q\) discarded incidences from \(B\).
At most \(|B|/(q+1)\) tips are unusable.
There are at most \(|B|\) discarded incidences from \(B\) and at most \(q|B|/(q+1)\) retained incidences from \(B\) at unusable tips.
Thus fewer than \(2|B|/q\) apexes in \(B\) have no retained leg to a usable tip, by counting all \(q\) incidences at each such apex.

At each usable tip the actual input set in \(B\) has size at most \(2q\).
For this argument use the unnormalized integral blocks \(L_z\) including the invertible integral numerical output operation, after undoing the signed permutation.
Fix a rational left inverse for each nonempty selection of at most \(2q\) blocks by (5).
There are only finitely many choices needed, independent of the sites.
Let \(d\ge1\) be a common integer denominator of their entries.

Starting with \(B=A\), recover in one step every apex having a retained leg to a usable tip.
Use one such tip for each apex, applying the corresponding left inverse to the residual output and undoing the leg permutation on the desired component.
Subtract the image under \(V\) of all recovered inputs, delete them from \(B\), and repeat.
For an output from a row supported on \(A\) this gives the exact input by induction.
The number \(l\) of steps is at most \(C\log(2+|A|)\) by the strict reduction just proved.
Take zero steps for \(A=\varnothing\).

For fixed choices the procedure defines a linear operator \(R_A\) on arbitrary outputs, returning a row supported on \(A\).
Each step has bounded norm on Hilbert space independently of \(A\).
Indeed the selected components of each local left inverse are distinct, different tips have disjoint output blocks, and subtraction uses the fixed bounded operator \(V\).
It follows by iteration and summation that
\[
                       d^l+\|R_A\|\le C(1+|A|)^C .                    \tag{8}
\]
Each step preserves finite support on individual labels and multiplies the necessary denominator by at most a factor \(d\) in the sense of divisibility.
For an integral input to the procedure, \(d^l R_A f\) is therefore integral.

Use cyclic sites and take \(S\) from \(f\), so \(|S|\le t N(f)\) even after the permutation, which only right translates each coordinate by an element of \(H\) and changes signs and positions.
For \(fP=0\), (6) confines the unique minimizing row to \(A\), hence it is \(R_A f\), proving the support and denominator claims.
For \(fP\ne0\) the row \(f-(R_A f)V\) is nonzero.
The corresponding linear map vanishes on the image of \(A\), so (7) and (8) imply
\[
             d^{-l}\le\|f-(R_A f)V\|_2
                    \le(1+\|V\|\|R_A\|)\|P_A f\|_2
                    \le C(1+N(f))^C\|fP\|_2 .
\]
This proves (1).

### Finite Gram determinants

Use single labels as sites and take \(S\) from the whole list, giving \(|A|\le4tn\).
Select \(j=\operatorname{rank}K\) of the \(f_i\) whose images under multiplication by \(P\) are independent.
The empty case is immediate.
By (7) their \(P_A\) images are independent and the determinant of their Gram matrix is at most \(C^{2j}\) times the corresponding principal minor of \(K\), by comparison on all linear combinations.

Adjoin to the selected original rows the images under \(V\) of the \(a|A|\) coordinate rows on \(A\).
They form an independent family together, and their Gram determinant is a positive integer.
Orthogonal elimination of the added rows factors it into the Gram determinant of the \(P_A\) images and the Gram determinant of the added rows alone.
The latter is at most \(\max(1,\|V\|)^{2a|A|}\).
Since \(j\le tn\) and the product in (2) is the sum of the principal minors of order \(j\), all nonnegative, this proves (2).

### Short central targets

The projection \(P\) is nonzero since \(t>b\).
Every nonzero Laurent polynomial \(Y_h\) in \(\zeta\) is injective by Fourier transformation on the infinite cyclic subgroup and decomposition over its right cosets.
In (3) at least one row of \(T_h P\) is nonzero and each has coefficient Hilbert norm at most \(p^{-h}\|Y_h\|_{\ell^1}\).
Apply (1) to obtain the exponential bound.
Lift a modular solution \(M_h\) without enlarging its support and take \(T_h=(Y_h I_t-M_h V)/p^h\).
Then \(N(T_h)\le1+|\operatorname{supp} V|N(M_h)\) by centrality in \(H\), proving the assertion for the residue ring.

For all sufficiently large \(h\) put \(L=\lceil 20h^2\log(2+h)\rceil\).
To each subset of \(\{0,\ldots,L-1\}\) assign the sums of the powers of its elements in degrees \(0,\ldots,h-1\), counting the elements at degree zero.
There are at most
\[
                   \prod_{j=0}^{h-1}(1+L^{j+1})
                       \le 2^h L^{h(h+1)/2}<2^L
\]
possible tuples, the last inequality following by taking logarithms.
Subtract the indicator polynomials of two different subsets with the same tuple.
Their difference \(Y_h\) is nonzero with \(1\)-norm at most \(L\) and has its first \(h\) Taylor coefficients at one equal to zero, by expressing the falling factorials as polynomials.
Thus \(Y_h=(1-\zeta)^h Q_h\) with \(Q_h\in\mathbb Z[\zeta]\) by monic division up to a sign.
For the finitely many smaller \(h\) one may instead take \(\prod_{j=0}^{h-1}(1-\zeta^{2^j})\).

With \(c_0=1-\zeta\), direct multiplication gives
\[
      \left(Q_h\sum_{j=0}^{h-1} c_0^{h-1-j}(pD)^j U\right)V
                              =Y_h I_t-p^h Q_h D^h .
\]
This proves attainability, and \(T_h=Q_h D^h\) satisfies the projection equation.
Multiplication by \(Q_h\) adds no cyclic cosets on \(H\).
Hence (3) proves (4), including at \(p=2\).

## Current assessment

[Selected decision](#decision-reviewed-polynomial-separation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T09:01 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both choices of the point set, the coefficient condition, all overgroups, projection and Gram estimates, arbitrary lifting solutions and every large power. |
| argument | [Argument](#argument) | Orientation, confinement, rational recovery, finite Gram comparison and the central polynomials. |
| dependency | [C1358](Yin_C_A1358_v1.md#decision-reviewed-central-lifts) | Both sets of geometric data and factors, oriented incidence counts, the simultaneous coefficient estimates and the modular product. |
| support | [C642](Yin_C_A0642_v1.md#decision-reviewed-all-precisions) | The geometric sum and the earlier distance obstruction on a different group. |
| support | [C564](Yin_C_A0564_v1.md#decision-reviewed-modular-products) | The determinant test motivating the support question. |

### Decision reviewed-polynomial-separation

| Field | Value |
| --- | --- |
| date | 2026-12-28T09:04 |
| status | proved |
| reason | I accept the recovery and determinant estimates and the resulting exponential lower bounds after the independent check. The projection bounds use the specified lift condition from C1358. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both choices of the point set, the coefficient condition, all overgroups, projection and Gram estimates, arbitrary lifting solutions and every large power. |
| argument | [Argument](#argument) | Orientation, confinement, rational recovery, finite Gram comparison and the central polynomials. |
| dependency | [C1358](Yin_C_A1358_v1.md#decision-reviewed-central-lifts) | Both sets of geometric data and factors, oriented incidence counts, the simultaneous coefficient estimates and the modular product. |
| support | [C642](Yin_C_A0642_v1.md#decision-reviewed-all-precisions) | The geometric sum and the earlier distance obstruction on a different group. |
| support | [C564](Yin_C_A0564_v1.md#decision-reviewed-modular-products) | The determinant test motivating the support question. |
| review | [R2140](../audits/reviews/Yin_R_A2140_v1.md#finding) | Independent review of the full statement and argument including the incidence estimates, denominators, coset counts and scope of the inputs. |
