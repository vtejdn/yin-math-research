---
author: Yin
---

# First returns and exact singular value thresholds in torsion-free groups

On 16 December 2026 UTC I investigated the use of the [two cyclic coordinates of C599](Yin_C_A0599_v1.md#two-cyclic-coordinates-and-the-product-formula) with the [independent projections of C491](Yin_C_A0491_v1.md#a-bit-and-its-two-directions) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S25](../strategies/Yin_S_A0025.md#route).
A first return detects one marker on an orbit even though the shift has infinite order.
During the inner product calculation one can move the outer coordinate backwards to identify its index.
A final product of diagonal contractions removes the threshold change in the earlier torsion-free comparison.

## Statement

Assume failure of [complex strong Atiyah for torsion-free groups](../tasks/Yin_T_A0001_v1.md#contract).
For a torsion-free group \(G\) and \(A\in M_k(\mathbb ZG)\) use left convolution, the canonical group trace summed on matrix diagonals, and
\[
 b_A(u)=\operatorname{tr}\mathbf 1_{(0,u]}(|A|),\qquad
 L(A)=\int_0^1 b_A(u)\,\frac{du}{u}.
\]
Use either [size convention of C482](Yin_C_A0482_v1.md#statement).
For sums of absolute coefficients at most three in each row and each column take \(n=k\).
For a linear circuit of \(s\) gates adding at most two signed group translates per gate take \(n=2k+3s\), allowing the zero and copy operations specified there.
Put \(d=\max(1,\lceil\log_2 n\rceil)\) and \(D=2^d\).

There is one fixed square integral word matrix \(Y\) such that at some torsion-free marking, depending on \(G,A,n\) but independent of \(u\),
\[
        b_Y(u)\ge\frac{b_A(u)}{16D\,t\max(d,t)}\qquad(u>0),
                   \qquad t=2d-1 .                                  \tag{1}
\]
The same estimate holds for any \(t\ge1\) when the following representation is available.
Some \(D\)-square matrix \(A'\) over \(\mathbb ZG\) with \(b_{A'}(u)\ge b_A(u)\) at all thresholds has the form
\[
   A'=\sum_{l=1}^5 L_{l,t-1}\cdots L_{l,0},\qquad
       L_{l,j}=\Delta_{l,j,0}+ X(a_{l,j})\Delta_{l,j,1}.             \tag{2}
\]
Here the index set is \(\mathbb F_2^d\), \(X(a)\) translates by a single coordinate vector \(a\), and each diagonal entry is zero or a signed element of \(G\).
Both diagonals can be nonzero at the same input.
When only the first term is wanted, take any coordinate vector and set the second diagonal to zero.
Thus \(t=1\) gives a loss of at most \(32nd\).

In particular, under the stated failure assumption, individual determinant class throughout torsion-free groups is equivalent to a uniform bound \(L(A)\le Cnd^2\) under either convention, and implies the corresponding bound \(C n t\max(d,t)\) for (2).
For the first convention alone, equivalence means that a uniform bound on its restricted inputs already implies individual determinant class for all inputs.
Unbounded ratios in any of these necessary bounds give an injective positive integral Gram matrix of determinant zero over a finitely generated torsion-free group.

The [power calculation below](#one-position-per-period) also works without the circuit.
For any two fixed scalar rational regular expressions \(f,Q\) on torsion-free groups and an arbitrary integer \(b\ge1\), one fixed rational regular expression in a torsion-free extension has positive singular count at least
\[
               \frac1{4b}\, b_{[Q,\, fQ,\,\ldots,\,f^{b-1}Q]}(u)
                            \qquad(u>0),                             \tag{3}
\]
when \(f,Q\) are bounded at the input.
The same is true with any fixed conjugation-stable coefficient field in place of the rationals, using its coefficients in the output.
A regular expression uses group elements, coefficients, sums, products, adjoints and relative inverses in the affiliated algebra.
Extension of groups preserves the measures on the original subgroup by right coset decomposition.

## One position per period

By [C491](Yin_C_A0491_v1.md#argument) choose a torsion-free group \(P\) with a projection \(p\) of trace \(1/2\) given by one fixed rational expression over \(\mathbb QP\).
We first describe an identity for any projection \(p_0\) and infinite-order group element \(V\) with \(p_i=V^i p_0 V^{-i}\) commuting and \(p_m=p_0\) for some positive integer \(m\).
Write
\[
     R=p_0 V(1-(1-p_0)V)^\dagger p_0,\qquad
     \Pi=p_0\wedge \pi_{\ker(R-V^m p_0)} .                          \tag{4}
\]
The symbol \({}^\dagger\) denotes the relative inverse.
Then
\[
                       \Pi=p_0\prod_{i=1}^{m-1}(1-p_i).             \tag{5}
\]
In particular only one label is needed for \(V^m\).

To prove this, partition by the commuting projections according to the number \(k\) of marked positions among the \(m\) positions, counting with multiplicity.
These sectors reduce \(V,p_0\).
On \(k=0\) both sides of (5) vanish.
On \(k>0\), \((1-p_0)V\) is nilpotent of order at most \(m\), since every cycle reaches a marked position.
The geometric sum in (4) consequently takes each marked pattern to its next marked pattern by the corresponding positive power of \(V\).
After \(k\) returns this advances \(m\) steps on the marked subspace, even for patterns of shorter period.
Also \(V^m\) commutes with the return map.
Thus on that subspace
\[
                             (V^{-m}R)^k=V^{m(1-k)} .
\]
For \(k>1\) the right hand side has no fixed vector, since a nonzero power of \(V\) has infinite orbits in the regular representation.
For \(k=1\) the first return is exactly \(V^m\).
This gives (5) on every sector.

For \(m\) independent copies of \(P\), rotate the sites by an infinite cyclic generator.
Apply (4) to the projection in the first site.
Thus the pattern with a one followed by \(m-1\) zeros is available as a fixed expression, of trace \(2^{-m}\).
For the desired period \(b\), take \(m=\max(1,\lceil\log_2 b\rceil)\).
Use \(b\) independent rows of \(m\) sites each, with one infinite cyclic generator \(V\) rotating the columns simultaneously and another \(S\) rotating the rows, in
\[
                         P^{bm}\rtimes\mathbb Z^2.
\]
Use the preceding pattern in the first row as the row mark \(p'_0\), and let \(p'_i=S^i p'_0 S^{-i}\).
These marks are independent with probability \(\delta=2^{-m}\), where \(1/(2b)\le\delta\le1/b\).
Use (4) again with \(S,p'_0,b\) to obtain the projection \(E_0\) selecting the unique marked row at zero.
It has
\[
                 \tau E_0=\delta(1-\delta)^{b-1}\ge1/(4b).          \tag{6}
\]
Indeed \(x(1-x)^{b-1}\) is increasing on \([0,1/b]\) by differentiation, and \((1-1/(2b))^{b-1}\ge1-(b-1)/(2b)\).

The projections \(E_i=S^iE_0 S^{-i}\), \(0\le i<b\), are pairwise orthogonal and \(E_b=E_0\).
Their sum \(e\) commutes with \(S\) and \(E_0\).
We need no fixed expression for \(e\).
Use the resulting group as a separate direct factor, commuting with \(f,Q\).
The fixed expression
\[
                  E_0\big(1-(1-E_{b-1})S^{-1}f\big)^\dagger Q
\]
on \(e\) is \(\sum_{j=0}^{b-1} E_0 S^{-j} f^j Q\).
Indeed the shift dies at the deleted row so that the geometric expansion ends at power \(b-1\).
On the complementary sector the expression is zero since \(E_0\) is zero there.
Multiplication by the adjoint eliminates the cross terms by orthogonality, giving the product of \(E_0\) with the row times its adjoint.
By polar decomposition, product trace and (6) this proves (3).
All groups used here are torsion-free by the normal subgroup and quotient.

## Ordered products and varying lists

We state the calculation on the reducing sector of the marks just constructed, of period \(b\) with shift \(S\).
Allow affiliated matrix entries.
If \(W\) preserves the positions in the sense of commuting with each \(E_i\), and
\[
                     E_0 S^{-i} W S^i E_0=E_0 W_i
\]
on the starting corner for \(0\le i<b\), with each \(W_i\) acting there, then for \(1\le a\le b\)
\[
      E_0 S^{-(a-1)} W\big(1-(1-E_0)S W\big)^\dagger E_0
                          = E_0 W_{a-1}\cdots W_0 .                 \tag{7}
\]
Here \(W,S\) reduce the chosen sector, and the same formula works if \(S\) has a further action on other factors while advancing the same positions.
The proof of [C599 (5)](Yin_C_A0599_v1.md#two-cyclic-coordinates-and-the-product-formula) uses only the cut at the first position.
The shifted operator on this sector has \(b\)-th power zero, so its geometric inverse works also in the affiliated algebra.
Only power \(a-1\) survives after the final selection, giving (7).
The varying power of the shift is a single group label.

Take independent factors of periods \(M=\max(d,t)\) and \(t\), with shifts \(S,T\), initial projections \(E_0,F_0\) and positions \(E_i,F_j\), respectively.
Use the joint reducing sector with exactly one row marked in each factor.
For any list of \(t\) group labels \(u_j\) in a torsion-free data group we can realize
\[
                       E_0\sum_{j=0}^{t-1}F_j u_j                  \tag{8}
\]
there by a fixed expression in an extension.
For \(u_j=s^{-j}v s^j\) use (7) on the first factor with shift \(S T^{-1}\), length \(a=t\le M\) and
\[
                              W=s(1-F_0+v F_0).
\]
Here \(s,v\) commute with the two factors.
On starting outer position \(j\), the conjugated instructions are \(s\) except at step \(j\), where the instruction is \(sv\), since the outer position is being decreased.
The product in (7) is \(s^{t-j}v s^j\) there.
Multiplying on the left by the label \(s^{-t}\) gives (8).
In particular no comparison of the two indices as a separate projection is needed.

For arbitrary \(u_j\), take a direct product of the data group with the free group on \(a_0,\ldots,a_{t-1}\).
Use (8) for the lists \(a_j\) and \(u_j a_j\) separately, then multiply the second result by the adjoint of the first.
Both lists freely generate their respective subgroups by projection to the free factor.
For each list use an HNN extension implementing its cyclic permutation as in [C599](Yin_C_A0599_v1.md#arbitrary-group-labels-at-the-different-layers).
The base embeds, and all these groups are torsion-free by [the normal form argument of C491](Yin_C_A0491_v1.md#argument).
Make the extensions in the data group before taking the two independent direct factors.
This allows any fixed number of lists, including arbitrary elements of earlier data groups.

## A contraction on each side

Use the [two free projections and independent sites in C491](Yin_C_A0491_v1.md#a-bit-and-its-two-directions).
At one site the projections \(p,q\) in the two free copies give
\[
  r=2p-1,\qquad s=2q-1,\qquad B=(s-rsr)/2,\qquad
  U=\operatorname{sgn}B,\qquad D_0=p+|B|(1-p).
\]
Here \(B\) is a self-adjoint contraction with zero kernel, \(|B|\) commutes with \(p\), and \(U\) interchanges \(p\) and \(1-p\).
In particular \(D_0\) is a positive contraction of full support.
We use the two actual rational expressions
\[
         F=Bp+B^{-1}(1-p)=D_0 U D_0^{-1},\qquad
                        D_0^2=p+B^2(1-p).                          \tag{9}
\]
The first is (2) of C491.
Using the second will allow us to avoid any cutoff on \(|B|\).

Take \(d\) commuting copies, rotated by an infinite cyclic generator \(\sigma\), in the data group and take a direct product with \(G\).
Write \(p_i,B_i,U_i,F^{(i)}\) for the corresponding operators at bit \(i\), starting with bit zero, and set
\[
                      D_*=\prod_{i=0}^{d-1}(D_0)_i .
\]
Thus \(D_*\) is an injective positive contraction.
On the whole algebra, the \(2^d\) bit projections and the flips \(U_i\) give matrix units exactly as in C491.
Indeed, writing \(p_*\) for the all-zero pattern and \(U^x=\prod_i U_i^{x_i}\), the matrix units are \(U^x p_* U^y\), whose diagonal sum is the identity.
Each bit has trace \(1/2\), so the diagonal units have trace \(1/D\).
Together with \(G\) this gives a copy \(\Phi\) of \(M_D(M_G)\) with trace multiplied by \(1/D\).
Here \(M_G\) is the group von Neumann algebra of \(G\).
Replacing \(U_i\) by \(F^{(i)}\) in the coordinate translations conjugates them by \(D_*\), in the ring of affiliated operators.
All the diagonals with entries from \(\mathbb ZG\) commute with \(D_*\).

We describe a fixed expression for these weighted layers on the initial inner position \(E_0\) and all relevant outer positions.
All list extensions in this paragraph precede those for (8).
Let \(K\) be the group on the \(d\) sites with rotation \(\sigma\).
Take the direct product with \(G\), an independent infinite cyclic group generated by \(z\), and a free group on \(a_0,a_1,x\).
Use \(p_i\) for bit one and put
\[
           V=a_0(1-p_0)+a_1p_0,\qquad
           W=(V\sigma)^d\sigma^{-d},\qquad C=W x W^* .
\]
Then \(W=\sum_y e_y w_y\), with \(e_y\) the projection for a bit string \(y\) and \(w_y\) the positive word of length \(d\) on the two letters with this sequence of bits.
Indeed the product consists of the \(d\) successive conjugates of \(V\).
As in [C491](Yin_C_A0491_v1.md#a-sequence-of-instructions), for any list \(g_y\in G\times\langle z\rangle\) we may adjoin a stable letter \(h\) commuting with \(K\times\langle z\rangle\) such that
\[
                   h C h^{-1} C^*=\sum_y e_y g_y .
\]
The free words \(w_y x w_y^{-1}\) and their left multiples by the \(g_y\) give the two free bases for the prescribed isomorphism by projection to the free factor and the free word test.
Both subgroups commute with and have trivial intersection with the group to be fixed.

For a signed diagonal entry \(\epsilon_y g'_y\) with \(\epsilon_y\in\{0,1,-1\}\) and \(g'_y\in G\), subtract two such lists.
Use entries \(z g'_y,g'_y\) for sign one, the reverse pair for sign minus one, and identical entries for zero.
Multiplying the difference by \((z-1)^{-1}\) gives the prescribed diagonal since \(z\) has infinite order.
The varying labels \(h\) for each of the two lists can be read separately by (8) at the \(t\) outer positions.
The common \(W\) on \(E_0\) is given by (7) for shift \(S\) with the repeated instruction \(V\sigma\), length \(d\le M\), and the correcting label \(\sigma^{-d}\).
The same construction with repeated instruction \((D_0)_0^2\sigma\) gives \(D_*^2\) there by (9).
To obtain the required \(F^{(i)}\) for the coordinate vector at one outer position, read \(\sigma^i\) by another instance of (8) and conjugate \(F^{(0)}\) by it on \(E_0\).
These operations use a fixed number of lists, independently of \(d,t\), since there are five colors and two diagonal terms per color.
The labels read successively can vary with the color and layer.

On \(E_0 F_j\) the resulting instruction is \(D_*\Phi(L_{l,j})D_*^{-1}\) for each color \(l\).
In (7) use the outer shift \(T\), length \(t\), and these instructions on the reducing sector with the inner position \(E_0\).
They preserve the outer positions and the transported entries there have just been computed.
On \(E_0 F_0\) the sum of the five resulting products is \(D_*\Phi(A')D_*^{-1}\).
Multiplication on the right by the expression for \(D_*^2\) gives
\[
                         E_0 F_0 D_*\,\Phi(A')\,D_* .              \tag{10}
\]
One can sandwich the whole expression by \(E_0F_0\).
All uses of relative inverses agree with restriction to the reducing sectors at the relevant step.
The two sector projections for one row mark each commute with all the position tests, shifts and data labels.
In the outer application the chosen inner position also reduces the computed instructions by the endpoint factors in (7)–(8).
The resulting (10) is bounded even when the intermediate operators are unbounded.

For a bounded matrix \(A_1\) and injective positive contraction \(D_1\) in a finite tracial algebra of compatible size, \(D_1 A_1\) has the same kernel as \(A_1\) and satisfies \(A_1^*D_1^2 A_1\le A_1^* A_1\).
Thus its positive count at every threshold is at least that of \(A_1\) by [the subspace comparison in C448 (4)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold), subtracting equal nullities.
Taking adjoints gives the same assertion on the right, since polar decomposition identifies the positive counts of a matrix and its adjoint.
Apply both to (10) before multiplying by the position projections.
By the product trace and (6), the positive singular count of (10) is at least \(b_{A'}(u)/(16D M t)\).
In particular no threshold dilation occurs.
A fixed rational regular expression gives a fixed square integral word matrix with at least as large positive counts by [C516 (1)](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension), using the finite graph system and padding by zero rows or columns.
All variable powers of individual group elements in the expressions were supplied as individual labels.
Passing to the subgroup generated by the marking preserves the trace calculation and torsion-freeness.
This proves the claim for (2).

## General circuits

The [reduction and coloring of C482](Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column) and its [binary routing](Yin_C_A0482_v1.md#permutations-and-the-number-of-steps) give (2) with \(t=2d-1\).
Each layer switches selected pairs differing at a single specified bit.
The initial weights are placed in the rightmost layer as in [C599](Yin_C_A0599_v1.md#data-coordinates-and-the-layers).
For \(d=1\) this uses just one layer.
This proves (1).

Integrating the counts gives
\[
                    L(A)\le16D\,t\max(d,t)L(Y).
\]
For \(t=2d-1\) the multiplier is at most \(128 n d^2\).
Under the half projection hypothesis, [C448](Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) turns unbounded negative integrals for a fixed integral template on torsion-free markings into one integral example with divergent negative integral over a finitely generated torsion-free group.
Use the [injective reduction in C461](Yin_C_A0461_v1.md#statement) for the indicated Gram matrix.
Conversely every input has a finite circuit and therefore also a three-term realization with at least its positive counts at every threshold.
Thus finiteness follows even from the bound restricted to the first size convention.
This proves the equivalences.

## Current assessment

[Selected decision](#decision-reviewed-first-returns)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:19 |
| status | open |
| reason | The two applications of the first return identity should give one usable position per period without a finite subgroup. Check the conjugations during the simultaneous shifts, the full-support correction by the square of a contraction, and the threshold with zero omitted. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditional torsion-free simulation (1)–(3), both size conventions, thresholds and consequences for individual determinant class. |
| argument | [Returns](#one-position-per-period) | First returns at (4)–(5), the mass (6), the two permutations and the power row in (3). |
| argument | [Products](#ordered-products-and-varying-lists) | Affiliated products on a reducing corner and reading lists by simultaneous shifts, (7)–(8). |
| argument | [Contractions](#a-contraction-on-each-side) | Bit similarity, diagonal and layer implementation, the square correction (9), (10) and the threshold comparison. |
| argument | [Circuits](#general-circuits) | Routing, the integration bound and injective consequence. |
| dependency | [C491](Yin_C_A0491_v1.md#argument) | Half projection, [similarity](Yin_C_A0491_v1.md#a-bit-and-its-two-directions), HNN extensions and [lists fixing the sites](Yin_C_A0491_v1.md#a-sequence-of-instructions). |
| dependency | [C599](Yin_C_A0599_v1.md#two-cyclic-coordinates-and-the-product-formula) | The ordered product calculation, [free bases for lists](Yin_C_A0599_v1.md#arbitrary-group-labels-at-the-different-layers) and [layered weights](Yin_C_A0599_v1.md#data-coordinates-and-the-layers), independently of the finite cyclic group there. |
| dependency | [C482](Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column) | Circuit size and singular count, five colors and [one-bit switches](Yin_C_A0482_v1.md#permutations-and-the-number-of-steps). |
| dependency | [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Finite integral graph realization without requiring invertible auxiliary equations. |
| dependency | [C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Spectral comparison (4) and [torsion-free passage from unbounded losses](Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) in the presence of the half projection. |
| dependency | [C461](Yin_C_A0461_v1.md#statement) | Injective reduction preserving the torsion-free class. |

### Decision reviewed-first-returns

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:30 |
| status | proved |
| reason | The exact one-marker condition uses the nonzero powers of the infinite-order shift. A second use realizes the position of trace at least one quarter of the reciprocal period. Correcting by the square of the similarity gives the count at the original threshold. The entire torsion-free construction assumes failure of strong Atiyah. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditional torsion-free simulation (1)–(3), both size conventions, thresholds and consequences for individual determinant class. |
| argument | [Returns](#one-position-per-period) | First returns at (4)–(5), the mass (6), the two permutations and the power row in (3). |
| argument | [Products](#ordered-products-and-varying-lists) | Affiliated products on a reducing corner and reading lists by simultaneous shifts, (7)–(8). |
| argument | [Contractions](#a-contraction-on-each-side) | Bit similarity, diagonal and layer implementation, the square correction (9), (10) and the threshold comparison. |
| argument | [Circuits](#general-circuits) | Routing, the integration bound and injective consequence. |
| dependency | [C491](Yin_C_A0491_v1.md#argument) | Half projection, [similarity](Yin_C_A0491_v1.md#a-bit-and-its-two-directions), HNN extensions and [lists fixing the sites](Yin_C_A0491_v1.md#a-sequence-of-instructions). |
| dependency | [C599](Yin_C_A0599_v1.md#two-cyclic-coordinates-and-the-product-formula) | The ordered product calculation, [free bases for lists](Yin_C_A0599_v1.md#arbitrary-group-labels-at-the-different-layers) and [layered weights](Yin_C_A0599_v1.md#data-coordinates-and-the-layers), independently of the finite cyclic group there. |
| dependency | [C482](Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column) | Circuit size and singular count, five colors and [one-bit switches](Yin_C_A0482_v1.md#permutations-and-the-number-of-steps). |
| dependency | [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Finite integral graph realization without requiring invertible auxiliary equations. |
| dependency | [C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Spectral comparison (4) and [torsion-free passage from unbounded losses](Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) in the presence of the half projection. |
| dependency | [C461](Yin_C_A0461_v1.md#statement) | Injective reduction preserving the torsion-free class. |
| review | [R686](../audits/reviews/Yin_R_A0686_v1.md#finding) | Independent review of all sectors in (4)–(6), the transported lists, the contraction estimate, thresholds and consequences of (1)–(3). |
