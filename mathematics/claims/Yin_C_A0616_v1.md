---
author: Yin
---
# Choosing among many translations in one layer of a fixed integral word matrix

A delegated researcher for Yin developed this project deduction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S25](../strategies/Yin_S_A0025.md#trace-loss-for-layered-matrices).
The [two cyclic coordinates of C599](Yin_C_A0599_v1.md#statement) implement one binary switch at each layer of a permutation.
Here the same inner coordinate used for reading an address also forms a sum of many translations.
Conjugating this sum by a diagonal unitary and subtracting selects just the requested translation at each address.
Thus each layer can implement a block of binary switches, saving a factor of order \(\log\log n\) in the general trace loss.

## Statement

For a discrete group \(G\) use left convolution and the group trace summed on the matrix diagonal.
For \(A\in M_k(\mathbb ZG)\), \(k\ge1\), write
\[
   b_A(u)=\operatorname{Tr}_G\mathbf1_{(0,u]}(|A|),\qquad
   L(A)=\int_0^1 b_A(u)\,\frac{du}{u}.
\]
This is the negative logarithmic integral in the [omitted-zero convention](../tasks/Yin_T_A0006_v2.md#contract).
Use either [size convention of C482](Yin_C_A0482_v1.md#statement).

* If each row and each column has sum of absolute coefficients at most three, take \(n=k\).
* For a linear circuit computing \(A\) with \(s\) gates, take \(n=2k+3s\).
  Each gate adds at most two signed left translates of inputs or earlier gate values.
  Final outputs can repeat inputs or gate values.

Put \(d=\max(1,\lceil\log_2 n\rceil)\), \(D=2^d\), \(P(a)=2^{\lceil\log_2 a\rceil}\) for positive integers \(a\), and set
\[
 \begin{split}
    b&=\lceil\log_2(d+1)\rceil,\qquad
    m=2^b,\qquad t=\lceil(2d-1)/b\rceil,\\
    M&=P(2\max(d,m,t)),\qquad J=P(t),\qquad H=4DMJ.
 \end{split}
\]
There are fixed positive integers \(r,l\) and a single \(Y\in M_l(\mathbb Z F_r)\), with \(F_r\) free on \(r\) letters, such that for every input there is an \(r\)-marked group on which
\[
       b_Y(u)\ge H^{-1}b_A(u)\quad(u>0),\qquad
       L(Y)\ge H^{-1}L(A),\qquad H\le 384nd^2/b.                    \tag{1}
\]
Both spectral quantities for \(Y\) refer to its evaluation.
The construction allows singular matrices and uses groups with torsion.

Here is the more general layer assertion for the same template.
Allow arbitrary positive integers \(n,m,t\) with \(d,D,M,J,H\) defined as above from them.
Index the \(D\) coordinates by \(V=\mathbb F_2^d\).
Suppose \(B\in M_D(\mathbb ZG)\) satisfies \(b_B(u)\ge b_A(u)\) for every \(u>0\) and
\[
          B=\sum_{\alpha=1}^5 L_{\alpha,t-1}\cdots L_{\alpha,0}.     \tag{2}
\]
Each \(L_{\alpha,j}\) has a list \(a_{\alpha,j,v}\in V\), \(0\le v<m\), a function \(f_{\alpha,j}:V\to\{0,\ldots,m-1\}\) and weights \(\delta_{\alpha,j}(x)\in\{0\}\cup\{\pm g:g\in G\}\).
It sends the column at \(x\) to \(x+a_{\alpha,j,f_{\alpha,j}(x)}\) with left multiplier \(\delta_{\alpha,j}(x)\).
The choices can vary independently and the destination map need not be injective.
Then both spectral inequalities of (1) hold with
\[
                       H\le64nt\max(d,m,t).                          \tag{3}
\]

Across all discrete groups, individual determinant class for every square integral matrix is equivalent to an absolute bound
\[
                        L(A)\le Cnd^2/b                              \tag{4}
\]
for the two size conventions, or just for the first one.
It also implies \(L(A)\le C'nt\max(d,m,t)\) under (2) and the stated spectral comparison.
Unbounded ratios in either necessary estimate give a positive injective integral Gram matrix of determinant zero over a finitely generated group.
The existence of the bounds and the possibility of loss \(O(nd)\) for general permutations remain open here.

## Argument

### Grouping binary switches

Apply the [gate and copy reduction of C482](Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column), including identity padding and coloring.
It gives a sum of five weighted permutations on \(D\) coordinates with the required comparison of positive counts.
For each permutation use the [routing in C482](Yin_C_A0482_v1.md#permutations-and-the-number-of-steps) by \(2d-1\) successive binary switches, each changing at most one specified bit.
Group consecutive switches in blocks of \(b\), allowing a shorter last block.
The displacement of each input through a block lies in the span of at most \(b\) specified basis vectors.
List this span in \(m=2^b\) places, allowing repetitions, and select one index for each displacement.
Put the input weights in the first block and use unit weights in the others.
This proves (2) with the parameters of (1), including zero summands by zero input weights.
We work from now on with the general (2).

### Selecting one summand in each column

Use the [data group \(K_d\) of C482](Yin_C_A0482_v1.md#representing-the-coordinates-and-the-diagonal-operations), its central involution \(z\), the projection \(p=(I-z)/2\) and the coordinate projections \(p_x\) summing to \(p\).
The group element \(X(a)\) acts by translation by \(a\) on this corner.
Over \(G\times K_d\) the resulting copy \(\Phi\) of \(M_D(\mathcal N(G))\) has trace equal to the summed matrix trace divided by \(2D\).
All subgroup inclusions below preserve spectral measures by right-coset decomposition.

Use the inner positions
\[
                  i_j=\frac{M}{2J}j,\qquad 0\le j<J.
\]
They are distinct integers strictly below \(M/2\), since \(M\ge2J\) and both numbers are powers of two.
For each color use an array indexed by \(0\le i,v<M\).
Suppress the color in formulas.
At row \(i_j\), \(j<t\), use the given list \(a_{j,v}\) for \(v<m\), with arbitrary extra vectors for \(m\le v<M\).
Denote the extended vectors by \(a_{i,v}'\) and put \(f_{i_j}'=f_j\).
Fill all other rows with arbitrary such data, keeping \(f_i'(x)<m\).

Start with \(K_d\times G\times F(c_x:x\in V)\), the last factor free.
Take a semidirect product with a free group on generators \(s_{\alpha,i,v}\), one for every color and array position.
Each generator centralizes \(K_d\times G\) and acts by
\[
        s_{i,v}c_xs_{i,v}^{-1}
          =z^{\mathbf1_{\{f_i'(x)=v\}}}c_{x+a_{i,v}'}.              \tag{5}
\]
This gives an automorphism for each generator.
Indeed the images of the free generators commute with \(K_d\times G\), and the permutation of their indices can be inverted, multiplying by the same central signs at the corresponding preimages.
No compatibility among these automorphisms is required for an action of the free group.
Put
\[
         g_{i,v}=X(a_{i,v}')s_{i,v},\qquad C=\sum_x p_xc_x .
\]
The entire array of \(g_{\alpha,i,v}\) freely generates a subgroup mapping isomorphically to the free group on the \(s_{\alpha,i,v}\) by the semidirect product quotient.
It centralizes \(z\) and intersects \(\langle z\rangle\) trivially.

For \(i=i_j\), \(j<t\), write \(T_j=\sum_{v=0}^{M-2-i}g_{i,v}\).
This range contains \(0,\ldots,m-1\) because \(i<M/2\) and \(m\le M/2\).
By (5) and \(g_{i,v}p_xg_{i,v}^{-1}=p_{x+a_{i,v}'}\),
\[
               C^*g_{i,v}C p_x
                   =(-1)^{\mathbf1_{\{f_j(x)=v\}}}g_{i,v}p_x .
\]
Consequently, with the indicated order of multiplication,
\[
 \begin{split}
         D_j'&=\sum_x p_x s_{i,f_j(x)}^{-1}\delta_j(x),\\
         \tfrac12(pT_j-C^*T_jC)D_j'
           &=\left(\sum_x g_{i,f_j(x)}p_x\right)D_j'
             =\Phi(L_j).                                             \tag{6}
 \end{split}
\]
The first equality uses centrality of \(z\), and the second uses commutation of the correcting labels with all data projections.
In particular all extra summands disappear, even when some vectors coincide.

### All the sums on two cyclic coordinates

First, in the data group adjoin two stable letters \(w,h\) that shift the row and column of the free arrays under conjugation, respectively.
For each color and with both indices taken modulo \(M\), require
\[
            w g_{i,v} w^{-1}=g_{i+1,v},\qquad
            h g_{i,v} h^{-1}=g_{i,v+1}.
\]
Both permutations of the free basis extend to automorphisms of its subgroup times \(\langle z\rangle\), fixing \(z\).
The successive HNN extensions embed their bases by the [normal-form input of C377 v3](Yin_C_A0377_v3.md#normal-form-source).
Thus \(g_{i,v}=w^ih^vg_{0,0}h^{-v}w^{-i}\) without any need for \(w,h\) to commute.

We use the [two cyclic coordinates of C599](Yin_C_A0599_v1.md#two-cyclic-coordinates-and-the-product-formula) as a separate direct factor after all extensions of the data group.
Recall its central element \(\zeta\) of order \(M\), \(q=(I-\zeta^{M/2})/2\), the coordinate projections \(E_i,F_j\) in \(q\), and the inner and outer shifts \(S_1,S_2\).
On \(E_i F_j\) the two commuting labels \(U_1,U_2\) act as \(\zeta^i,\zeta^{Mj/J}\).
All \(E_iF_j\) have trace \(1/(2MJ)\).
The eigenvalues of \(\zeta\) on \(q\) are primitive, so
\[
          P_*=q\,\pi_{\ker(U_1^2-U_2)}
             =\sum_{j=0}^{J-1} (E_{i_j}+E_{i_j+M/2}) F_j .           \tag{7}
\]
Indeed the congruence \(2i\equiv Mj/J\pmod M\) has just these two solutions.
The first one will determine when to change from \(w^{-1}\) to \(h^{-1}\).

All formulas now use group labels, rational coefficients, arithmetic, adjoints and relative inverses in the affiliated algebra.
For example \(\pi_{\ker T}=I-T^\dagger T\), and we use \(q\) as identity in its corner.
Put \(S=S_1\) and form
\[
 \begin{split}
         A_1&=\big(q-(q-E_0)S w^{-1}(q-P_*)\big)^\dagger E_0,\\
         A_2&=\big(q-(q-E_0)S h^{-1}\big)^\dagger(q-E_0)S P_* A_1 .
 \end{split}                                                         \tag{8}
\]
Both subtracted shifts have \(M\)-th power zero because they vanish on crossing back to the initial position.
Their geometric sums therefore compute the relative inverses in (8) on \(q\).
On \(F_j\) the first sum reaches \(i_j\) and stops there, since \(q-P_*\) acts before the shift.
The factor \(P_*\) selects just this last position and the next shift goes to \(i_j+1<M\).
Thus
\[
         A_2F_j=
           \sum_{v=0}^{M-2-i_j}
             S^{i_j+1+v} E_0 F_j\,h^{-v}w^{-i_j}.                    \tag{9}
\]
This includes \(i_j=0\) and \(M=2\).
As \(g_{0,0}\) commutes with the separate cyclic factor, orthogonality of the different inner positions gives
\[
     A_2^*g_{0,0}A_2 F_j
       = E_0 F_j\sum_{v=0}^{M-2-i_j}w^{i_j}h^v g_{0,0}h^{-v}w^{-i_j}
       = E_0 F_j T_j \qquad(j<t).                                    \tag{10}
\]
Different outer coordinates also stay orthogonal.
There is a single marked \(g_{0,0}\) per color.
The sums in (7), (9) and (10) evaluate fixed expressions and do not enter their lengths.

### The remaining operations and the trace

On \(pE_0\) use the [address formula of C599](Yin_C_A0599_v1.md#data-coordinates-and-the-layers) and [its arbitrary lists at the layers](Yin_C_A0599_v1.md#arbitrary-group-labels-at-the-different-layers).
Here the lists over \(x\) for \(C\) and \(D_j'\) have labels commuting with \(K_d\).
For zeros and signs in \(D_j'\), take half the sum of two identical group labels for a nonzero entry, absorbing the sign in \(z\), and use \(1,z\) for a zero.
The [free lists of C482](Yin_C_A0482_v1.md#reading-a-list-of-group-elements-by-binary-addresses) use one common address word and one stable letter per list.
All these extensions apply after adjoining \(w,h\).
The common word is computed on \(E_0\) using \(d\le M\) steps of the inner coordinate as in C599 (3) and (5).
For each of the two stable letters needed at a varying layer of a color, C599 (6) selects its value at \(F_j\) on \(E_0\), padding unused layers by identities.
This uses that all these letters commute with \(z\) and \(J\) divides \(M\).
The selection there uses the original kernel of \(U_1-U_2\), independently of (7).
All additional group extensions for these operations precede the direct product with the cyclic factor.

Substitute (10) and the diagonal expressions into (6).
This realizes the layers on \(pE_0F_j\) for \(j<t\) with a fixed number of operations and marked group elements.
The same inner coordinate can be used in each formula since each resulting operator is supported on \(E_0\) on both sides.
The coefficients at the outer positions act on the data and inner factors and commute with \(S_2\).
Apply the [product formula of C599 (5)](Yin_C_A0599_v1.md#two-cyclic-coordinates-and-the-product-formula) in the outer coordinate with \(t\le J\), and sum the five products.
By (2) the result, extended by zero, is
\[
             Z=E_0F_0\Phi(B),\qquad
             b_Z(u)=\frac{b_B(u)}{4DMJ}.                            \tag{11}
\]
The trace factors come from the separate cyclic factor and the data matrix units.
The expression for \(Z\) has fixed length because the variable powers in the product and address formulas of C599 are supplied as single marked group elements.

Use the [graph comparison of C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) for this rational expression.
Clearing denominators in the graph equations before adjoining the coordinate row selecting the output gives a fixed rectangular integral word matrix whose positive count at \(u/\sqrt{1+u^2}\) dominates \(b_Z(u)\).
Pad by zeros to a square matrix \(Y\) and pass to the subgroup generated by the marked elements.
Monotonicity, (11) and nonnegative integration prove both spectral comparisons.
Since \(D\le2n\), \(M\le4\max(d,m,t)\) and \(J\le2t\), we have (3).
In the grouped construction \(b\le d\), \(m\le2d\), \(t\le2d\) and \(t\le3d/b\).
These give (1).

Finally the [fixed-template implication and divergence argument of C482](Yin_C_A0482_v1.md#the-logarithmic-consequence) apply to this same \(Y\) for all parameters.
Individual finiteness forces a uniform bound on \(L(Y)\), giving (4) and the estimate under (2).
Conversely the first size convention suffices for individual finiteness by the gate and copy reduction, since any integral matrix admits a finite circuit.
If either ratio is unbounded, the corresponding \(L(Y)\) are unbounded, so that same argument supplies a positive injective integral Gram matrix with divergent negative logarithm.

## Current assessment

[Selected decision](#decision-reviewed-grouped-translations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T14:16 |
| status | open |
| reason | The conjugation and the two geometric sums give the proposed layer selection. The complete comparison and its uniformity consequences await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both size conventions, arbitrary layers in (2), the trace estimates, the equivalence and the consequence of unbounded ratios. |
| argument | [Argument](#argument) | Grouping, conjugation, simultaneous sums, fixed expression, positive counts and logarithmic consequences. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit reduction, coloring, binary routing, data coordinates, free addressing and passage from unbounded logarithms of one template to an injective Gram matrix. |
| dependency | [C377 v3](Yin_C_A0377_v3.md#normal-form-source) | HNN base inclusions for the two permutations of a free basis fixing the central involution. |
| dependency | [C599](Yin_C_A0599_v1.md#decision-reviewed-cyclic-coordinates) | Cyclic coordinates and traces, common address word, varying lists of group elements and ordered products. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Fixed rational graph equations, integral output construction and positive singular comparison. |

### Decision reviewed-grouped-translations

| Field | Value |
| --- | --- |
| date | 2026-12-14T14:31 |
| status | proved |
| reason | The two sums on the inner coordinate give all labels required at each outer position. The central signs select one per input, including at a repeated displacement. Grouping consecutive switches gives the asserted savings for both size conventions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both size conventions, arbitrary layers in (2), the trace estimates, the equivalence and the consequence of unbounded ratios. |
| argument | [Argument](#argument) | Grouping, conjugation, simultaneous sums, fixed expression, positive counts and logarithmic consequences. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit reduction, coloring, binary routing, data coordinates, free addressing and passage from unbounded logarithms of one template to an injective Gram matrix. |
| dependency | [C377 v3](Yin_C_A0377_v3.md#normal-form-source) | HNN base inclusions for the two permutations of a free basis fixing the central involution. |
| dependency | [C599](Yin_C_A0599_v1.md#decision-reviewed-cyclic-coordinates) | Cyclic coordinates and traces, common address word, varying lists of group elements and ordered products. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Fixed rational graph equations, integral output construction and positive singular comparison. |
| review | [Independent finding R566](../audits/reviews/Yin_R_A0566_v1.md#finding) | All of (1)–(11), group extensions, selection, the two positions of the clock, trace, constants and unrestricted implications for logarithmic integrals. |
