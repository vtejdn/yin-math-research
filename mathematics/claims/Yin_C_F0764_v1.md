---
author: Yin
---

# An exterior estimate with prescribed matrices acting on whole random columns

<a id="statement"></a>
## Inputs and estimates

In the [singular evaluation question of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider the following extension of the [two ranges of the exterior estimate](Yin_C_F0419_v1.md#exterior).
The purpose is to allow a full matrix multiplying each column, even when many of these matrices have the same range.
The test for the short range will be invariant under all choices of the remaining marks.

Fix positive integer bounds \(g,b,d\), real \(C\ge 1\) and \(0<\alpha\le 1\).
All dimensions and constants in the spaces below have the indicated bounds.
For each size allow conditioning on data that prescribe the following objects.

* For \(j=1,\ldots,g\), \(p\in[n]\) take complex linear spaces \(\mathcal B_{pj}\) of \(n\)-square matrices of dimension at most \(b\), satisfying
  \[
                 \|B\|\le C |B|_2,\qquad
             |B|_2:=n^{-1/2}\|B\|_{\rm HS},\quad B\in\mathcal B_{pj} .
                                                                     \tag{1}
  \]
  The unsubscripted matrix norm is the operator norm.
  The spaces can be zero.
  The [common left contraction](Yin_C_F0763_v1.md#statement) is one way of obtaining (1).
  The spaces can vary, subject to one further requirement.
  \[
                 V_i=\sum_{p,j}\mathcal B_{pj}e_i,\qquad
                              \dim V_i\le b\quad(i\in[n]).
  \]
  For example this holds with a fixed common space, and the bound on \(\dim V_i\) also allows column-dependent diagonal multipliers with a common left factor by increasing \(b\).
* Take a complex subspace \(\mathcal L\subset\mathbb C^n\) of dimension \(o(n)\), a list \(\mathcal M\) of at most \(d\) arbitrary \(n\)-square matrices and an initial omission \(T_0\subset[n]\).
  Write \(\mathcal M[S]=\sum_{M\in\mathcal M}M\mathbb C^S\), using coordinate subspaces.
* Let \(X_j\) be Hermitian matrices, with a prescribed diagonal.
  On and above the diagonal they may have arbitrary prescribed entries.
  All other upper positions are independent over letters and pairs.
  For a position of letter \(j\) in order \(i,p\), \(i\ne p\), let \(\Delta\) be the difference of two independent copies of that entry in this order under the conditional law.
  Call the triple good if
  \[
               \mathbb E|\Delta|^2{\bf1}_{|\Delta|\le\gamma_n}
                                       \ge\alpha/n .                  \tag{2}
  \]
  Count prescribed positions as bad.
  We assume a bound on the number of bad ordered triples and a bound on \(\gamma_n\) as below.
  No real direction of the complex differences is prescribed.
* There may also be changes \(E_j\) in \(X_j\).
  Use a prescribed set of positions meeting each column in at most \(a_n\ge1\) rows in each letter and allow arbitrary \(E_j\) supported there with \(\|E_j\|\le C\) satisfying
  \[
            \left\|\sum_{p,j} B_{pj} E_j e_p\right\|
                \le C\left(\sum_{p,j}|B_{pj}|_2^2\right)^{1/2}
                  \quad(B_{pj}\in\mathcal B_{pj}).                   \tag{2a}
  \]
  For a fixed common space (1) and bounded operator norms give (2a) with a possible increase of \(C\).
  Indeed expand on a fixed orthonormal basis for \(|\cdot|_2\), applying \(E_j\) to each column of coefficients before the basis matrix.
  Every possible change position must be a prescribed position.
  The choice of the \(E_j\)'s for the long range is fixed before sampling the independent positions.
  It can be random and conditionally independent of them given the preceding data.

Take \(m=m_n\to\infty\), \(m=o(n)\), with
\[
  |T_0|\le m/2,\qquad a_n m=o(n),\qquad
  \gamma_n^2 n=o(m),\qquad
                 \#\{\text{bad triples}\}=o(mn).                     \tag{3}
\]
Use deterministic rates after conditioning, including for \(\dim\mathcal L\).
We will take all conclusions on the event
\[
                         \sum_j\|X_j\|_{\rm HS}^2\le C n .             \tag{4}
\]
In particular we do not condition the independent entries further on (4).

Use arbitrary \(B_{pj}\in\mathcal B_{pj}\), \(1\le p\le n\), and set
\[
                  v_p^2=\sum_j |B_{pj}|_2^2,\qquad
         y=\sum_{p,j} B_{pj}(X_j+E_j)e_p + t .
\]
There are constants \(c,\xi>0\) depending only on the fixed bounds and a choice of \(T\supset T_0,\ |T|\le 2m\), with the following property.
The choice uses the prescribed data, the support sets of possible changes and the actual \(X_j\)'s, with the same selection rule ignoring all the values of the changes.
For
\[
     J\subset T^c,\qquad k\le |J|\le 4k,\qquad F=T\cup J,
     \qquad t\in\mathcal L+\mathcal M[F\cup S],\qquad |S|\le d k ,
\]
write \(v_{(k)}\) for the \(k\)-th largest value on \(J\).
Then
\[
              \sum_{p\notin F}v_p^2+\|y\|^2
                         \ \ge\ c k v_{(k)}^2 .                       \tag{5}
\]
The conditional probability of (4) and failure is \(o(1)\).
This is simultaneous on all coefficients, supports, translations and the following two ranges.

1. For \(1\le k\le m\) it holds for **all** the allowed changes, including changes selected from the observed entries.
2. For \(m<k\le\xi n\) it holds for the indicated single choice of changes and in fact for every \(T\supset T_0,\ |T|\le2m\).
   This part can be imposed on the sampled member before selecting positive sections.

One can also use any common finite number of columns in (5), taking arbitrary separate coefficients for the columns, with the same spaces, matrices and supports.
Use the sum of squares in \(v_p\) over the columns and the Hilbert–Schmidt norm of the output.
The assertion is simultaneous in that number.
An [additional version](#probes) allows sublinearly many masked Gaussian probes after \(T\) is chosen.

<a id="argument"></a>
<a id="separation"></a>
## Separating independent rows without inverting their joint map

We first give the estimate for a single column supported in \(F\), \(|F|\le 6h\) and \(m\le h\le\xi n\).
Fix a small number \(\beta>0\), to be chosen using only the fixed bounds.
Condition on all entries except the independent positions across \(F^c,F\).
Allow an arbitrary subspace \(\mathcal N\) of dimension at most \(\delta n\) prescribed before this rectangle is sampled.
Here \(\delta>0\) is sufficiently small depending only on the fixed bounds and \(\beta\).
We allow fixed offsets \(a_{pj}\in\mathbb C^n\), prescribed at the same time.
Write
\[
           Y=\sum_{p\in F,j} B_{pj}(\pi_{F^c}X_j e_p+a_{pj}),
\]
where \(\pi_{F^c}\) denotes the coordinate projection.
We will prove, for a sufficiently small fixed \(u>0\), with failure probability at most \(e^{-10n}\) at all large sizes, that
\[
 \operatorname{dist}(Y,\mathcal N)\ge u\sqrt h
            \quad\text{if}\quad \#\{p\in F:v_p\ge1\}\ge\beta h .       \tag{6}
\]
The bound is simultaneous for the \(B_{pj}\), with no upper restriction on the \(v_p\).
The rate 10 can be increased to any prescribed fixed rate, by changing \(u\) and then decreasing \(\xi\).
We use only one given space and one set of offsets for this conditional statement.

For each large site choose one \(j=j(p)\) with \(w_p=|B_{pj}|_2\ge 1/\sqrt g\), and set \(D_p=B_{pj}/w_p\).
Thus \(\|D_p\|\le C\) and \(\|D_p\|_{\rm HS}^2=n\).
In this paragraph we show a deterministic implication for these choices.
For \(I\subset F^c\) and \(i\in I\) let \(P_i\) project off
\[
                    \mathcal N+\sum_{l\in I\setminus\{i\}}V_l .
\]
Choose \(I\) initially by independent inclusion with probability \(\rho\) on \(F^c\).
We claim some \(I\) satisfies
\[
            \sum_{p:\,v_p\ge1}\ \sum_{\substack{i\in I\\
                                (i,p,j(p))\ {\rm good}}}
                            \|P_i D_p e_i\|^2
                                    \ \ge\ c_1 n h ,                 \tag{7}
\]
where the large sites are taken in \(F\).
Before the projections the expected sum is at least
\(\rho(\beta h(n-6 C^2 h)-C^2 o(mn))\)
by (3), for \(\xi\) small.
For the cost of the projections fix \(p\).
In bounding the loss sum over all \(i\in F^c\) regardless of goodness.
The inclusion of \(i\) is independent of the span formed by the other rows.
In this expectation, after removing its inclusion indicator at cost of the factor \(\rho\), enlarge that span to \(\mathcal N+\sum_{l\in I}V_l\) for every \(i\).
For this common projection the squared loss summed over \(i\) is bounded by \(C^2(\delta n+b|I|)\).
The expected loss for this \(p\) is thus at most \(\rho C^2(\delta+b\rho)n\).
There are at most \(6h\) such sites.
Taking \(\rho,\delta,\xi\) sufficiently small proves (7).
The estimate permits \(\mathcal N\) to contain the common images of some \(V_i\)'s.
We never invert the sum map from the \(V_i\)'s.

Choose an orthonormal basis \(u_{ia}\) of each \(V_i\) padded by zeros to length \(b\).
For \(v\in V_i\) with \(\|v\|\le C\),
\[
         \sum_a |\langle P_i u_{ia},v\rangle|^2
                    =\|\pi_{V_i}P_i v\|^2\ge \|P_i v\|^4/C^2
\]
by testing against \(v\), where \(\pi_{V_i}\) denotes orthogonal projection.
Thus for some single \(a\), setting \(r_i=P_i u_{ia}\) and \(R y=(r_i^*y)_{i\in I}\), there are at least \(c_2 n\) rows with
\[
          \sum_{\substack{p\in F,j\\(i,p,j)\ {\rm good}}}
                   \min(1,|r_i^* B_{pj}e_i|^2)\ \ge\ c_2 h .          \tag{8}
\]
Indeed (7) and the upper bound \(C^2\) give a fixed positive multiple of \(nh\) incidences above a fixed positive threshold.
Use the basis estimate and \(w_p\ge1/\sqrt g\) there, then sum over \(a\) and use the per-row bound \(6gh\).

<a id="rows"></a>
## Large singular values of the test rows

The rows of \(R\) have norms at most one.
We do not assume a uniform bound on its operator norm.
Fix a large constant \(L_0\).
Let \(U\subset\mathbb C^I\) be the space of left singular directions of \(R\) with singular values above \(L_0\).
Its dimension is at most \(n/L_0^2\).
A violation of (6) therefore gives
\[
                    \|RY+z\|< L_0 u\sqrt h
                     \quad\text{for some } z\in U ,                  \tag{9}
\]
since \(R\mathcal N=0\).
The translation \(z\) can be arbitrary in this small space, which is fixed before sampling the rectangle for each \(I,a\).
This use of the left singular directions avoids any requirement that the rows used to separate the variables form a bounded analysis operator.

For this fixed choice of \(I,a\) additionally expose rows outside \(I\).
The row \(i\in I\) of \(RY+z\) now has the form
\[
       z_i+\ell_i(B)+\sum_{p\in F,j}(r_i^* B_{pj} e_i)(X_j)_{ip},
                                                                     \tag{10}
\]
where \(\ell_i\) is a prescribed linear function.
Indeed \(B_{pj}e_l\in V_l\) for all \(l\) and \(r_i\) annihilates every other such row in \(I\).
This also explains why the total dimension restriction on each \(V_l\) is needed when the matrix spaces vary with \(p\).
For fixed coefficients the remaining data are independent between the rows, including when some of the pairs use the reflected order.

At any row with (8), the probability of a disk of radius \(t\sqrt{h/n}\) in (10) is at most \(C_1\sqrt{t^2+n\gamma_n^2/h}\) by the [linear concentration test on actual differences](Yin_C_F0419_v1.md#direction).
In detail the scalar on an entry is \(z'=r_i^*B_{pj}e_i\).
The truncated second moment in the numerator of that test after division by the sum of the squared radius and the squared difference contributes at least
\[
              \frac{\min(1,|z'|^2)\alpha/n}{t^2 h/n+\gamma_n^2}
\]
by (2), even for arbitrarily large \(z'\).
This uses only the difference and does not require the conditional entries to be centered.
The same bound with a changed constant works with half the energy in (8).

For clarity we give the uniform count.
Fix a subset \(I_0\) of \(\lfloor c_2 n/2\rfloor\) such rows.
If (9) holds then for \(u\) small enough compared with \(t/L_0\) some such subset has both real and imaginary parts in \([-t\sqrt{h/n},t\sqrt{h/n}]\).
Take a witness on a countable dense set with twice this width and half the required energy, by continuity.
For a fixed large integer \(L\) choose \(t\) small enough that the probability to pass that square for a fixed witness with the relaxed energy is at most \(1/(4L)\), for every large \(n\) by (3).
If a witness exists take the first, and add \(L\) independent copies at each row of \(I_0\).
With conditional probability at least \(1/2\), the total number of additional passes is at most \(|I_0|\) by Markov's inequality.

Condition on the unordered copies including the original at each row, and distinguish them by independent uniform permutations.
For any pattern with at most \(2|I_0|\) passes in the entire array, the probability of passing at all original positions is at most \((2/(L+1))^{|I_0|}\), by the arithmetic-geometric mean inequality.
By the [hyperplane count for the copied rows](Yin_C_F0419_v1.md#direction), the number of patterns is bounded by
\[
                   \left(C_2 L n/D\right)^D,\qquad
                   D=1+2gb\,|F|+2\lceil n/L_0^2\rceil .
\]
Here the inequalities for the square are linear in the real coordinates of \(B,z\).
One extra parameter suffices to include boundary points by an arbitrarily small enlargement of all passing inequalities.
The energy tests are used in selecting the first witness and need no pattern count.
The dimension is smaller than the number of hyperplanes after the choices below.

First take \(L\) large enough for the desired rate, paying also for at most \(b\,4^n\) choices of \(I,a,I_0\).
Then take \(L_0\) large and \(\xi\) small to make the logarithmic pattern cost as small a fraction of \(n\) as needed.
Take \(t,u\) as indicated.
These choices establish (6) by the factor two from adding the copies.
Although the useful \(I\) in (7) can depend on the unknown coefficients, the probability argument has now covered all \(I\).

<a id="outside"></a>
## Restoring the columns outside the support

Fix \(F\) as in (6) and an additional set \(S\) of size at most \(5d h\).
Use \(h=m\) for the short test, \(m<h\le\xi n\) for the long test.
In both tests include in \(\mathcal N\)
\[
                 \mathcal L+\mathcal M[F\cup S]+\sum_{i\in F}V_i .     \tag{11}
\]
The last summand removes every term from a row in \(F\), including those from reflections of the fresh rectangle.
For the short test add the \(V_i\)'s for all rows meeting any prescribed change position in columns of \(F\), across all letters.
This costs at most \(bg a_n |F|=o(n)\) by (3).
In that test take zero offsets in (6).
In the long test put \(a_{pj}=E_j e_p\), fixing the changes before the independent positions.
All contributions on \(F\) are now accounted for.

There is one more space to include in \(\mathcal N\).
For \(p\notin F\) regard
\[
        \mathcal T((B_{pj})_{p\notin F})
              =\sum_{p\notin F,j} B_{pj}\pi_{F^c}X_j e_p
\]
as an operator from the direct sum of the coefficient spaces with squared norm \(\sum_{p\notin F}v_p^2\).
It is prescribed by the complementary square.
On (4) its squared Hilbert–Schmidt norm is at most \(b C^3 n\), by summing on orthonormal bases for (1) at each \(p,j\).
Include its left singular directions above a large fixed constant \(L_1\).
To define the conditional test without imposing (4) first, use at most \(\lceil b C^3 n/L_1^2\rceil\) of these directions in decreasing order, with a measurable choice at ties.
This covers all of them on (4).
Choose \(L_1\) sufficiently large and decrease \(\xi\) in terms of \(b,d,\delta\) to keep the total dimension below \(\delta n\).
The resulting space is determined before sampling the fresh rectangle, since both indices of each random entry in \(\mathcal T\) are in \(F^c\).
The extra change on exterior inputs costs at most \(C(\sum_{p\notin F}v_p^2)^{1/2}\) in norm by (2a).
All these conclusions are simultaneous in \(F,S,h\).
Indeed the conditional bound (6) pays for at most \(n4^n\) such choices, and we use (4) only after that test.

<a id="choice"></a>
## A common omission for all changes in the first range

Use the [successive disjoint supports argument](Yin_C_F0419_v1.md#exterior) with the following details, including the case of changes differing among violations.
Start with \(T_0\).
If the short test fails for the current omission, adjoin the violating \(J\) and continue until the first crossing of \(m\) added sites, or until no violation exists.
Use (5) with no probes for now.
It suffices to seek violations of any finite column width.
For given omission, supports and changes the failure can equivalently be sought in a bounded width depending on \(n\), by compressing the column coordinate to the span of the rows of all scalar coefficients and translations.
This preserves all squared norms and all linear constraints in question.
The contribution from changes is linear in those same coefficients for any fixed changes.
The tests for allowed changes in (2a) can likewise be written with finite real quantifiers.
Thus one can take the first admissible omission in fixed order by the [real quantifier convention](Yin_C_F0583_v1.md#convention), on failure using \(T_0\).
In particular its choice requires no values of the actual changes and no probe columns.
We show that such an omission exists on (4) and the successful rectangle events.

At a first crossing let \(F\) denote the final union including \(T_0\).
Then \(|F|\le6m\) and the sum of the \(k\)'s over the disjoint violating \(J\)'s is between \(m/4\) and \(5m\).
Use the union of their \(S\)'s, of size at most \(5dm\).
Normalize \(v_{(k)}=1\) in each violating test.
Multiply the columns in each violation by an independent complex standard Gaussian column with identity covariance, then add the resulting scalar coefficient lists and outputs, using the same multipliers for each.
For each of at least \(m/4\) distinct sites the resulting coefficient vector has expected squared norm at least one.
Indeed in its own violation that site has squared coefficient norm at least one, and the other independent violations cannot reduce the variance.
A centered circular Gaussian vector of expected squared norm at least one has probability at least an absolute constant of having norm at least \(1/2\).
To see this use its second moment of the squared norm, at most twice the squared first moment by diagonalizing the covariance, and Cauchy–Schwarz on the part above \(1/4\).
The argument requires no independence between sites.
By expectation and the upper bound \(6m\) on their count, with probability at least an absolute constant there are at least \(\beta m\) sites with norm at least \(1/2\), for an absolute \(\beta>0\).
Use this \(\beta\) in (6), multiplying the summed inputs and outputs by two.

Work modulo the final \(\mathcal N\) from (11) and the subsequent enlargements.
Every summed translation belongs to it.
The crossing inputs restricted to \(F\) have exactly the image in (6) modulo that space, since all possible changes on these columns are removed.
The expected squared norm of the summed violating outputs is at most \(20 c m\), using independence between violations.
On \(F^c\) the expected sum of squared coefficient norms is at most \(20 c m\) as well, since the current exterior in each violation contains the final one.
Restoring these exterior inputs for the unmodified \(X_j\)'s therefore costs at most \(20 L_1^2 c m\) in expected squared norm modulo \(\mathcal N\).
For the changes on \(F^c\) apply (2a) **before** summing over the independent Gaussian multipliers.
Their total cost is at most \(20 C^2 c m\) in expected squared norm.
This works even when no one choice of changes realizes the sum of witnesses.
By Markov's inequality, for small enough \(c\) the sum of these three norms can be made less than \(u\sqrt m\) simultaneously with the lower count of large sites.
This contradicts (6).

Consequently one can stop before the crossing and the omission has size at most \(2m\).
For the second range take just one violating test, with \(h=k\), \(F=T\cup J\) and \(|F|\le6k\).
The same Gaussian argument gives at least \(\beta k\) large sites with fixed positive probability, using a smaller absolute \(\beta\) in both tests if necessary.
The changes on \(F\) are now exactly the offsets in (6).
The same exterior bound gives a contradiction.
This proves (5) with the claimed choices and simultaneity.

<a id="probes"></a>
## Adding probes after the selection

The following version will be useful when the mask depends on all the entries used to select \(T\).
For a fixed member with its changes as in the second range, take **after** the selection a common diagonal projection \(Z\) deleting \(o(n)\) sites and a matrix space \(\mathcal B\) of bounded dimension satisfying (1) with a fixed constant.
These data may be functions of all the preceding data and the member.
Allow in \(y\) an additional sum
\[
                   \sum_{l=1}^{d_n} A_l Z g_l,\qquad
                   A_l\in\mathcal B,\qquad d_n=o(n),
\]
using independent centered circular Gaussian columns of covariance \(I/n\), drawn after all these choices.
For several output columns use the same list of Gaussian columns, allowing arbitrary separate matrices in the indicated space.
With the same omission, after decreasing \(c,\xi\) if necessary, (5) still holds in both ranges with probability tending to one on the stated events, in the same sense of bounding the probability of failure intersected with (4).
This assertion with probes is for the sampled member.

Indeed for each \(F,S\) put in a subspace \(V\) the translations \(\mathcal L+\mathcal M[F\cup S]\) and the entire span of the contributions from columns \(p\in F\) for that member.
Adjoin the left singular directions above a large fixed constant \(L_2\) of the **full** exterior coefficient map on \(F^c\) for \(X+E\).
Here no fresh entries have to be reserved.
Its squared Hilbert–Schmidt norm is bounded by a fixed multiple of \(n\) on (4), using (1) and the operator bounds on the changes.
Take \(L_2\) large and \(\xi\) small so that the dimension of \(V\) fits the [masked Gaussian estimate](Yin_C_F0763_v1.md#gaussian) with \(\eta\) a sufficiently small fixed positive number for (1) on \(\mathcal B\).
That estimate uses only the first bound of (2) there on the matrix space.
All supports here have size at most a fixed multiple of \(\xi n\) for all sufficiently large sizes.
The logarithm of the number of such choices is at most \(O_d(\xi\log(1/\xi))n+o(n)\), so a further decrease of \(\xi\) permits the simultaneous test.
Such a decrease does not affect the short range since \(m=o(n)\).

For one output column before adding probes write the output as \(f+r\) with \(f\in V\) and \(\|r\|\le L_2(\sum_{p\notin F}v_p^2)^{1/2}\).
By (5) of that Gaussian estimate, after adding the probes the resulting norm plus \(\|r\|\) controls \(\|f\|\) up to an absolute factor.
Thus the squared norm before adding probes is bounded by a fixed multiple of the squared norm afterwards plus a fixed multiple of the exterior input cost.
Sum over the columns and apply (5) above without probes.
This proves the assertion.

## Current assessment

[Selected decision](#decision-column-matrices-reviewed)

## Assessment history

### Decision column-matrices-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T14:18 |
| status | open |
| reason | The proposed estimate projects off the other independent rows and treats the large left singular directions of the resulting test as translations. The short range permits differing changes among the combined witnesses. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exterior estimate](#statement) | Matrix coefficients acting on each physical column, one omission under sparse changes, a second range at the sampled member and the additional Gaussian assertion. |
| argument | [Selecting independent rows](#separation) | Deterministic gain of energy after projection off the other selected rows. |
| argument | [Uniform testing](#rows) | Removal of large left singular directions in the row test and the copied-row count for unbounded coefficients. |
| argument | [Exterior restoration](#outside) | The complementary square, support changes and projections independent of the test rectangle. |
| argument | [Common choice](#choice) | Simultaneous omission for the first range and a uniform second range with one member. |
| argument | [Additional probes](#probes) | Mask after the omission and lower bound in both ranges for the sampled member. |
| support | [singular evaluation question of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [successive disjoint supports argument](Yin_C_F0419_v1.md#exterior) | Combining witnesses by Gaussian multipliers in the first range, with the changes proved here. |
| support | [common left contraction](Yin_C_F0763_v1.md#statement) | Obtaining a matrix space satisfying (1). |
| dependency | [hyperplane count for the copied rows](Yin_C_F0419_v1.md#direction) | Linear concentration in terms of actual differences and the independent copied-row count. |
| dependency | [real quantifier convention](Yin_C_F0583_v1.md#convention) | Measurable choice by real quantifiers. |
| dependency | [masked Gaussian estimate](Yin_C_F0763_v1.md#gaussian) | Conditional Gaussian bound over the prescribed subspaces. |

### Decision column-matrices-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T14:23 |
| status | proved |
| reason | The independent review verifies the conditional row selection and energy count without upper bounds on the coefficients, the common omission over adaptive short tests and the Gaussian estimate at the sampled member. Failure is estimated in intersection with the Hilbert–Schmidt bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exterior estimate](#statement) | Matrix coefficients acting on each physical column, one omission under sparse changes, a second range at the sampled member and the additional Gaussian assertion. |
| argument | [Selecting independent rows](#separation) | Deterministic gain of energy after projection off the other selected rows. |
| argument | [Uniform testing](#rows) | Removal of large left singular directions in the row test and the copied-row count for unbounded coefficients. |
| argument | [Exterior restoration](#outside) | The complementary square, support changes and projections independent of the test rectangle. |
| argument | [Common choice](#choice) | Simultaneous omission for the first range and a uniform second range with one member. |
| argument | [Additional probes](#probes) | Mask after the omission and lower bound in both ranges for the sampled member. |
| support | [singular evaluation question of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [successive disjoint supports argument](Yin_C_F0419_v1.md#exterior) | Combining witnesses by Gaussian multipliers in the first range, with the changes proved here. |
| support | [common left contraction](Yin_C_F0763_v1.md#statement) | Obtaining a matrix space satisfying (1). |
| dependency | [hyperplane count for the copied rows](Yin_C_F0419_v1.md#direction) | Linear concentration in terms of actual differences and the independent copied-row count. |
| dependency | [real quantifier convention](Yin_C_F0583_v1.md#convention) | Measurable choice by real quantifiers. |
| dependency | [masked Gaussian estimate](Yin_C_F0763_v1.md#gaussian) | Conditional Gaussian bound over the prescribed subspaces. |
| review | [Independent review](../audits/reviews/Yin_R_F0768_v1.md#finding) | Independent review of the exterior estimate with prescribed matrices acting on whole random columns. |
