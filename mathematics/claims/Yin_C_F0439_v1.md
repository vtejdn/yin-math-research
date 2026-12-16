---
author: Yin
---

# Joint visibility of forced responses outside a reserved set

<a id="statement"></a>
## A set of allowed forcing sites

Use the [scalar model](Yin_C_F0432_v1.md#statement) with fixed active coefficients, (L-off) and (D-trunc).
Thus \(X=\sum c_\beta W_\beta,\ \sum |c_\beta|^2=1\), \(M=X-zI,\ |z|\le R\).
Fix \(0<\kappa<1/10\), a positive integer \(r\) and \(R<\infty\).
Take any sufficiently small fixed \(\sigma>0\) and then any sufficiently small fixed \(\theta>0\).
Write \(A=[\lfloor\sigma n\rfloor]\), \(m=\lfloor\theta n\rfloor\).
There is a set \(T\) chosen from the diagonals and edges touching \(A\), and a set \(Z\) chosen with the additional edges touching \(T\), with the following properties except with probability exponentially small in \(n\).
The set \(T\) has at most \(2m\) sites and contains all sites with \(|X_{ii}|>1\) or any active \(|W_{\beta,ii}|>1\).
Write \(O=T^c\).
The set \(Z\subset O\) has size at most \(4r|T|\).
Use
\[
                        V_0=O\setminus(A\cup Z).
\]
Edges inside \(V_0\) have not been used in these choices.

On imposing also the test \(\|X^\circ\|\le n^2\), with the circle removing the diagonal, the following holds simultaneously for all \(J\subset V_0,\ |J|\le r\), all indicated \(z\), and all \(v\) with \(Mv\) supported on \(J\).
Write \(t(v)\) for the Euclidean norm left on \(O\) after removing the \(m\) largest coordinate moduli there.
There are fixed \(L<\infty,\ c>0\) such that
\[
   \|Mv\|\le n^3\|v_O\|,\qquad
      \|v_O\|\le n^L t(v),\qquad
        \#\{i\in O:|v_i|<c t(v)/\sqrt n\}\le\kappa n .                 \tag{1}
\]
Thus if more than \(\kappa n\) coordinates on \(O\) have modulus at most \(s\), the two norms in (1) are at most \(n^{L+4}s/c\).
The statement applies to \(M^{\mathsf T}\) as well if \(Z\) is enlarged to have size at most \(8r|T|\).

<a id="basis"></a>
## A common normalization for two columns

Let \(P\) have two columns such that \(MP\) is supported on these same rows \(J\).
For any fixed \(C_0>0\), if
\[
                s_{\min}(P_{O,:})\ge n^{-C_0},\qquad
                                \|P_{O,:}\|\le K,\qquad K\ge1 ,
\]
there is an invertible two-square \(C\) such that
\[
 \begin{split}
     &\|C\|\le n^{L'},\qquad \|C^{-1}\|\le n^{L'}K,\qquad
                  \max_{i\in O}\|(PC)_i\|\le n^{L'},\\
     &\#\{i\in O:\|(PC)_i\|>L'\}\le\kappa n,\qquad
       \#\{i\in O:|(PC)_i w|<c'\}\le\kappa n\quad(\|w\|=1).             \tag{2}
 \end{split}
\]
The constants \(L',c'>0\) are independent of \(K\).
If the lower bound on the smallest singular value is instead \(n^{-C_0}/K\), one may replace the first estimate by \(\|C\|\le n^{L'}K\).
The choices can be made Borel for Borel data.

<a id="response"></a>
## Application at a central site

For \(j\in V_0\), place \(j\) first and write
\[
          M=\begin{pmatrix} a&b\\ c_0&Y\end{pmatrix},\qquad
                                 H=Y^{-1}
\]
at any level where \(Y\) is invertible.
Take any collection of vectors \(q_a\) supported on pairwise disjoint sets in \(V_0\setminus\{j\}\), each of norm at least \(n^{-C_0}\).
Suppose their combined supports together with \(j\) have size at most \(r\).
Use the columns
\[
                        y_0=\binom{1}{-Hc_0},\qquad
                        y_a=\binom{0}{H q_a}.
\]
Their restriction to \(O\) has least singular value at least \(n^{-C_0-4}\) for \(C_0>0\).
Every combination with coefficient norm one has at least \(|O|-\kappa n\) coordinates of modulus at least \(n^{-C_0-L-6}\) on \(O\).
In particular single coordinate vectors may be used among the \(q_a\).
This is the version for [the central row changes](Yin_C_F0437_v1.md#statement) and [the proposed test on marked pairs](../ledger/Yin_L_F0080_v8.md#minor) in [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="proof"></a>
## The projection and the exterior estimate

Use the [reserved-row construction](Yin_C_F0432_v1.md#proof), taking its small fractions and uniform estimates for both \(M\) and \(M^{\mathsf T}\).
Conjugating the adjoint formulation gives the transpose case.
For the first orientation let \(Q\) be orthogonal projection on the range of \(X_{O,T}\) in \(\mathbb C^O\).
Include in \(Z\) the sites with \(\|Q e_i\|>1/(2\sqrt r)\), numbering at most \(4r|T|\) by the trace.
Use the union with the transpose choice if requested.
Every vector \(f\) supported on \(J\) thus has \(\|Q f_O\|\le\|f\|/2\).
For \(f=Mv\),
\[
             \tfrac12\|f\|\le\|(1-Q)f_O\|
                     \le(n^2+1+R)\|v_O\|
\]
by removing the columns on \(T\) and using the norm test.
This proves the first estimate of (1).

For a vector as in (1) let \(b_l\) be the decreasing list of coordinate moduli on \(O\), and set \(F_l=\sum_{p>l} b_p^2\).
In the [exterior recursion (4)](Yin_C_F0432_v1.md#proof) the output rows tested are only in \(A\) outside \(T\) and the \(l\) largest sites.
The forcing vanishes there since \(J\cap A=\varnothing\).
The residual term can therefore be set to zero in that argument.
Explicitly, for the color inputs \(c_\beta v\) the exterior squared input off the deleted sites is \(F_l\).
The output of the zero-diagonal sum on the tested rows is just the diagonal correction of modulus at most \((1+R)|v_i|\).
The same estimates hold with conjugated inputs and output for the transpose.
Consequently
\[
          l b_l^2\le C_1 F_l,\qquad
                  F_{l-1}\le(1+C_1/l)F_l\quad (1\le l\le m) .          \tag{3}
\]
This proves the middle estimate of (1) by iteration.
It gives also \(F_{\lfloor m/2\rfloor}\le C_2 t(v)^2\) and \(b_m\le C_2 t(v)/\sqrt n\) by the same comparison over the upper half of this range.

<a id="spread"></a>
## Trimming with the forcing included in the exceptions

The [positive-fraction estimate](Yin_C_F0428_v1.md#statement) holds with its residual bound required only **off its input exceptional set**.
Indeed in the [deletion proof](Yin_C_F0428_v1.md#proof) that set is enlarged by the large diagonal sites.
The residual is used in (3) there only on the remaining principal rows and in the final test only on the deleted small-coordinate rows, both disjoint from the enlarged exceptional set.
Neither the principal singular count nor the conditional rectangle estimate uses a residual hypothesis.
Thus the proof gives this exact extension with the same exponential failure bound and order of constants.

Use this estimate at \(\kappa/2\).
Choose \(\theta\) sufficiently small that \(3m+r\) is within the exceptional allowance eventually, and \(2m+r\le\kappa n/2\).
For \(t(v)>0\), remove \(T\), the \(m\) largest remaining sites, and \(J\).
After division by \(t(v)\) the norm remaining lies between \(1/2\) and one for large \(n\), since at most \(r\) additional coordinates, of modulus at most \(C_2/\sqrt n\) after division, were removed.
This bound and the cap give a fixed positive fraction of coordinates of modulus at least \(1/(4\sqrt n)\) after division.
The output off the removed sites vanishes.
Apply the extended estimate, giving the last bound of (1), also immediate for \(t(v)=0\).

Use now the [column replacement argument](Yin_C_F0432_v1.md#basis) for \(t(Pu)\).
Choose two feasible columns \(u_1,u_2\) with \(t(Pu_i)\le1\), attaining more than half the maximum determinant modulus.
The feasible set is bounded by (1) and the lower singular hypothesis, and contains the ball of radius \(1/K\).
As in that argument the choice is Borel by a countable dense search.
With \(U_0\) the matrix of these columns, replacing one column gives \(\|U_0^{-1}u\|_\infty\le 2t(Pu)\), by homogeneity.
For every unit \(w\),
\[
                       (2\sqrt2)^{-1}\le t(P U_0 w)\le \sqrt{2C_2}.
\]
The upper bound uses (3) on the two columns, deleting the union of their \(\lfloor m/2\rfloor\) largest sites on \(O\).
Set \(C=\sqrt n\, U_0\).
The feasible set radius bounds and column replacement give both matrix norm bounds, with the additional factor \(K\) on \(\|C\|\) in the weaker case.
The middle bound of (1) gives the polynomial bound for every row in \(O\).
The estimate on \(b_m\) gives a fixed upper bound off at most \(2m\) sites, and the last bound in (1) on every combination gives the directional assertion.
This proves (2).

Finally for a combination \(v=\mu y_0+\sum_a \xi_a y_a\) one has \(v_j=\mu\) and \((Mv)_{j^c}=\sum_a \xi_a q_a\).
Thus \(\|v_O\|\) is at least both \(|\mu|\) and \(n^{-3-C_0}\|(\xi_a)\|\) by (1) and disjointness.
This proves the claimed lower singular bound and the coordinate assertion follows from (1).

## Current assessment

[Selected decision](#decision-forcing-reviewed)

## Assessment history

### Decision forcing-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:25 |
| status | open |
| reason | A projection on the exceptional columns selects all allowed forcing sites before exposing their mutual edges. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Visibility of forced vectors](#statement) | One fixed admissible set, norm estimates and a bound on small coordinates. |
| argument | [Projection and exterior estimates](#proof) | Full argument with zero forcing on the reserved rows. |
| support | [A common basis](#basis) | Both versions of the lower singular bound. |
| support | [Central response columns](#response) | Quantitative joint visibility for disjoint forcing sets. |
| support | [Trimming and changing the basis](#spread) | Spread off the exceptional rows and the normalization argument. |
| dependency | [Scalar model](Yin_C_F0432_v1.md#statement) | Model, coefficient and scale conventions. |
| support | [The central row changes](Yin_C_F0437_v1.md#statement) | Intended use in a comparison of stars. |
| support | [The proposed test on marked pairs](../ledger/Yin_L_F0080_v8.md#minor) | Motivation for using disjoint sources. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Research scope. |
| dependency | [Reserved-row construction](Yin_C_F0432_v1.md#proof) | Common exterior recursion with output on reserved rows. |
| dependency | [Positive-fraction estimate](Yin_C_F0428_v1.md#statement) | Order of constants, fixed fractions and exponential failure. |
| dependency | [Deletion proof](Yin_C_F0428_v1.md#proof) | The residual is only tested off the exceptional set. |
| dependency | [Column replacement argument](Yin_C_F0432_v1.md#basis) | Selection of the maximizing columns and simultaneous normalization. |

### Decision forcing-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:30 |
| status | proved |
| reason | The forcing sites avoid the reserved rows and the exceptional column projection. Independent inspection confirms uniform visibility and normalization on both orientations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Visibility of forced vectors](#statement) | One fixed admissible set, norm estimates and a bound on small coordinates. |
| argument | [Projection and exterior estimates](#proof) | Full argument with zero forcing on the reserved rows. |
| support | [A common basis](#basis) | Both versions of the lower singular bound. |
| support | [Central response columns](#response) | Quantitative joint visibility for disjoint forcing sets. |
| support | [Trimming and changing the basis](#spread) | Spread off the exceptional rows and the normalization argument. |
| dependency | [Scalar model](Yin_C_F0432_v1.md#statement) | Model, coefficient and scale conventions. |
| support | [The central row changes](Yin_C_F0437_v1.md#statement) | Intended use in a comparison of stars. |
| support | [The proposed test on marked pairs](../ledger/Yin_L_F0080_v8.md#minor) | Motivation for using disjoint sources. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Research scope. |
| dependency | [Reserved-row construction](Yin_C_F0432_v1.md#proof) | Common exterior recursion with output on reserved rows. |
| dependency | [Positive-fraction estimate](Yin_C_F0428_v1.md#statement) | Order of constants, fixed fractions and exponential failure. |
| dependency | [Deletion proof](Yin_C_F0428_v1.md#proof) | The residual is only tested off the exceptional set. |
| dependency | [Column replacement argument](Yin_C_F0432_v1.md#basis) | Selection of the maximizing columns and simultaneous normalization. |
| review | [Independent review](../audits/reviews/Yin_R_F0443_v1.md#finding) | Full simultaneous implication subject to the norm test, including visibility of the central response columns. |
