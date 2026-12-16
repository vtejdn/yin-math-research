---
author: Yin
---

# One slowly shrinking set of eliminated sites for every scalar test

<a id="statement"></a>
## Ordinary coordinates and forces

Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/n\), (L-off) and (D-trunc) on each active color.
Discard inactive colors.
Use fixed complex \(c_j\), \(\sum |c_j|^2=1\), and
\[
 X=\sum_j c_j W_j,\qquad M=X-zI,\qquad b=\log n,\qquad
                          \delta_n=e^{-n/b^5}.
\]
Write \(X^\circ\) for \(X\) with diagonal removed.
There are a deterministic initial interval \(A\subset[n]\) of size \(o(n)\) and a set \(T\) chosen using only the diagonals and edges touching \(A\).
Put \(O=T^c\), and use the additional edges touching \(T\) to choose \(V_0\subset O\setminus A\).
Except with probability \(O(n^{-B})\) for every fixed \(B\), the following hold.

* The set \(T\) contains every site with \(|X_{ii}|>1\) or any \(|W_{j,ii}|>1\), and \(n-|V_0|=o(n)\) with a deterministic rate.
* Fix arbitrary \(R<\infty,\ 0<\kappa<1/10\) and positive integer \(r\).
  The bounds below hold simultaneously at \(|z|\le R\), excluding the finite spectra of \(X\) and \(X_{T,T}\).
  Their exceptional probabilities can depend on these fixed parameters and \(B\).
  The sets \(A,T,V_0\) use none of these parameters.

Set
\[
 H=M_{T,T},\quad P=M_{O,O},\qquad
               S=P-X_{O,T} H^{-1} X_{T,O}
\]
with correction zero for empty \(T\).
In the following assertions allow also \(S^*, S^{\mathsf T}\) in place of \(S\).
Use a set \(J\subset V_0,\ |J|\le r\).
For an ordinary vector \(v\in\mathbb C^O\) suppose
\[
                    \|(Sv)_{O\setminus J}\|\le\delta_n\|v\|.          \tag{1}
\]
There are constants \(c>0,\ C<\infty\) and \(0<\xi<\kappa/10\) depending only on the fixed data and tests such that, for \(m_0=\lfloor\xi n\rfloor\) and \(a(v)\) the norm after removing the \(m_0\) largest moduli,
\[
 \begin{split}
  & \|v\|\le e^{b^3} a(v),\\
  & \#\{i\in O:|v_i|<c a(v)/\sqrt n\}\le\kappa n,\qquad
    \#\{i\in O:|v_i|>C a(v)/\sqrt n\}\le m_0.                            \tag{2}
 \end{split}
\]
On imposing \(\|X^\circ\|\le n^2\), one has also \(\|Sv\|\le n^3\|v\|\).
This norm test on the input itself is required only eventually almost surely.

Let \(Z\) have one or two independent columns whose span satisfies (1) with the same \(J\).
There is a Borel invertible change \(U\) on the columns such that
\[
 \begin{split}
   &\|U\|\le e^{2b^3}/s_{\min}(Z),\qquad
       \|U^{-1}\|\le e^{2b^3}\|Z\|,\qquad \max_i\|(ZU)_i\|\le e^{2b^3},\\
   &\#\{i:\|(ZU)_i\|>C\}\le\kappa n,\qquad
           \#\{i:|(ZU)_i w|<c\}\le\kappa n\quad(\|w\|=1).              \tag{3}
 \end{split}
\]
The constants may be relaxed in this conclusion.

<a id="tail"></a>
## Losses after the first logarithmically many indices

With the same sites put \(h=\lceil200\log n\rceil\) and \(\ell_j=\log^-s_j(S)\), singular values in increasing order.
Almost surely for every coupling, on every fixed disk \(D_R\) about zero,
\[
         \lim_{L\to\infty}\limsup_n\frac1n
                       \int_{D_R}\sum_{j>h}(\ell_j-L)^+\,d^2 z=0.      \tag{4}
\]
There is no upper bound on the diagonal logarithms in these assertions for [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="choice"></a>
## Choosing the two fractions

Use the [two ranges of the exterior estimate](Yin_C_F0416_v1.md#choice) starting at the required diagonal sites.
At fixed small \(\sigma\) use \(A=[\lfloor\sigma n\rfloor]\), and at sufficiently small \(\theta<\sigma/100\) put \(m=\lfloor\theta n\rfloor\).
Except for exponentially small probability, the initial count is at most \(m/2\) by independent indicators with total mean \(o(n)\).
Use the first admissible \(T\) of the construction, with its indicated fallback on failure.
It has size at most \(2m\) on success.

Recall the precise exterior bounds for stacks \(Y_j\) of any common width and \(F=T\cup I,\ I\subset O,\ l\le|I|\le 4l\).
Write \(v_l\) for the \(l\)-th largest stacked row norm on \(I\), across all colors and columns.
One has
\[
     \sum_j\|(Y_j)_{F^c}\|_{\rm HS}^2+
       \left\|\pi_{U_0\setminus F}\sum_j W_j^\circ Y_j\right\|_{\rm HS}^2
                                                       \ge c_l l v_l^2, \tag{5}
\]
where \(U_0=A,\ c_l=c_\sigma>0\) for \(1\le l\le m\), and \(U_0=[n],\ c_l=c_*>0\) for \(m<l\le\lfloor\xi_* n\rfloor\).
The constants \(c_*,\xi_*>0\) are independent of the two fractions and \(c_\sigma\) is independent of \(\theta\).
The first range uses only edges touching \(A\) and has exponentially small failure for fixed fractions by the [reserved-row proof](Yin_C_F0432_v1.md#proof).
In the second range the proof of the cited two-range estimate gives exponentially small failure as well.
Indeed the good row estimate is uniform for \(l\ge m\) at fixed \(\theta>0\), and the pattern and support cost \(\exp(O_g(\xi_*\log(1/\xi_*))n)\) is beaten by the copied-row bound with a fixed negative exponent times \(n\).
The [leakage estimate](Yin_C_F0399_v1.md#proof) at the fixed exceptional fraction has exponential failure and the union over \(l\) costs at most \(n\).
The second range is simultaneous over all \(T\) of the indicated size and is used only in verification.

Take \(\sigma\downarrow0\) in steps with \(\theta=\theta(\sigma)\) so small that \(\theta(1+c_\sigma^{-1})\to0\).
Begin the \(j\)-th step sufficiently late that all the preceding failure probabilities together are at most \(n^{-j}\), \(m\ge j\), and \(1+c_\sigma^{-1}\le b\) for all sizes in that step.
As usual the finitely many unused sizes can use empty sets with no assertions.
Let \(r_n\to\infty\) slowly enough that \(r_n\theta\to0\), for example \(r_n=\lceil\theta^{-1/2}\rceil\).
For the two projections \(Q\) in \(\mathbb C^O\) onto the ranges of \(X_{O,T}\) and \((X^{\mathsf T})_{O,T}\), remove from \(O\setminus A\) the sites with \(\|Q e_i\|>1/(2\sqrt{r_n})\) for either choice.
Use the remainder as \(V_0\).
This removes at most \(8r_n |T|\) sites by the traces.
It also gives the conjugate tests, since the coordinate norms are unchanged by complex conjugation.
For \(f=Sv\), the appropriate projection has \(\|Q f_J\|\le\|f_J\|/2\), using zero extension and \(r_n\ge r\).
Thus (1) gives
\[
        \tfrac12\|f\|\le\|(1-Q)f\|+2\delta_n\|v\|
                     \le (\|P\|+2\delta_n)\|v\|.
\]
This proves the force bound under the additional norm test, as in the [support projection argument](Yin_C_F0439_v1.md#proof).
The latter test itself holds eventually almost surely since the expectation of the squared Hilbert–Schmidt norm is \(n-1\).

<a id="trim"></a>
## Trimming to a fixed fraction

Lift \(v\) by adding \(-H^{-1}X_{T,O}v\) on \(T\).
Call the resulting vector \(\widetilde v\), so \(M\widetilde v\) is zero on \(T\) and equals \(Sv\) on \(O\).
For \(S^*\) use the adjoint blocks and conjugated coefficients.
For the transpose conjugate the adjoint statement.

With \(u_i\) the decreasing rearrangement of the moduli on \(O\), put
\[
                 f(l)=\sum_{i>l}u_i^2+\delta_n^2\|v\|^2 .
\]
In (5) use the inputs \(c_j\widetilde v\) and the \(l\) largest sites in \(O\).
In the second range add \(J\) to the test sites in \(O\), possible since \(m\to\infty\).
In the first range \(J\) misses \(A\).
Thus the output on the tested rows is the residual plus a diagonal term bounded by \(1+R\) times the ordinary vector there.
This gives
\[
        l u_l^2\le C_l f(l),\qquad f(l-1)\le (1+C_l/l) f(l),             \tag{6}
\]
where \(C_l=C_R(1+c_\sigma^{-1})\) in the first range and \(C_l=C_R(1+c_*^{-1})\) in the second.
For any fixed \(0<\xi<\xi_*\), iteration up to \(m_0=\lfloor\xi n\rfloor\) costs at most \(e^{O_R(b^2)}\) by the schedule.
The term involving \(\delta_n\) can then be absorbed, giving the first bound of (2).
In the interval from \(\lfloor m_0/2\rfloor\) to \(m_0\) the cost is bounded independently of \(n\) by the second range.
Hence
\[
        \sum_{i>\lfloor m_0/2\rfloor} u_i^2\le C' a(v)^2,\qquad
                          u_{m_0}\le C'a(v)/\sqrt n.                    \tag{7}
\]

Apply the [spread estimate](Yin_C_F0428_v1.md#statement) on the bounded disk in both orientations with tolerance \(\kappa/2\), using [residuals only on the unerased rows](Yin_C_F0439_v1.md#spread).
Choose \(\xi<\kappa/10\) small enough that \(T,J\) and the largest \(m_0\) sites together fit the erasure allowance.
For \(v\ne0\), divide by \(a(v)\).
On the retained part the norm lies between \(1/2\) and one for large \(n\) by (7), since only \(r\) additional sites are removed.
The fixed cap in (7) then gives a fixed positive fraction of sites above \(1/(4\sqrt n)\).
The residual there is at most \(e^{b^3}\delta_n\).
This proves (2) by the spread estimate, with the zero vector case immediate.

Use the [determinant maximizing columns](Yin_C_F0432_v1.md#basis) with \(a(Zv)\) as the trimmed norm.
Indeed the compact feasible set \(a(Zv)\le1\) contains the ball of radius \(1/\|Z\|\) and lies in the ball of radius \(e^{b^3}/s_{\min}(Z)\).
Choose columns giving more than half the maximum absolute determinant and multiply their matrix by \(\sqrt n\) to obtain \(U\).
Replacement of one column bounds \(\|U^{-1}\|\) by \(2\sqrt2\|Z\|/\sqrt n\).
For any unit \(w\), \(a(ZU w)\ge\sqrt n/(2\sqrt2)\) by replacement, and \(a(ZU w)\le C''\sqrt n\) by (7) applied to each column with half the trimming allowance.
Use (2) in each column for the exceptional upper count and on every unit combination for the lower count.
The all-site bound follows from the first part of (2).
This gives (3) with Borel choices by dense search as there.

<a id="restoration"></a>
## A summable version of the scalar deletion count

We detail the rates for (4).
For either \(S\) or \(S^*\) take an isometry \(Y\) with \(d\) columns and \(\|S Y\|\le e^{-t}\) in the chosen orientation.
Use all ordinary rows with no forcing.
Apply (5) to the lifted matrices as above, with decreasing ordinary row norms \(u_i\).
This gives (6) with \(f(l)=\sum_{i>l}u_i^2+d e^{-2t}\).
With \(m_*=\lfloor\xi_* n\rfloor\), one has \(f(\lfloor d/2\rfloor)\ge d/2\), since all row norms are at most one.
By the [two-range iteration](Yin_C_F0416_v1.md#visibility), for \(\alpha=1/32\) there are constants \(C\) and \(C_\sigma=C'(1+c_\sigma^{-1})\) such that for
\[
                 t\ge T_n(d)=C\log(en/d)+C_\sigma\log^+(4m/d)            \tag{8}
\]
the squared norm sum \(s^2\) after deleting the \(m_*\) largest sites is at least \(d e^{-\alpha t}/4\).
Indeed the sum of \(1/l\) from above \(\lfloor d/2\rfloor\) through any larger index \(l_0\) is bounded by a constant times \(\log(4l_0/d)\).
Use this estimate up to \(m\) when needed and up to \(m_*\), increasing the constants to absorb \(de^{-2t}\).
If \(\lfloor d/2\rfloor\ge m_*\), monotonicity suffices.
The second range of (6) gives a fixed cap \(C''s/\sqrt n\) on these remaining rows.
Choose \(C\) large enough that \(n e^{-2\alpha t}\le s^2/4\).
Thus at least \(\beta n\) rows in \(O\setminus A\) have norm at least \(e^{-\alpha t}\) for some fixed \(\beta>0\), since \(|A|=o(n)\).

Fix \(z\) and omit samples on which either principal inverse in use is undefined.
For \(k>h\) through \(|O|\) take \(t=T_n(k/2)+C_0\), with \(C_0\) a sufficiently large constant.
Use the [reverse restoration argument](Yin_C_F0416_v1.md#deletion).
After revealing the diagonals and the edges meeting \(A\), then all remaining edges meeting \(T\), the unrevealed edges in \(O\setminus A\) retain independence.
Apply the count before imposing the simultaneous estimates.
We give details so that neither the fixed level nor the variable fractions require a probability rate in (L-off).

On \(\ell_k>t\) with the simultaneous estimates, select ordered lists of \(\lfloor k/2\rfloor\) sites.
At each step the left low space at \(e^{-t}\) contains a unit vector vanishing on previous sites and of modulus at least \(e^{-\alpha t}\) at the new site \(i\), for at least \(\beta n/2\) choices of good \(i\in O\setminus A\).
Indeed vanishing leaves dimension at least \(k/2\), so use (8) and discard the \(o(n)\) deterministic bad rows of the [scalar concentration estimate](Yin_C_F0398_v1.md#proof) for the combined zero-diagonal row.
Previously selected sites cannot be among the large rows.
Let \(P'\) be the ordinary sites remaining after this step, \(Q'\) the projection onto the right singular space of \(S_{P',P'}\) up to \(e^{-t/2}\).
Testing the left vector on columns of \(P'\) restricted to \(Q'\) gives
\[
                  \|S_{i,P'} Q'\|\le 2e^{-t/2+\alpha t}.               \tag{9}
\]
Also
\[
           \#\{l\in P'\setminus A:\|Q'e_l\|\ge e^{-\alpha t}/2\}
                                                           \ge\beta n. \tag{10}
\]
Indeed impose vanishing on the sites selected through this step in the original right low space and apply (8).
Each unit vector there restricts to a unit vector on \(P'\) with distance at most \(e^{-t/2}\) from the range of \(Q'\), by its residual.
Use a unit combination attaining the row norm at each detected site.

For a prescribed list restore the sites in reverse order.
The projection \(Q'\) and the truth of (10) are known before restoring the edges from \(i\) into \(P'\setminus A\).
Given (10), (9) has conditional probability at most \(\beta/4\) for good \(i\) by (7) of the scalar concentration estimate, increasing \(C_0\) and then taking \(n\) sufficiently large.
The ratio of the required radius to the coordinate threshold in (10) is \(4e^{-(1/2-2\alpha)t}\).
All frozen terms give only a translation in the Gaussian test there.
The fresh edges have their original joint law on this sublist even when the other direction of each restored edge is included at the same step.
The proof imposes no simultaneous event in this conditioning.

Consequently the expected count of ordered good lists satisfying (9) and (10) at every step is at most \((n\beta/4)^{\lfloor k/2\rfloor}\), whereas the violation with the simultaneous estimates supplies at least \((n\beta/2)^{\lfloor k/2\rfloor}\).
The same estimate covers the test \(k\le |O|\) since the sites are already known before restoration.
Summing over \(k>h\) bounds the probability by \(O(n^{-60})\).
Integrating over \(D_R\) is legitimate because the omitted spectra have area zero for each matrix.
Markov and summability show that eventually almost surely the area where any of these bounds on \(\ell_k\) fails is at most \(n^{-10}\), using also the simultaneous estimates.

<a id="area"></a>
## The discarded area and the sum

Compression of \(M^{-1}\) gives \(S^{-1}\), hence \(\sum_j\ell_j\le\sum_j\log^-s_j(M)\).
The [coarse logarithm estimate (10)](Yin_C_F0398_v2.md#proof) bounds the latter sum divided by \(n\) in disk \(L^2\) by \(O_R(\log n)\) eventually almost surely.
It requires no control on the untruncated diagonal logs.
Thus the discarded area costs \(o(1)\) after normalization.

On the remaining points use \(\ell_k\le T_n(k/2)+C_0\) for each \(k>h\).
The terms \(C\log(2en/k)+C_0\) have uniformly vanishing normalized excess above \(L\) by integration of the decreasing logarithm on \((0,1]\).
The other terms have normalized sum at most
\[
                \frac{C_\sigma}{n}\sum_{k=1}^n\log^+(8m/k)
                               \le 8 C_\sigma m/n\longrightarrow0
\]
by the choice of fractions.
This proves (4), using integer disk radii for simultaneity.

## Current assessment

[Selected decision](#decision-sites-reviewed)

## Assessment history

### Decision sites-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:18 |
| status | open |
| reason | The second range gives fixed cap and counting constants even with shrinking fractions in the first. Reverse restoration above a logarithmic index has summable failure in area. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Common sites](#statement) | One set for all fixed parameters, both orientations and bounded forcing supports. |
| argument | [Choosing the sets](#choice) | Full argument starting with the two ranges, failure rates and projection. |
| support | [Integrated losses](#tail) | Only the first logarithmically many indices are left uncontrolled. |
| support | [Normalization](#trim) | Uniform cap, spread, all-site norm bound and change of basis. |
| support | [Reverse restoration](#restoration) | Uniform detectable rows and the conditional count at deterministic levels. |
| support | [Discarded area](#area) | Integrated cost and removal of the tail. |
| dependency | [Independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Model, centering, scale and two truncation assumptions. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scalar ordinary coordinates for the planar problem. |
| dependency | [Two ranges of the exterior estimate](Yin_C_F0416_v1.md#choice) | Two ranges of the exterior estimate and the original filtration. |
| dependency | [Reserved-row proof](Yin_C_F0432_v1.md#proof) | Fixed-fraction exponential failure in the reserved range. |
| dependency | [Leakage estimate](Yin_C_F0399_v1.md#proof) | Clipping and uniform leakage at a fixed fraction. |
| dependency | [Support projection argument](Yin_C_F0439_v1.md#proof) | Support exclusion by projection of the exceptional columns. |
| dependency | [Spread estimate](Yin_C_F0428_v1.md#statement) | Uniform scalar estimate on compact level disks. |
| dependency | [Residuals only on the unerased rows](Yin_C_F0439_v1.md#spread) | Erasing the sites of the force from the residual tests. |
| dependency | [Determinant maximizing columns](Yin_C_F0432_v1.md#basis) | Determinant maximizing columns and measurable selection. |
| dependency | [Two-range iteration](Yin_C_F0416_v1.md#visibility) | Iteration in two ranges of row counts. |
| dependency | [Reverse restoration argument](Yin_C_F0416_v1.md#deletion) | Conditional reverse restoration at width one. |
| dependency | [Scalar concentration estimate](Yin_C_F0398_v1.md#proof) | Good rows and the translated projection estimate (7). |
| dependency | [Coarse logarithm estimate (10)](Yin_C_F0398_v2.md#proof) | Disk norm for the full negative logarithm under truncated square negligibility. |

### Decision sites-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:22 |
| status | proved |
| reason | The review confirms a common choice of sites and the summable reverse restoration bound with a cap independent of the shrinking fractions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Common sites](#statement) | One set for all fixed parameters, both orientations and bounded forcing supports. |
| argument | [Choosing the sets](#choice) | Full argument starting with the two ranges, failure rates and projection. |
| support | [Integrated losses](#tail) | Only the first logarithmically many indices are left uncontrolled. |
| support | [Normalization](#trim) | Uniform cap, spread, all-site norm bound and change of basis. |
| support | [Reverse restoration](#restoration) | Uniform detectable rows and the conditional count at deterministic levels. |
| support | [Discarded area](#area) | Integrated cost and removal of the tail. |
| dependency | [Independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Model, centering, scale and two truncation assumptions. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scalar ordinary coordinates for the planar problem. |
| dependency | [Two ranges of the exterior estimate](Yin_C_F0416_v1.md#choice) | Two ranges of the exterior estimate and the original filtration. |
| dependency | [Reserved-row proof](Yin_C_F0432_v1.md#proof) | Fixed-fraction exponential failure in the reserved range. |
| dependency | [Leakage estimate](Yin_C_F0399_v1.md#proof) | Clipping and uniform leakage at a fixed fraction. |
| dependency | [Support projection argument](Yin_C_F0439_v1.md#proof) | Support exclusion by projection of the exceptional columns. |
| dependency | [Spread estimate](Yin_C_F0428_v1.md#statement) | Uniform scalar estimate on compact level disks. |
| dependency | [Residuals only on the unerased rows](Yin_C_F0439_v1.md#spread) | Erasing the sites of the force from the residual tests. |
| dependency | [Determinant maximizing columns](Yin_C_F0432_v1.md#basis) | Determinant maximizing columns and measurable selection. |
| dependency | [Two-range iteration](Yin_C_F0416_v1.md#visibility) | Iteration in two ranges of row counts. |
| dependency | [Reverse restoration argument](Yin_C_F0416_v1.md#deletion) | Conditional reverse restoration at width one. |
| dependency | [Scalar concentration estimate](Yin_C_F0398_v1.md#proof) | Good rows and the translated projection estimate (7). |
| dependency | [Coarse logarithm estimate (10)](Yin_C_F0398_v2.md#proof) | Disk norm for the full negative logarithm under truncated square negligibility. |
| review | [Independent review](../audits/reviews/Yin_R_F0454_v1.md#finding) | Both orientations, the filtration, forced responses, residual tests and logarithmic cutoff in area. |
