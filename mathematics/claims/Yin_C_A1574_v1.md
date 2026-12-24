---
author: Yin
---
# One spectral cut for the output of several group lists with repeated labels

A short combination of lists may have a very large number of terms.
If it approximates a target with its mass spread over many label cosets, a matrix with few rows, columns and labels must already have a large negative logarithm.
This matrix uses just the original coefficient products and free generators.
There is no separation condition on the address differences, and the input to the combination may already contain an arbitrary subgroup of the label group.

I obtained the estimates on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
A delegated researcher proposed cutting the input on the right after the [equation reduction of C1572](Yin_C_A1572_v1.md#statement).
I use label cosets to keep the cut in the input algebra and [C1573](Yin_C_A1573_v1.md#statement) to compare logarithms.
Compare [C1371](Yin_C_A1371_v1.md#statement), which permits a different input at every address when different pairs can be separated.

## Statement

### Setup

Use [C1572 (1)](Yin_C_A1572_v1.md#the-coefficients-and-the-equations) with \(\mathcal V\) finite and only finitely many \(P_u\ne0\).
Use \(k,n,s,d\) there, and let \(\mathcal E\) denote the active addresses from that calculation.
One may use either bound of C1572 under its stated hypotheses.
Take any subgroup \(L_0\le L\), let \(B_0=H\times G\times L_0\times F\) and choose representatives \(l\) for the left cosets \(lL_0\).
Write \(g_v=l_v g'_v\) with \(g'_v\in L_0\), and set \(\Lambda=\{l_v:v\in\mathcal E\}\).

In the HNN extension \(J\) of \(B\) let \(h\) fix \(H\) and conjugate \(c_v\) to \(y_v=g_v c_v\).
For a matrix \(Z\) of size \(n\) by \(k\) over \(L^0(M_{B_0})\) form
\[
           Y=\sum_{u,v} h u x v^{-1}h^{-1} P_u Q_v Z,\qquad
           M_*=\max\{1,\sum_{u,v}\|P_u Q_v\|\}.
\]
Suppose \(A\in M_k(M_B)\) and \(\epsilon=\|Y-A\|_2<\infty\), using \(\|X\|_2^2=\mathrm t(X^*X)\).
Write \(A=\sum_l l A_l\) in trace square norm with coefficients over \(M_{B_0}\).

### A test on the coefficient group times a free group

Form the stack
\[
             S_{w,l}=\sum_{v:l_v=l} (g'_v c_v)P_{wv}Q_v
                               \qquad(w\ne1).
\]
Ignore rows with no terms.
There is a matrix \(S_0\) over \(M_{H\times\mathbb F}\), with \(\mathbb F\) a finitely generated free group, of the form
\[
                S_0=\sum_{\alpha} B_\alpha u_\alpha
\]
with distinct free generators \(u_\alpha\).
Here one chooses common scalar rows and columns of \(S\) and a subset of its letters, retaining the corresponding coefficient entries.
There are at most \(dr(S)\) rows and \(dr(S)\) columns, and at most \((dn+1)^2-1\) letters.
The matrix has rank \(r(S)\le n\).
Write \(\mathcal P\) for the logarithmic determinant omitting zero, with the summed trace.

For \(0<t<1\) there is one projection \(q\in M_k(M_{B_0})\) satisfying
\[
 \begin{split}
      \mathrm t(1-q)&\le b_S(t):=\mathrm t\mathbf1_{(0,t]}(|S|)
              \le\frac{n\log M_*-\mathcal P(S_0)}{\log(1/t)},\\
      \sum_{l\notin\Lambda}\|A_l q\|_2^2
                         &\le(1+M_*/t)^2\epsilon^2 .              \tag{1}
 \end{split}
\]
In fact one can replace the labels at **all** discarded addresses arbitrarily and simultaneously.
In the corresponding new HNN extension, using the same \(Z,q\), the new output \(Y'\) satisfies
\[
                      \|(Y'-A)q\|_2\le(1+2 M_*/t)\epsilon .       \tag{2}
\]
For \(L_0=L\) this last assertion permits any input over the base, even though (1) may then give no separation of target labels.

### Spread over label cosets

Suppose \(A_l=\pi_l p\) with \(p\) a projection over \(M_{B_0}\) of size \(k\) and the \(\pi_l\) orthogonal projections there summing to the identity.
Then
\[
         \mathrm t(p)\le
              |\Lambda|\sup_l\mathrm t(\pi_l)+b_S(t)
                             +(1+M_*/t)^2\epsilon^2.              \tag{3}
\]
Along a sequence indexed by \(P\to\infty\), suppose \(n,d\) stay bounded and
\[
 \begin{gathered}
     \mathrm t(p)\ge cP^{-1+\eta},\qquad
     |\Lambda|\sup_l\mathrm t(\pi_l)=o(P^{-1+\eta}),\\
     \epsilon\le e^{-\lambda P},\qquad \log M_*=o(P^\eta)
 \end{gathered}                                                     \tag{4}
\]
for \(c,\lambda>0,\ 0<\eta<1\).
Then for all sufficiently large \(P\)
\[
                     \mathcal P(S_0)\le -c\lambda P^\eta/4.       \tag{5}
\]
Thus (4) is impossible if multiplying each \(S_0\) by a positive integer \(D\) with \(\log D=o(P^\eta)\) gives an integral group matrix on a group satisfying the integral determinant inequality.
The same exclusion holds for arbitrary \(H\) if after this multiplication each entry of each original coefficient at row \(i\), column \(j\), letter \(v\) has the form
\[
                        a_{ivj}\,h_i h'_v h''_j,
                  \qquad a_{ivj}\in\mathbb Z,\quad
                       h_i,h'_v,h''_j\in H .                     \tag{6}
\]
Here \(i\) includes the row indices \(w,l\), and the factorization is simultaneous.

## Argument

### Cosets

The two lists of conjugates define isomorphic free subgroups by projection to \(F\) and free product normal form.
Taking their products with \(H\) gives the isomorphism for the HNN extension.
Use the [normal form and coset argument of C1371](Yin_C_A1371_v1.md#cosets-separating-the-errors).
The cosets \(h w h^{-1} B\) for distinct \(w\in F_0\) are disjoint, since the intersection of \(F_0\) with the domain of the conjugation is trivial by killing \(x\) and the other direct factors in the base.
This also gives the separation for the identity.
Each coset splits further using the \(l B_0\) in \(B\).
With \(S_{1,l}\) defined by the same sum as the other rows, we have
\[
       h u x v^{-1} h^{-1}=h(uv^{-1})h^{-1} g_v c_v,\qquad
       \epsilon^2=\|S Z\|_2^2+\sum_l\|S_{1,l} Z-A_l\|_2^2 .        \tag{7}
\]
Indeed this is Fourier orthogonality for bounded \(Z\).
In general multiply everything on the right by the increasing spectral cutoffs of \(|Z|\), and take limits using normality on the positive square integrals.
For the countable sum use monotone convergence, since \(\|Xq'\|_2^2=\mathrm t(X q' X^*)\) increases with \(q'\), first by spectral truncation for unbounded \(X\).

The letters \(g'_v c_v\) still generate a free group tensor independent of \(H\).
Apply [C1573 (3)](Yin_C_A1573_v1.md#statement) to \(S\) in that product subgroup, identifying its generators with abstract free letters.
The column count selected is at most \(n\), so the smaller letter bound there gives at most \((dn+1)^2-1\).
We obtain \(S_0\) as stated with \(\mathcal P(S)\ge\mathcal P(S_0)\).
Since \(\|S\|\le M_*\) by summing the embedded individual terms, integration on the two positive spectral ranges cut at \(t\) gives the second inequality in the first line of (1).

### The cut and label replacement

Let \(K'\) be the kernel projection of \(S\).
It is carried by \(K\) of C1572, since \(T_w=\sum_l l S_{w,l}\) for every \(w\ne1\).
In particular all \(P_u Q_v\) with \(v\notin\mathcal E\) kill \(K'\).
Put \(q\) equal to the kernel projection of \(\mathbf1_{(0,t]}(|S|)Z\).
Then \(\mathrm t(1-q)\le b_S(t)\) by polar decomposition, and
\[
                    \|(1-K') Z q\|_2\le t^{-1}\epsilon
\]
by spectral inversion on \((t,\infty)\) and (7).
For \(l\notin\Lambda\) only discarded addresses occur in \(S_{1,l}\).
The vertical stack of these matrices has norm at most \(M_*\) and kills \(K'\).
Use (7) and the triangle inequality after right multiplication by \(q\) to prove the remaining inequality of (1).

Remove all discarded contributions from \(Yq\).
By the same inverse bound their combined norm is at most \(M_* \epsilon/t\), using the triangle inequality for the original summands.
The part left after removal, minus \(Aq\), has the same square norm in both extensions by the first coset decomposition \(h w h^{-1}B\), since the active coefficients in the base do not change.
This comparison does not require the new labels to lie in the same \(L_0\)-cosets as the old ones.
Restoring the discarded contributions with the new labels costs at most another \(M_* \epsilon/t\), giving (2).

### The mass estimate

Orthogonality gives
\[
           \mathrm t(p)-\mathrm t(1-q)\le\mathrm t(q p q)
                            =\sum_l\|\pi_l p q\|_2^2 .
\]
Each term on \(\Lambda\) is at most \(\mathrm t(\pi_l)\).
Apply (1) to the rest to get (3).
At \(t=e^{-\lambda P/2}\) the error term is exponentially small, so \(b_S(t)\ge(c-o(1))P^{-1+\eta}\) under (4).
The first line of (1) now implies (5).

Under the determinant inequality, \(\mathcal P(S_0)\ge-r(S_0)\log D\) by scaling, using zero padding if necessary.
For (6), remove the left and right unitary factors from \(D S_0\).
The remaining entries are integral linear combinations of \(h'_v u_v\), still free generators by projection to the free factor.
Use the [sofic integral estimate of C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) on this free subgroup.
Indeed one gets finite quotient models by completing the partial translations of the generators on a ball to permutations and taking the resulting finite permutation group with its regular action.
Each nontrivial word shorter than the radius moves the center in the permutation representation and therefore has zero fixed points in that regular action.
This proves the same lower bound and excludes (4).

The estimates test a common input over the base before any further use of the stable letter.
They do not control arbitrary nested lists or the cost of producing the input itself.

## Current assessment

[Selected decision](#decision-reviewed-common-cut)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T04:16 |
| status | open |
| reason | The quantitative estimate and its scope for repeated labels await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite lists, common cut, simultaneous replacement, trace inequality and bounded-size test for an exponential error. |
| argument | [Argument](#argument) | Cosets and affiliated products, coefficient selection, kernel comparison, trace bounds and free group specialization. |
| dependency | [C1371](Yin_C_A1371_v1.md#decision-reviewed-output-error) | HNN normal form and the first coset separation. |
| dependency | [C1572](Yin_C_A1572_v1.md#decision-initial) | The active set, individual annihilation and the two counts. |
| dependency | [C1573](Yin_C_A1573_v1.md#decision-initial) | Free pencil selection with no increase of the logarithm. |
| dependency | [C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Integral determinant inequality in the sofic case. |

### Decision reviewed-common-cut

| Field | Value |
| --- | --- |
| date | 2026-12-24T04:19 |
| status | proved |
| reason | I accept the joint spectral cut, the estimate for all replacements after that cut and the determinant test. The scope requires the shared input to lie over the base. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite lists, common cut, simultaneous replacement, trace inequality and bounded-size test for an exponential error. |
| argument | [Argument](#argument) | Cosets and affiliated products, coefficient selection, kernel comparison, trace bounds and free group specialization. |
| dependency | [C1371](Yin_C_A1371_v1.md#decision-reviewed-output-error) | HNN normal form and the first coset separation. |
| dependency | [C1572](Yin_C_A1572_v1.md#decision-reviewed-active-count) | The active set, individual annihilation and the two counts. |
| dependency | [C1573](Yin_C_A1573_v1.md#decision-reviewed-pencil-selection) | Free pencil selection with no increase of the logarithm. |
| dependency | [C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Integral determinant inequality in the sofic case. |
| review | [R1534](../audits/reviews/Yin_R_A1534_v1.md#finding) | Independent inspection of the full statement and argument including (1)–(7), the coefficient factorization and the cited interfaces. |
