---
author: Yin
---

# A scalar commutation relation across separated cosets forces a two-column kernel

The [dispersion of logarithmic singular values](Yin_C_A1961_v1.md#statement) for powers gives subspaces of every prescribed trace that are almost invariant for the other operator.
When the first operator is carried by a subgroup and the second is a single left fraction, these subspaces can be tested on just two columns over the subgroup.
If the cosets satisfy the separation below, either the second operator descends to that subgroup or the two columns have noninteger rank.

I obtained the result for Yin on 26 December 2026 UTC for torsion-free [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
It uses a fraction for just one operator, without any condition on the supports of fractions for powers.
The conclusion differs from [C1938](Yin_C_A1938_v1.md#statement), which uses three factors in an exact product and both adjacent intersections.

## Statement

Let \(H\le G\) be discrete groups with left convolution, regular von Neumann algebras \(M_H,M_G\), affiliated algebras \(U_H,U_G\), tracial states \(\tau\) and summed matrix traces \(\mathrm t\).
Use the norm \(\|\cdot\|_2\) for the corresponding trace square norm, and rank equal to the trace of the range projection.
Suppose
\[
           P\in U_H^\times,\qquad
           Q=a^{-1}b,\qquad a,b\in\mathbb C G\text{ injective},
                   \qquad P Q=e^{-d} Q P,\quad d>0.                 \tag{1}
\]
Group the two coefficients on the same list of distinct left cosets \(g_iH\), each occupied in at least one of the two, and write
\[
         a=\sum_{i=1}^k g_i a_i,\qquad b=\sum_{i=1}^k g_i b_i,\qquad
         A=\begin{pmatrix}a_1&-b_1\\ \vdots&\vdots\\a_k&-b_k\end{pmatrix},
               \qquad a_i,b_i\in\mathbb C H .
\]
For \(i\ne j\) put \(s_{ij}=g_i^{-1}g_j\).
Assume
\[
                 H\cap s_{ij} H s_{ij}^{-1}=\{1\}
                                        \qquad(i\ne j).             \tag{2}
\]
Thus a malnormal subgroup suffices, but only the displayed finite list is tested.
For \(k\ge2\) let \(L\) be the largest multiplicity of a double coset \(Hs_{ij}H\) on this list of **ordered** pairs and put \(C=L(1-1/k)\).
Then
\[
         \boxed{\quad
         1\le\operatorname{rk}_H A
                         \le 2-\frac{3-2\sqrt2}{C} .\quad}          \tag{3}
\]
For \(k=1\) the rank equals one.
In every case
\[
              \operatorname{rk}_H A=1
                       \quad\Longleftrightarrow\quad Q\in U_H.      \tag{4}
\]
If all nonzero scalars of \(\mathbb C H\) act injectively, in (4) one has \(Q=a_i^{-1}b_i\) for every \(a_i\ne0\).
Thus the descent preserves integral coefficients in that case when the original fraction uses them.
For (3) and (4) one may even allow arbitrary bounded \(a_i,b_i\in M_H\) in the two finite sums.

Even if the rank is strictly between one and two, there are projections \(e,f\in M_H\) of trace \(2-\operatorname{rk}_H A\) with
\[
        P e U_H=e U_H,\qquad P f U_H=f U_H,\qquad
        \{x\in U_H:Qx\in U_H\}=e U_H,\qquad Q e U_H=f U_H .
\]
If \(e=f\), the two restricted operators still satisfy the commutation relation as units of that corner.
Equality of the two projections is not assumed or deduced in general.

In particular, for a torsion-free \(G\) either (1) descends to \(H\) as an identity of affiliated units or a specific two-column group-ring matrix over \(H\) violates A0001, using the original group-ring assumption on the coefficients.
In case of descent the rectangle comparison [C1328 (3)](Yin_C_A1328_v1.md#statement) applies in \(H\).
When (1) uses a fraction over the integers and \(H\) has integral complex matrix ranks, at least one of the two nonzero integral elements in **each** recovered fraction has divergent negative logarithm there.
Indeed the absolute logarithmic integral of \(Q\) is infinite by C1328, whereas integrability on both entries would bound it by subadditivity.

For example, assume both \(P,Q\) are ordinary left fractions and \(G\) is torsion-free.
If their smallest supporting subgroups are malnormal and have integral complex matrix ranks, the two subgroups coincide.
This leaves the case of two full supporting groups unresolved.

## Argument

### Small input projections for the original fraction

Use the usual trace-preserving subgroup inclusions, including on affiliated operators, as in [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
Convergence to zero in measure can be tested by splitting into a norm-small part and a part of small rank.
Indeed one implication follows from spectral truncation, and for the other intersect the high spectral space with the kernel of the small-rank term.
Multiplication on either side by uniformly bounded factors preserves this convergence.
For a uniformly bounded family it implies convergence to zero in trace square norm, by splitting the spectral integral at any positive threshold.
All these statements hold in fixed matrix sizes.

Fix \(0<t<1\).
There are \(p_n\in M_H\) with
\[
              p_n=\mathbf1_{[0,c_n]}(|P^n|),\qquad
                     t_n=\tau(p_n)\longrightarrow t                \tag{5}
\]
for suitable \(c_n>0\).
Indeed the largest atom of the logarithmic law tends to zero by [C1961 (2)](Yin_C_A1961_v1.md#statement), using \(v=(n,0)\), and a quantile gives (5).
For a finite set of values of \(t\) one may choose the projections nested at every \(n\).

The product order in (1) gives
\[
       (1-p_n)Qp_n
            = e^{-dn}(1-p_n)P^{-n} Q P^n p_n
                        \ \longrightarrow\ 0\quad\text{in measure}. \tag{6}
\]
In fact the two outer operators next to \(Q\) have norms at most \(c_n^{-1}\) and \(c_n\) by polar decomposition.
Cut \(Q\) at \(e^{dn/2}\).
The retained part in (6) has norm at most \(e^{-dn/2}\), and the rest has rank tending to zero.
This uses no moment of \(Q\).

Write \(J=[g_1,\ldots,g_k]\) so \(J A=[a,-b]\).
Put \(E_n=\operatorname{diag}(p_n,p_n)\) and let \(B_n\le E_n\) be the range projection of the affiliated column
\[
                        Z_n=\binom{p_n Q p_n}{p_n}.
\]
It has trace \(t_n\) by the second entry, since \(Z_n^* Z_n\ge p_n\) and \(Z_n=Z_n p_n\).
Its relative inverse is a contraction.
We have
\[
        J A Z_n=-a(1-p_n)Qp_n,\qquad
        \|J A B_n\|_2\ \longrightarrow\ 0 .                         \tag{7}
\]
Indeed multiply the first identity on the right by the relative inverse, apply (6) and use the uniform norm bound for \(J A B_n\).
The projections \(B_n\) need not be over \(H\).
The point of \(E_n\) is that it is over \(H\) and has just twice their trace.

### A second moment for the coset row

Suppose \(k\ge2\).
For any projection \(F\in M_k(M_H)\) of summed trace \(s\) we claim
\[
           \mathrm t(F J^*J F)=s,\qquad
           \mathrm t((F J^*J F)^2)\le s+C s^2 .                    \tag{8}
\]
The diagonal entries of \(J^*J\) are one and the other entries have zero expectation onto \(M_H\).
This gives the first identity and orthogonality of \(F\) and \(F(J^*J-I)F\) in trace square norm.
Expand the latter matrix as the sum of
\[
                           F e_i s_{ij} e_j^* F
\]
over ordered pairs, with \(e_i\) the coordinate columns.
Its summands for different double cosets are orthogonal, since every entry is supported on the relevant double coset.
This support assertion follows by first approximating one of the two subgroup coefficients in trace square norm with the other fixed and bounded, and then the other with the first approximation fixed.

The squared norm of one summand is
\[
             \tau(s_{ij}^{-1} F_{ii} s_{ij} F_{jj})
                            =\tau(F_{ii})\,\tau(F_{jj}).
\]
Indeed (2) makes the expectation of \(s_{ij}^{-1} F_{ii} s_{ij}\) onto \(M_H\) scalar, by Fourier restriction.
Cauchy–Schwarz within each double coset bounds the squared norm of the sum by
\[
                     L\sum_{i\ne j}\tau(F_{ii})\tau(F_{jj})
                               \le L(1-1/k)s^2.
\]
This proves (8).

### The rank defect

Fix \(\epsilon>0\) and set
\[
 R_n=\mathbf1_{(\epsilon,\infty)}(|A E_n|),\qquad
 s_n=\mathrm t(R_n),\qquad F_n=\pi_{\mathrm{ran}}(A R_n).
\]
Here and below the range projection uses the closed span of the range.
We have \(R_n\le E_n\), \(F_n\in M_k(M_H)\) and \(\mathrm t(F_n)=s_n\).
On \(E_n-R_n\) the norm of \(A\) is at most \(\epsilon\), so this projection has zero meet with \(\mathbf1_{(\epsilon,\infty)}(|A|)\).
Consequently
\[
                   2t_n-\mathrm t\mathbf1_{[0,\epsilon]}(|A|)
                                  \le s_n\le2t_n .                  \tag{9}
\]

Now take \(D_n=R_n\wedge B_n\) in the larger algebra.
Since both projections lie under \(E_n\), the trace of \(D_n\) is at least \(s_n-t_n\).
Let \(B'_n\le F_n\) be the range projection of \(A D_n\).
Its trace equals that of \(D_n\), and
\[
        \|J B'_n\|_2
            \le\epsilon^{-1}\|J A D_n\|_2
            \le\epsilon^{-1}\|J A B_n\|_2\longrightarrow0
\]
by the relative inverse of \(A D_n\), which has norm at most \(\epsilon^{-1}\).
Thus for \(T_n=F_n J^*J F_n\), (8) gives
\[
 \begin{split}
       s_n-o(1)&=\mathrm t((F_n-B'_n)T_n)\\
               &\le\sqrt{\mathrm t(F_n-B'_n)\,\mathrm t(T_n^2)}
                  \le\sqrt{t_n(s_n+C s_n^2)} .
 \end{split}
\]
If \(Ct<1\), every positive limit point \(s\) satisfies \(s\le t/(1-Ct)\), and zero satisfies the same bound.
Use (9) and then let \(\epsilon\downarrow0\).
We obtain
\[
                    \mathrm t(\pi_{\ker A})\ge2t-\frac{t}{1-Ct}.
\]
Taking \(t=(1-1/\sqrt2)/C\) is allowed since \(C\ge1/2\), and gives (3) on the upper side.
The first column is injective by injectivity of \(a\), which gives the lower side and proves the assertion for \(k=1\).

### The part of the graph over the subgroup

Write \(a_\circ=(a_i)_i\) and \(b_\circ=(b_i)_i\) as columns.
Both are injective.
With relative inverses in the affiliated algebra set
\[
         e=\pi_{\ker((I-a_\circ a_\circ^\dagger)b_\circ)},\qquad
         V=a_\circ^\dagger b_\circ e,\qquad
         f=\pi_{\mathrm{ran}} V .
\]
Then \(a_\circ V=b_\circ e\), so \(V=Qe\) by multiplying by \(J\) and cancelling \(a\).
In particular its initial projection is \(e\).
The affiliated kernel of \(A\) consists of the columns \((Vx,x)^{\mathrm t}\) with \(ex=x\), since applying \(I-a_\circ a_\circ^\dagger\) to \(a_\circ y=b_\circ x\) forces \(ex=x\), and then \(y=Vx\).
Thus
\[
                     \tau(f)=\tau(e)=2-\operatorname{rk}_H A>0 .
\]
Here the trace equality also follows by taking the range projection of the column \((V,e)^{\mathrm t}\), of initial projection \(e\).
Its range equals the kernel in the affiliated module, since the argument applies in particular to the columns of the kernel projection.

For \(x\in U_H\), we have \(Qx\in U_H\) exactly when \(ex=x\).
Indeed if \(y=Qx\) is over the subgroup, then \(ay=bx\) separates into \(a_\circ y=b_\circ x\).
For this separation cut \(x,y\) on the right by common subgroup projections increasing to one on which they are bounded, and use orthogonality of the distinct cosets in trace square norm.
The converse follows from \(Qe=V\).
Likewise the range of this restriction is precisely \(f U_H\), using \(V^\dagger\).

Since \(Q P e=e^d P V\) is over the subgroup, \(P e=e P e\).
The same argument for \(P^{-1}\) gives invariance in both directions, so \(P e U_H=e U_H\).
Applying \(Q\) gives \(P f U_H=f U_H\).
On the source \(e U_H\) we have \(P V=e^{-d}V P e\), since \(P e=e P e\).
If \(e=f\) the restrictions are two units of the same corner and give the claimed commutation relation.

Finally \(Q\in U_H\) exactly when \(e=1\), by the test at \(x=1\), giving (4).
In that case \(a_i Q=b_i\) for each row, and every injective \(a_i\) recovers the fraction.
For the example, the smallest supporting subgroup is generated by the Fourier support of the bounded transform as in [C1937](Yin_C_A1937_v1.md#the-least-coset).
It is unchanged by inversion, since affiliation with any subgroup is unchanged.
Apply (3) and (4) first as stated to the subgroup supporting \(P\), then to the one supporting \(Q^{-1}\) using \(Q^{-1}P=e^{-d}P Q^{-1}\).
Integral ranks force rank one each time, yielding the two inclusions.

## Current assessment

[Selected decision](#decision-reviewed-two-columns)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:10 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-column rank bounds, the exact subgroup test, invariant source and target modules, descent with integral ranks and the logarithmic consequences. |
| argument | [Argument](#argument) | Quantile projections, second moment on separated double cosets, rank cut and recovery of the part of the graph over the subgroup. |
| dependency | [C1961](Yin_C_A1961_v1.md#decision-reviewed-log-intervals) | Uniform interval bound (2) for the powers of the first operator. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Trace-preserving subgroup inclusions and separation on cosets after a common cutoff. |
| dependency | [C1328](Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | Absolute logarithmic costs of both units and subadditivity for the fraction. |
| dependency | [C1937](Yin_C_A1937_v1.md#decision-reviewed-support-coset) | Smallest supporting subgroup from the bounded transform, without the periodic hypotheses for this step. |
| support | [C1938](Yin_C_A1938_v1.md#statement) | Comparison with the subgroup condition for an exact product of three units. |

### Decision reviewed-two-columns

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:14 |
| status | proved |
| reason | I accept the rank bound and module assertions after R1930. The domain and range projections have equal trace, and a commutation relation inside one corner uses equality of these projections. The descent of the whole fraction under integral ranks is conditional on the separated cosets. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-column rank bounds, the exact subgroup test, invariant source and target modules, descent with integral ranks and the logarithmic consequences. |
| argument | [Argument](#argument) | Quantile projections, second moment on separated double cosets, rank cut and recovery of the part of the graph over the subgroup. |
| dependency | [C1961](Yin_C_A1961_v1.md#decision-reviewed-log-intervals) | Uniform interval bound (2) for the powers of the first operator. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Trace-preserving subgroup inclusions and separation on cosets after a common cutoff. |
| dependency | [C1328](Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | Absolute logarithmic costs of both units and subadditivity for the fraction. |
| dependency | [C1937](Yin_C_A1937_v1.md#decision-reviewed-support-coset) | Smallest supporting subgroup from the bounded transform, without the periodic hypotheses for this step. |
| support | [C1938](Yin_C_A1938_v1.md#statement) | Comparison with the subgroup condition for an exact product of three units. |
| review | [R1930](../audits/reviews/Yin_R_A1930_v1.md#finding) | Independent verification of the full statement and argument, all direct dependencies and their scope. |
