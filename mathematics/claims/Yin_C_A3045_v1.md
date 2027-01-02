---
author: Yin
---

# Rank and logarithms when a smooth coefficient acts on several coordinates

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route), I considered on 2 January 2027 UTC a matrix with a prescribed number of uses of the same smooth coefficient.
The rational part specifies a subspace of the input and output coordinates at these uses.
Keeping this subspace in the simultaneous comparison of C3043 gives a rank lower bound from **any** specialization over the abelian normal subgroup, even one chosen by measurable functions.
For one coordinate this accounts for the whole positive spectrum.

## Statement

### A polynomial matrix at the six lamps

Use the groups \(N\lhd G\), smooth \(D\), lengths, regular left convolution, trace summed on matrix diagonals and cost convention of C3044.
Thus \(N\) is torsion-free abelian and contains the six independent lamps.
The quotient satisfies C3033 (1) at fixed height \(h\) and radius \(R\).
Use the pulled-back length on \(G\).
Write
\[
  \Delta_x(Z)=\mathrm t\mathbf1_{(x,\infty)}(|Z|),\qquad
  r(Z)=\Delta_0(Z),\qquad
  I_j(Z)=\int_0^\infty\big(j-\Delta_{e^{-v}}(Z)\big)_+\,dv .
\]
In particular \(I_{r(Z)}(Z)=L_-(Z)\), omitting zero, and \(L_+(Z)=\mathrm t\log^+|Z|\) with value zero in the integrand at zero.

Take fixed rational expressions \(A,B,C\) as in C3033 in group marks and complex parameters \(z\), with sizes \(m\)-by-\(n\), \(m\)-by-\(s\), \(s\)-by-\(n\), respectively.
Let \(s\ge1\).
Take an \(s\)-square polynomial matrix \(\Phi(t)\) over the fraction field \(F\) of \(\mathbb C N\).
Each coefficient is a fixed rational expression of the same kind using only marks taking values in \(N\).
Require positive degrees \(d_i\) for the rows, with the matrix formed from the coefficients of \(t^{d_i}\) in row \(i\) invertible over \(F\).
This includes \(\Phi(t)=t I_s\).
Use one tuple for all parameters and allow arbitrary specializations satisfying the requirements.

Set
\[
 \begin{split}
       T&=A+B\Phi(D) C,\qquad
       l=r[\,A\ B\,],\qquad f=r\binom{A}{C},\\
       e&=\inf_{\Lambda\in M_s(U_N)}
                              r(A+B\Lambda C),\qquad M=l+f-s ,
 \end{split}
\]
where \(U_N\) is the affiliated algebra of \(N\).
All products are affiliated products.
Put
\[
              j=\max\{0,\ \lceil M/2\rceil,\ M-\lfloor e\rfloor\}.
\]
There are a computable length denominator \(u\ge1\) and a finite computable list of nonzero integral polynomials \(\mathcal B\) such that, for marks of length at most \(R/u\), both \(l,f\) are integers and
\[
 \begin{split}
        j\le r(T)&\le \min(l,f),\\
        L_+(T)+I_j(T)&\le C_0 \mathcal H(a),\qquad a=(z,\bar z),\\
        \mathcal H(a)&=1+\log\max(1,\|a\|_\infty)
                +\sum_{p\in\mathcal B,\ p(a)\ne0}|\log|p(a)|| .        \tag{1}
 \end{split}
\]
The finite constant \(C_0\) and the computable data depend only on the fixed expressions, height and fixed function, with norm zero for an empty tuple.
The infimum uses even unbounded \(\Lambda\) without any rationality, norm or logarithmic condition.
No computation of this infimum is required.
One can replace \(e\) by the rank for any one such \(\Lambda\), with the same bound, in particular by \(r(A)\).

### Exact cases

If \(s=1\), then
\[
             r(T)=\min(l,f),\qquad L_+(T)+L_-(T)\le C_0 \mathcal H(a).         \tag{2}
\]
This covers one occurrence of any nonconstant scalar polynomial in \(D\) between one column and one row.
For general \(s\) the same conclusion holds when \(|l-f|\ge s-1\), or when some \(\Lambda\) as above has \(r(A+B\Lambda C)<\max(l,f)-s+1\).
For \(s\ge2\) it cannot be required just from the hypotheses for (1).
The loss in rank can be \(\lfloor s/2\rfloor\) even at \(l=f=s\), and (1) then controls the entire remaining rank.
At a different fixed size the rank attains the upper bound but the full negative log part is infinite.

## Argument

### A rational subspace for the repeated coefficient

Use the following rational matrices \(K,E,H\) and the test row \(J_\Lambda\), with daggers denoting matrix relative inverses.
\[
     K=[\,A\ B\,],\qquad
     E=\begin{pmatrix} C&0\\0&I_s\end{pmatrix},\qquad
     H=E(I-K^\dagger K),\qquad J_\Lambda=[-\Lambda\ \ I_s].
\]
Let \(P\) be the left support of \(H\).
Its trace is
\[
                        b=s+f-l .                                    \tag{3}
\]
Indeed the vertical stack of \(K,E\) has rank \(s+f\) by using the identity to clear \(B\).
Subtract \(E K^\dagger\) times the first rows from the lower rows.
The remaining blocks \(K,H\) have orthogonal input supports so their ranks add, proving (3).
These calculations use only affiliated products and rank preservation by invertible shears.

Take \(u\) large enough for C3033 (2) for the finitely many rational expressions here and for C3043 on \(H\).
This gives integral \(l,f,b\).
Use a matrix isometry onto \(P\) with \(b\) columns, denoted \(U\), available by C3043.
For every \(\Lambda\) as in the statement form
\[
                 M_\Lambda=\binom{K}{J_\Lambda E}
                      =\begin{pmatrix} A&B\\-\Lambda C&I_s\end{pmatrix}.
\]
Eliminating the identity corner gives rank \(s+r(A+B\Lambda C)\).
Alternatively subtract \(J_\Lambda E K^\dagger\) times the first rows from the last.
This gives the stack of \(K,J_\Lambda H\), again with orthogonal input supports.
Since \(H\) and \(U\) have the same left support, \(H=U U^* H\) and \(U=H H^\dagger U\).
Thus
\[
              r(A+B\Lambda C)=l-s+r(J_\Lambda U).                    \tag{4}
\]
Factoring the original sum through the horizontal and vertical matrices defining \(l,f\) gives the upper bound in (1).

### A generic rank and all specializations at once

Use C3043 to let \(P^0\) be the projection onto the specialized range, with \(b\)-column isometry \(U^0\).
The entries of \(P^0\) belong to \(F\) by the full column Gram formula in C3044.
Over \(F(t)\) put
\[
                        a_*=\operatorname{rank}
                                ([-\Phi(t)\ \ I_s]P^0).
\]
After evaluating the entries in \(F\) on the dual of \(N\), this is also the rank over \(\mathbb C(t)\) almost everywhere.
Indeed the denominators are nonzero almost everywhere, and a nonzero coefficient in a minor of maximal order remains nonzero almost everywhere.
The rank of \(P^0\) itself is \(b\) almost everywhere.

Fix any \(\Lambda\in M_s(U_N)\).
On almost every fiber \(\omega\), the determinant of
\(\Phi_\omega(t)-\Lambda(\omega)\) has nonzero coefficient at degree \(\sum_i d_i\) by the row degree assumption.
The graphs of these two maps are therefore disjoint except for zero over \(\mathbb C(t)\).
Inside the \(b\)-dimensional range of \(P^0(\omega)\) the kernels of the two corresponding rows intersect trivially, so their ranks sum to at least \(b\).
For the constant row the rank here is the ordinary complex rank.
Integrating gives
\[
                    a_*+r(J_\Lambda U^0)\ge b .
\]
This holds for each \(\Lambda\) separately, with the same \(a_*\) and \(U^0\).
C3043 (1) gives \(r(J_\Lambda U)\ge r(J_\Lambda U^0)\).
Using (4) and taking an infimum therefore shows
\[
                        l-s+a_*\ \ge\ M-e .                           \tag{5}
\]
Indeed \(2l-2s+b=M\) by (3).

Also \(2a_*\ge b\).
To see this on a fiber of generic rank, use two independent indeterminates \(t,t'\) over \(\mathbb C\).
The same determinant argument with \(\Phi_\omega(t')\) in place of \(\Lambda(\omega)\) works over \(\mathbb C(t')\).
Both rows have rank \(a_*\) on the given range after scalar extension, proving the assertion.
Consequently \(l-s+a_*\ge\lceil M/2\rceil\).
All three of \(l,s,a_*\) are integers, so (5) gives \(l-s+a_*\ge M-\lfloor e\rfloor\).

### The logarithmic estimate on the rational subspace

In the rest of the proof the phrase bounded cost means at most a fixed multiple of \(\mathcal H(a)\), allowing finite unions of polynomial lists and increasing \(u\) by computable amounts depending on the fixed data.
By C3033 the two logarithmic parts of each fixed rational expression used below have bounded cost.
The estimates in C1311 (4) control \(L_+\) through any fixed number of additions, products and adjoints, and bounded operators of fixed norm have bounded cost for \(L_+\).
Thus for
\[
         J=[-\Phi(D)\ \ I_s],\qquad W=JU,\qquad W_0=JU^0 ,
\]
the positive log parts of \(J,W,W_0,T\) have bounded cost.
Here \(D\) is bounded and \(\Phi\) has bounded degree.

We claim
\[
                  r(W)\ge a_*,\qquad I_{a_*}(W)
                             \text{ has bounded cost}.               \tag{6}
\]
As in C3044, clear a common denominator of \([-\Phi(t)\ \ I_s]P^0\).
The finite calculation there applies also to the coefficients of \(\Phi\).
Indeed they too are rational expressions on marks in \(N\), so elimination in \(F\) gives finitely many possible fraction formulas using only parameters and words in \(N\).
All possible collected coefficients in the cleared minors are therefore covered by a computable finite list of integral polynomials in \(a\).
Using C2709 (1) on an order \(a_*\) minor which is nonzero before evaluating \(D\) gives rank \(a_*\) almost everywhere and bounded cost for the negative log part of its absolute value after restoring the denominator.
Explicitly, the cost below the largest coefficient scale is uniformly bounded by integrating the power estimate.
The negative log of the scale is controlled by one nonvanishing coefficient polynomial, and the log of the maximum of one and the denominator norm is bounded by the fixed polynomial and term bounds.
When \(a_*=0\), the rank conclusion is immediate and no minor is needed.

For \(a_*>0\) the product of the positive singular values in each such fiber of \(J P^0\) dominates the magnitude of the chosen minor.
The total negative log part of these values is bounded by the negative log part of that magnitude plus the total positive log part.
Integrating and using equality of the output Grams of \(J P^0\) and \(W_0\) gives bounded cost for \(L_-(W_0)\), without a uniform operator norm requirement on \(\Phi(D)\).
In particular \(r(W_0)=a_*\).

Use C3043 on \(J\), then on the test formed by appending \(e^{-v}I_{2s}\) to \(J\).
These entries are in \(\mathscr L_N\).
We obtain the rank comparison in (6) and
\[
              \tfrac12\mathrm t\log(W^*W+e^{-2v}I_b)
                       \ge -(b-a_*)v-C_1 \mathcal H(a)\qquad(v>0).
\]
Here the kernel contribution on the specialized side is exactly \(-(b-a_*)v\), and the rest is bounded below by \(-L_-(W_0)\).
The truncation calculation of C3044 uses only \(L_+(W)\) for its upper bound, since the pointwise error between the regularized and truncated logarithms is at most \((\log 2)/2\).
Consequently the integral of \(a_*-\Delta_{e^{-x}}(W)\) on \([0,v]\) is bounded above independently of \(v\) by a fixed multiple of \(\mathcal H(a)\).
The supremum of these integrals is \(I_{a_*}(W)\) by monotonicity of the integrand, proving (6).

### Passing back to the original matrix

We record the cost of the transfers.
Whenever \(F_1=L F_2 R_1\) and the two outside matrices have bounded cost for \(L_+\),
\[
                I_d(F_2)\le
                  3\big(I_d(F_1)+L_+(L)+L_+(R_1)\big)               \tag{7}
\]
for each \(d\ge0\).
In fact the product tail inequality in C1311, at thresholds \(e^{v/3},e^{-v},e^{v/3}\), gives
\[
            \Delta_{e^{-v/3}}(F_1)\le
            \Delta_{e^{v/3}}(L)+\Delta_{e^{-v}}(F_2)
                                     +\Delta_{e^{v/3}}(R_1).
\]
Rearrange, take the positive part of the deficit for \(F_2\), and integrate.
This also covers a missing factor by using an identity.

Use \(W=J H H^\dagger U\).
By (7), \(I_{a_*}(JH)\) has bounded cost, since \(H^\dagger\) is a fixed rational expression.
In the vertical stack of \(K,JH\) the two rows of blocks have orthogonal input supports, so the output Gram is block diagonal.
Positive singular counts add, and the integral \(I_{l+a_*}\) of the stack is at most \(L_-(K)+I_{a_*}(JH)\).
This has bounded cost.

Take \(\Lambda=\Phi(D)\) in the two eliminations for (4).
The stack just estimated is obtained from \(M_\Lambda\) by a shear with off-diagonal entry \(-J E K^\dagger\).
In turn \(M_\Lambda\) is
\[
        \begin{pmatrix}I_m&B\\0&I_s\end{pmatrix}
        \begin{pmatrix}T&0\\0&I_s\end{pmatrix}
        \begin{pmatrix}I_n&0\\-\Lambda C&I_s\end{pmatrix}.
\]
All outside factors have bounded cost for \(L_+\) as above.
Apply (7) to conclude that \(I_{l+a_*}\) of this central diagonal matrix has bounded cost.
Its identity block contributes exactly \(s\) to each count at \(e^{-v}\) for \(v>0\).
Therefore \(I_{\max(0,l-s+a_*)}(T)\) has bounded cost.
This proves (1) by (4)–(6).

### Equality and limits of the estimate

Both \(l\) and \(f\) are between \(r(A)\) and \(r(A)+s\).
If \(|l-f|\ge s-1\), then \(\lceil M/2\rceil=\min(l,f)\).
This includes all cases with \(s=1\).
If instead \(\lfloor e\rfloor\le\max(l,f)-s\), use \(M-\lfloor e\rfloor\ge\min(l,f)\).
Either way the upper and lower bounds coincide and the integral in (1) is the entire negative logarithmic part.

For sharpness take \(m=n=s\), \(B=-I_s\), \(C=I_s\), \(\Phi(t)=t I_s\).
Use the examples \(A\) in C3042 consisting of the two-coordinate exchanges and a last scalar zero in odd size.
Then \(l=f=s\) and \(r(T)=\lceil s/2\rceil\).
All hypotheses hold in C3035 with the original or quotient action, and every mark in these examples has length zero.
For an example with the entire rank and divergent integral take instead the fixed size of the smooth system \(Y=A+D I_s\) there, now with \(B=C=I_s\).
Its bounded-length labels are admissible for all sufficiently large initial indices.
This proves the two different limitations in the statement.

For comparison, C1376 obtains an exact rank formula with independent variation of lamps in a regular orbit, and C1627 also controls logarithms when an action of the circle exposes a unique border of full required rank.
The formula here for one occurrence has the same row and column minimum, using polynomial dependence on \(D\) and the finite specialization over the normal subgroup.
The other coefficients may themselves involve the lamp group.
The argument uses only the prior local estimates for the specialization, the polynomial minors and products of affiliated matrices.

## Current assessment

[Selected decision](#decision-reviewed-polynomial-action)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T07:20 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank bounds for a polynomial matrix in the six-lamp coefficient acting between two rational matrices. Arbitrary affiliated substitutions over the lamp subgroup, logarithmic costs up to the guaranteed rank, exact one-coordinate and other full cases. |
| argument | [Argument](#argument) | The rational subspace of the input and output coordinates, simultaneous specialization, disjoint polynomial graphs, estimate by a cleared minor, passage through shear operations and sharpness examples. |
| dependency | [C3043](Yin_C_A3043_v1.md#decision-reviewed-finite-specialization) | The common specialization for all ranks and logarithmic tests over the normal subgroup. |
| dependency | [C3044](Yin_C_A3044_v1.md#decision-reviewed-uniform-integrals) | The six-lamp setting, finite denominator clearing and the integrated logarithmic estimate for restrictions to a rational range. |
| dependency | [C2709](Yin_C_A2709_v1.md#decision-reviewed-minor-scales) | Uniform small-value bound for a cleared polynomial minor. |
| dependency | [C3033](Yin_C_A3033_v1.md#decision-reviewed-total-length) | Integral ranks and both logarithmic bounds for rational expressions at short markings. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Upper singular counts under products and positive logarithmic parts through fixed arithmetic operations. |
| dependency | [C3042](Yin_C_A3042_v1.md#decision-reviewed-sharp-separation) | The example with the rank loss on each pair of coordinates. |
| dependency | [C3035](Yin_C_A3035_v1.md#decision-reviewed-all-scales) | The fixed divergent smooth system with injective evaluation. |
| support | [C1376](Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Related row and column formula for lamps on a regular orbit. |
| support | [C1627](Yin_C_A1627_v1.md#decision-reviewed-exposed-border) | Related logarithmic comparison under the exposed border hypothesis. |

### Decision reviewed-polynomial-action

| Field | Value |
| --- | --- |
| date | 2027-01-02T07:25 |
| status | proved |
| reason | The comparison for the same rational subspace applies to every measurable substitution over the abelian normal subgroup. The leading rows of the polynomial ensure the required rank comparison in the fibers. The logarithmic estimate reaches the full rank for one coordinate, and the two examples show distinct limitations at larger sizes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank bounds for a polynomial matrix in the six-lamp coefficient acting between two rational matrices. Arbitrary affiliated substitutions over the lamp subgroup, logarithmic costs up to the guaranteed rank, exact one-coordinate and other full cases. |
| argument | [Argument](#argument) | The rational subspace of the input and output coordinates, simultaneous specialization, disjoint polynomial graphs, estimate by a cleared minor, passage through shear operations and sharpness examples. |
| dependency | [C3043](Yin_C_A3043_v1.md#decision-reviewed-finite-specialization) | The common specialization for all ranks and logarithmic tests over the normal subgroup. |
| dependency | [C3044](Yin_C_A3044_v1.md#decision-reviewed-uniform-integrals) | The six-lamp setting, finite denominator clearing and the integrated logarithmic estimate for restrictions to a rational range. |
| dependency | [C2709](Yin_C_A2709_v1.md#decision-reviewed-minor-scales) | Uniform small-value bound for a cleared polynomial minor. |
| dependency | [C3033](Yin_C_A3033_v1.md#decision-reviewed-total-length) | Integral ranks and both logarithmic bounds for rational expressions at short markings. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Upper singular counts under products and positive logarithmic parts through fixed arithmetic operations. |
| dependency | [C3042](Yin_C_A3042_v1.md#decision-reviewed-sharp-separation) | The example with the rank loss on each pair of coordinates. |
| dependency | [C3035](Yin_C_A3035_v1.md#decision-reviewed-all-scales) | The fixed divergent smooth system with injective evaluation. |
| support | [C1376](Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Related row and column formula for lamps on a regular orbit. |
| support | [C1627](Yin_C_A1627_v1.md#decision-reviewed-exposed-border) | Related logarithmic comparison under the exposed border hypothesis. |
| review | [R3039](../audits/reviews/Yin_R_A3039_v1.md#finding) | Independent check of all substitution quantifiers, the polynomial calculation, the singular value transfers, exact cases and examples. |
