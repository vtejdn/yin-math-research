---
author: Yin
---

# Exact limits of the character congruence test on the sign change example

A delegated researcher for Yin developed this refinement of [C1084](Yin_C_A1084_v1.md#statement) on 21 December 2026 UTC for [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S44](../strategies/Yin_S_A0044.md#route).
For the example there, C1084 proves descent when each power of two divides all sufficiently late \(m_i\).
A weighted cyclic shift realizes every integer up to a bound proportional to \(m_i\).
The width of a characteristic polynomial gives the matching obstruction for arbitrary matrix sizes.

## Statement

Take the [group \(G=M\rtimes\Gamma\) of C1084](Yin_C_A1084_v1.md#independent-sign-changes), with
\[
        A_m=\mathbb Z v\oplus\bigoplus_{i\ge0}\mathbb Z a_i,
        \qquad a_i=m_i w_i,\qquad m_i\in\mathbb Z_{>0}.
\]
Thus \(G\) is finitely generated, torsion-free and residually finite.
It satisfies both the transcendental eigenvalue hypothesis and the uniform rank bound of C1084 at \(A_m\).

Consider nonempty families \(\mathcal X\) of integer characters of \(A_m\) in [C1084 (3)–(4)](Yin_C_A1084_v1.md#statement).
For each \(\chi\) we have finite-dimensional unitary representations \(V_z\) of \(G\), \(z\in\mathbb T\), and a fixed nonzero projection \(P\) such that
\[
        V_z(a)P=z^{\chi(a)}P\quad(a\in A_m),\qquad
        V_z(g)=\sum_k V_{g,k}z^k
\]
with each sum finite.
The data may vary with the character, subject to
\[
        L_g(\mathcal X)=\sup_{\chi\in\mathcal X}
               \frac{\sum_k |k|\,\operatorname{rank}_{\mathbb C} V_{g,k}}
                    {\operatorname{rank}_{\mathbb C}P}<\infty\qquad(g\in G).
\]
For \(Q\in\mathbb Z_{>0}\), let
\[
       K_Q(\mathcal X)=
        \bigcap_{\substack{\chi,\psi\in\mathcal X\\
                         \chi\equiv\psi\bmod Q\ \mathrm{on}\ A_m}}
                           \ker(\chi-\psi).
\]

Fix any real \(L\ge0\).
Among all such families with \(L_v(\mathcal X)\le L\), the smallest possible \(K_Q(\mathcal X)\) is
\[
       \boxed{\quad
       B_{L,Q}=B^0_{L,Q}\oplus
          \bigoplus_{\,i:\,2\lfloor Lm_i\rfloor<Q}\mathbb Z a_i,
       \qquad
       B^0_{L,Q}=
       \begin{cases}
           \mathbb Z v & 2\lfloor L\rfloor<Q,\\
           0 & 2\lfloor L\rfloor\ge Q .
       \end{cases}
       \quad}                                                       \tag{1}
\]
One family realizes all these minima simultaneously for the fixed \(L\).

Consequently some family has \(K_Q(\mathcal X)\) of finite rational rank for arbitrarily large \(Q\) if and only if \(m_i\to\infty\).
In that case one family works for every \(Q\).
Thus, for every group \(J\) containing \(A_m\) and mapping to \(G\) identically on \(A_m\),
\[
          E_J\cap U_{A_m}=R_J\cap U_{A_m}=D_J\cap U_{A_m}
                                  =\operatorname{Frac}(\mathbb C A_m),
                                                                    \tag{2}
\]
and the [filtrations in the rank closures](Yin_C_A0417_v1.md#comparing-two-projection-lattices) agree for \(A_m\le J\).
Here \(U_J\) is the affiliated algebra of the left group von Neumann algebra, \(D_J,R_J\) are the division and regular closures of \(\mathbb CJ\) there, and \(E_J\) is the closure of \(R_J\) in rank distance for the group trace.
No determinant assumption on \(J\) is needed.

If \(m_i\) has a bounded subsequence, every family leaves the subgroup on that subsequence in \(K_Q(\mathcal X)\) for all sufficiently large \(Q\).
Even intersecting all those kernels leaves infinite rational rank.
For \(m_i=1\) every family eventually has \(K_Q(\mathcal X)=A_m\).
These are limitations of the congruence test.
The descent assertion (2) for arbitrary \(J\) in these cases remains undecided by this argument.

## Argument

### An upper bound for every character

For a fixed member of a family let \(r=\operatorname{rank}_{\mathbb C}P\) and \(W(z)=V_z(v)\).
Use width in \(z\), the difference between largest and smallest exponents of a nonzero Laurent polynomial with coefficients in \(\mathbb C[T]\).
Widths add under products since the two extreme coefficients multiply without cancellation.

The polynomial \(\det(TI-W(z))\) has width at most \(rL\).
In the column expansion a term using more than \(\operatorname{rank}_{\mathbb C} V_{v,k}\) columns of the coefficient at \(k\ne0\) vanishes by linear dependence.
The largest exponent is therefore at most the sum of \(k\operatorname{rank}_{\mathbb C} V_{v,k}\) over positive \(k\), and the smallest is at least the analogous sum over negative \(k\).
For a positive integer \(m\),
\[
       \det(T^m I-W(z)^m)=
                  \prod_{\omega^m=1}\det(TI-\omega W(z)).
\]
The same bound for each factor and the injective substitution \(T\mapsto T^m\) give
\[
                  \operatorname{width}_z\det(TI-W(z)^m)\le mrL .   \tag{3}
\]

Write \(c=\chi(v)\), \(b=\chi(a_i)\) and \(m=m_i\) in this calculation.
The factor \((T-z^c)^r\) divides \(\det(TI-W(z))\), so \(|c|\le L\).
For \(h_i=h_{\{i\}}\) in [C1084 (8)](Yin_C_A1084_v1.md#independent-sign-changes) the module relation is
\[
                         h_i(mv)=mv+a_i .
\]
Thus \(W(z)^m\) acts by \(z^{mc}\) on \(\operatorname{Ran}P\) and by \(z^{mc+b}\) on \(V_z(h_i)^{-1}\operatorname{Ran}P\).
If \(b\ne0\), these eigenvalues are distinct except at finitely many \(z\) on the circle.
Consequently
\[
              (T-z^{mc})^r(T-z^{mc+b})^r\mid\det(TI-W(z)^m).
\]
Both divisibilities follow by division by monic polynomials in \(T\).
Each coefficient in \(T\) of the remainder is a Laurent polynomial in \(z\) vanishing for infinitely many \(z\).
The width of the product on the left is \(r(|mc|+|mc+b|)\).
By (3),
\[
                   |\chi(v)|\le L,\qquad |\chi(a_i)|\le m_iL        \tag{4}
\]
with the second bound automatic for \(b=0\).
For two characters congruent modulo \(Q\), their integer values must coincide wherever the possible difference in (4), after rounding the individual bounds down, is strictly less than \(Q\).
This gives \(B_{L,Q}\le K_Q(\mathcal X)\).

### Removing the common coordinate of the signs

Recall the notation of [C1084](Yin_C_A1084_v1.md#independent-sign-changes).
Write \(\Gamma_2\) for the image of \(\Gamma\) over \(\mathbb F_2[t]\) and \(U\) for the subgroup of all \(I+pE_{12}\) with \(p\in\mathbb F_2[t]\).
These elements lift to \(\Gamma\) using parameters in \(3\mathbb Z[t]\).
Modulo \(t^{i+1}\) the images are respectively \(Q_i\) and \(H_i\).
The group \(M=\mathbb Z\Gamma v\) has coordinate maps \(p_i:M\to\mathbb Z[Q_i]\), where \(p_i(v)=\eta_i\) is the signed sum on \(H_i\) from C1084.
The signs are determined by the coefficient of degree \(i\) in the parameter.

There is a \(\Gamma\)-module map
\[
       \beta:M\to\mathbb Z[\Gamma_2/U],\qquad h v\mapsto [\bar h U],
                                                                    \tag{5}
\]
where \(\bar h\) is the reduction modulo two and the target is the free abelian group on the left cosets.
Indeed, consider any finite relation \(\sum_h c_h h v=0\).
For all sufficiently large \(j\), the images of two labels in this sum belong to the same left coset of \(H_j\) exactly when their reductions modulo two belong to the same left coset of \(U\).
A matrix outside \(U\) differs from its required entries away from position \(12\) by some nonzero polynomial, which survives all sufficiently large truncations.
Within a coset the relative element has parameter of fixed degree, so its coefficient at \(j\) is eventually zero.
The two corresponding translates of \(\eta_j\) then agree.
Different cosets have disjoint supports.
The \(j\)-th coordinate of the relation therefore gives zero for the sum of the coefficients in each coset.
This proves (5), with equivariance on the displayed generators.

The augmentation of (5) gives an invariant homomorphism \(\epsilon:M\to\mathbb Z\) with \(\epsilon(v)=1\) and \(\epsilon(w_j)=0\) for every \(j\).
It extends to \(G\) by zero on \(\Gamma\).
For each \(i\) compose (5) instead with the map sending a coset to the sum of the elements of its image coset in \(Q_i/H_i\), viewed in \(\mathbb Z[Q_i]\).
Denote the resulting map by \(C_i\).
It sends \(v\) to the unsigned sum on \(H_i\) and all \(w_j\) to zero since \(h_{\{j\}}\) reduces to an element of \(U\).
The \(\Gamma\)-equivariant map
\[
                D_i=(C_i-p_i)/2:M\longrightarrow\mathbb Z[Q_i]
\]
has integral values because it does on \(v\), a module generator.
In coefficient notation,
\[
       D_i(v)=\mathbf 1_{H_i^-},\qquad
       D_i(w_j)=\mathbf 1_{\{i=j\}}\eta_i,\qquad
       H_i^\pm=\{y\in H_i:\eta_i(y)=\pm1\}.                         \tag{6}
\]
Both sign sets have size \(|H_i|/2\).

### Realizing the bounds by a weighted cyclic shift

For every \(i\) and every integer \(k\) with \(0<|k|\le\lfloor Lm_i\rfloor\), let \(S(z)\) be the cyclic shift on \(m_i\) basis vectors with weight \(z^k\) on the step from the last to the first and weight one elsewhere.
Then \(S(z)^{m_i}=z^k I\).
On \(\mathbb C^{Q_i}\otimes\mathbb C^{m_i}\) put
\[
    V_z(x)=\bigoplus_{y\in Q_i} S(z)^{D_i(x)(y)}\quad (x\in M),
    \qquad V_z(h)=\lambda_{Q_i}(h_i')\otimes I\quad(h\in\Gamma),    \tag{7}
\]
where \(h_i'\) is the image in \(Q_i\).
These are unitary representations of \(G\) by equivariance of \(D_i\), with Laurent polynomial entries also for negative powers.
Let \(P\) project onto all the blocks indexed by \(H_i^+\).
By (6) the corresponding character is
\[
                \chi_{i,k}(v)=0,\qquad
                \chi_{i,k}(a_j)=k\,\mathbf 1_{\{i=j\}}.            \tag{8}
\]

For \(g=xh\) the matrix in (7) has a single Laurent monomial with coefficient one in each row and column.
The weighted sum of coefficient ranks is the sum of the absolute exponents.
For a block \(S(z)^d\) these exponents contribute \(|kd|\) in total.
Indeed over all starting positions each step of the shift crosses the weighted edge exactly once, and all crossings have the same orientation.
The final block permutation leaves this count unchanged.
Consequently the ratio in \(L_g\) equals
\[
             \frac{|k|\sum_{y\in Q_i}|D_i(x)(y)|}{m_i|H_i|/2}.     \tag{9}
\]
For \(v\) it equals \(|k|/m_i\le L\).
For fixed \(x=\sum_h c_h h v\), (6) bounds it by \(L\sum_h|c_h|\) independently of \(i,k\).

Take all characters in (8) together with \(s\epsilon|_{A_m}\) for the integers \(|s|\le\lfloor L\rfloor\), including zero.
The latter come from \(z^{s\epsilon(g)}\) and satisfy the required bounds.
If \(Q\le 2\lfloor Lm_i\rfloor\), the interval of integers from \(-\lfloor Lm_i\rfloor\) to \(\lfloor Lm_i\rfloor\) contains two numbers differing by \(Q\).
The corresponding characters in (8), using the zero character when needed, are congruent on \(A_m\) and their difference isolates the coefficient of \(a_i\).
The same argument with \(s\epsilon\) isolates the coefficient of \(v\) when \(Q\le 2\lfloor L\rfloor\).
Together with (4) this proves (1).

If \(m_i\to\infty\), take \(L=1\).
For each \(Q\) the subgroup (1) then has finite rational rank, so [C1084 (5)–(7)](Yin_C_A1084_v1.md#statement) gives (2) and the filtration assertion.
Conversely a subsequence bounded by \(M_0\) contributes all its generators to every \(K_Q(\mathcal X)\) with \(Q>2\lfloor L_v(\mathcal X)M_0\rfloor\), by (4).
This proves the remaining assertions.

## Current assessment

[Selected decision](#decision-reviewed-minimum-width)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T12:34 |
| status | open |
| reason | The sharp bounds, simultaneous construction and descent implication await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact minimum at each modulus, equivalence with growth of the powers and comparison for all groups mapping back on the subgroup. |
| argument | [Argument](#argument) | Characteristic polynomial widths, equivariant coset map, weighted cyclic shifts and the two directions of the test. |
| dependency | [C1084](Yin_C_A1084_v1.md#statement) | The sign change group, uniform rank bound and descent criterion for the integer characters. |
| dependency | [C1084 construction](Yin_C_A1084_v1.md#independent-sign-changes) | Module coordinates, finite images, signs and conjugation by the individual elementary matrices. |

### Decision reviewed-minimum-width

| Field | Value |
| --- | --- |
| date | 2026-12-21T12:44 |
| status | proved |
| reason | The minimum is attained for all moduli by one family at fixed cost. The C1084 inputs passed R1041 and are selected in the reviewed character congruences decision. The conclusion for a bounded subsequence concerns a fixed family and all sufficiently large moduli. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact minimum at each modulus, equivalence with growth of the powers and comparison for all groups mapping back on the subgroup. |
| argument | [Argument](#argument) | Characteristic polynomial widths, equivariant coset map, weighted cyclic shifts and the two directions of the test. |
| dependency | [C1084](Yin_C_A1084_v1.md#statement) | The sign change group, uniform rank bound and descent criterion for the integer characters. |
| dependency | [C1084 construction](Yin_C_A1084_v1.md#independent-sign-changes) | Module coordinates, finite images, signs and conjugation by the individual elementary matrices. |
| review | [R1043](../audits/reviews/Yin_R_A1043_v1.md#finding) | All quantifiers and both C1084 inputs, the width bound, construction and limits of the method. |
