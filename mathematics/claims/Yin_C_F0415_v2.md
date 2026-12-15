---
author: Yin
---

# Relative precision for the common channel map

<a id="statement"></a>
## A version for fixed channel data on measurable patches

Use the [common channel problem](Yin_C_F0415_v1.md#statement).
Thus \(K_j=S B_j\) for an irreducible tuple of fixed size \(q\) in a compact family of irreducible tuples with active norms bounded below.
Require \(S,S^{-1}\) uniformly bounded, \(K_j^{\mathsf T}=\pm K_j\), and write
\[
       A=S\otimes 1_n+\sum_j K_j\otimes W_j,\qquad
       U=S\otimes 1_n+\sum_j\sigma_j K_j\otimes W_j^{\mathsf T}
\]
for arbitrary subexponentially bounded \(n\)-square \(W_j\) and signs \(\sigma_j\).
Assume the same bounds there on \(G,G^{-1},T_i,D_i\), the phases \(p_{ij}\) of modulus one with \(p_{i1}=1\) and the site notation \(\mathcal T,\mathcal D\).
Take a basis matrix \(P\) of \(q\) columns from the horizontal stack of the \(K_j\), with \(P,P^{-1}\) uniformly bounded.
Use primes for \(Y'=P^{-1}Y P^{-\mathsf T}\) on channel matrices in this paragraph.
Require that every nonzero entry of \(S',K_1',\ldots,K_g'\) have modulus at least \(e^{-o(n)}\).
This condition is automatic for fixed data.
For a fixed Borel family of channel data independent of \(n\) it holds uniformly on a countable exhaustion after choosing the first largest absolute determinant basis, by bounding the finitely many nonzero moduli below on each patch.

Let \(0\le t\le e^{-an}\) with fixed \(a>0\).
Assume off \(o(n)\) sites
\[
       \max_j\big(\|K_j T_i-p_{ij}G K_j\|+
                       \|D_i K_j-p_{ij}K_j\|\big)\le t,\qquad
               \nu_t(G^{-1}A\mathcal T-\mathcal D U)=o(n),              \tag{1}
\]
where the rank test is on the full matrix and \(\nu_t\) counts singular values strictly above \(t\).
There exist invertible \(T,G_1\) with subexponential norms and inverse norms, and \(L_n=e^{o(n)}\), such that
\[
 \begin{split}
         \|T_i-T\|&\le L_nt\quad\text{off }o(n)\text{ sites},\\
          \max_j\|K_j T-G_1 K_j\|&\le L_nt,\\
       \nu_{L_nt}\left((G_1^{-1} S T-S)\otimes 1_n+
             \sum_j K_j\otimes(W_j-\sigma_j W_j^{\mathsf T})\right)
                                                     &=o(n).            \tag{2}
 \end{split}
\]
In particular \(y-\mathcal Tz\) of norm at most \(t\) outside \(o(n)\) sites gives \(y-Tz\) of norm at most \(t e^{o(n)}\) outside \(o(n)\) sites if \(z\) there has subexponential norm.
The constants and rates can be taken deterministic and uniform for given bounds, including simultaneously in \(t\).

<a id="coordinates"></a>
## Reading the entries absent from all noise matrices

Use \(O_*(t)\) for a norm or modulus bounded by \(t e^{o(n)}\), including zero at \(t=0\).
On the good sites of (1) put \(\Lambda_i=\operatorname{diag}_h \lambda_{ih}\), where \(\lambda_{ih}=p_{ij}\) for a column of \(P\) chosen from \(K_j\) in position \(h\).
Then
\[
        D_i=P\Lambda_i P^{-1}+O_*(t),\qquad
                  K_j D_i^{\mathsf T}=p_{ij}K_j+O_*(t).
\]
The second identity uses the transpose signs of \(K_j\).
All good \(D_i\) have bounded inverses.
All good \(T_i\) have subexponentially bounded inverses by stacking the equations for \(K_jT_i\), using \(G^{-1}\) and the positive joint kernel margin for the \(K_j\).
That margin and its adjoint version follow by compactness and irreducibility as in [the drift comparison](Yin_C_F0415_v1.md#projection), also giving existence of the indicated basis.
Since \(K_jT_i D_i^{-\mathsf T}=G K_j+O_*(t)\), fixing one good product \(T_*=T_iD_i^{-\mathsf T}\) gives
\[
                     T_i=T_* D_i^{\mathsf T}+O_*(t)
\]
throughout the good set by the same joint margin.

Restrict the rank test to good sites.
Put \(B=G^{-1}S T_*\).
Up to \(O_*(t)\) in operator norm the tested matrix is
\[
    \operatorname{diag}_i(BD_i^{\mathsf T}-D_i S)+\sum_j K_j\otimes Z_j ,
       \qquad (Z_j)_{il}=p_{lj}(W_j)_{il}-\sigma_j p_{ij}(W_j)_{li}.
\]
Indeed each noise error is a product of a uniformly small block diagonal error with a subexponentially bounded input on one side or the other.
Apply the fixed channel congruence in the statement, now also using \(B'=P^{-1}B P^{-\mathsf T}\).
For any \(h,l\) with all \((K_j')_{hl}=0\), restriction to output channel \(h\) and input channel \(l\) therefore gives a diagonal matrix with entries
\[
                          B'_{hl}\lambda_{il}-\lambda_{ih} S'_{hl}      \tag{3}
\]
of rank \(o(n)\) up to \(O_*(t)\) in norm.
Here \(P^{-1}D_iP=\Lambda_i+O_*(t)\) on the good set.
Hence (3) is \(O_*(t)\) outside another \(o(n)\) sites simultaneously for all these pairs.

<a id="connectivity"></a>
## Propagating a phase on the channel indices

Fix a remaining reference site \(r\).
For any remaining site \(i\) put \(u_h=\lambda_{ih}/\lambda_{rh}\).
Join two channel indices \(h,l\) by an undirected edge if one of the two entries between them in \(S'\) or some \(K_j'\) is nonzero.
This graph is connected.
Otherwise all those matrices would be simultaneously block diagonal and so would
\((S')^{-1}K_j'=P^{\mathsf T}B_j P^{-\mathsf T}\), contrary to irreducibility.

On any noise edge, use an orientation with \((K_j')_{hl}\ne0\).
The equations for \(D_i K_j,K_j D_i^{\mathsf T}\) give
\[
              (\lambda_{ih}-p_{ij})(K_j')_{hl}=O_*(t),\qquad
              (\lambda_{il}-p_{ij})(K_j')_{hl}=O_*(t).
\]
Thus \(u_h-u_l=O_*(t)\) by the nonzero entry bound and the same identities at \(r\).
On an edge present only in \(S'\), use an orientation with \(S'_{hl}\ne0\).
Subtract (3) at \(r\) multiplied by \(u_l\) from (3) at \(i\).
This gives \((u_h-u_l)\lambda_{rh}S'_{hl}=O_*(t)\), hence again \(u_h-u_l=O_*(t)\).
There is a nonzero entry of \(K_1'\), possibly diagonal, and at that entry the noise equations force \(u_h=1+O_*(t)\) by \(p_{i1}=p_{r1}=1\).
Connectivity proves this for all \(h\), since \(q\) is fixed.
This argument uses one division by a nonzero coefficient at each comparison and does not take a root of the error.

It follows that \(D_i-D_r=O_*(t)\) and \(T_i-T_r=O_*(t)\) throughout the remaining sites.
Set \(T=T_r,\ G_1=G D_r\).
The first test in (1) gives \(K_j T=G_1 K_j+O_*(t)\).
Replace all site maps in the rank test by these constant site maps \(T_r,D_r\).
The exceptional sites cost rank \(o(n)\) and the other errors have norm \(O_*(t)\).
Multiply on the left by \(D_r^{-1}\) to get \(G_1^{-1} A T-U\) and use the coefficient estimate on each \(W_j\).
This proves (2).
The vector conclusion follows from the uniform bound outside the union of exceptional sets.

## Current assessment

[Selected decision](#decision-relative-reviewed)

## Assessment history

### Decision relative-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:54 |
| status | open |
| reason | A nonzero noise entry compares two phases directly. A drift entry outside all noise supports compares their ratios at two sites. Connectivity gives the relative estimate. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Channel map](#statement) | Relative error at all scales with lower bounds on nonzero entries. |
| argument | [Absent entries](#coordinates) | Full proof starting with the site transformation. |
| support | [Connectivity](#connectivity) | Propagating ratios, normalization, rank and vector conclusions. |
| dependency | [Channel problem](Yin_C_F0415_v1.md#statement) | Hypotheses on tuples, norms and phases. |
| dependency | [Drift](Yin_C_F0415_v1.md#projection) | Joint kernel margins and basis choice. |

### Decision relative-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:58 |
| status | proved |
| reason | The congruence records which entries are absent from the noise. Independent inspection verifies the phase comparison on both types of edges, normalization at the first active color and the relative rank and vector estimates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Channel map](#statement) | Relative error at all scales with lower bounds on nonzero entries. |
| argument | [Absent entries](#coordinates) | Full proof starting with the site transformation. |
| support | [Connectivity](#connectivity) | Propagating ratios, normalization, rank and vector conclusions. |
| dependency | [Channel problem](Yin_C_F0415_v1.md#statement) | Hypotheses on tuples, norms and phases. |
| dependency | [Drift](Yin_C_F0415_v1.md#projection) | Joint kernel margins and basis choice. |
| review | [Independent review](../audits/reviews/Yin_R_F0419_v2.md#finding) | Complete deterministic implication with nonzero entry margins, including zero tolerance. |
