---
author: Yin
---

# Deleting one edge with both the determinant and its cofactor invertible on the circle

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I developed this block on 1 January 2027 UTC to keep uniform norm bounds when eliminating auxiliary variables in cubic covers.
[C1484](Yin_C_A1484_v1.md#short-explicit-edge-replacements) supplies a block of controlled size with an invertible numerical matrix and a nonzero inverse entry.
[C2930](Yin_C_A2930_v1.md#a-last-replacement-with-two-primitive-polynomials) achieves primitivity at every prime for both polynomials.
Here both requirements hold with uniform inversion over the circle, and the marked edges form a single perfect matching.

## Statement

For each integer \(g\ge4\) there is a computable connected simple cubic bipartite graph of girth at least \(g\), with a specified perfect matching and a specified edge \((i,j)\) outside that matching.
Use rows and columns for the two parts, of common size \(l\) with
\[
                        l\le64\,3^{12(g+1)} .                          \tag{1}
\]
Delete that edge.
The resulting graph is connected, its two vertices of degree two are at distance at least \(g-1\), and its biadjacency is
\[
            D(z)=D_0+zE,\qquad
            q(z)=\det D(z),\qquad
            p(z)=(\operatorname{adj}D(z))_{ji},
\]
using label \(z\) on the matching and \(1\) elsewhere.
Thus \(E\) is a permutation matrix.
The two polynomials have leading coefficients of absolute value one, and neither has a zero on the unit circle.
In particular both remain nonzero in every prime characteristic, and on \(|z|=1\)
\[
                 \|D(z)^{-1}\|,\quad |p(z)/q(z)|,\quad |q(z)/p(z)|
                                    \le 2^{10l^2}.                    \tag{2}
\]
The norm is the operator norm.
Consequently evaluation at any unitary gives bounded inverses of \(D\) and its indicated inverse entry with the same estimates by functional calculus.

## Argument

### Two permutations and two coordinates modulo a power of two

Use the Sanov generators of [Morris, Exercises 4.9, 4–5, p. 76](../literature/pdf/Mor15.pdf#page=92),
\[
                A=\begin{pmatrix}1&2\\0&1\end{pmatrix},\qquad
                B=\begin{pmatrix}1&0\\2&1\end{pmatrix}.
\]
By the [two domains and row sum estimate in C2856](Yin_C_A2856_v1.md#size-of-the-exceptional-summand), every nonempty freely reduced word of length at most \(g\) is nonidentity and has entries of modulus at most \(3^g\).
Use the same letters for their reductions modulo \(2^j\), with \(j\) least such that \(2^j>3^g+1\).
The words still survive there.
Their generated group \(P\) is a two-group, since both matrices are the identity modulo two and the successive reduction kernels are elementary abelian as in C1484.
Write \(h=|P|\).
Then \(g<h\le2^{4j}\le3^{4(g+1)}\), where the lower bound follows from the order of \(A\).

Let \(n=8h\).
Take \(n\) cyclic layers indexed by \(0,\ldots,n-1\), and within each layer take sheets indexed by \(P\times C_n\), where \(t\) generates the cyclic group \(C_n\).
There are \(d=hn\) sheets and \(nd=64h^3\) rows in all, and the same number of columns.
Use left permutations of the sheet basis.
Write \(e\) for the identity basis vector, \(e_u\) for that at a sheet \(u\), and put
\[
    T=A+Bt,\qquad F=T^n,\qquad R=A T^{n-1},\qquad \lambda=e^*R .
\]
In particular \(\lambda e=1\), since a product in \(R\) reaching cyclic coordinate zero from zero must take \(A\) throughout, and \(A^n=1\).
Let \(v=t^{n/2}\), \(w=t^{-n/4}\).
Use \(\sigma\) equal either to the identity permutation or to the transposition of \(v,w\).

### The graph and the deleted edge

Start with the block biadjacency having \(zI\) on the diagonal and \(T\) from column layer \(r-1\) to row layer \(r\) for \(1\le r<n\), with \(\sigma T\) from the last column layer to the first row layer.
Each row and column has three distinct incidences by the layer and cyclic coordinates.
For \(\sigma=I\) contract the matching edges labeled \(z\).
The contracted graph has the two directed steps labeled by \(A,Bt\), and their reverses for traversals in the opposite direction.
A simple cycle projects to a nonempty closed walk without immediate reversal, since an immediate reversal would use the same nonmatching edge twice.
On forgetting the layer and the cyclic sheet coordinate, successive labels spell a freely reduced word in \(A,B\), read in reverse chronological order for left actions.
Indeed at any vertex there is a unique step with each of the four oriented labels.
The word fixes a sheet in the regular action of \(P\), so its length exceeds \(g\).

For the transposition, permute the two affected rows of layer zero to undo the change in \(T\).
The resulting graph differs from the original one by swapping the ends of the two matching edges at \(v,w\) in layer zero.
In the original graph the distance between any endpoint of one and any endpoint of the other is at least \(n/4>g\), since the cyclic sheet coordinate changes by at most one per edge.
A cycle using just one new edge needs an old path of at least that length.
For a cycle using both, the two remaining paths either connect the two distant sets of endpoints, or respectively connect the ends of each old matching edge while avoiding that edge.
In the latter case each path has length at least \(g-1\) by the old girth.
This proves the girth requirement in both cases.

Delete the \(A\)-edge from the last column layer at \(A^{-1}\) to the first row layer at the identity sheet.
This changes \(\sigma T\) to \(\sigma T-ee^* A\).
The edge is indeed present for both permutations, since both fix the identity sheet.

### Determinants of the two matrices

Put \(Y=z^n\).
The full determinant before deletion is \(\det(YI-\sigma F)\).
Indeed, at \(z\ne0\) the rows in layers \(1,\ldots,n-1\) eliminate all layers after layer zero with total determinant factor \(z^{(n-1)d}\).
For initial value \(x_0\) the successive unknowns are \((-z^{-1}T)^r x_0\).
The remaining matrix is \(z^{1-n}(YI-\sigma F)\) since \(n\) is even.
This proves the formula as a polynomial.
For the deletion, the same computation gives the determinant and the cofactor at the deleted position, respectively,
\[
 \begin{split}
   Q(Y)&=\det(YI-\sigma F+e\lambda),\\
   H(Y)&=-\lambda\operatorname{adj}(YI-\sigma F)e .
 \end{split}                                                         \tag{3}
\]
Indeed the determinant before deletion minus the one after deletion equals that cofactor, and the rank-one change gives the displayed difference by multilinearity.
The leading coefficients of \(Q,H\) are \(1,-1\) in degrees \(d,d-1\), since \(\lambda e=1\).

### The two congruences

First treat \(t\) as a central indeterminate, before imposing \(t^n=1\).
In the polynomial ring over the group ring of \(P\) modulo four,
\[
                (A+Bt)^n=(1+t)^n=1+2t^{n/2}+t^n .                    \tag{4}
\]
To see this, use the augmentation ideal \(J\) in \(\mathbb F_2[P]\).
The [central involution induction in C2664](Yin_C_A2664_v1.md#preserving-a-nonzero-annihilator) gives \(J^h=0\).
In fact the induction in the quotient by a central involution puts \(J^{h/2}\) in the ideal generated by that involution minus one, and this ideal squares to zero.
For the trivial group \(J=0\).
Consequently \(C=A+Bt-(1+t)\) has \(C^h\) divisible by two coefficientwise, so \(C^{2h}=0\) modulo four.
Expand the \(n\)-th power of \((1+t)+C\) using centrality of \(1+t\).
For \(0<i<2h\), the identity \(i\binom ni=n\binom{n-1}{i-1}\), with \(n=8h\) a power of two, makes \(\binom ni\) divisible by four.
This gives the first equality of (4).
For the second, square the expression \(1+t^{n/2}\) plus an even polynomial for \((1+t)^{n/2}\).

Put \(x=BA^{-1}\), so \((1+xt)R=F\).
The coefficient of \(t^r,\ 0\le r<n\), in \(R\) is therefore
\[
             (-x)^r+2\mathbf1_{\{r\ge n/2\}}(-x)^{r-n/2}\pmod4 ,
\]
where the second term is used only when its exponent is nonnegative.
Now impose \(t^n=1\) and use the sheet action.
Since \(x^{n/4}=1\) and \(n/4\) is even, we obtain
\[
     F\equiv2(I+v),\qquad \lambda e_v\equiv3,\qquad
                   \lambda e_w\equiv1\pmod4,\qquad
                   \lambda v\equiv\lambda\pmod2.                    \tag{5}
\]
Here \(v\) also denotes its permutation matrix.
Indeed the two entries of the row at \(v,w\) use the identity coefficient in degrees \(n/2,n/4\), respectively.
Modulo two, the coefficients of \(R\) repeat with period \(n/2\).

Since \(F\) is even, (3) gives modulo two
\[
                 Q(Y)=Y^{d-1}(Y+1),\qquad H(Y)=Y^{d-1}.
\]
A root on the unit circle would have a monic irreducible polynomial over the rationals with integer coefficients, dividing the polynomial in question up to sign.
Its reciprocal is a scalar multiple of it since complex conjugation takes this root to its inverse.
In particular its constant coefficient is a unit.
Thus the reduction modulo two of this factor has full degree and nonzero constant coefficient.
There is no such factor of positive degree for \(H\), and for \(Q\) only degree one is possible.
It remains to exclude \(Y=\pm1\) for \(Q\).

### Choice of the two ends of the matching

For either permutation, (5) gives \(\lambda\sigma\equiv\lambda\bmod 2\) and hence \(\lambda\sigma F\equiv0\bmod4\).
The two numbers \(\lambda\sigma F e\) differ by four modulo eight.
In fact the change from swapping the two coordinates is
\[
           (\lambda e_w-\lambda e_v)(e_v^*F e-e_w^*F e)
                                      \equiv 2\cdot2\pmod8 .
\]
Choose the permutation giving \(\lambda\sigma F e\equiv4\bmod8\).
At either sign \(Y\), the determinant of \(YI-\sigma F\) is odd, so it is a unit modulo eight.
In that ring the determinant ratio is
\[
      \frac{Q(Y)}{\det(YI-\sigma F)}
         =1+\lambda (YI-\sigma F)^{-1}e
         =1+Y+4 .
\]
For the last equality use \(Y^{-1}=Y\) and expand through the linear term in \(\sigma F\).
All higher terms vanish after applying \(\lambda\), since \(\lambda\sigma F\) is divisible by four and \(F\) is even.
The two residues are six and four, both nonzero, proving the claim about (3).

Keep only the connected component of the deleted edge in the graph **before** deletion.
The matching restricts to a perfect matching of each component.
Up to possibly different signs, \(Q(z^n)\) and \(H(z^n)\) are products of the desired \(q,p\), respectively, with determinants from the other components.
The leading coefficients and the absence of zeros on the circle therefore pass to both polynomials.
The size satisfies (1).
The deleted edge cannot be a bridge, since in either resulting component the difference of the two degree sums would give \(3(\#\text{rows}-\#\text{columns})=\pm1\).
Thus the deletion keeps this graph connected and the old girth bounds the remaining distance between its endpoints from below by \(g-1\).

### Size of the inverses

Take \(f=q\) or \(p\), made monic by a change of sign.
The determinant expansion has at most \(3^l\) terms, so \(\|f\|_1\le3^l\).
Write \(\alpha_1,\ldots,\alpha_b\) for the roots with multiplicity.
By the [circle integral in C2426](Yin_C_A2426_v1.md#logarithms-on-the-translates),
\[
             M=\prod_i\max(1,|\alpha_i|)\le3^l .
\]
The product of \(1-\alpha_i\alpha_j\) over all ordered pairs with \(\alpha_i\alpha_j\ne1\) is a nonzero integer.
Indeed it is the first nonzero coefficient at \(u=0\) of \(\prod_{i,j}(1+u-\alpha_i\alpha_j)\), an integral polynomial by symmetry in the roots.
Choose a permutation of the indices pairing each root with its complex conjugate.
All \(b\) selected factors occur in that product, since none of the roots lies on the circle.
The product of the moduli of the other factors is at most \(2^{b^2} M^{2b}\), by the factorwise bound with the two maxima.
Thus on the circle,
\[
 \begin{split}
 |f(z)|&\ge\prod_i\big|1-|\alpha_i|\big|\\
       &=\frac{\prod_i\big|1-|\alpha_i|^2\big|}{\prod_i(1+|\alpha_i|)}
                  \ \ge\ 2^{-b^2-b} M^{-2b-1}
                  \ \ge\ 2^{-7l^2}.
 \end{split}
\]
The upper bound \(3^l\) for either modulus and the norm bound \(\|D(z)\|\le3\) now imply (2), using the product of the singular values for \(D\).
All choices are finite, including the computation of the permutation by residues.

## Current assessment

[Selected decision](#decision-reviewed-circle-block)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T20:33 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exponential size in the prescribed girth, a perfect matching of marked edges and invertibility on the full circle with primitive determinant and port cofactor. |
| argument | [Argument](#argument) | Cyclic layers with a finite two-group, switching two distant matching edges, congruences modulo four and eight and quantitative bounds on the circle. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Reduction through two-groups with exponential size and the numerical version of the edge replacement. |
| support | [C2930](Yin_C_A2930_v1.md#decision-reviewed-cubic-template) | Earlier construction with a primitive pair of polynomials. |
| dependency | [C2856](Yin_C_A2856_v1.md#decision-reviewed-nine-terms) | Freeness of the two integer matrices and row sum estimate before reduction. |
| support | [Mor15](../literature/pdf/Mor15.pdf#page=92) | Attribution of the Sanov generators and the two domains in Exercises 4.9, 4–5. |
| dependency | [C2664](Yin_C_A2664_v1.md#decision-reviewed-modular-witness) | Induction for the augmentation ideal in a finite group of prime power order. |
| dependency | [C2426](Yin_C_A2426_v1.md#decision-reviewed-torus-laws) | One-variable logarithmic circle integral for the bound on root products. |

### Decision reviewed-circle-block

| Field | Value |
| --- | --- |
| date | 2027-01-01T20:38 |
| status | proved |
| reason | The cyclic layer elimination and the switch between distant edges force both polynomials to avoid the unit circle without losing the degree conditions, girth or primitivity. R2944 verifies the construction, the congruence calculations, the absolute constants and the source attribution. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exponential size in the prescribed girth, a perfect matching of marked edges and invertibility on the full circle with primitive determinant and port cofactor. |
| argument | [Argument](#argument) | Cyclic layers with a finite two-group, switching two distant matching edges, congruences modulo four and eight and quantitative bounds on the circle. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Reduction through two-groups with exponential size and the numerical version of the edge replacement. |
| support | [C2930](Yin_C_A2930_v1.md#decision-reviewed-cubic-template) | Earlier construction with a primitive pair of polynomials. |
| dependency | [C2856](Yin_C_A2856_v1.md#decision-reviewed-nine-terms) | Freeness of the two integer matrices and row sum estimate before reduction. |
| support | [Mor15](../literature/pdf/Mor15.pdf#page=92) | Attribution of the Sanov generators and the two domains in Exercises 4.9, 4–5. |
| dependency | [C2664](Yin_C_A2664_v1.md#decision-reviewed-modular-witness) | Induction for the augmentation ideal in a finite group of prime power order. |
| dependency | [C2426](Yin_C_A2426_v1.md#decision-reviewed-torus-laws) | One-variable logarithmic circle integral for the bound on root products. |
| review | [R2944](../audits/reviews/Yin_R_A2944_v1.md#finding) | Independent review of the entire statement and argument, including the graph after the switch, the inverse estimates and the attribution to Morris. |
