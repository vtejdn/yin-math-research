---
author: Yin
---

# Propagating a two-site deletion test to the changed positions of a cube

<a id="statement"></a>
## A cancellation test for one actual change

The following deterministic implication treats the [marked pair problem](../ledger/Yin_L_F0080_v8.md#minor) at one spectral level.
Use a sequence of complex matrices of size \(n\), with one central site \(j\) placed first,
\[
               M(x)=\begin{pmatrix}a& b(x)\\ c(x)&Y\end{pmatrix},
                          \qquad x\in\{0,1\}^m ,
\]
where \(Y\) is invertible and independent of \(x\).
Take fixed \(m\ge1000,\ r\ge1\) and write
\[
            b(x)=b_0+\sum_{p=1}^m x_p b_p,\qquad
            c(x)=c_0+\sum_{p=1}^m x_p c_p .
\]
For each \(p\) the increments \(b_p,c_p\) are supported on the same set \(J_p\) of at most \(r\) sites.
The \(J_p\)'s are nonempty and pairwise disjoint.
Use
\[
      H=Y^{-1},\qquad y(x)=-Hc(x),\qquad w(x)=-b(x)H,\qquad
                            s(x)=a-b(x)Hc(x).
\]
Here \(w\) is a row.
Write \(y^p=-Hc_p,\ w^p=-b_pH\), including \(p=0\).
All norms of \(H\) and the coefficients of \(b,c\) are bounded by \(e^{o(n)}\).
Suppose the following hold for some fixed \(\tau>0\) and \(\epsilon=1/(1000r)\), uniformly over the stated choices.

1. Every unit combination of the columns \(y^0,\ldots,y^m\), meaning one with Euclidean coefficient norm one, has modulus at least \(e^{-o(n)}\) at \(0.9n\) or more sites.
   The same holds for unit combinations of the columns \(H e_l\), \(l\in J_p\), for each \(p\) separately.
2. At all but \(\epsilon n\) sites \(i\) of \(Y\),
\[
 \begin{split}
             &|H_{ii}|\le e^{-\tau n},\\
             &\#\{p\ge1:|y_i^0 w_i^p-w_i^0 y_i^p|>e^{-\tau n}\}\le12 .
 \end{split}                                                           \tag{1}
\]
3. At every corner \(x\), \(|s(x)|\le e^{-\tau n}\) and at all but \(\epsilon n\) sites one has
\[
              |y_i(x)|,\ |w_i(x)|\ge e^{-o(n)}.
\]
   There is a set \(G(x)\) of sites satisfying these lower bounds such that for **each** \(l\in G(x)\)
\[
         \left|\det M(x)_{\widehat i\widehat l,\widehat i\widehat l}
                                    /\det Y\right|\le e^{-\tau n}
                 \quad\text{for all but }\epsilon n\text{ other sites }i .  \tag{2}
\]
   Hats mean deletion, with the central row and column kept.
4. For every \(p\) split \(J_p=J_p^0\sqcup J_p^1\) with \(J_p^0\ne\varnothing\).
   When \(x_p=d\) require \(J_p^d\subset G(x)\), for \(d=0,1\).
   No corresponding deletion test is required at positions of the other half of this split.

Then for some \(p\ge1\) one has, for all \(l\in J_p^0\),
\[
               \left|(b_p)_l+(c_p)_l\, w_l^0/y_l^0\right|
                                           \le e^{-\tau n/2}            \tag{3}
\]
for all large \(n\), allowing \(p\) to vary with \(n\).
In the reflected setting \(J_p^0\) can consist of the actual marks removed by the change.
The test is for [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="minor"></a>
## Three directions with the same ratios

By (1), over the sites meeting it, the number of failures of its second test summed over all \(p\) is at most \(12n\).
There are therefore three distinct positive indices \(p,q,t\) with at most \(0.02n\) failures each on these sites, since at most 600 indices can exceed that count.
Use the eight corners on these three indices with every other entry zero.
There is a common set \(I\) of at least \(0.92n\) sites for large \(n\) on which (1), all three determinant tests of alignment and all eight pairwise coordinate lower bounds hold.
Indeed remove at most \(9\epsilon n+0.06n\) sites and the central site.
With
\[
                 P_i=w_i^0/y_i^0,\qquad i\in I ,
\]
one has \(|P_i|,|P_i^{-1}|\le e^{o(n)}\), and
\[
                    w_i(x)=P_i y_i(x)+O(e^{-\tau n+o(n)})              \tag{4}
\]
on the eight corners, by linearity.

Fix \(l\in J_p^d\).
Use the three corners \(x^1,x^2,x^3\) obtained by taking \(x_p=d\), and \((x_q,x_t)\) equal to \((0,0),(1,0),(0,1)\), respectively.
The position \(l\) belongs to \(G(x)\) for every one of these corners.
For any of them the exact ratio on the left of (2) before absolute values equals
\[
 \begin{split}
     s(x)(H_{ii}H_{ll}-H_{il}H_{li})
         &+H_{ii}y_l(x)w_l(x)+H_{ll}y_i(x)w_i(x)\\
         &-H_{il}y_l(x)w_i(x)-H_{li}y_i(x)w_l(x).                     \tag{5}
 \end{split}
\]
Indeed for invertible \(M(x)\) use the two-site principal minor of the inverse and multiply by \(s(x)\).
The lower block of the inverse is \(H+y(x)w(x)/s(x)\).
The determinant identity follows by block inversion, or by expanding in the two corresponding diagonal increments.
Continuation in \(a\) covers the singular case.

Restrict to \(i\in I\setminus\{l\}\) meeting (2) at all three corners, losing at most \(3\epsilon n+1\) sites.
Insert (4), divide (5) by \(y_i(x)P_i\), and use (1).
This gives for all three choices
\[
            H_{ll} y_i(x)=H_{il}y_l(x)+(H_{li}/P_i)w_l(x)
                                                +O(e^{-\tau n+o(n)}).  \tag{6}
\]
Choose a common unit vector of three coefficients annihilating both lists \(y_l(x^b),w_l(x^b)\), \(1\le b\le3\), by linear combination.
The resulting combination of the three \(y(x^b)\) has coefficient norm bounded below by an absolute positive constant in \(y^0,y^p,y^q,y^t\).
Indeed the coefficient at \(y^0\) is the sum, and the last two coefficients are the second and third entries of the chosen vector.
By hypothesis 1 its modulus is at least \(e^{-o(n)}\) somewhere on the retained sites.
Equation (6) there yields
\[
                              |H_{ll}|\le e^{-\tau n+o(n)}.             \tag{7}
\]
In particular this conclusion uses no assumption that marked pairs sample a dense set of ordinary pairs.

<a id="change"></a>
## Comparing the two ends of a change

For every \(l\in J_p^d\), set \(R_l=w_l(x^1)/y_l(x^1)\) using the stated corner with \(x_p=d\).
The ratios and their reciprocals are bounded by \(e^{o(n)}\).
In particular \(R_l=w_l^0/y_l^0\) for \(l\in J_p^0\).
By (6) and (7),
\[
                     H_{li}/P_i=-H_{il}/R_l
                                           +O(e^{-\tau n+o(n)}).       \tag{8}
\]
These equations hold simultaneously for all \(l\in J_p\) on a common subset of \(I\) after losing at most \(r(3\epsilon n+1)\) sites.
It has size at least \(0.9n\) eventually.
The bound on \(\epsilon\) uses the number of positions of a **single** group.

Now \(w^p=-b_pH,\ y^p=-Hc_p\) and (4) gives \(w_i^p/P_i=y_i^p+O(e^{-\tau n+o(n)})\).
Using (8) on the common subset yields
\[
        \sum_{l\in J_p} H_{il}\left((c_p)_l+(b_p)_l/R_l\right)
                                                 =O(e^{-\tau n+o(n)}).
\]
Apply the second visibility assertion of hypothesis 1 on normalizing the vector of coefficients if nonzero.
Its norm must be at most \(e^{-\tau n+o(n)}\), since some site of the common subset has the prescribed visibility.
Multiplying by \(R_l\) gives (3).

The two visibility requirements are available from [joint visibility for disjoint forcing sets](Yin_C_F0439_v1.md#response) when the entire support and central site are allowed there, the forcing vectors have inverse-polynomial norm lower bounds and the set and exceptional fractions are sufficiently small.
For the second use take the separate coordinate vectors at the selected sites.
For the first use take the changes of the reflected column, and drop the single central coordinate after applying that result.
This observation concerns the visibility assumptions only.

## Current assessment

[Selected decision](#decision-marked-reviewed)

## Assessment history

### Decision marked-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:27 |
| status | open |
| reason | Three corners keeping one marked site force its missing diagonal estimate. The aligned change then tests a single group through the inverse columns. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Cancellation at the changed sites](#statement) | A deterministic implication with one corner-dependent set of allowed positions per corner. |
| argument | [Transferring the diagonal estimate](#minor) | Full proof from choosing three directions through the two-site determinant identity. |
| support | [Testing the coefficient vector](#change) | A common subset for a single group and normalization by the ratios at the respective corners. |
| support | [Marked pair problem](../ledger/Yin_L_F0080_v8.md#minor) | Provenance of the three-corner test. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar affine problem at index one. |
| dependency | [Joint visibility for disjoint forcing sets](Yin_C_F0439_v1.md#response) | Application to the two deterministic visibility requirements only. |

### Decision marked-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:30 |
| status | proved |
| reason | Keeping a marked site fixed across three corners forces the missing inverse diagonal estimate. Independent inspection confirms a single changing group and all its original labels. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Cancellation at the changed sites](#statement) | A deterministic implication with one corner-dependent set of allowed positions per corner. |
| argument | [Transferring the diagonal estimate](#minor) | Full proof from choosing three directions through the two-site determinant identity. |
| support | [Testing the coefficient vector](#change) | A common subset for a single group and normalization by the ratios at the respective corners. |
| support | [Marked pair problem](../ledger/Yin_L_F0080_v8.md#minor) | Provenance of the three-corner test. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar affine problem at index one. |
| dependency | [Joint visibility for disjoint forcing sets](Yin_C_F0439_v1.md#response) | Application to the two deterministic visibility requirements only. |
| review | [Independent review](../audits/reviews/Yin_R_F0444_v1.md#finding) | Deterministic transfer from two-site minors under the stated joint visibility and incidence assumptions. |
