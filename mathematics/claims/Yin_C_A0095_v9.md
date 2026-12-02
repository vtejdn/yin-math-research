---
author: Yin
---

# Normality beyond a fixed cyclic Laurent degree

## Statement

Use the actual triangle group and transverse alphabet of [C374 v1](../claims/Yin_C_A0374_v1.md#statement).
Let \(P\in\mathbb C[c,c^{-1}]\), let \(W\) be any complex linear combination of the twelve transverse letters, and put \(D=P+W\).
Write \(M=\max(\{0\}\cup\{|n|:P_n\ne0\})\).
Then
\[
 M\ge9,\qquad \operatorname{ad}_D^3(D^*)=0
 \quad\Longrightarrow\quad [D,D^*]=0.
\]
More precisely, if \(W\ne0\), there is a scalar \(\eta\) of modulus one such that
\[
                    W^*=\eta W,\qquad \eta P-P^\#\in\mathbb C,
 \qquad P^\#(z)=\sum_n\overline{P_n}z^{-n}.
\]
Thus any nonnormal solution in this entire Laurent family would have its cyclic part supported in \([-8,8]\).
This does not settle that remaining band, arbitrary support in the triangle group, or the all-group domain question.
The [independent whole-proof review](../audits/reviews/Yin_R_A0294_v1.md#whole-finding) covers both exponent directions, every coefficient and degenerate branch, and the complete projected equation.
It uses the accepted two-transverse separation, but does not assume the continuing complete three-transverse return classification.

## Argument

### Coordinate bounds from the fixed projective model

Use \(Q=\operatorname{diag}(d_0,d_1,d_2)\), \(d_j=1+\omega^jx\), \(S=d_0d_1d_2\), and the transverse matrices \(L_t\) from [C374 v1](../claims/Yin_C_A0374_v1.md#the-splitting-matrices-at-the-three-cyclic-zero-places).
Each positive generator has reduced norm \(S\), each off-diagonal entry of \(L_t\) is a nonzero constant, and its distinguished diagonal order at a zero of \(d_j\) is \(\delta\in\{0,1\}\).

Suppose a polynomial matrix \(F(x)\), representing an actual group word up to a central power of \(S\), has determinant \(S^\ell\) with integer \(\ell\ge2\), and that the group word lies in \(CtC\).
The projective scalar lies in \(\mathbb F_2(s)\) before splitting.
The norm and unique-factorization argument in C374 therefore gives
\[
 F=S^h Q^i L_tQ^j,\qquad 3h+i+j=\ell-1=:K.
\]
Polynomial entries, evaluated at any cyclic zero place, imply
\[
 h\ge0,\qquad h+i\ge0,\qquad h+j\ge0,
 \qquad h+i+j+\delta\ge0.
\]
The first three orders are supplied by the three types of off-diagonal entries; the last is the distinguished diagonal entry.
Consequently
\[
 0\le h\le\left\lfloor\frac{K+\delta}{2}\right\rfloor,
 \qquad -h\le i,j\le K-2h,
 \qquad |i|,|j|\le K,                         \tag{1}
\]
where the last inequality uses \(K\ge1\).
Multiplication by a central power changes the scalar exponent, not the group coordinates \(i,j\).
This is a necessary bound on actual returning words; it is not an assertion that all coordinates in the box return.

Write every signed transverse letter as \(s=c^{l_s}s_0c^{r_s}\), with positive \(s_0\) and \(l_s,r_s\in\{0,1\}\), using
\[
 A=cb,\quad B=ac,\quad D=gc,\quad E=fc,\quad F=ce,\quad G=cd.
\]
For two signed letters and \(|n|\le2\), the middle word is \(p_0c^Nq_0\), where \(N=n+r_p+l_q\in[-2,4]\), and there is at most one external \(c\) on either side.
If \(N\ge0\), its polynomial matrix has determinant \(S^{N+2}\).
If \(N=-k<0\), multiply its matrix by \(S^k\); the resulting polynomial matrix has determinant \(S^{2k+2}\), because \(SQ^{-1}\) is polynomial.
In both cases \(K\le5\) in (1), so each coordinate after the external shifts has absolute value at most six.
Together with C374's separation, this proves
\[
 pc^nq\in CtC\quad\Longrightarrow\quad |n|\le2,
 \quad |i|,|j|\le6.                          \tag{2}
\]

For three signed letters use
\[
 pc^nqr=c^{l_p}p_0c^Nq_0c^mr_0c^{r_r},
 \quad N=n+r_p+l_q,\quad m=r_q+l_r\in[0,2].
\]
For \(|n|\le J\), \(J\ge0\), the polynomial normalization has
\[
 K=N+m+2\le J+6\quad(N\ge0),
 \qquad K=-2N+m+2\le2J+4\quad(N<0).
\]
Thus every returning word satisfies
\[
                |i|,|j|\le2J+7.              \tag{3}
\]
For the pattern \(pqc^nr\), direct signed conversion gives the positive middle word \(p_0c^m q_0c^Nr_0\), with the same ranges and the same determinant and polynomial bounds.
No commutation of matrices is required for either pattern.
For four signed letters without an internal Laurent power, the positive conversion has total generator length at most eight.
Its polynomial matrix has determinant \(S^\ell\) with \(4\le\ell\le8\), and (1) gives
\[
                       |i|,|j|\le7.          \tag{4}
\]
External cyclic factors may be included in this positive word; the bound then already concerns the full original word.
For three signed letters without an internal power the same reasoning gives a bound of five, which will be used with an external Laurent multiplier.

### The projected commutator equation

Project coefficients onto the six free components \(CtC\) and use their identification with \(\mathbb C[x^{\pm1},y^{\pm1}]\).
Write \(w_t,v_t\) for the components of \(W,W^*\).
For \(t=a,f,g\) these depend only on \(y\), and for \(t=b,d,e\) they depend only on \(x\):

| \(t\) | \(w_t\) | \(v_t\) |
| --- | --- | --- |
| \(a\) | \(z_a+z_B y\) | \(\overline{z_A}+\overline{z_b}y\) |
| \(b\) | \(z_b+z_A x\) | \(\overline{z_B}+\overline{z_a}x\) |
| \(d\) | \(z_d+z_G x\) | \(\overline{z_D}+\overline{z_g}x\) |
| \(e\) | \(z_e+z_F x\) | \(\overline{z_E}+\overline{z_f}x\) |
| \(f\) | \(z_f+z_E y\) | \(\overline{z_F}+\overline{z_e}y\) |
| \(g\) | \(z_g+z_D y\) | \(\overline{z_G}+\overline{z_d}y\) |

Put \(H_1=[P,W^*]+[W,P^*]\), \(H_2=[W,W^*]\), \(\mathcal P=\operatorname{ad}_P\), and \(\mathcal W=\operatorname{ad}_W\).
Direct expansion gives
\[
 E=E_1+E_2+E_3+E_4,
\]
\[
 E_1=\mathcal P^2H_1,
 \quad E_2=\mathcal P^2H_2+(\mathcal P\mathcal W+\mathcal W\mathcal P)H_1,
 \quad E_3=(\mathcal P\mathcal W+\mathcal W\mathcal P)H_2+\mathcal W^2H_1,
 \quad E_4=\mathcal W^2H_2.                    \tag{5}
\]
These are counts of transverse factors before collection, not a group-algebra grading.
All four projected contributions remain in the equation.
With \(\Delta P=P(x)-P(y)\),
\[
 (H_1)_t=\Delta P\,v_t-\Delta P^\#\,w_t,
 \qquad (E_1)_t=(\Delta P)^2(H_1)_t.           \tag{6}
\]

Choose \(\varepsilon\in\{1,-1\}\) with \(P_{\varepsilon M}\ne0\), and let \(\deg_\varepsilon\) be the largest exponent of \(x^\varepsilon\), treating \(y\) as part of the coefficient field.
Each term of \(E_2\) has two transverse factors and at most two Laurent factors.
Its internal Laurent factor, possibly a product, is projected by the exact cutoff (2); the external factors contribute at most \(2M\) to this degree.
Each term of \(E_3\) has three transverse factors and one Laurent factor.
An internal factor uses (3), and an external factor uses the fixed three-letter bound five.
Equation (4) treats \(E_4\).
Therefore, componentwise,
\[
 \deg_\varepsilon(E_2)_t\le2M+6,
 \qquad\deg_\varepsilon(E_3)_t\le2M+7,
 \qquad\deg_\varepsilon(E_4)_t\le7.            \tag{7}
\]
Zero components can be omitted from degree comparisons.
Since \(\deg_\varepsilon\Delta P=M\), the equation \(E=0\), (6), and (7) imply
\[
                   \deg_\varepsilon(H_1)_t\le7               \tag{8}
\]
for every nonzero component.
This uses degree additivity in the actual free Laurent component, not a separation of the four summands.

### The adjoint scalar is forced

Set \(A=P_{\varepsilon M}\ne0\), \(B=\overline{P_{-\varepsilon M}}\), and \(\eta=B/A\).
For \(t=a,f,g\), the coefficient of \(x^{\varepsilon M}\) in (6) is \(A v_t-Bw_t\), because \(w_t,v_t\) contain no \(x\).
As \(M\ge9\), (8) gives
\[
                         v_t=\eta w_t\quad(t=a,f,g).          \tag{9}
\]
The explicit coefficient table then gives
\[
                         w_t=\overline\eta v_t\quad(t=b,d,e).
                                                                    \tag{10}
\]
If all three \(v_t\) on the latter side are zero, their coefficients give all six letters occurring in \(w_a,w_f,w_g\) equal to zero; (9) then gives the other six zero, so \(W=0\).
Otherwise choose a nonzero \(v_t\), \(t\in\{b,d,e\}\).
Equations (6) and (10) give
\[
 (H_1)_t=\Delta(P-\overline\eta P^\#)v_t.
\]
If \(|\eta|\ne1\), the first factor has degree \(M\), with nonzero leading coefficient \(A(1-|\eta|^2)\).
The nonzero linear polynomial \(v_t\) has \(\deg_\varepsilon v_t\ge-1\).
Thus this component has degree at least \(M-1\ge8\), contradicting (8).
Hence \(|\eta|=1\); (9)--(10) give \(W^*=\eta W\) in all six components.
In particular \(H_2=0\).

### The remaining cyclic commutator vanishes

Put \(K=\eta P-P^\#\).
Then \(K^\#=-\overline\eta K\), so if \(K\) is nonconstant its extreme exponents are \(\pm L\) for some \(1\le L\le M\).
In either chosen direction \(\deg_\varepsilon K=L\).
Now
\[
 H_1=[K,W],\qquad
 E_1=\mathcal P^2H_1,
 \quad E_2=(\mathcal P\mathcal W+\mathcal W\mathcal P)H_1,
 \quad E_3=\mathcal W^2H_1,
 \quad E_4=0.
\]
For any nonzero \(w_t\), formula (6) becomes
\[
                 (E_1)_t=(\Delta P)^2\Delta K\,w_t,
\]
whose degree is at least \(2M+L-1\).
The same bounds (2)--(3), now retaining one \(P\) and one \(K\) rather than two arbitrary \(P\)'s, give
\[
 \deg_\varepsilon(E_2)_t\le M+L+6,
 \qquad\deg_\varepsilon(E_3)_t\le2L+7.
\]
For \(M\ge9\) and \(L\le M\), both are strictly less than \(2M+L-1\).
They cannot cancel the leading coefficient of \((E_1)_t\).
Therefore \(K\) is constant, \(H_1=H_2=0\), and \(D\) is normal.

The proof uses the accepted fixed group model only to bound positions of returning group labels, and performs all coefficient and adjoint arguments in the complex group algebra.
No characteristic-two algebra identity is transferred to complex coefficients.
The remaining degree-eight band is a finite support class, not a proved normality theorem or a certified computational reduction of the full group-algebra conjecture.


## Assessment history

### Decision degree-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-02T04:57 |
| status | open |
| reason | The all-coefficient large-degree implication and fixed remaining band await independent inspection of the complete argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Normality of every genuine-adjoint cubic solution P(c)+W when the absolute cyclic degree is at least nine, with arbitrary finite Laurent coefficients and arbitrary coefficients on the twelve transverse letters. |
| argument | [Argument](#argument) | Polynomial target-coordinate bounds, complete projected equation, paired coefficient forcing of the adjoint scalar, and second degree comparison eliminating the residual cyclic commutator. |
| dependency | [Accepted cyclic separation and free components](Yin_C_A0374_v1.md#decision-reviewed-sharp-cyclic-separation) | Actual group and characteristic-two projective splitting, nonzero off-diagonal entries and norm calculation, six free complex Laurent components, inverse-letter rules, and the sharp all-integer two-transverse cutoff. |

### Decision reviewed-large-cyclic-degree

| Field | Value |
| --- | --- |
| date | 2026-12-02T05:06 |
| status | proved |
| reason | Independent complete mathematical inspection verifies all returning-coordinate bounds, both degree directions, arbitrary genuine-adjoint coefficients and the two comparisons forcing normality. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entire normality implication for absolute cyclic degree at least nine and the stronger common adjoint scalar and constant-difference conclusion when W is nonzero. |
| argument | [Argument](#argument) | Whole polynomial coordinate argument, complete projected equation, paired coefficient forcing, all degenerate cases and the final strict degree comparison. |
| dependency | [Accepted cyclic separation and free components](Yin_C_A0374_v1.md#decision-reviewed-sharp-cyclic-separation) | Actual group and characteristic-two projective splitting, nonzero off-diagonal entries and norm calculation, six free complex Laurent components, inverse-letter rules, and the sharp all-integer two-transverse cutoff. |
| review | [Independent complete review](../audits/reviews/Yin_R_A0294_v1.md#whole-finding) | Entire fixed statement, argument, exact declared input, both signs, all coefficient cases and the stated degree-eight and arbitrary-support limits. |

## Current assessment

[Selected decision](#decision-reviewed-large-cyclic-degree)
