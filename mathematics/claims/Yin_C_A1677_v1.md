---
author: Yin
---
# Comparing a critical resolvent trace with two single-factor traces

The scale given by the branch median controls the entire first inverse moment at a positive shift.
The resulting regularized dimension is bounded below using each factor at the original retention and above using each factor at any slightly reduced retention.
The frequencies of very small branch weights admit a uniform stretched exponential estimate after rescaling.

I obtained the comparison for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).

## Statement

Assume [C1676 (1)](Yin_C_A1676_v1.md#statement) for \(K=B_1+B_2\) and \(q=p_1+p_2\le1\).
Assume also that for at least one of the support projections \(R_i\) no other column is parallel to its root column.
This holds if at least one of the factors is torsion-free by [C1661](Yin_C_A1661_v1.md#statement).
Keep the weights \(Z_i(s)\), the median \(b=b(s)\), and \(M(s)=\mathrm t_Y(s(A+sI)^{-1})\) of [C1675](Yin_C_A1675_v1.md#statement) and [C1676](Yin_C_A1676_v1.md#statement).
For \(E_y\) independent sites of probability \(y\) on factor \(i\), put
\[
  T_i(y)=B_i^{1/2} E_y B_i^{1/2}|_{R_i},\quad
  m_i(y,t)=\mathrm t_{R_i}\big(t(T_i(y)+tI)^{-1}\big),\quad
  m(y,t)=m_1(y,t)+m_2(y,t).
\]
For \(0<s\le1\) and positive \(c,C,\nu\) depending only on the data,
\[
 \begin{split}
   \mathbb P(Z_i(s)< b/u)&\le C e^{-c u^\nu}\qquad (u\ge1),\\
                c\,s/b&\le M(s)\le C\,s/b .                        \tag{1}
 \end{split}
\]
For every fixed \(0<y<q\), with the upper constant allowed to depend on \(y\),
\[
                     m(q,c b)\le M(s)\le m(y,C_y b).                 \tag{2}
\]
When \(q=1\) one may also take \(y=1\) on the right.
The function \(b(s)\) is continuous and strictly increasing.

## Argument

### Lower tails at the median scale

The branch variational formula [C1658 (4)](Yin_C_A1658_v1.md#zero-energy-and-zero-cost-competitors) applies with incoming penalties \(Z_j=s+U_j\), \(j=3-i\).
For a small threshold \(a>0\) put \(F_i(a)=\mathbb P(Z_i<a)\), temporarily suppressing the common shift.
Declare a site other than the root on coset \(i\) cheap if it is retained and \(Z_j<L a\), where \(L>1\) will be fixed.
These choices are independent of each other and have probability \(x=q F_j(L a)\).

Use a spectral cutoff \(P'_i=\mathbf1_{[\beta,1]}(B_i)\) of positive trace for sufficiently small fixed \(\beta>0\).
On a side with no parallel root column for \(R_i\) we may assume the same for \(P'_i\).
Indeed the root column converges in norm, hence uniformly in its entries, to that of \(R_i\) as \(\beta\downarrow0\).
The trace converges too and [C1661](Yin_C_A1661_v1.md#statement) gives a strict uniform gap below the root diagonal for the absolute values of all other entries.

By [C1661 (1)](Yin_C_A1661_v1.md#statement), except for probability \(C x^{k_i}\), the squared distance of the root column of \(P'_i\) from the closed span of the cheap columns is at least a fixed \(d_i>0\).
Here \(k_i=2\) on a side without parallel root columns and \(k_i=1\) otherwise.
Indeed choose the loss cutoff strictly below the trace as there, and for \(x>1/2\) enlarge the constant.
The remaining selected coefficients of norm \(z\) can reduce the distance by at most \(z\) and cost at least \(L a z^2\).
Consequently outside this exception
\[
          U_i\ge\inf_{z\ge0}\{\beta(\sqrt{d_i}-z)_+^2+L a z^2\}
                       =\frac{\beta d_i L a}{\beta+L a}.
\]
Choose \(L\) large and then \(a_*>0\) small so this is at least \(a\) for \(a\le a_*\) on both sides.
Since \(Z_i\ge U_i\), we have \(F_i(a)\le C F_j(L a)^{k_i}\).
Composing twice and using \(k_1k_2\ge2\) gives
\[
      F_i(a)\le C_0 F_i(L^2 a)^2
                  \qquad(0<a\le a_*/L),                            \tag{3}
\]
where \(C_0\ge1\) is independent of \(s\).

By tightness in [C1676 (2)](Yin_C_A1676_v1.md#statement) and \(b\le2\), choose a fixed \(\eta>0\) with \(\eta b\le a_*/L\) and \(C_0 F_i(\eta b)\le1/2\) for both sides uniformly in \(s\).
Iteration gives \(C_0 F_i(\eta b L^{-2n})\le2^{-2^n}\).
Monotonicity proves the first assertion of (1) with \(\nu=\log 2/(2\log L)\).
In particular \(\mathbb E Z_i^{-1}\le C/b\) by integration.
The denominator \(D=s+U_1+U_2\) is at least either \(Z_i\) and is at most \(C b\) with probability at least \(1/2\) by tightness.
Using \(M(s)=q\mathbb E[s/D]\) gives the second assertion of (1).

### Comparing the traces

In the coset of type \(i\), condition on the retained sites \(E\).
For \(X_i\) of [C1675](Yin_C_A1675_v1.md#statement) its conditional mean is \((\mathbb E Z_j^{-1})T_i(q)\) by independence of incoming weights.
The conditional mean of \((I+X_i)^{-1}\) dominates \((I+\mathbb E[X_i\mid E])^{-1}\).
Indeed the quadratic form of an inverse at \(w\) is the supremum over \(v\) of
\(2\operatorname{Re}\langle w,v\rangle-\langle(I+X_i)v,v\rangle\).
Taking the supremum only after expectation gives the bound.
Use the estimate on \(\mathbb E Z_j^{-1}\) and sum over \(i\) using [C1675 (1)](Yin_C_A1675_v1.md#statement) to obtain the lower bound of (2).

For the upper bound choose \(C_y\) so large that \(q\mathbb P(Z_j\le C_y b)\ge y\) for each side and all shifts in the stated range, possible by tightness.
On the coset these retained sites with small incoming weight form an independent sample, so thin them to probability \(y\).
Then \(X_i\ge T_i(y)/(C_y b)\).
Invert after adding the identity, take the trace and sum to get (2).
For \(q=1\) the two weights are deterministic, so tightness gives \(Z_j\le C b\) for both, allowing \(y=1\).

Finally the functions \(s\mapsto Z_i(s)\) are Lipschitz on compact positive shift intervals uniformly over the configurations, by [C1675](Yin_C_A1675_v1.md#integrating-the-fractions).
Their increments are at least the increment of \(s\) for increasing shifts.
Under the common coupling these two bounds pass to the lower median of the mixture by comparison of distribution functions.
This proves the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-critical-resolvent)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:52 |
| status | open |
| reason | The tail iteration, the direction of both trace estimates and the median regularity await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform lower tails at the median scale and bounds on the regularized dimension by the factor traces at the original and smaller retention probabilities. |
| argument | [Argument](#argument) | Use the projection loss bound for a uniform two-step estimate, start the iteration by tightness and estimate the two resolvents by averaging or thinning the incoming weights. |
| dependency | [C1658](Yin_C_A1658_v1.md#decision-reviewed-branch-nullity) | Branch energy minimum and weights along each coset. |
| dependency | [C1661](Yin_C_A1661_v1.md#decision-reviewed-cubic-nullity) | Probability of small residual under Bernoulli sampling and gap below the root diagonal. |
| dependency | [C1675](Yin_C_A1675_v1.md#decision-reviewed-free-compression-traces) | Exact resolvent trace and uniform Lipschitz bound in the shift on compact intervals. |
| dependency | [C1676](Yin_C_A1676_v1.md#decision-initial) | Median and uniform tightness on the logarithmic scale. |

### Decision reviewed-critical-resolvent

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:55 |
| status | proved |
| reason | I accept the proof after independent inspection of the cutoff gaps, uniform iteration, both resolvent inequalities and the lower median. C1676 establishes the tightness used conditionally in R1637. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform lower tails at the median scale and bounds on the regularized dimension by the factor traces at the original and smaller retention probabilities. |
| argument | [Argument](#argument) | Use the projection loss bound for a uniform two-step estimate, start the iteration by tightness and estimate the two resolvents by averaging or thinning the incoming weights. |
| dependency | [C1658](Yin_C_A1658_v1.md#decision-reviewed-branch-nullity) | Branch energy minimum and weights along each coset. |
| dependency | [C1661](Yin_C_A1661_v1.md#decision-reviewed-cubic-nullity) | Probability of small residual under Bernoulli sampling and gap below the root diagonal. |
| dependency | [C1675](Yin_C_A1675_v1.md#decision-reviewed-free-compression-traces) | Exact resolvent trace and uniform Lipschitz bound in the shift on compact intervals. |
| dependency | [C1676](Yin_C_A1676_v1.md#decision-reviewed-common-scale) | Median and uniform tightness on the logarithmic scale. |
| review | [R1637](../audits/reviews/Yin_R_A1637_v1.md#finding) | Uniform rescaled tail and traces at the median, factor comparison by conditioning and thinning, and full retention. |
