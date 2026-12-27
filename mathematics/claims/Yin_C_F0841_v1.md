---
author: Yin
---

# Mixed quadratic forms on the two signs of a Lindeberg converse

<a id="statement"></a>
## Positive and negative forms on disjoint lists

For [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) retain the [array hypotheses and modes](Yin_C_F0840_v1.md#statement) for the pole test.
Let \(I_+,I_-\) be disjoint finite lists of letters and \(U,V\) positive semidefinite Hermitian coefficient matrices on their respective lists.
Use just active letters, so the two matrices have strictly positive diagonal entries on those lists.
The lists together have positive length.
Allow one list to be empty.
Consider
\[
           P(x)=\sum_{j,k\in I_+}U_{jk}x_j x_k
                       -\sum_{j,k\in I_-}V_{jk}x_j x_k .
\]
Thus one may take arbitrary sums of \(L^*L\) on the first list and subtract any such sum on the second list, using complex linear forms.

Here is a finite test on these coefficients.
For a subset \(I\) of letters meeting both lists, for each positive eigenvalue \(\lambda\) of either matrix keep only the subspace
\[
                \operatorname{span}\{E_\lambda e_j:
                        j\in I\text{ on this list}\}
                         \subseteq\operatorname{ran} E_\lambda ,       \tag{1}
\]
where \(E_\lambda\) is the corresponding spectral projection.
Use multiplicities equal to these dimensions and discard zero multiplicities.
Both retained spectra are nonempty.
For each such subset one may interchange the signs.
With \(a\) the largest retained eigenvalue on the positive side and \(b_l\) all retained eigenvalues on the negative side with multiplicities, require
\[
                              \sum_l\frac{b_l}{a+b_l}\le1 .            \tag{2}
\]
Call the test strict when one can use strict inequality for every subset.

Under (2), mean weak convergence of the empirical probabilities of \(P(W)\) to the free semicircular evaluation law forces (L-off) on every letter.
The weak and potential implications and the [uniform moment statements (3) and (4)](Yin_C_F0840_v1.md#uniform) hold with this \(P\), using (4) only under strictness.
Under strictness the converse holds throughout an operator norm neighborhood in the space of selfadjoint matrix quadratics, including linear terms and products across the two lists.
The center is \(P I_m\) at each output order \(m\), with one radius for all fixed orders and the same active letters.
This is the coefficient convention of (2) in the preceding pole test, with each central coefficient replaced by the corresponding coefficient of this \(P I_m\).

In particular, subtracting **one** \(L^*L\) on the second list always passes the strict test, regardless of either list length or the positive coefficients.
On an empty negative list use the same conclusion with the second form zero.
A diagonal choice of both matrices recovers the signed square test.

<a id="formal"></a>
## Recursion on the letter coordinates

Use all the notation for finite site tables, tree moments, \(\delta,m_j\), and the [contradiction by coefficientwise agreement](Yin_C_F0840_v1.md#formal).
Write \(\mathcal B\) for the block diagonal coefficient matrix with blocks \(U,-V\).
For a site vector \(g\) use the diagonal matrices \(S(g)=\operatorname{diag}_j(S_jg)\), \(D(g)=\operatorname{diag}_j(D_jg)\) at each site.
On a field of matrices \(A\) in the letter coordinates write
\[
                          \mathcal S(A)=\sum_j S_j(A_{jj}) .
\]
The output is a scalar at each site, and the trace \(\operatorname{Tr}\) on letter coordinates is **unnormalized**.
For \(G\) the vector of rooted moment series at infinity, the recursion is
\[
            G^{-1}=z-\mathcal S\big(\mathcal B
                              (I-S(G)\mathcal B)^{-1}\big).           \tag{3}
\]
The left inverse is pointwise.
To check (3) from the [paired path identity](Yin_C_F0824_v1.md#paths), take a base state and one internal state for each letter.
Opening a two-step word with letter \(j\) goes from the base to internal state \(k\) with weight \(z^{-1}\mathcal B_{jk}\), then letter \(k\) returns with weight one.
Only paths between states on the same side of this bipartition have complete pairings.
In the internal block the first excursion starting at \(j\) contributes \((S_j G)\mathcal B_{jk}\) for its end at \(k\), by pairing the first step to the base with the matching step back out of the base.
Thus the internal series is \((I-S(G)\mathcal B)^{-1}\).
In the base block the first pair uses the product of \(\mathcal B\) with that internal series in the indicated order, since the return to the base is from state \(j\).
This gives (3).
In particular for full tables the inverse parameter is
\[
                    z(t)=1/t+\operatorname{Tr}\big(\mathcal B
                                          (I-t\mathcal B)^{-1}\big).
\]

Take a sequence of models as in either contradiction there, with \(\delta>0\) and moment errors \(o(\delta)\) in every fixed degree.
In the non-strict case \(\delta\) is bounded away from zero.
Let \(I\) be the indices with positive limiting ratios \(m_j/\delta\) after extraction.
The first moment gives \(\sum_j\mathcal B_{jj}m_j=o(\delta)\), so \(I\) meets both lists.
If one list was empty this is already impossible.
Choose the orientation in (2) and use the notation \(U,V\) for the oriented matrices.
Replace \(S_j\) by \(J\) off \(I\), at cost \(o(\delta)\) per fixed moment by the same edge telescoping.
For \(h_{\rm old}=G(z(t))/t\), composition now gives
\[
                        E h_{\rm old}=1+o(\delta)
\]
coefficientwise.
In \(t\) times (3) we may replace \(S(h_{\rm old})\) by \(I-D(h_{\rm old})\) at coefficientwise cost \(o(\delta)\) in sup norm.
All series operations have uniform bounds at fixed order since the coefficient matrices have fixed size, the table actions have norm at most one, and the formal matrix inverses here have constant term identity.

On either list the part of a positive eigenspace orthogonal to (1) consists of vectors vanishing on the coordinates in \(I\).
Such omitted subspaces are killed on the left and right by \(D(h_{\rm old})\).
They reduce the matrices in (3) after the replacement.
On each omitted eigenspace the transformed inverse term is the same scalar multiple of its projection as in \(t z(t)\), including the sign.
Its diagonal is supported off \(I\), where all the \(S_j\) act on constants as identity.
Thus these terms cancel completely.
Replace \(U,V\) from now on by their restrictions to the retained spaces extended by zero on the orthogonal complements.
In particular \(a=\|U\|\).
The zero eigenspaces contribute no direct term because of the coefficient factor.

<a id="equation"></a>
## Positive matrix expressions for the two contributions

On the separate lists put
\[
 \begin{split}
  B&=tU(I-tU)^{-1},\qquad C=tV,\qquad
  c_t=1-\operatorname{Tr}\big(C(I+C)^{-1}\big),\\
  X&=D(h)|_{I_+},\qquad Y=S(h)|_{I_-},\\
  R&=B(I+XB)^{-1},\quad K=B-R,\qquad
  L=C(I+YC)^{-1}.
 \end{split}
\]
The restrictions here use the original coordinate lists, after the possible sign reversal.
Use \(\mathcal S_+,\mathcal S_-\) for the two partial sums of \(\mathcal S\).
We take the formal equation
\[
          \frac1h=\Phi_t(h)=c_t+\sum_{j\in I_+} B_{jj}d_j
                                       +\mathcal S_+(K)+\mathcal S_-(L).
                                                                         \tag{4}
\]
Indeed on the positive side \(tU(I-(I-X)tU)^{-1}=R\).
The difference \(\operatorname{Tr}B-\mathcal S_+(R)\) gives the two displayed positive-list terms.
On the negative side restore \(S(h_{\rm old})\) in place of \(I-D(h_{\rm old})\) after the omission, still with coefficientwise cost \(o(\delta)\) on that column.
This gives the last term with a plus sign.
Hence \(h_{\rm old}\) solves (4) up to \(o(\delta)\) coefficientwise.
As the dependence of \(\Phi_t\) on \(h\) has strictly positive order in \(t\), the formal solution \(h\) of (4) has \(E h=1+o(\delta)\) coefficientwise too.

For \(0\le t<t_*=1/a\), we have \(c_t>0\) by (2).
For positive \(h\) we have
\[
 \begin{split}
  W&=B^{1/2}XB^{1/2},\qquad Z=C^{1/2}YC^{1/2},\\
  R&=B^{1/2}(I+W)^{-1}B^{1/2},\qquad
  K=B^{1/2}W(I+W)^{-1}B^{1/2},\\
  L&=C^{1/2}(I+Z)^{-1}C^{1/2}.
 \end{split}
\]
These identities follow by right multiplication in the original formulas and also hold for singular coefficient matrices.
Consequently \(0\preceq K\preceq B,\ 0\preceq L\preceq C\), and
\[
                        c_t\le\Phi_t(h)\le
                      M_t:=1+\operatorname{Tr}B+\operatorname{Tr}C.
\]
For a real direction of sup norm at most one in the variable \(\log h\), the differentials satisfy
\(-X\preceq\dot X\preceq X,\ -Y\preceq\dot Y\preceq Y\).
Thus the derivative of \(K\) is \(R\dot X R\), bounded above and below by \(\pm R X R\), and that of \(L\) is \(-L\dot Y L\), bounded by \(\pm L Y L\).
We have
\[
                    R X R\preceq K,\qquad L Y L\preceq L
\]
by applying the scalar inequalities \(u/(1+u)^2\le u/(1+u)\) and \(u/(1+u)^2\le1/(1+u)\) at \(W\) and \(Z\), respectively.
Since both \(\mathcal S_\pm\) preserve these orders, the logarithmic map contracts with constant at most \(1-c_t/M_t\).

<a id="average"></a>
## Analytic control and the retained pole

There is a unique positive solution on this real interval with \(1/M_t\le h\le1/c_t\).
The [common complex neighborhoods](Yin_C_F0840_v1.md#extension) also apply.
In detail, for real centers on a compact initial subinterval the matrix inverses have bounded norms uniformly in the sites and the models.
For example \((I+XB)^{-1}=I-XR\), bounded by the real estimates above, and likewise for \((I+YC)^{-1}\).
In sufficiently small complex neighborhoods the rational formulas in (4) therefore have uniformly bounded derivatives of the required two orders by the inverse rule.
Only the rational formulas, without square roots, are used for holomorphic continuation.
The derivative of the logarithmic map at a real center is a real matrix because its values on real data are real.
Its complex sup operator norm equals its real norm by the absolute row sum formula.
Thus the same uniform contraction on balls around the fixed points and the same analytic iteration apply, giving the formal germ at zero.

Put \(H=E h\).
Averaging \(h\Phi_t(h)=1\) gives
\[
  1=c_tH+\mathcal P+\mathcal N,\qquad
  \mathcal P=E\operatorname{Tr}\big(BX+K(HI-X)\big),\qquad
  \mathcal N=E\operatorname{Tr}(LY).                                    \tag{5}
\]
Indeed \(S(h)|_{I_+}=H I-X\) and \(E(d_jh)=E(D_jh)\).
On a sufficiently small common neighborhood of any compact initial real subinterval,
\[
  \mathcal P=O(\delta),\qquad
  \mathcal N=\operatorname{Tr}\big(CH(I+CH)^{-1}\big)+O(\delta).
\]
Here \(E\|X\|+E\|Y-HI\|\le\delta\|h\|_\infty\), \(K=BXR\), and replacing \(Y\) by \(HI\) costs \(O(\delta)\) in the average by the resolvent identity with the common bounds.
For real \(0\le t<t_*\) the last replacement even has constants uniform up to \(t_*\) under strictness.
Indeed \(1/c_t\) then stays bounded, and both \((I+YC)^{-1}\) and \((I+HC)^{-1}\) have bounded norm by the same real estimates using just \(V\).

The scalar comparison in (5) now factors exactly as after (10) of the preceding pole test, since the nonzero eigenvalues of \(C\) are the \(t b_l\).
Thus \(H-1=O(\delta)\) on common smaller neighborhoods and the coefficientwise estimate gives
\[
                       H-1=o(\delta)
             \quad\text{for each real }0\le t<t_* .
\]
This uses compactness for the normalized averages and connectedness as in that proof.

For real \(t\), cyclicity of the finite trace gives the more precise identity
\[
       \mathcal P=E\operatorname{Tr}\big((I+HB) W(I+W)^{-1}\big).
\]
Indeed \(BX+K(HI-X)=RX+HK\).
Let \(\Pi\) be the retained spectral projection at \(a\), and let \(p=ta/(1-ta)=\|B\|\).
Since \(X\succeq X_0/M_t\) with \(X_0=\operatorname{diag}_{j\in I_+} d_j\), we have
\[
      W(I+W)^{-1}\succeq
           \frac{B^{1/2} X_0 B^{1/2}}{M_t+p}.
\]
For this, the map \(W\mapsto I-(I+W)^{-1}\) preserves the order on positive matrices by inverse order, and \(B^{1/2}X_0B^{1/2}\preceq pI\).
Consequently
\[
               \mathcal P\ge
             \frac{p(1+pH)}{M_t+p}\sum_{j\in I_+}\Pi_{jj}m_j.         \tag{6}
\]
At least one summand has \(\Pi_{jj}>0\) with \(j\in I\) by (1).
The ratio of the sum to \(\delta\) therefore has a positive limit.
As \(t\uparrow t_*\) we have \(p\to\infty\) and \(M_t=O(1+p)\).
This contradicts \(\mathcal P\le1\) in the case of a positive lower bound on \(\delta\), taking the size limit first.
In the strict case the replacement in \(\mathcal N\) with uniform constants bounds \(\limsup\mathcal P/\delta\) uniformly in \(t\), since the comparison at \(H=1\) sums to one and \(H-1=o(\delta)\) at each fixed \(t\).
This contradicts (6) divided by \(\delta\).
These are the two limits of the [scalar pole argument](Yin_C_F0840_v1.md#pole), now with the projection onto the retained eigenspace.

Finally the [coefficient telescoping and array transfer](Yin_C_F0840_v1.md#transfer) apply without change.
The telescoping compares every word coefficient with the fixed one in the present \(\mathcal B\), so its constant remains independent of the output order.
The active diagonal coefficients of both signs are nonzero and remain so in a sufficiently small neighborhood.
Thus the truncation and the conclusions on every original letter apply.

## Current assessment

[Selected decision](#decision-mixed-pole-reviewed)

## Assessment history

### Decision mixed-pole-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:47 |
| status | open |
| reason | The matrix form of the site equations permits both signs on disjoint lists with internal mixed coefficients and uses the part of each eigenspace seen by the missing variances. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Disjoint forms](#statement) | Both tests and the application including the case of one negative Hermitian square. |
| argument | [Recursion](#formal) | Matrix path identity and cancellation on the omitted eigenspaces. |
| argument | [Equation](#equation) | Order estimates for both positive contributions and contraction. |
| argument | [Average](#average) | Uniform analytic estimate, retained pole and applications. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter necessity. |
| dependency | [array hypotheses and modes](Yin_C_F0840_v1.md#statement) | Hypotheses, matrix neighborhood convention and mode implications. |
| dependency | [uniform moment statements (3) and (4)](Yin_C_F0840_v1.md#uniform) | Finite profile assertions to be extended. |
| dependency | [contradiction by coefficientwise agreement](Yin_C_F0840_v1.md#formal) | The normalized contradiction, extraction and substitution. |
| dependency | [paired path identity](Yin_C_F0824_v1.md#paths) | Paired state recurrence. |
| dependency | [common complex neighborhoods](Yin_C_F0840_v1.md#extension) | Uniform analytic iteration and scalar comparison. |
| dependency | [scalar pole argument](Yin_C_F0840_v1.md#pole) | The two types of contradiction at the pole. |
| dependency | [coefficient telescoping and array transfer](Yin_C_F0840_v1.md#transfer) | Perturbation of word coefficients and array passage. |

### Decision mixed-pole-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:53 |
| status | proved |
| reason | The independent review verifies the matrix path formula, the cancellation of omitted eigenspaces, the uniform order estimates and the projection at the first positive pole, including both array conclusions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Disjoint forms](#statement) | Both tests and the application including the case of one negative Hermitian square. |
| argument | [Recursion](#formal) | Matrix path identity and cancellation on the omitted eigenspaces. |
| argument | [Equation](#equation) | Order estimates for both positive contributions and contraction. |
| argument | [Average](#average) | Uniform analytic estimate, retained pole and applications. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter necessity. |
| dependency | [array hypotheses and modes](Yin_C_F0840_v1.md#statement) | Hypotheses, matrix neighborhood convention and mode implications. |
| dependency | [uniform moment statements (3) and (4)](Yin_C_F0840_v1.md#uniform) | Finite profile assertions to be extended. |
| dependency | [contradiction by coefficientwise agreement](Yin_C_F0840_v1.md#formal) | The normalized contradiction, extraction and substitution. |
| dependency | [paired path identity](Yin_C_F0824_v1.md#paths) | Paired state recurrence. |
| dependency | [common complex neighborhoods](Yin_C_F0840_v1.md#extension) | Uniform analytic iteration and scalar comparison. |
| dependency | [scalar pole argument](Yin_C_F0840_v1.md#pole) | The two types of contradiction at the pole. |
| dependency | [coefficient telescoping and array transfer](Yin_C_F0840_v1.md#transfer) | Perturbation of word coefficients and array passage. |
| review | [Independent review](../audits/reviews/Yin_R_F0845_v1.md#finding) | Independent review of the two mixed forms on disjoint lists, retained eigenspaces, uniform contraction and limiting comparisons. |
