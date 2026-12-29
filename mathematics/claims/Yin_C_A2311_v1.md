---
author: Yin
---

# Divergence on the full intersection along a one-sided chain

I obtained this result on 29 December 2026 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The transfer of small vectors in [C2113](Yin_C_A2113_v1.md#lifting-small-vectors) uses exact Gram identities and descending subgroups.
Here one-sided estimates on spectral intervals suffice and the groups need not be nested.
At each step I retain the coordinate equal to the identity, even after restricting to the next subgroup.
The final matrix is a finite compression of the **last** positive operator.
Its width can grow with the number of steps.

## Statement

Let \(G\) be a discrete group, \(m\ge1\) and \(U_0,\ldots,U_m\in M_k(\mathbb C G)\) selfadjoint contractions in left regular convolution.
Use the regular trace \(\mathrm t\) summed over matrix coordinates and \(\tau=\mathrm t/k\) on \(k\)-square matrices.
Write
\[
  p_i(t)=\mathbf1_{[1-e^{-t},1]}(U_i),\quad
  q_i(t)=\mathbf1_{[1-e^{-t},1]}(|U_i|),\quad A_i=1-U_i^2 .
\]
Assume \(A_m\) injective and for all large \(t\), with \(c,C>0\), \(d\ge0\),
\[
          F(t)=\tau p_0(t)\ge c/t,\qquad
          \tau(A_{i+1}p_i(t))\le C(1+t)^d e^{-2t}
                    \quad(0\le i<m).                                 \tag{1}
\]
This covers any finite chain of [the one-sided tests of C2173](Yin_C_A2173_v1.md#two-tests-at-the-upper-endpoint) with \(U_i\) the upper endpoint argument and \(U_{i+1}\) the other operator, by [C2215 (1)](Yin_C_A2215_v1.md#two-signs-and-coset-restrictions).
The proof below needs no equality of laws.

Take \(K_m\) containing \(\operatorname{supp}U_m^2\).
At each intermediate level \(1\le i<m\) take a subgroup \(K_i\) with
\[
                 \operatorname{supp} U_i^2\subseteq K_i,\qquad
                                 E_{K_i} U_i=0,                        \tag{2}
\]
where \(E\) deletes coefficients outside the indicated subgroup.
A sign character negative on all labels of \(U_i\) allows \(K_i=\langle\operatorname{supp} U_i^2\rangle\), or the kernel of that character.
Take \(H_0\) containing \(\operatorname{supp}U_0\).
Let \(s_i\) count distinct group labels of \(U_i\) across all entries.
There are two choices of conclusion.

* Set \(J=H_0\cap K_1\cap\cdots\cap K_m\), \(b=1\), \(P(t)=p_0(t)\).
* If (2) also holds at \(i=0\), one may instead take \(J=K_0\cap K_1\cap\cdots\cap K_m\), \(b=0\), \(P(t)=q_0(t)\).

There are distinct left \(J\)-cosets \(fJ\) represented by a finite list \(\mathcal F\subset K_m\) containing the identity, with
\[
    |\mathcal F|\le \prod_{i=b}^{m-1}(1+s_i),\qquad
    B=\big(E_J(f^{-1} A_m f')\big)_{f,f'\in\mathcal F}.              \tag{3}
\]
This positive injective matrix over \(J\) satisfies, for every fixed \(0<\lambda<1\) and large \(t\),
\[
    \mathrm t\,\mathbf1_{[0,e^{-\lambda t}]}(B)
       \ \ge\ \mathrm t P(t)-O\big((1+t)^d e^{-(1-\lambda)t}\big).
                                                                         \tag{4}
\]
In particular its logarithm has integral \(-\infty\).
For \(a\in\mathbb N\) positive with \(a A_m\) integral, \(a B\) is a counterexample to both bounds on the class containing \(J\), with
\[
         \operatorname{size}(a B)=k|\mathcal F|,\qquad
         \|a B\|_{\ell^1}\le|\mathcal F|\,\|a A_m\|_{\ell^1}.          \tag{5}
\]
Only the last matrix \(A_m\) needs rational coefficients for this conclusion.
Even with arbitrary complex coefficients a finite \(J\) is impossible.

For example, let \(\phi\) be a group automorphism and take a single pair \(U,\phi(U)\) satisfying either test of C2173, with \(U\) signed as above and rational.
All intersections
\[
                  K\cap\phi(K)\cap\cdots\cap\phi^m(K),\qquad
                           K=\langle\operatorname{supp} U^2\rangle     \tag{6}
\]
carry such integral examples.
This includes conjugation, and no condition on the coset graphs or pairwise stabilizers is needed.
The assertion concerns every finite length separately.

## Argument

### Restricting a column with a distinguished block

For \(L\le K_m\), write \(B(\mathcal D,L)\) for the compression in (3) with a list \(\mathcal D\) in \(K_m\) representing distinct left \(L\)-cosets and containing the identity.
It represents the quadratic form of \(A_m\) on \(\ell^2(\mathcal D L)^k\) by using \(u\mapsto f u\) for the coordinates in each \(fL\).
Thus it is a positive injective contraction.
The statement holds as well on the ambient group by the copies on right cosets.
In particular \(B(\{e\},K_m)=A_m\).

Suppose \(B=B(\mathcal D,L)\) and \(V=(V_f)_{f\in\mathcal D}\) is a column of \(k\)-square group-ring blocks, allowed to have labels anywhere in \(G\).
Its length for this argument is the sum of the numbers of labels of the individual blocks.
Fix a subgroup \(M\), let \(L'=L\cap M\), and assume
\[
                                 E_M V_e=1 .                          \tag{7}
\]
We construct a list \(\mathcal D'\) in \(K_m\) and a column \(V'\) over \(M\) of length no greater, with \(V'_e=1\) and all blocks nonzero, such that for every projection \(p\) over \(M\) of size \(k\),
\[
           \| B(\mathcal D',L')^{1/2} V'p\|_2^2
                         \le\| B^{1/2} Vp\|_2^2 .                    \tag{8}
\]
Here \(\|W\|_2^2=\mathrm t(W^*W)\).

In block \(f\) retain only the left cosets \(zM\) meeting the support of \(V_f\) and admitting a representative \(z\in L\).
Use one such representative per retained coset and \(z=e\) for \(M\).
For each retained pair use the new index \(fz\) and block
\[
                           V'_{fz}=E_M(z^{-1}V_f).
\]
Distinct original indices give distinct cosets even modulo \(L\).
For fixed \(f\), coincident new cosets modulo \(L'\) would imply coincident \(zM\).
Condition (7) gives the identity block, and disjoint selection of labels gives the length bound.

To verify (8), view the columns of \(Vp\) at the group identity as vectors in \(\ell^2(G)^{k|\mathcal D|}\), one for each input matrix coordinate.
Their summed quadratic form for \(B\) is the right side of (8).
Restrict each output block to \(LM\).
This can only decrease the sum since the coordinate projection commutes with the entries of \(B\), which are over \(L\).
The restricted vector in block \(f\) is the sum of the vectors \(z V'_{fz}p\) at the identity, since right multiplication by \(p\) preserves the left \(M\)-cosets.
The form in these coordinates has blocks
\[
   E_M(z^{-1} B_{f,f'} z')
   =E_{L'}\big((fz)^{-1} A_m (f'z')\big),
\]
using \(z,z'\in L\) and \(E_M E_L=E_{L'}\).
This gives exactly the left side of (8).
The list and column do not depend on the projection or its scale.

### Passing through both endpoints

We work backwards.
At level \(i\) suppose we have \(L=\bigcap_{j=i+1}^m K_j\), \(B=B(\mathcal D,L)\) and a fixed column \(V\) with \(V_e=1\) and
\[
             \|B^{1/2} V p_i(t)\|_2^2=O((1+t)^d e^{-t}).             \tag{9}
\]
At \(i=m-1\) take \(A_m\) itself and \(V=1\), by (1).

Whenever (2) is in force at this level, use the column \(W=V(1+U_i)\).
Its length is at most \((1+s_i)\) times that of \(V\), and \(E_{K_i} W_e=1\).
We have
\[
              \|B^{1/2} W q_i(t)\|_2^2=O((1+t)^d e^{-t}).
\]
Indeed on \(p_i(t)\) the squared norm is at most four times (9) by commutation of that projection with \(1+U_i\).
On \(q_i(t)-p_i(t)\) the latter operator has norm at most \(e^{-t}\), and \(B,V\) are bounded and fixed.
The two squared norms add by orthogonality of the input projections.
Apply (8) to \(W\) with \(M=K_i\), since \(q_i(t)\) is over \(K_i\) by (2).
For the resulting \(B',V'\), this proves
\[
              \|(B')^{1/2} V' q_i(t)\|_2^2=O((1+t)^d e^{-t}).         \tag{10}
\]
The column again has identity block at \(e\).

For \(i\ge1\) use \(A_i\ge e^{-t}(1-q_i(t))\) and (1) to obtain
\[
       \|(1-q_i(t))p_{i-1}(t)\|_2^2
                      \le e^t\mathrm t(A_i p_{i-1}(t))
                      =O((1+t)^d e^{-t}).
\]
Splitting the input \(p_{i-1}(t)\) on the left by \(q_i(t)\) and its complement, use (10) on the first piece and boundedness of \((B')^{1/2}V'\) on the second.
This gives (9) at level \(i-1\).

At level zero for the first choice apply (8) directly to \(V\) in (9) with \(M=H_0\) and \(p=p_0(t)\).
For the second choice take (10) at \(i=0\).
In both cases we have reached the claimed \(J\) and a fixed column \(V_*\) with identity block at \(e\) satisfying
\[
               \|B^{1/2} V_* P(t)\|_2^2=O((1+t)^d e^{-t}).
\]
Each restriction kept only nonzero blocks.
The initial length was one, so multiplication of the length bounds gives (3).

### The mass after restriction

Let \(Q\) be the projection onto the closure of the range of \(V_*P(t)\) in the ambient regular representation.
Since \(V_*^*V_*\ge1\), the nonzero singular values on the initial space are bounded below by one.
Thus \(\mathrm t Q=\mathrm t P(t)\) by polar decomposition and \(Q\le V_* P(t)V_*^*\).
It follows that \(\mathrm t(BQ)=O((1+t)^d e^{-t})\).
The trace of \(Q\) against the projection for \(B>e^{-\lambda t}\) is at most \(e^{\lambda t}\mathrm t(BQ)\).
This proves (4), since the trace on \(B\) and its spectral projections is the same over \(J\) as over \(G\).
Integration using \(P(t)\ge p_0(t)\) proves divergence.
A finite \(J\) would give a positive minimum eigenvalue on the finite regular space.

For any input coset \(f'J\), a group label \(g\) of \(A_m\) can contribute only to the unique output coset \(gf'J\), if selected.
This proves (5) and integrality after the indicated scaling.
The logarithmic integral changes by a finite constant.
For (6) take \(U_i=\phi^i(U)\), using trace preservation of the induced regular automorphism, and use the second choice with \(K_i=\phi^i(K)\).
This proves the assertion.

## Current assessment

[Selected decision](#decision-reviewed-one-sided-chain)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:03 |
| status | open |
| reason | Independent verification is pending for the full iteration, compression and integral conclusion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both choices of intersection, quantitative spectral transfer, width and coefficient bounds, and the automorphism case. |
| argument | [Argument](#argument) | Restricting an identity block on a double coset, passing from one endpoint to both, induction and the final dimension. |
| dependency | [C2215](Yin_C_A2215_v1.md#decision-reviewed-signed-cycles) | Estimates (1) for consecutive pairs satisfying either one-sided test of C2173. |

### Decision reviewed-one-sided-chain

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:06 |
| status | proved |
| reason | The identity coordinate survives every restriction, giving both intersections and the quantitative bound with the stated width. Independent review confirms the finite-length scope. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both choices of intersection, quantitative spectral transfer, width and coefficient bounds, and the automorphism case. |
| argument | [Argument](#argument) | Restricting an identity block on a double coset, passing from one endpoint to both, induction and the final dimension. |
| dependency | [C2215](Yin_C_A2215_v1.md#decision-reviewed-signed-cycles) | Estimates (1) for consecutive pairs satisfying either one-sided test of C2173. |
| review | [R2279](../audits/reviews/Yin_R_A2279_v1.md#finding) | Independent whole review of the simultaneous coset choices, endpoint induction, both dimension estimates and their consequences. |
