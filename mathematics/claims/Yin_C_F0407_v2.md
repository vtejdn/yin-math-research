---
author: Yin
---

# Restoring a pair of sites at an arbitrarily small singular scale

<a id="statement"></a>
## Precision of the probe test

Take the [two-site experiment with offsets](Yin_C_F0410_v1.md#pair) on a sequence of deterministic frozen data.
Use (3)–(4) and the coefficient and offset bounds of [the restoration hypotheses](Yin_C_F0410_v1.md#statement) with two new sites, \(n-o(n)\) old ordinary sites of fixed channel size \(q\) and possibly additional coordinates.
Use \(n\) for the second moment normalization and all asymptotics.
Assume \(\|M\|+1/s_2(M)\le e^{o(n)}\) for the old matrix, with increasing singular order.
Assume the spread tests (2) there on both sides at every fixed width and list length, arbitrarily small positive fixed exponents and arbitrarily small fixed exceptional fractions.
The spread bound \(\beta\) may depend on the test, each of which is required eventually along this sequence.
No total log bound is required.

Let \(0<t_n\le e^{-bn}\) for fixed \(b>0\), with
\[
                        \liminf_n\mathbb P(s_1(\widehat M)\le t_n)>0 .  \tag{1}
\]
Take unit bottom singular vectors \(Y,W\) with \(MY=s_1(M)W,\ M^*W=s_1(M)Y\), also at zero.
At each new site use the [independent probes](Yin_C_F0407_v1.md#statement) on permitted positions with uniform old site \(i\), uniform color \(j\) and weighted direction \(\theta\) of an independent difference there.
Write
\[
                 V=\binom{P^{\mathsf T}}{Q},
            \qquad P=\bar\theta W_i^* B_j,\qquad Q=\theta B_jY_i .
\]
Then for **every** fixed \(\epsilon>0\),
\[
 \begin{split}
               s_1(M)&\le t_n e^{\epsilon n}\quad\text{eventually},\\
 \mathbb P\{s_{\min}([V^{(1)},\ldots,V^{(q+1)}])
                                    \ge t_n e^{\epsilon n}\}&\to0       \tag{2}
 \end{split}
\]
at each new site separately.
In particular there is no assumption that \(\log(1/t_n)=O(n)\).

<a id="coefficient"></a>
## Keeping the old singular value in the leading coefficient

The old value \(s=s_1(M)\) is at most \(e^{-a n}\) eventually for some \(a>0\).
Otherwise along a further subsequence \(1/s\le e^{o(n)}\), contradicting the zero-count conclusion of the two-site experiment.
Put \(m=2q,\ h=2m\), and let \(G\) denote the complementary inverse, zero on the omitted singular direction.
In the [reduced determinant](Yin_C_F0407_v1.md#experiment) take the term of highest possible degree \(h\) in the fresh entries and their conjugates.
It is
\[
 F_s(R,C)=
           \det\begin{pmatrix}
                       s&W^*C\\ RY&-RGC
                \end{pmatrix}.                                         \tag{3}
\]
Only the random parts \(R,C\) occur here, since the offsets and new internal block cost degree.
We have kept \(s\), including its contribution of degree \(h\).
The entire reduced determinant has modulus at most \(t_n e^{o(n)}\) with probability bounded below positively, by the complementary inverse bound and the norm estimates in the reduction with offsets.

Let \(f_s\) be the coefficient of \(z_1\cdots z_h\) in (3) with the sum of \(h\) probes multiplied by formal variables \(z_i\), embedded at their respective new sites.
All formal combinations use the same scalar on both sides, the conjugations already being in the probe coefficients.
For independent probes and any assignment of their new sites, for every fixed \(\delta>0\),
\[
                         \mathbb P(|f_s|\ge t_n e^{\delta n})\to0 .     \tag{4}
\]
Indeed the [thinning and disjoint matching argument](Yin_C_F0407_v1.md#experiment) applies with the full coefficient (3).
At distinct accepted labels the degree-\(h\) sign coefficient is exactly \(f_s\) times the product of difference lengths divided by \(2^h\), up to sign.
Repeated positions in terms of lower distinct degree cannot contribute at this degree.
Every accepted length is at least \(1/n\).
A positive fraction of successful probes gives a diverging disjoint matching with probability tending to one as there, using \(n-o(n)\) positions, the common cutoff and the fixed degree.
One real projection has at least half the matching with coefficient modulus at least \(t_n e^{\delta n}/(\sqrt2 (2n)^h)\).
The [matching concentration theorem](../audits/literature/MNV16/Yin_U001.md#matching-rank) after scaling rules out the positive probability of the much smaller determinant disk.
This proves (4).

<a id="late"></a>
## Late arguments with exactly zero linear observations

The following selection works on any subsequence and also in the presence of one fixed finite list of extra probes whose requirements have positive lower probability.
On each of the two sites select countably many labels as in [the list and field construction](Yin_C_F0407_v1.md#field).
Include for both orders of distinct sites \(a,b\) and all positive integers \(l\) the [return witnesses](Yin_C_F0407_v1.md#witnesses).
These witnesses apply with the present ordinary positions and offsets by the [pair proof with additional coordinates](Yin_C_F0410_v1.md#pair).
For clarity, write
\[
             K_{ab}(u,v)=R_a(u)G C_b(v)
\]
for the ordered return, a \(q\)-square matrix.
For each \(l\), one obtains \(l\) combinations \(v_1,\ldots,v_l\) at \(b\) for which the tuples \((K_{ab}(u,v_i))_{i=1}^l\) span \(M_q(\mathbb C)^l\) using the chosen probes \(u\) at \(a\), with coefficient and inverse costs \(e^{o(n)}\).
Indeed each fixed test at a fixed positive cost exponent has positive lower probability.
For the first \(j\) lists require the tests at exponent \(1/j\) and \(|f_s|\le t_n e^{n/j}\) on every \(h\) distinct labels, including the extra probes.
The fixed finite tests can be imposed at arbitrarily large sizes, by independence of the separate lists, (4), and the vanishing probability of repeated old sites.
Choose the sizes successively increasing, so that each fixed set of distinct labels eventually has coefficient bound \(t_n e^{o(n)}\).

Use the characteristic zero field \(\mathbb F\) in the list construction.
For any required countable set of subexponentially bounded scalar sequences take limits of the normalized log moduli of all rational polynomial expressions by diagonal subselection.
Divide the ring of expressions by the prime ideal of strictly negative rates and then take the fraction field.
Take the entries of \(P,Q,K\) on these labels, all witness coefficients and inverses, the extra bounded sequences used below, and the following additional sequences in the countable set.
For every finite subset of the ordinary probe labels at a given new site, excluding the extra probes, take the matrix entries of the **orthogonal projection in coefficient coordinates** onto the kernel of the stacked map \((P^{\mathsf T},Q)\) of that subset, before passage to the field.
Each fixed finite subset is present eventually.
These entries are bounded.
Each column gives a combination on which both linear observations vanish exactly at each size.

Let \(H_a\) be the space of finite formal linear combinations of the ordinary labels at \(a\) over \(\mathbb F\).
The field images of all these projection columns span a subspace \(H_a^0\) of codimension at most \(2q\).
Indeed on every finite initial segment the complementary projection has rank at most \(2q\), by its minors even after passage to the field.
This gives the codimension bound on each segment and then on the union.
In particular this subspace is made from **exact** kernel representatives, without dividing a small observation error by \(t_n\).

For any finite forbidden set of labels one can insist on projection columns made entirely outside that set.
These span a subspace still of finite codimension in \(H_a\), by the same argument on the remaining labels.
Hence disjoint support can be imposed on the actual finite lists used in multilinear expansions, even if additional coefficients vanish after passage to the field.

Use the [joint return space](Yin_C_F0407_v1.md#field) \(\mathcal B\subset M_q(\mathbb F)^2\) of
\[
                     (K_{ab}(u,v),K_{ba}(v,u))
\]
after minimizing its span by finite-codimension restrictions on both spaces of arguments.
Its projections are onto by the return witnesses of every length, since any nonzero scalar functional on either ordered return has infinite bilinear rank.
The space is unchanged on further finite-codimension restrictions, including use of the preceding projection columns, avoidance of previous labels and requiring the two ordered returns with each previous argument to be zero in the field.
For arguments at the same site use \(R_a(u)G C_a(v)\) for this last condition, also included in the field entries.
Consequently late arguments can be added one pair at a time, one argument at each site, having zero returns in the field with all earlier late pairs.
Each pair can supply a joint return in a spanning family for \(\mathcal B\).

Embed such a joint return as the two off-diagonal blocks of an \(m\)-square matrix \(U\) with zero diagonal blocks, including the common minus sign in (3).
The resulting space contains an invertible \(U\), since the determinants of the two projections are nonzero polynomials on it and the field is infinite.
As in [the distinct-label polarization](Yin_C_F0407_v1.md#polarization), a vanishing identity multilinear in the successive within-pair returns then holds with this same \(U\) in every slot.
Start with the last pair, for which a spanning family is available after the preceding choices, then proceed backwards.
In using this argument all expansions with specific projection columns refer to their actual disjoint sets of labels.
After division by the small scalar indicated in each application below, the resulting polynomial identities over the field extend by multilinearity to the spans of the projection columns.
This step requires no lifts of arbitrary field scalars with disjoint support.

<a id="old"></a>
## Comparing the old and new values

If the first conclusion in (2) fails, take a subsequence with \(s>t_n e^{\epsilon n}\).
Use the selection with no extra probes.
On \(h\) arguments from the projection columns with mutually disjoint label sets, expand before passing to the field.
Every contribution to (3) through the linear slots vanishes exactly.
Thus
\[
             f_s/s=[z_1\cdots z_h]\det(-RGC)
\]
on these arguments, where the variables on the right multiply the arguments.
The left side is bounded by \(e^{-\epsilon n+o(n)}\) by (4) on the selected lists and boundedness of the projection entries.
The right side is an expression in ordered returns, so it is zero in the field.
These identities are multilinear in the \(h\) arguments.

Use \(m\) late pairs with the imposed disjointness and zero returns between different pairs.
In a contributing term each pair must occupy one quadratic slot, since each label is used once.
The coefficient is the mixed determinant of the \(m\) within-pair return matrices, equivalently the coefficient of the product of the \(m\) variables in the determinant of their formal linear combination.
Replacing all by the same invertible \(U\) gives \(m!\det U=0\), impossible.
This proves the old-value assertion, in particular \(s\le t_n e^{o(n)}\).

<a id="extra"></a>
## Comparing the extra probe direction at the same precision

Suppose the second conclusion in (2) fails at site \(a\) on a subsequence.
For the extra probes take a successful list of \(q+1\) at this site and a separate \(P\)-basis of \(q\) probes at \(b\) with inverse cost \(e^{o(n)}\).
The latter uses the positive lower probability at each fixed exponent of [the probe basis test](Yin_C_F0407_v1.md#witnesses), included in the same successive choices.
At each selected size take a unit coefficient vector on the first list annihilating its \(P\)-map exactly.
For the resulting early argument \(u\) write
\[
             P_a(u)=0,\qquad Q_a(u)=\lambda v,\qquad
                        \|v\|=1,\quad \lambda\ge t_n e^{\epsilon n} .
\]
Use the minimum bound on the stacked columns for the last inequality.
Include the entries of \(v\) in the field construction, taking a further subsequence with a fixed entry of modulus at least \(1/\sqrt q\), so \(v\ne0\) there.
For the second early argument \(u'\) use one of the \(P\)-basis probes at \(b\).

Take \(m-1\) late pairs as before, first using actual projection columns on disjoint label sets.
On all \(h\) arguments take \(f_s/\lambda\).
It has modulus at most \(e^{-\epsilon n+o(n)}\).
The term from the old scalar is also exponentially small after division, since \(s/\lambda\le e^{-\epsilon n+o(n)}\) and the returns are subexponentially bounded on each fixed list.
In the other terms exactly two arguments must occur in the linear slots.
The late ones vanish there exactly, so \(u'\) occupies the \(P\) slot and \(u\) the \(Q\) slot.
After division the latter contributes precisely \(v\).
The remaining coefficient is therefore a polynomial in the returns on late arguments and the entries of \(P_b(u'),v\), zero in the field.

Again impose zero returns between distinct late pairs and substitute \(U\) in their slots.
Summing over the enumerated \(P\)-basis by linearity in the field gives
\[
             (m-1)!\det\begin{pmatrix}0&p_b\\v_a&U\end{pmatrix}=0
\]
for every row supported on site \(b\), with \(v_a\) the nonzero vector \(v\) in the site \(a\) block.
This is impossible, since \(U^{-1}v_a\) is nonzero and supported on \(b\).
The same argument interchanging the sites proves (2).

## Current assessment

[Selected decision](#decision-relative-reviewed)

## Assessment history

### Decision relative-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:50 |
| status | open |
| reason | Finite projection columns kill both linear slots exactly. The leading coefficient can then be divided by the old value or by a single extra observation before taking exponential rates. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Precision](#statement) | Relative bounds with no lower bound on the positive test scale. |
| argument | [Leading coefficient](#coefficient) | Full proof preserving the old scalar. |
| support | [Late arguments](#late) | Exact finite kernels and disjoint lists in the field. |
| support | [Old value](#old) | Division by the old singular value. |
| support | [Extra direction](#extra) | Division by one surviving linear observation. |
| dependency | [Offset experiment](Yin_C_F0410_v1.md#pair) | Zero-count exclusion, reduction and witnesses with additional coordinates. |
| dependency | [Hypotheses](Yin_C_F0410_v1.md#statement) | Fixed spread, coefficient margins and independent fresh rows. |
| dependency | [Probes](Yin_C_F0407_v1.md#statement) | Weighted direction law and convention for observations. |
| dependency | [Matching argument](Yin_C_F0407_v1.md#experiment) | Degree, normalization and distinct sign testing. |
| dependency | [Concentration](../audits/literature/MNV16/Yin_U001.md#matching-rank) | Theorem 1.6 for one real projection and fixed degree. |
| dependency | [Witnesses](Yin_C_F0407_v1.md#witnesses) | Spanning one orientation and return tuples. |
| dependency | [Field](Yin_C_F0407_v1.md#field) | Countable selection, exponential ideal and joint return spaces. |
| dependency | [Polarization](Yin_C_F0407_v1.md#polarization) | Consecutive finite restrictions and backward substitution. |

### Decision relative-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:53 |
| status | proved |
| reason | Exact kernel representatives permit the two divisions before the field argument. Independent inspection confirms both conclusions at every prescribed positive scale under the frozen hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Precision](#statement) | Relative bounds with no lower bound on the positive test scale. |
| argument | [Leading coefficient](#coefficient) | Full proof preserving the old scalar. |
| support | [Late arguments](#late) | Exact finite kernels and disjoint lists in the field. |
| support | [Old value](#old) | Division by the old singular value. |
| support | [Extra direction](#extra) | Division by one surviving linear observation. |
| dependency | [Offset experiment](Yin_C_F0410_v1.md#pair) | Zero-count exclusion, reduction and witnesses with additional coordinates. |
| dependency | [Hypotheses](Yin_C_F0410_v1.md#statement) | Fixed spread, coefficient margins and independent fresh rows. |
| dependency | [Probes](Yin_C_F0407_v1.md#statement) | Weighted direction law and convention for observations. |
| dependency | [Matching argument](Yin_C_F0407_v1.md#experiment) | Degree, normalization and distinct sign testing. |
| dependency | [Concentration](../audits/literature/MNV16/Yin_U001.md#matching-rank) | Theorem 1.6 for one real projection and fixed degree. |
| dependency | [Witnesses](Yin_C_F0407_v1.md#witnesses) | Spanning one orientation and return tuples. |
| dependency | [Field](Yin_C_F0407_v1.md#field) | Countable selection, exponential ideal and joint return spaces. |
| dependency | [Polarization](Yin_C_F0407_v1.md#polarization) | Consecutive finite restrictions and backward substitution. |
| review | [Independent review](../audits/reviews/Yin_R_F0411_v2.md#finding) | Leading sign coefficient, late arguments, preservation of the old value and the extra probe direction. |
