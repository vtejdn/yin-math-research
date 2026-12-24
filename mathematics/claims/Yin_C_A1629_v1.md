---
author: Yin
---
# Successive support projections for a sum of homogeneous operators

A sum of terms of different degrees has two increasing families of projections, one for the inputs and one for the outputs seen up to each degree.
Keep only the part of each term between the two new projections at that degree.
The sum of these parts gives a lower bound for the singular logarithms above any threshold, with coefficient one.
It need not have the full rank of the original sum.

I obtained the comparison on 24 December 2026 UTC for Yin under torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It uses [the disk calculation of C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison).
It complements [C1627](Yin_C_A1627_v1.md#statement) when the selected terms all have negative degrees and the other variable terms have positive degrees.
The projections and the individual ranks can have arbitrary trace.

## Statement

### Two increasing families

Let a circle act by trace preserving automorphisms on a finite von Neumann algebra with a faithful normal finite trace.
Use the summed trace \(\mathrm t\) on matrices, \(r\) for the trace of the range projection, and
\[
  H_s(X)=\mathrm t\log^+(|X|/s),\qquad
  J_u^-(X)=\int_{(0,\infty)}\min(u,\log^- t)\,d\mu_{|X|}(t)
\]
for \(s,u>0\), with \(\log^+ 0=0\).
Here \(\mu_{|X|}\) is the trace measure and \(\log^-t=\max(0,-\log t)\) for \(t>0\).
Write \(\mathcal P(X)\) for the integral of the logarithm omitting zero.

Let \(T=\sum_{i=1}^l T_i\) be a sum of bounded rectangular matrices, with \(T_i\) homogeneous of degree \(w_i\).
This means that the action at \(z\) multiplies \(T_i\) by \(z^{w_i}\).
Use strictly increasing integer degrees.
Write \(P_i,Q_i\) for the projections onto the closed spans of the ranges of \(T_j,T_j^*\), respectively, for \(j\le i\), starting with \(P_0=Q_0=0\).
Put
\[
              p_i=P_i-P_{i-1},\qquad q_i=Q_i-Q_{i-1},\qquad
              D_i=p_i T_i q_i.
\]
Then
\[
 \boxed{\qquad H_s(T)\ \ge\ \sum_i H_s(D_i)\quad(s>0),
                   \qquad r(T)\ge\sum_i r(D_i).\qquad}             \tag{1}
\]
The same comparison holds with \(H_s(X)\) replaced by
\(\mathrm t\log(I+tX^*X)\) for every \(t>0\).
In particular, writing \(b=r(T)-\sum_i r(D_i)\),
\[
 \begin{split}
 J_u^-(T)&\le\sum_i J_u^-(D_i)+H_1(T)-\sum_i H_1(D_i)+ub,\\
 \mathcal P(T)&\ge\sum_i\mathcal P(D_i)\qquad\text{if } b=0 .
 \end{split}                                                       \tag{2}
\]
The statements hold also on stopping the construction at any degree \(a\), discarding all terms above it on the right, and including the entire remaining input and output complements at degree \(a\).
More precisely use the same pairs \(p_i,q_i\) up to but excluding \(a\), then the complements of their sums at \(a\), inserting a zero term there if necessary.
One can reverse the order by changing the action.

### A sum with columns and rows

As an application take fixed bounded \(A,B,C\) with \(A\) of size \(m\)-by-\(n\) and
\[
             T=A+\sum_{i=1}^k B_i Y_i C_i+W,
       \qquad B=[\,B_1\ \cdots\ B_k\,],\quad
                   C=(C_1^*,\ldots,C_k^*)^* .                       \tag{3}
\]
Here fixed means invariant under the action.
Let \(e_i,f_i\) be fixed projections in finite matrix sizes, possibly different, and assume
\[
 B_i=B_i e_i,\qquad C_i=f_i C_i,\qquad
                  Y_iY_i^*=e_i,\qquad Y_i^*Y_i=f_i.
\]
Let \(Y_i\) be homogeneous of strictly negative degree, allowing repetitions, and \(W\) any finite sum of homogeneous bounded terms of strictly positive degrees.
Set \(d=\sum_i\mathrm t(e_i)\).
Assume just
\[
                            r(B)=r(C)=d .
\]
Let \(p,q\) be the projections onto \(\ker B^*\), \(\ker C\), respectively.
Then
\[
 \begin{split}
       r(T)&\ge d+r(pAq),\\
       &\boxed{\quad\mathcal P(T)\ge
          \mathcal P(B)+\mathcal P(C)+\mathcal P(pAq)
                      \qquad\text{at equality of ranks.}\quad}
 \end{split}                                                        \tag{4}
\]
In fact at every \(s>0\),
\[
             H_s(T)\ge \mathcal P(B)+\mathcal P(C)
                                     -d\log s+H_s(pAq).              \tag{5}
\]
These estimates allow \(-\infty\) for any omitted-zero logarithm.
All the quantities on the right involve fixed matrices.
When \(W=0\) and \(A=0\), the rank equality and equality of the full omitted-zero logarithms in (4) always hold.

For example, consider an integer character of a group and matrices over the group von Neumann algebra of its kernel.
Use the circle action given by the character and group elements of negative degrees for the \(Y_i\), taking \(e_i=f_i=1\).
If \(B,C\) have full column and row rank respectively and \(r(pAq)=\min(m,n)-k\), the upper size bound forces equality of ranks in (4) for all \(W\) as above.
The degrees of the selected group elements may coincide and no rank test is required on the other submatrices of the coefficients.

## Argument

### A threshold on an analytic family

For a bounded rectangular matrix polynomial \(L(z)\) suppose that all boundary values have the same singular law.
Then
\[
                           H_s(L(0))\le H_s(L(1)).                  \tag{6}
\]
Indeed put \(E=\mathbf1_{(s,\infty)}(|L(0)|)\).
Apply [the regularized submean inequality](Yin_C_A0468_v1.md#a-local-logarithmic-comparison) to \(L(z)E/s\).
In the trace on the input corner \(E\) this gives the submean inequality for
\[
              \tfrac12\mathrm t_E\log\big(
                      E L(z)^*L(z)E/s^2+\epsilon E\big).
\]
Here \(\mathrm t_E\) is the restricted trace.
One can apply the full matrix calculation and subtract the constant term on \(I-E\).
For \(0<\epsilon\le1\) the center value is at least \(H_s(L(0))\).
On the boundary the trace is at most \(H_s(L(1))+\tfrac12\mathrm t(E)\log(1+\epsilon)\), since \(\log(t^2+\epsilon)\le2\log^+ t+\log(1+\epsilon)\), and a right compression can only decrease the upper spectral tails at positive thresholds.
For this last fact restrict to the compressed inputs, where the norm of the image is unchanged, and intersect with the low spectral space of the original matrix as in [C1311](Yin_C_A1311_v1.md#elementary-comparisons-and-minimality).
Letting \(\epsilon\) decrease gives (6).
The regularized comparison itself follows directly from submean.

### Shifting the two families

Use the stopping convention in the statement, with the largest degree as default.
Renumber the retained degrees from \(1\) through \(h\).
At the last degree taking the two complements has the same effect on that term as taking just its new projections, because its range and adjoint range already lie in the two final spans.
On the circle take
\[
 L(z)=\left(\sum_{i=1}^h z^{-i}p_i\right)
             \left(\sum_j z^{Nw_j}T_j\right)
             \left(\sum_{k=1}^h z^{k-Nw_k}q_k\right),
                       \qquad N>h\text{ integral}.
\]
The middle sum includes the terms after stopping.
The outer factors are unitaries and the middle factor has the law of \(T\) by the action at \(z^N\).
In a nonzero product \(p_iT_jq_k\) one has \(j\ge k\), since all earlier terms kill \(q_k\).
For \(j>k\) the exponent \(N(w_j-w_k)+k-i\) is strictly positive.
For \(j=k\) one has \(i\le k\), since later output projections miss the range of \(T_k\).
Thus the polynomial is analytic with constant term \(\sum_i p_iT_iq_i\).
This is a direct sum on the two orthogonal decompositions.
Applying (6) and its regularized counterpart gives the comparisons in (1), with the rank assertion by dividing \(H_{\exp(-u)}\) by \(u\) and letting \(u\) grow.
The identity
\[
          H_{\exp(-u)}(X)=u r(X)+H_1(X)-J_u^-(X)
\]
proves the first estimate in (2), and monotone convergence at rank equality gives the second.

### The two factors of every negative degree

Group the indices in (3) by increasing degree, making \(B_j',C_j'\) the grouped columns and rows, and \(Y_j'\) the direct sum of the corresponding \(Y_i\).
Let \(e_j',f_j'\) be their grouped projections and \(d_j=\mathrm t(e_j')=\mathrm t(f_j')\).
Apply the construction stopping at zero.
On its indicated inputs \(B\) is injective and \(C\) has dense range in its indicated outputs, by the rank assumptions and faithfulness.
The same is true on taking any sublist of columns and rows.
Consequently \(P_j\) is the range projection of the first \(j\) grouped columns and \(Q_j\) the range projection of the adjoints of the first \(j\) grouped rows.
Indeed each homogeneous term has the same range closure as its column block, and analogously for its adjoint.
Both increments have trace \(d_j\).
It follows that
\[
             D_j=(p_j B_j')Y_j'(C_j' q_j)
\]
has rank \(d_j\), since the first factor has dense range in \(p_j\), the last has adjoint with dense range in \(q_j\), and all successive spaces have trace \(d_j\).
For instance the range of \(p_j B_j'\) is dense there by projecting the span defining \(P_j\) away from \(P_{j-1}\).
The last block at zero is \(pAq\).
This gives the rank inequality in (4).

Use [multiplicativity of the logarithm](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) on the indicated supports.
For a chain of bounded maps injective with dense range between projections, their polar partial isometries identify all the projections with one of them.
The positive singular measures do not change, so the usual product rule in this one finite corner gives additivity of \(\mathcal P\), also for a value \(-\infty\).

We have
\[
        \mathcal P(B)=\sum_j\mathcal P(p_jB_j'),\qquad
        \mathcal P(C)=\sum_j\mathcal P(C_j'q_j).
\]
This is the triangular identity of [Haagerup and Schultz, Proposition 2.24, (2.60)](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) iterated after identifying the supports.
To see this for \(B\), identify \(p_j\) with \(e_j'\) by the polar isometry of \(p_jB_j'\).
The result is upper triangular on the direct sum.
Conjugate by the diagonal with entries \(z^{-j}\) for nonzero \(z\).
The result is a polynomial with the diagonal as center, constant singular law on the boundary and unchanged full determinant off zero by multiplicativity.
The center logarithm is at most that of the original by (6) at equal rank, using the identity preceding this subsection.
It is at least that of the original by upper semicontinuity of the full logarithm, the decreasing limit of the continuous regularized logarithms in the corner.
This proves the formula including divergent logarithms.
Apply it to \(C^*\) for the other formula.

Since each \(Y_j'\) has logarithm zero on its support, additivity gives
\[
                 \sum_j\mathcal P(D_j)=\mathcal P(B)+\mathcal P(C)
\]
for the negative degrees.
Use \(H_s(D_j)\ge\mathcal P(D_j)-d_j\log s\) in (1) to obtain (5), and use (2) for the last assertion of (4).
For \(A=W=0\) the product rule applies directly to \(B\operatorname{diag}(Y_i)C\) between its supports, proving equality there.
In the group example the character phases are implemented by diagonal unitaries on the regular space fixing the identity vector, so the action preserves the trace.
The subgroup trace on the fixed matrices agrees by decomposition into right cosets.

## Current assessment

[Selected decision](#decision-reviewed-successive-supports)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T10:09 |
| status | open |
| reason | The threshold compression, shifts and support identifications await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Singular logarithms above any threshold, rank and omitted-zero bounds from successive supports, with a formula for column and row blocks of arbitrary trace. |
| argument | [Argument](#argument) | Shift the input and output projections by two different sets of powers, compress at the center threshold and compute the logarithms of triangular factors. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Disk inequality for a bounded analytic matrix with the regularized trace logarithm. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Upper spectral tails under compression. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity applied to bounded maps after partial isometry identifications. |
| support | [C1627](Yin_C_A1627_v1.md#decision-reviewed-exposed-border) | Comparison with the single border under integer rank hypotheses. |

### Decision reviewed-successive-supports

| Field | Value |
| --- | --- |
| date | 2026-12-24T10:13 |
| status | proved |
| reason | I accept the proof after checking the two shifts, the center threshold projection and the ranks of the grouped factors against the independent inspection. I corrected the alignment and tagging of (4) and credited HS07 for the locally proved triangular formula. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Singular logarithms above any threshold, rank and omitted-zero bounds from successive supports, with a formula for column and row blocks of arbitrary trace. |
| argument | [Argument](#argument) | Shift the input and output projections by two different sets of powers, compress at the center threshold and compute the logarithms of triangular factors. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Disk inequality for a bounded analytic matrix with the regularized trace logarithm. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Upper spectral tails under compression. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity applied to bounded maps after partial isometry identifications. |
| support | [C1627](Yin_C_A1627_v1.md#decision-reviewed-exposed-border) | Comparison with the single border under integer rank hypotheses. |
| review | [R1589](../audits/reviews/Yin_R_A1589_v1.md#finding) | Independent inspection of both comparisons, all limiting cases and the column and row application. The two presentation changes preserve its scope. |
