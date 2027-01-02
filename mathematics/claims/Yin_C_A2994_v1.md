---
author: Yin
---

# Comparing restrictions before counting translates of a Gram matrix

On 2 January 2027 UTC for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#next-discriminating-step-and-decision-conditions), I separated two roles of a stabilizer in [C2980 v2](Yin_C_A2980_v2.md#covering-the-representatives).
For counting images one still fixes the actual ratios.
For estimating the forms one can instead use a larger subgroup when one knows how to pass between the two restrictions.
This allows even strict containments between conjugates of the actual stabilizers.

## Statement

### A finite family of subgroups

Use the [action and Gram presentation of C2980 v2](Yin_C_A2980_v2.md#two-tests-on-the-ratios), with
\[
  \Gamma=\langle a,b\rangle,\qquad K_H=\{y\in G:|H y|<\infty\},
       \quad K=K_\Gamma,\qquad
  P=BB^*,\qquad B=\sum_{i=1}^m B_i g_i .
\]
Here \(H\le\Gamma\), the action on the discrete group \(G\) is by automorphisms, the \(K g_i\) are distinct right cosets, and the tuple of \(B_i\in M_{k,w}(\mathcal N(K))\) is fixed as operators by a finite-index normal subgroup \(\Gamma_0\) of \(\Gamma\).
Write \(\tau=\mathrm t/k\) for the regular trace with the same divisor in every matrix size.
Require [C2980 v2 (2)–(4)](Yin_C_A2980_v2.md#the-spectral-estimate), including the positive contraction hypothesis on \(P\).
These are the stretched exponential estimate for averages of distinct translates of one ratio with arbitrary phases at \(\delta=1/(4m^2)\), the quadratic inequality with \(d\ge0\), and the lower bound \(\beta>0\) for the specified inverse word average of \(E_K P\).
We replace the relative index condition (1) there as follows.

Set
\[
  S=\{g_i g_j^{-1}:i\ne j\},\qquad
  J_T=\Gamma_0\cap\operatorname{Stab}_{\rm pt}(T)
                                           \quad(T\subseteq S).
\]
Write \(H\preceq W\) if \([H:H\cap W]<\infty\), and \(H\prec W\) if in addition \(W\not\preceq H\).
Let \(\mathcal L\) be a finite family of subgroups of \(\Gamma_0\), containing \(\Gamma_0\) and closed under conjugation by \(\Gamma\).
For each \(T\) choose \(L_T\in\mathcal L\) with \(J_T\preceq L_T\).
For a positive contraction \(Y\) use the estimate
\[
              \tau\mathbf1_{[0,e^{-t}]}(Y)\le C e^{-c t^\epsilon}
                  \quad(t\ge1),\qquad C,c,\epsilon>0.                \tag{1}
\]
Suppose for each \(T\) we have the following implication for the two restrictions of the original \(P\),
\[
  \text{(1) for }E_{K_{L_T}}P
               \quad\Longrightarrow\quad
  \text{(1) for }E_{K_{J_T}}P ,                                      \tag{2}
\]
allowing changes in the three constants.
In particular no comparison is needed when \(L_T\preceq J_T\), since the restrictions then coincide.

Then (1) holds for \(P\) and for every \(E_{K_H}P\) with \(H\in\mathcal L\).
In particular \(P\) is injective and every positive moment of \(-\log P\) is finite.

Uniform conclusions hold under the following controls, provided (2) transfers uniform estimates to uniform estimates on any subfamily of the inputs and choices of \(T\).

* Fix \(m,k,w,d,\beta\), the constants in the orbit estimate and an upper bound on the lengths of the inverse words in the average.
* Bound \([\Gamma:\Gamma_0]\), \(|\mathcal L|\) and \([J_T:J_T\cap L_T]\).
* Bound the finite values of \([L:L\cap H]\), \(|H x|\) and \(|J_T x|\) for \(L,H\in\mathcal L,\ x\in S,\ T\subseteq S\).

## Argument

### Passing from a cut to a single representative

The relation \(\preceq\) is transitive and gives reverse inclusion for the subgroups \(K_H\), as in [C2980 v2](Yin_C_A2980_v2.md#subgroups-and-the-order-for-the-induction).
In detail, if \(H\preceq W\), the finite \(W\)-orbit of an element contains its orbit under \(H\cap W\), and finitely many translates cover its \(H\)-orbit.
Passing to equivalence under mutual \(\preceq\) gives a finite partially ordered set on the family.
We proceed from larger groups to smaller ones for this order.

For \(Y\) as in (1), the estimate is equivalent to the existence of a polynomial \(A\) with nonnegative coefficients such that for every nonzero projection \(Q\) of trace \(p=\tau Q\),
\[
     -\log \omega(Y)\le A(u),\qquad
     \omega(Z)=\tau(QZ)/p,\qquad u=1+\log(1/p).                        \tag{3}
\]
Indeed choose a threshold \(t\ge1\) polynomially bounded in \(u\) giving mass at most \(p/2\) in (1).
The complement contributes at least \(e^{-t}/2\) to \(\omega(Y)\), by traciality and positivity.
Conversely take as \(Q\) the cut in (1) whenever it is nonzero and solve \(t\le A(u)\), increasing the degree to at least one if necessary.
Both conversions preserve uniformity.
The estimate is invariant under translation by any \(g\in\Gamma\).

For a fixed \(H\in\mathcal L\), we bound (3) for the forms \(E_{K_H}(gP)\), uniformly in \(g\).
For finite-index \(H\) we have \(K_H=K\).
The [initial inverse word bound in C2980 v2](Yin_C_A2980_v2.md#the-induction-and-its-first-step) gives (3) with \(A=2^l(\log(1/\beta)+2d)\), where \(l\) bounds the lengths.
Here the restriction is exactly \(g(E_K P)\).
No other subgroup condition enters that bound.

Let \(H\) have infinite index and assume the result for all \(L\in\mathcal L\) with \(H\prec L\).
For any subgroup \(H'\) of finite index in \(H\) put
\[
  f(g)=-\log\omega(E_{K_H}(gP)),\qquad
  F(H'g)=\inf_{h\in H'}f(hg) ,
\]
using \(+\infty\) at zero.
By applying the same compression to \(gP,gaP,gbP\), then the state \(\omega\), we get
\[
     f(g)\ge (f(ga)+f(gb))/2-d,\qquad
     F(v)\ge (F(va)+F(vb))/2-d.                                     \tag{4}
\]
For the first inequality use Cauchy–Schwarz on the right coset blocks and on the identity columns of \(Q\), as in [C2984 (4)](Yin_C_A2984_v1.md#fixed-labels-and-strict-inclusions).
For the second, each of the two successor values for any lift is at least the infimum on the respective coset.

It suffices to bound \(F\) uniformly for \(H'\) of bounded index in \(H\), with a bound on the index specified next.
For any chosen \(g\), the restriction selects a pair of positions exactly when the translated ratio belongs to \(K_H\), since both coefficients lie over \(K\).
Choose \(H'\) fixing all these retained ratios.
Their orbit sizes are finite values of \(|(g^{-1}H g)x|\) with \(x\in S\) or are one.
The product of these sizes bounds the index of the joint stabilizer.
The translated coefficients are already fixed by \(\Gamma_0\) by normality.
Thus \(F(H'g)=f(g)\) for this choice, even though the same \(H'\) need not work at other representatives.

### Counting the cosets with large values

For \(T\subseteq S\) and \(g\in\Gamma\) put \(W=gJ_Tg^{-1}\), \(L=gL_Tg^{-1}\).
We have
\[
        E_{K_W}(gP)=g(E_{K_{J_T}}P),\qquad
        E_{K_L}(gP)=g(E_{K_{L_T}}P).
\]
In all cases with \(H\prec L\) the induction hypothesis gives (1) for the second form, whence (2) gives (1) for the first.
Indeed one can first translate back, apply (2) and then translate forward.
There are only finitely many choices of \(T\) and of \(L\) in the family.
Thus a common polynomial \(A(u)\ge1\) works in (3) for the first form whenever \(H\prec L\).

Set \(M=A(u)+\log 4\).
We cover the representatives \(g\) with \(f(g)>M\) by adapting [the covering argument of C2980 v2](Yin_C_A2980_v2.md#covering-the-representatives).
Begin with the right cosets of \(\Gamma_0\).
At each stage use a piece
\[
      Wg_0=g_0J_T,\qquad
      W=g_0J_Tg_0^{-1},\qquad H\preceq W .
\]
For \(L=g_0L_Tg_0^{-1}\) we have \(H\preceq W\preceq L\).
If \(L\preceq H\), stop on the whole piece.
The number of right \(H'\)-cosets meeting it is
\[
 [W:W\cap H']\le [J_T:J_T\cap L_T]\,[L:L\cap H]\,[H:H'] .             \tag{5}
\]
Indeed one may first intersect \(W\) with \(L\), then with \(H\) and finally with \(H'\).
All factors are bounded as specified above.

Otherwise \(H\prec L\).
For \(g\in Wg_0\), \(gJ_Tg^{-1}=W\), so we can use
\[
                     \omega(E_{K_W}(gP))\ge e^{-A(u)} .               \tag{6}
\]
Here (6) holds throughout the piece by the translation formula for the first form and the estimate already obtained at \(g_0\).
There is no need to identify the various \(g L_Tg^{-1}\) on this piece.

Let \(T_0\subseteq S\) consist of all ratios with finite \(J_T\)-orbit.
Divide \(g_0J_T\) into left cosets \(g_1J_{T_0}\).
Their number is at most the product of those finite orbit sizes.
On each such coset the \(gB_i\) and \(g x\) for \(x\in T_0\) are constant, and \(W_1=g_1J_{T_0}g_1^{-1}\) has finite index in \(W\).
In particular \(K_{W_1}=K_W\).
Choose one \(i_C\) for each block \(C\) of positions with the same right coset \(K_W g(g_i)\), and put
\[
    D_C=\sum_{i\in C}(g B_i)\,g(g_i g_{i_C}^{-1}),\qquad
                    V_C=D_C^*Q .
\]
The partition is constant because membership of a translated ratio in \(K_W\) is equivalent to membership of its original in \(T_0\) for distinct indices.
The \(D_C\) are constant as well.
By (6),
\[
 \sum_C D_C D_C^*=E_{K_W}(gP)\le I_k,\qquad
        m_0=\sum_C\tau(V_C^*V_C)\ge p e^{-A(u)}.
\]

Since \(K_W\subseteq K_H\), the restriction to \(K_H\) joins whole blocks.
At any representative with \(f(g)>M\), the trace against \(Q\) of this restriction is less than \(m_0/4\).
Exactly the calculation in [C2980 v2 (12)–(13)](Yin_C_A2980_v2.md#covering-the-representatives) gives distinct joined blocks with
\[
  x=g_{i_C}g_{i_{C'}}^{-1}\notin T_0,\qquad y=g x\in K_H,\qquad
           |\tau(V_C^* y V_{C'})|\ge m_0/(2m^2).
\]
For \(n\) distinct such \(y\) at a fixed pair, align the phases of their average \(Z\).
Cauchy–Schwarz gives \(\|ZV_{C'}\|_2\ge\sqrt{m_0}/(2m^2)\).
The low part at \(\delta\) contributes at most \(\delta\sqrt{m_0}\) to this norm and \(\|V_{C'}\|\le1\).
Thus the orbit estimate gives
\[
           k p e^{-A(u)}/(16m^4w)
                \le \tau_G\mathbf1_{(\delta,\infty)}(|Z|)
                \le C_0\exp(-c_0 n^{\epsilon_0}) .
\]
Consequently only polynomially many images in \(u\) are possible.

For each such choice take a representative \(g_2\) giving this image.
All choices with that same pair and image within the coset are covered by
\[
  W_2 g_2,\qquad
  W_2=W_1\cap\operatorname{Stab}(y)
                         =g_2 J_{T_0\cup\{x\}}g_2^{-1}.
\]
We have \(H\preceq W_2\) since \(H\preceq W_1\) and \(y\) has finite \(H\)-orbit.
Each descent strictly enlarges \(T\).
The depth is at most \(|S|\), and a branch without an eligible pair covers no required representative.
Thus (5) bounds the total number of right \(H'\)-cosets meeting the high set by a polynomial in \(u\).

### Finishing the induction

The set on which \(F>M\) is contained in the last set of cosets.
Write \(N\) for its cardinality.
By (4) the [finite support estimate of C2980 v2](Yin_C_A2980_v2.md#counting-cosets-and-estimating-the-maximum) applies on \(H'\backslash\Gamma\).
This space is infinite because \(H\) has infinite index.
The steps and their inverses connect it, and each step is a permutation.
For every attained or exceeded level \(t>2M\), that argument applied to \((\min(F,t)-M)_+\) gives
\[
                           t\le48(d+M)N^2 .
\]
Hence \(F\) has a polynomial bound, including exclusion of infinite values.
Choosing \(H'\) at each representative as above proves (3) for the desired restrictions.
This completes the induction.

Finally take \(T=S\).
Every ratio is fixed by \(J_S\), so \(E_{K_{J_S}}P=P\).
We have (1) for \(E_{K_{L_S}}P\) and use (2) once more.
Since (1) includes zero, it gives injectivity and the moment assertion by integration.
The conversions, finite index bounds, branching, depth and induction length used only the uniform data listed in the statement.

## Current assessment

[Selected decision](#decision-reviewed-comparison-count)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T01:06 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Stretched exponential logarithmic tails via a finite family closed under conjugation and comparison of the indicated restrictions, including the uniform version. |
| argument | [Argument](#argument) | Take the infimum on finite-index subgroups chosen at one representative and stop counting when the larger subgroup is almost contained in the target. Bound all other pieces by the earlier estimates and the orbit test. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Finite-orbit subgroups, initial bound, correlation estimate, covering step and energy bound on the coset space. |
| support | [C2984](Yin_C_A2984_v1.md#decision-reviewed-exact-stabilizers) | Quadratic comparison after one common restriction for the three translated forms. |

### Decision reviewed-comparison-count

| Field | Value |
| --- | --- |
| date | 2027-01-02T01:11 |
| status | proved |
| reason | Choosing the finite-index subgroup at one representative recovers its actual value. The comparison at an earlier rank bounds the entire piece by translation, even when the chosen larger subgroup varies. The finite family and the specified uniform implications suffice. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Stretched exponential logarithmic tails via a finite family closed under conjugation and comparison of the indicated restrictions, including the uniform version. |
| argument | [Argument](#argument) | Take the infimum on finite-index subgroups chosen at one representative and stop counting when the larger subgroup is almost contained in the target. Bound all other pieces by the earlier estimates and the orbit test. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Finite-orbit subgroups, initial bound, correlation estimate, covering step and energy bound on the coset space. |
| support | [C2984](Yin_C_A2984_v1.md#decision-reviewed-exact-stabilizers) | Quadratic comparison after one common restriction for the three translated forms. |
| review | [R2987](../audits/reviews/Yin_R_A2987_v1.md#finding) | Independent check of all statements and deductions, including directions of cosets, induction, uniform data and applicability of the upstream comparisons. |
