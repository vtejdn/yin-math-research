---
author: Yin
---

# A common channel map from approximate site maps of a signed tuple

<a id="statement"></a>
## Normalization by one color

This is a deterministic implication at sizes \(n\to\infty\), with fixed \(q,g\ge1\).
Suppose \((B_j)_{j=1}^g\) belongs to a compact family of irreducible complex \(q\)-square tuples, with all coefficient norms bounded below positively.
Let \(S\) have uniformly bounded norm and inverse norm, and set \(K_j=S B_j\).
Assume \(K_j^{\mathsf T}=\pm K_j\), with a sign for each color.
Use arbitrary \(n\)-square matrices \(W_j\) of subexponential norm, meaning bounded by \(e^{o(n)}\), and write
\[
       A=S\otimes I_n+\sum_j K_j\otimes W_j,\qquad
       U=S\otimes I_n+\sum_j \sigma_j K_j\otimes W_j^{\mathsf T}
\]
for signs \(\sigma_j\).
Use site order and suppress tensor identities on channel maps.
As in [the row implication](Yin_C_F0414_v1.md#statement), let \(\nu_t\) count singular values strictly above \(t\).

Suppose \(G\) and \(G^{-1}\) have subexponential norms.
Take site matrices \(T_i,D_i\) of uniformly subexponential norm and phases \(|p_{ij}|=1\) with \(p_{i1}=1\).
Put \(\mathcal T=\operatorname{diag}_i T_i,\ \mathcal D=\operatorname{diag}_i D_i\).
For fixed \(a>0\) assume, except on \(o(n)\) sites, for every color
\[
         \|K_j T_i-p_{ij}G K_j\|+\|D_i K_j-p_{ij}K_j\|
                                                        \le e^{-an},    \tag{1}
\]
and assume
\[
                     \nu_{\exp(-an)}(G^{-1} A\mathcal T-\mathcal D U)
                                                            =o(n).      \tag{2}
\]
Then there are invertible \(q\)-square \(T,G'\) with norms and inverse norms subexponential, such that for some fixed \(b>0\)
\[
 \begin{split}
                  \|T_i-T\|&\le e^{-bn}\qquad\text{off }o(n)\text{ sites},\\
                  \max_j\|K_j T-G'K_j\|&\le e^{-bn},\\
      \nu_{\exp(-bn)}\left(
         ((G')^{-1} S T-S)\otimes I_n+
          \sum_j K_j\otimes(W_j-\sigma_j W_j^{\mathsf T})\right)&=o(n).  \tag{3}
 \end{split}
\]
In particular if \(y,z\) have subexponential norms and \(y-\mathcal T z\) has norm at most \(e^{-an}\) off \(o(n)\) sites, then \(y-Tz\) has exponentially small norm off \(o(n)\) sites.
One may use deterministic rates in the conclusion when all input bounds have deterministic rates.

<a id="projection"></a>
## Separating the drift without assuming constant dimension of a span

Call the sites in (1) good.
Both joint kernel margins of \(K_j\) are bounded below.
This follows from irreducibility and nonvanishing for \(B_j\) and the uniform bounds for \(S\).
In particular one can form a basis matrix \(P\) from \(q\) columns of \([K_1,\ldots,K_g]\) with uniformly bounded norm and inverse norm.
Use a largest absolute determinant, which is bounded below by compactness.
Then on good sites
\[
                 D_i=P\Lambda_i P^{-1}+O(e^{-an}),                     \tag{4}
\]
where \(\Lambda_i\) is diagonal with entries \(p_{ij}\) for the colors of the chosen columns.
Thus \(D_i\) and \(D_i^{-1}\) are uniformly bounded.
Also \(T_i\) is invertible with subexponential inverse norm, since stacking \(K_j T_i\) vertically gives a lower singular bound \(e^{-o(n)}\) by (1), the bound on \(G^{-1}\) and the joint margin.
Transposing the second relation in (1) gives \(K_j D_i^{\mathsf T}=p_{ij}K_j+O(e^{-an})\), by the transpose signs.
Consequently
\[
                 K_j T_i D_i^{-\mathsf T}=G K_j+O(e^{-an+o(n)}).
\]
The left sides determine \(T_iD_i^{-\mathsf T}\) with bounded inverse cost by the vertical stack.
Fixing any one such product as \(T_*\), we have
\[
             T_i=T_*D_i^{\mathsf T}+O(e^{-an+o(n)}) .
\]
Write \(B=G^{-1} S T_*\), of subexponential norm.

Erase the exceptional sites on both sides of (2).
On the remaining sites the tested matrix equals, up to error of norm \(e^{-an+o(n)}\),
\[
      \operatorname{diag}_i N_i+\sum_j K_j\otimes Z_j,\qquad
             N_i=B D_i^{\mathsf T}-D_i S,\qquad
      (Z_j)_{il}=p_{lj}(W_j)_{il}-\sigma_j p_{ij}(W_j)_{li}.             \tag{5}
\]
Indeed use (1) in the block products.
The entrywise errors times the subexponential input norms and a polynomial size factor are covered by the stated bound.

Let \(\Phi:\mathbb C^g\to M_q(\mathbb C)\) send \(v\) to \(\sum_j v_j K_j\), with Hilbert--Schmidt output norm.
Project in \(M_q\) perpendicular to the left singular directions of \(\Phi\) with singular values greater than \(e^{-an/4}\), calling this projection \(Q\).
Apply \(Q\) to every channel block of (5).
A linear map of norm one or less on \(M_q\) so applied costs at most a factor \(q^4\) in rank and a fixed factor in operator norm.
Indeed use the matrix entries of the map to express it as at most \(q^4\) left and right matrix-unit multiplications with coefficients bounded by one, leaving the site factor unchanged.
As \(\|Q K_j\|_{\rm HS}\le e^{-an/4}\) and the \(Z_j\) have subexponential norms, the block diagonal \(\operatorname{diag}_i QN_i\) has a rank \(o(n)\) approximation at error at most \(e^{-an/5}\).
Remove a further \(o(n)\) sites so \(\|QN_i\|\le e^{-an/5}\) on all retained sites.
The retained \(N_i\) therefore have representations
\[
            N_i=\sum_j c_{ij} K_j+O(e^{-an/5}),\qquad
                        |c_{ij}|\le e^{an/4+o(n)} .                    \tag{6}
\]
Use the inverse of \(\Phi\) on the retained singular directions and the bound on \(N_i\).
This avoids any lower bound on all nonzero singular values of \(\Phi\).

<a id="commutator"></a>
## Comparing any two retained sites

Fix one retained site \(r\).
For each retained \(i\) put \(C_i=D_iD_r^{-1}\) and \(u_{ij}=p_{ij}/p_{rj}\).
Then
\[
       C_i K_j=u_{ij} K_j+O(e^{-an}),\qquad
       K_j C_i^{\mathsf T}=u_{ij} K_j+O(e^{-an}).
\]
By (4), \(D_r^{-1}D_i=C_i+O(e^{-an})\).
Subtracting the two drift terms gives
\[
       D_r^{-1}(N_i-N_r C_i^{\mathsf T})
                      = S C_i^{\mathsf T}-C_i S+O(e^{-an}).
\]
Denote \(S C_i^{\mathsf T}-C_i S\) by \(L_i\).
By (6), \(L_i\) is a linear combination of the \(K_j\) with coefficients bounded by \(e^{an/4+o(n)}\) up to norm error \(O(e^{-an/5})\).
Here multiplication on the right by \(C_i^{\mathsf T}\) and on the left by \(D_r^{-1}\) preserves each \(K_j\) up to its indicated unit factor and \(O(e^{-an})\) error, which is still negligible after multiplication by the coefficients.
It follows that
\[
                       C_i L_i-L_i C_i^{\mathsf T}=O(e^{-an/5}).        \tag{7}
\]

Write \(\Lambda_i\Lambda_r^{-1}=\operatorname{diag}_h \lambda_h\).
In (7) replace \(C_i\) by \(P(\Lambda_i\Lambda_r^{-1})P^{-1}\), also in \(L_i\), at cost \(O(e^{-an})\).
Multiply on the left by \(P^{-1}\) and on the right by \(P^{-\mathsf T}\).
With \(S'=P^{-1}SP^{-\mathsf T}\) we get
\[
                     |(\lambda_h-\lambda_l)^2 S'_{hl}|
                                                       \le C e^{-an/5}.
\]
Since \(S'\) is uniformly bounded, \(|(\lambda_h-\lambda_l) S'_{hl}|\le C'e^{-an/10}\).
Transform back to conclude \(L_i=O(e^{-an/10})\).
This square-root step allows arbitrarily close phases.

Now \(S^{-1} C_i S=C_i^{\mathsf T}+O(e^{-an/10})\), and \(C_i K_j-K_j C_i^{\mathsf T}=O(e^{-an})\).
It follows that \(C_i^{\mathsf T}\) commutes with every \(B_j\) up to \(O(e^{-an/10})\).
On traceless matrices the map taking the list of commutators is uniformly bounded below by compactness and irreducibility, since a nonscalar commuting matrix would have a nonzero proper invariant eigenspace.
The scalar commutant assertion is the finite-dimensional complex instance of [Schur's lemma, Hun74, IX.1.10(i)–(ii), p. 419](../literature/pdf/Hun74.pdf#page=445), for the simple module of the unital algebra generated by the \(B_j\).
For \(q=1\) every matrix is already scalar.
Thus \(C_i\) is within \(O(e^{-an/10})\) of a scalar matrix.
The equation for \(K_1\) has \(u_{i1}=1\), so the scalar is within \(O(e^{-an/10})\) of one by the lower bound on \(\|K_1\|\).
Consequently \(D_i=D_r+O(e^{-an/10})\) and \(T_i=T_r+O(e^{-an/10+o(n)})\).

Take \(T=T_r,\ G'=G D_r\).
Then \(K_j T-G'K_j=O(e^{-an+o(n)})\) by (1).
Replace all \(T_i,D_i\) by \(T,D_r\) in (2).
Exceptional rows and columns cost rank \(o(n)\), and the remaining error is \(e^{-an/10+o(n)}\) by the uniform norm bounds.
Multiply on the left by \(D_r^{-1}\) to obtain \((G')^{-1} A T-U\), whose noise coefficients for \(W_j\) differ from \(K_j\) by \(e^{-an+o(n)}\).
This gives (3), for example with \(b=a/20\).
The vector assertion follows by the same substitutions outside the union of exceptional sets.
The estimates use only the stated bounds, so their sizes and counts can be chosen uniformly.

## Current assessment

[Selected decision](#decision-site-reviewed)

## Assessment history

### Decision site-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T16:16 |
| status | open |
| reason | A truncated projection separates the drift and a second commutator compares the site phases even without a uniform separation of eigenvalues. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Site maps](#statement) | Fixed first phase, subexponential input bounds and estimates outside a vanishing fraction of sites. |
| argument | [Projection](#projection) | Joint margins, a uniformly conditioned basis and the truncated drift decomposition. |
| support | [Commutator](#commutator) | Two sites, square-root estimate, irreducibility and transfer of the rank and vector tests. |
| support | [Row notation](Yin_C_F0414_v1.md#statement) | Notation for singular counts and the form of the site estimates. The present implication is deterministic. |

### Decision site-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T16:22 |
| status | proved |
| reason | A projection on channel matrices separates the drift independently of any rank changes in the noise span. Independent review confirms the estimates on two sites and the common maps. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Site maps](#statement) | Fixed first phase, subexponential input bounds and estimates outside a vanishing fraction of sites. |
| argument | [Projection](#projection) | Joint margins, a uniformly conditioned basis and the truncated drift decomposition. |
| support | [Commutator](#commutator) | Two sites, square-root estimate, irreducibility and transfer of the rank and vector tests. |
| support | [Row notation](Yin_C_F0414_v1.md#statement) | Notation for singular counts and the form of the site estimates. The present implication is deterministic. |
| review | [Independent review](../audits/reviews/Yin_R_F0419_v1.md#finding) | Full deterministic implication, including rates, signs, the vector conclusion and the scalar commutant attribution. |
