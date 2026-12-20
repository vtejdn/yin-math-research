---
author: Yin
---

# Total order of rank loss on a finite cover of the affine line

At each closed point the first drop in rank counts all the elementary divisors with positive order.
To measure their total order, count each with its length and include the degree of the residue field.
One degree estimate controls all these contributions at once.
The proof also counts the contribution at infinity in the polynomial presentation.

## Statement

### A matrix on a curve

Use \(E,K,A,S=E\otimes_K A\) and the ranks \(r_0,r_{\mathfrak p,n}\) of [C1050](Yin_C_A1050_v1.md#ranks-on-the-curve).
In particular \(A\) is a Noetherian normal domain of dimension one with separable residue extensions of \(K\).
Assume a polynomial subalgebra \(K[t]\subseteq A\) such that \(A\) is finite free of rank \(s\) over \(K[t]\).
For a matrix \(X\) over \(S\) let
\[
        g=r_0(X),\qquad
        L_{\mathfrak p}(X)=\sum_{j\ge1}j h_{\mathfrak p,j}
           =\lim_{n\to\infty} n\big(g-r_{\mathfrak p,n}(X)\big),
                                                                    \tag{1}
\]
where the nonnegative \(h_{\mathfrak p,j}\) are from [C1050, (2)](Yin_C_A1050_v1.md#the-rank-formula).

Choose a \(K[t]\)-basis of \(A\).
Expand \(X\) by this basis as a matrix \(Y\) over \(E[t]\), using the matrices of multiplication by elements of \(A\) acting on **rows on the right**.
Thus if the basis is \(b_i\), the \((i,j)\)-coefficient for \(a\in A\) is the coefficient of \(b_j\) in \(b_i a\).
Choose \(d\ge0\) bounding the degrees of the entries of \(Y\).
At infinity use the reversed polynomial
\[
                       Y^\vee(v)=v^dY(1/v).
\]
Write \(L_\infty(Y;d)\) for
\[
                \lim_{n\to\infty}
                   \big(nsg-r_E(T_n(Y^\vee))\big),                 \tag{2}
\]
where \(T_n\) is the lower triangular coefficient matrix of [C1046](Yin_C_A1046_v1.md#statement) and \(r_E\) is the normalized rank of \(E\).
Then all these limits exist, the terms inside the limits increase weakly, and
\[
        \boxed{\quad L_\infty(Y;d)+
          \sum_{\mathfrak p}[\kappa(\mathfrak p):K]\,L_{\mathfrak p}(X)
                                   \ \le\ d s g.\quad}              \tag{3}
\]
Each index \(\mathfrak p\) is a maximal ideal.
The terms are nonnegative and finite, including for rectangular matrices.
No separability of the fraction field over \(K(t)\) is required.
For \(A=K[t]\) with its usual basis the bound is sharp already at \(t^d\), under the residue hypothesis.

### Consequences

For every closed point,
\[
                 0\le g-r_{\mathfrak p,n}(X)
                       \le \frac{d s g}{n[\kappa(\mathfrak p):K]} .
\]
If all ranks on \(E\) lie in \(D^{-1}\mathbb Z\), \(D\) a positive integer, then
\[
        [\kappa(\mathfrak p):K]\,h_{\mathfrak p,j}
                                    \in D^{-1}\mathbb Z_{\ge0}.
\]
Thus (2) of C1050 has finite support for \(X\), with at most \(D d s g\) nonzero terms and no order above \(D d s g\).

## Argument

### Field and finite quotient ranks

The \(K(t)\)-algebra obtained by localization of \(A\) is a finite-dimensional domain, so is its fraction field, of degree \(s\).
The expansion of \(Y\) at the generic point has rank \(s g\).
Indeed the matrix representation in the given basis and the unique rank over \(E\otimes_K K(t)\), divided after expansion by \(s\), give a normalized rank over the tensor product of \(E\) with the fraction field of \(A\).
Apply [C1023](Yin_C_A1023_v1.md#statement).
Changing the field variable to \(1/v\) and multiplying by \(v^d\) leave this generic rank unchanged, by uniqueness and invertibility.
By C1046 the successive increments of \(r_E(T_n(Y^\vee))\) increase to \(sg\), using the inclusion \(K(v)\subseteq K((v))\) and C1023.
This gives monotonicity and nonnegativity in (2).
For (1) use the identity in [C1050](Yin_C_A1050_v1.md#recovering-all-matrix-values)
\[
       n(g-r_{\mathfrak p,n}(X))=
                           \sum_j h_{\mathfrak p,j}\min(n,j).
\]
At this stage the two limits could be infinite.

Take any monic polynomial \(f\in K[t]\) of degree \(a>0\).
The ring \(A/fA\) has dimension \(as\) over \(K\).
Its [Artinian product decomposition](../audits/literature/The26b/readme.md#yin-on-artinian-products) has factors
\[
                  A_{\mathfrak p}/\mathfrak p^{e_{\mathfrak p}}A_{\mathfrak p},
                   \qquad e_{\mathfrak p}=\operatorname{ord}_{\mathfrak p}(f)>0 ,
\]
using the discrete valuation of each localization.
Every maximal ideal of \(A\) lies over a nonzero polynomial.
Indeed for \(0\ne a_0\in\mathfrak p\), multiplication by \(a_0\) on the finite free module has nonzero determinant over \(K[t]\) by passage to the fraction field.
The adjugate identity puts that determinant in \(a_0 A\), proving the claim.
It also follows that every residue degree \(b_{\mathfrak p}=[\kappa(\mathfrak p):K]\) is finite.

Let \(Y_f\) be the matrix over \(E\) obtained from \(Y\) by multiplication on the row basis of \(K[t]/f\).
Then
\[
 \begin{split}
               as&=\sum_{\mathfrak p\mid f} b_{\mathfrak p}e_{\mathfrak p},\\
        r_E(Y_f)&=\sum_{\mathfrak p\mid f}
                  b_{\mathfrak p} e_{\mathfrak p}
                             r_{\mathfrak p,e_{\mathfrak p}}(X).   \tag{4}
 \end{split}
\]
To see this use a \(K\)-basis adapted to the Artinian decomposition.
Each local ring in (4) is \(L[u]/(u^e)\) over \(K\), by [the parameter construction](Yin_C_A1038_v1.md#regular-parameters), with \(L=\kappa(\mathfrak p)\), \(e=e_{\mathfrak p}\).
This gives the first identity.
On a \(K\)-basis of \(L\) expand right multiplication in \(L\) and divide ranks by \([L:K]\).
This gives the unique rank on \(E\otimes_K L\) by C1023.
Over that coefficient ring the row convention for \(u\) gives the upper shift, whereas \(T_e\) uses the lower shift.
Reversing the \(e\) indices on input and output interchanges them, without transposing the noncommutative entries.
Using the power basis and that \(K\)-basis together therefore gives the second identity.
Applying the same argument to each quotient \(A_{\mathfrak p}/\mathfrak p^n A_{\mathfrak p}\) separately shows that \(b_{\mathfrak p} n r_{\mathfrak p,n}(X)\) is a rank over \(E\).

### Adding infinity to the interpolation

For \(N=a+l>d\), \(l\ge1\), let \(U_N\) denote the polynomials of degree below \(N\) in \(K[t]\).
There is a \(K\)-linear isomorphism
\[
    U_N\longrightarrow K[t]/f\ \oplus\ K[v]/v^l,\qquad
                h\longmapsto(h\bmod f,\ v^{N-1}h(1/v)\bmod v^l).
\]
Indeed vanishing of the second entry forces \(\deg h<a\), so vanishing of the first gives zero, and both dimensions are \(N\).
Use this identification on the input and output coordinates of the direct sum of \(Y_f\) and multiplication by \(Y^\vee\) modulo \(v^l\) in the row convention.

There is also a map of input spaces
\[
     U_{N-d}\longrightarrow K[t]/f\ \oplus\ K[v]/v^l,\qquad
           h\longmapsto(h\bmod f,\ v^{N-d-1}h(1/v)\bmod v^l).
\]
After this input map the direct sum multiplication is the expansion of ordinary polynomial multiplication by \(Y\) from \(U_{N-d}\) to \(U_N\), using the output identification above.
This holds entry by entry with the coefficients in \(E\), since the two exponents on the input reversal and \(Y^\vee\) add to \(N-1\).
Thus the rank of the direct sum is at least the rank of this polynomial multiplication matrix.

By [C1028, (3)](Yin_C_A1028_v1.md#every-finite-restriction-bounds-the-competitor) the latter is at least \((N-d)sg\).
Indeed \(K\) is relatively algebraically closed in \(K(t)\) by the Laurent argument of C1046.
Use \(W=U_{N-d}\), \(W'=U_N\), and the generic rank \(sg\).
With (4) we obtain
\[
   l s g-r_E(T_l(Y^\vee))+
        \sum_{\mathfrak p\mid f} b_{\mathfrak p} e_{\mathfrak p}
                    \big(g-r_{\mathfrak p,e_{\mathfrak p}}(X)\big)
                                      \le d s g .                 \tag{5}
\]
The reversal of row indices also justifies the \(T_l\) convention here.

For any finite list of maximal ideals choose a nonconstant monic polynomial in each, and take \(f\) to be the product of arbitrarily high positive powers of those polynomials.
This makes each specified \(e_{\mathfrak p}\) arbitrarily large simultaneously.
All extra terms are nonnegative.
Passing to the limits in (5) with \(l\) also increasing, then taking the supremum over finite lists, proves (3).
At \(t^d\) the only positive order is \(d\) at zero if \(d>0\), with multiplicity one, and the reversal is constant.

The convergence estimate follows from (1) and (3).
For the discrete conclusion take second differences of the rank values \(b_{\mathfrak p} n r_{\mathfrak p,n}(X)\) over \(E\) in (4)'s local calculation.
Thus every nonzero weighted \(h_{\mathfrak p,j}\) is at least \(1/D\) and contributes at least \(j/D\) to (3).
This proves both finiteness bounds.

## Current assessment

[Selected decision](#decision-reviewed-total-order)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T22:37 |
| status | open |
| reason | Check the total order including the infinite place for a finite free presentation, with all matrix orientations and residue field factors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The three formulas, simultaneous estimate, sharpness on the line and finiteness statements under a common denominator. |
| argument | [Argument](#argument) | Multiplication in a field basis, every finite local quotient, reversal at infinity, interpolation with a restricted input space and an increasing family of losses. |
| dependency | [C1050](Yin_C_A1050_v1.md#statement) | Local ranks, elementary multiplicities and the expansion of losses. |
| dependency | [C1023](Yin_C_A1023_v1.md#statement) | Uniqueness for the finite fields of coefficients and the fraction fields. |
| dependency | [C1046](Yin_C_A1046_v1.md#statement) | Increment limit at infinity and relative algebraic closedness in the Laurent field. |
| dependency | [The26b](../audits/literature/The26b/readme.md#yin-on-artinian-products) | Decomposition into local quotients. |
| dependency | [C1038](Yin_C_A1038_v1.md#regular-parameters) | Scalar power basis in each local quotient of a regular curve. |
| dependency | [C1028](Yin_C_A1028_v1.md#every-finite-restriction-bounds-the-competitor) | Lower bound for polynomial multiplication on a restricted family of inputs. |

### Decision reviewed-total-order

| Field | Value |
| --- | --- |
| date | 2026-12-20T22:41 |
| status | proved |
| reason | Local multiplication in the basis of powers keeps the ramification and residue degrees. Simultaneous interpolation incorporates infinity in the same polynomial rank bound, including for rectangular matrices. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The three formulas, simultaneous estimate, sharpness on the line and finiteness statements under a common denominator. |
| argument | [Argument](#argument) | Multiplication in a field basis, every finite local quotient, reversal at infinity, interpolation with a restricted input space and an increasing family of losses. |
| dependency | [C1050](Yin_C_A1050_v1.md#statement) | Local ranks, elementary multiplicities and the expansion of losses. |
| dependency | [C1023](Yin_C_A1023_v1.md#statement) | Uniqueness for the finite fields of coefficients and the fraction fields. |
| dependency | [C1046](Yin_C_A1046_v1.md#statement) | Increment limit at infinity and relative algebraic closedness in the Laurent field. |
| dependency | [The26b](../audits/literature/The26b/readme.md#yin-on-artinian-products) | Decomposition into local quotients. |
| dependency | [C1038](Yin_C_A1038_v1.md#regular-parameters) | Scalar power basis in each local quotient of a regular curve. |
| dependency | [C1028](Yin_C_A1028_v1.md#every-finite-restriction-bounds-the-competitor) | Lower bound for polynomial multiplication on a restricted family of inputs. |
| review | [R1010](../audits/reviews/Yin_R_A1010_v1.md#finding) | The estimate for every specified presentation, the local degrees and orientations, and the two quantitative consequences. |
