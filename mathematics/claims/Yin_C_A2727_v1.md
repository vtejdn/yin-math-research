---
author: Yin
---

# Logarithmic displacement for every commensurated set

For A0006 v2 on S49, [C2726](Yin_C_A2726_v1.md#trees) uses the positions along a tree path to obtain a logarithmic weight.
The same weight works for every commensurated subset, including when there is no such ordering.
One can also take the first displacement from the set and the logarithmic factor from an unrelated affine Hilbert space action.

On 31 December 2026 UTC a delegated strategy researcher for Yin found the obstruction to ordering lamps and the proof by projecting onto the boundary columns and twisting by a second representation.
The responsible main researcher had considered twisting both crossing spaces and here uses the single projection argument, adding independent displacements and rescaling.

## Statement

### Two displacements

Let \(G\) be a discrete group acting on a set \(Y\).
Take \(D\subset Y\) with \(d(g)=|D\mathbin{\triangle}gD|<\infty\) for each \(g\).
For \(A\in M_{m,k}(\mathbb C G)\) of positive dimensions let \(S\) be the union of its supports, \(P\) its kernel projection in left convolution and \(p_g=\|P_g\|_{\rm HS}^2\) the sum of the squared moduli of the matrix coefficients at \(g\).
Use the regular trace summed on matrix diagonals.
Use the finite set and matrix of [C2726](Yin_C_A2726_v1.md#two-lists-of-masses),
\[
 B=\bigcup_{s,t\in S}(D\setminus s^{-1}t D),\qquad b=|B|,\qquad
 X=\bigoplus_i E_{H_i}(J_i P J_i^*).
\]
Here \(H_i\) is the stabilizer of a chosen point \(o_i\) of each orbit meeting \(B\).
Stack \(r_y^{-1}I_k\) for \(r_y o_i=y\) over its part \(B_i\) of \(B\) to form \(J_i\).
Use the entrywise trace preserving subgroup expectations, the omitted-zero count \(b_X(v)=\mathrm t\mathbf1_{(0,v]}(X)\) and \(L_-(X)=\int_0^1 b_X(v)\,dv/v\).
Put \(M=\sum_g d(g)p_g\) and \(b_0=\max(1,b)\).

For any affine isometric action on a real Hilbert space and point \(\xi\), put \(w(g)=\|g\xi-\xi\|\) and \(V=\sum_g w(g)p_g\).
Then \(M\le kb/2\) and \(V\) is bounded in terms of \(m,k\), the number of group terms across all entries of \(A\) and the maximum \(w\) on their positions, using zero for an empty list.
The following bounds hold for \(a>0,\ 0<v\le1\):
\[
       \sum_g d(g)(1-e^{-a w(g)^2})p_g
        \le b_X(v)+\frac{2b}{v}\sum_g(1-e^{-a w(g)^2})p_g .             \tag{1}
\]
In particular
\[
 \begin{split}
      \sum_g d(g)\log(1+w(g)^2)p_g
          &\le 2L_-(X)+8V+2M\log b_0,\\
      \sum_g d(g)\log(1+d(g))p_g
          &\le 2L_-(X)+(4+\log b_0) M.                                \tag{2}
 \end{split}
\]

### The torsion-free questions

On all torsion-free groups, bounding either sum in (2) for integral \(A\) is equivalent to the corresponding assertion of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
For the first sum test all choices of the second action and point.
For the individual assertion require finiteness on every input.
For uniformity bound \(m,k,\|A\|_{\ell^1}\) and the displacements \(d\) and, when used, \(w\) on \(S\).
Effective bounds transfer.
On the class of finitely presented torsion-free groups these statements hold with finitely generated \(H_i\) for the individual tests, and arbitrary \(H_i\) for the uniform ones.

For every torsion-free elementary amenable \(G\) and integral \(A\) there is the unconditional bound
\[
   L_-(X)\le
      \sum_i \left(q_i\log q_i+
         2q_i\max(m+1,k)\log\big(q_i(\|A\|_{\ell^1}+q_i)\big)\right),
                    \qquad q_i=k|B_i|.                                \tag{3}
\]
For locally indicable \(G\) there is a computable bound \(C\log(2+\max|A_{ij}(g)|)\) with \(C\) depending only on \(m,k,b\) and the term count, again taking an empty maximum as zero.

## Argument

### Retain only the boundary columns

Let \(\rho\) be the permutation representation and \(Q\) the projection onto \(D\) in the site coordinate, repeated in every matrix coordinate.
In the representation \(\Phi(g)=\lambda(g)\otimes\rho(g)\) of [C1372](Yin_C_A1372_v1.md#joint-input-and-output-spaces), write
\[
             \widetilde P=\Phi(P),\qquad Z=\widetilde P I_B^*,
               \qquad R=\pi_{\overline{\operatorname{ran} Z}},
\]
where \(I_B\) restricts to \(B\).
Use the group trace summed on matrix and site diagonals, also denoted by \(\mathrm t\).
By the [boundary compression in C2726](Yin_C_A2726_v1.md#comparing-the-positive-spectrum), \(Z^*Z\) is unitarily conjugate to \(X\).
Thus \(R\) has trace at most \(kb\).
The projection \(\widetilde P-R\) is onto \(\ker\Phi(A)\cap\ker I_B\), by taking the orthogonal complement of the boundary columns in the kernel.

If \(x\) belongs to that intersection, the outputs of \(Qx\) and \((I-Q)x\) under \(\Phi(A)\) are supported in disjoint sets of sites.
Indeed \(s y=t y'\) with \(y\in D,\ y'\notin D,\ s,t\in S\) forces \(y\in B\), where \(x\) vanishes.
The two outputs sum to zero, so both vanish.
The intersection therefore reduces \(Q\), giving
\[
             [Q,\widetilde P]=[Q,R],\qquad
             d(g)p_g=\|[Q,R_g]\|_{\rm HS}^2\le\|R_g\|_{\rm HS}^2.        \tag{4}
\]
Here \(R_g\) is the group Fourier coefficient on the site and matrix coordinates.
For the equality, \(P_g\otimes\rho(g)\) crosses the cut precisely on the sites whose membership changes, numbering \(d(g)\).
The inequality keeps only the two off-diagonal blocks of \(R_g\).
Parseval is applied on the group coordinate and then summed over the site and matrix entries.
In particular
\(M=\|[Q,R]\|_2^2\le kb/2\), since the commutator has rank at most \(2\mathrm t(R)\) and norm at most \(1/2\) by using the off-diagonal blocks of the unitary \(2R-I\).

For \(V\), apply [C1238 (6)](Yin_C_A1238_v1.md#displacements-and-a-fourier-bound) to each entry of the contraction \(P=I-A^\dagger A\) with the indicated displacement.
It bounds the first moment by the sum of letter displacements with computable multiplicities from the expression, independent of coefficient sizes.
The countable case of that argument suffices on the subgroup generated by \(S\) using [right cosets](Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates), since the Fourier coefficients vanish outside that subgroup.
Thus the sum over \(k^2\) entries gives the asserted bound.

### Changing just the group coordinate

For \(a>0\) take a unitary representation \(\sigma\) with a unit vector \(e\) such that
\(\langle \sigma(g)e,e\rangle=e^{-a w(g)^2}\).
The [exponential Gram construction of C1238](Yin_C_A1238_v1.md#displacements-and-a-fourier-bound) applies with parameter \(\sqrt{2a}\) on the orbit of \(\xi\).
The Gram forms there use only finite subsets, so arbitrary cardinalities are allowed.

Twist the group coordinate by \(\Psi(g)=\lambda(g)\otimes\sigma(g)\), leaving all previous coordinates unchanged.
As for \(\Phi\), conjugating by \(\sigma(h)\) at group site \(h\) gives a normal representation preserving projections and closed ranges.
Let \(J_e\) insert the vector \(e\) in the extra factor, with the appropriate copies on input and output.
Put \(C=(I-\Psi(R))J_e\) on the original output.
This is a contraction.
We have
\[
 \begin{split}
 \|C R\|_2^2
       &=\sum_g (1-e^{-a w(g)^2})\|R_g\|_{\rm HS}^2,\\
 \|C Z\|_2^2
       &\le\|J_e Z-\Psi(Z)J_e\|_2^2
        =2b\sum_g(1-e^{-a w(g)^2})p_g .                              \tag{5}
 \end{split}
\]
Indeed \(J_e^*\Psi(R)J_e\) has coefficients \(e^{-a w(g)^2}R_g\) by the identity column of the diagonal representation.
It has finite squared norm, and its trace pairing with \(R\) gives the first equality after subtraction from \(\mathrm t(R)\).
For the second, \(\Psi(R)\Psi(Z)=\Psi(Z)\), so the second term of the difference is killed by \(I-\Psi(R)\).
The two inserted vectors at \(g\) differ by \(e-\sigma(g)e\), and \(\|Z_g\|_{\rm HS}^2=b p_g\) since the \(b\) site columns of \(\rho(g)I_B^*\) are orthonormal.
All rectangular squared norms are computed on the input by the Gram product.
They do not require a finite trace for the identity on the new factor.

Split \(R\) into the spectral projections of \(ZZ^*\) on \((0,v]\) and \((v,\infty)\).
The first has trace \(b_X(v)\) by polar decomposition, and the second is at most \(ZZ^*/v\).
Thus
\(\|C R\|_2^2\le b_X(v)+\|C Z\|_2^2/v\).
Use (4) and (5) to obtain (1).

### Integration

In (1) take \(v=\sqrt t,\ a=t/b_0^2\), and integrate against \(dt/t\) for \(0<t<1\).
Use nonnegative integration and, for \(x\ge0\),
\[
 \int_0^1(1-e^{-tx})\,\frac{dt}{t}\ge\log(1+x),\qquad
 \int_0^1(1-e^{-tx})\,\frac{dt}{t^{3/2}}\le4\sqrt x .
\]
The first bound uses \(1-e^{-u}\ge u/(1+u)\), the second uses \(\min(1,tx)\) and can extend the integral to infinity.
The first term on the right of (1) integrates to \(2L_-(X)\), while the second costs at most \(8V\).
The resulting logarithm on the left has argument \(1+w(g)^2/b_0^2\).
Replacing that argument by \(1+w(g)^2\) costs at most \(2M\log b_0\).

Now use the affine action with displacement \(\sqrt{d(g)}\).
Its orthogonal part is \(\rho\) on real \(\ell^2(Y)\) and its translation part is \(\mathbf1_{gD}-\mathbf1_D\), satisfying the cocycle identity by subtraction, with base point zero.
Take \(a=t/b_0\) instead.
Using \(1-e^{-u}\le u\) gives cost at most \(4M\) for the second term on the right after integration.
The replacement in the logarithm costs at most \(M\log b_0\), proving (2).

### Classes of groups

For the forward implications use [C2711](Yin_C_A2711_v1.md#the-torsion-free-questions) on each block of \(X\) as in [C2726](Yin_C_A2726_v1.md#applying-the-two-tests).
One has \(b\le2|S|^2\max_{s\in S}d(s)\) since \(d\) is symmetric and subadditive.
The number of letters is bounded by the coefficient sum for integral inputs, and the bound on \(V\) uses only the other indicated data.
The individual and uniform conditions on stabilizers in the finitely presented assertion are those of C2711.
Conversely the first test includes the second by the preceding affine action.
For the directed edges of a tree, \(d(g)\) equals twice the distance used in C2726 (2).
That test is sufficient in reverse even on a line, including for the finitely presented case.

For (3) the amalgams of finitely many copies of \(G\) over \(H_i\) in C2711 map onto \(G\) by the identity on each copy.
Their kernels are free.
Indeed on the Bass–Serre tree they have trivial vertex stabilizers by injectivity on every conjugate of a vertex group, and there is no edge inversion.
Use the [tree argument in C377 v4](Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank) through freeness only, without any conclusion of finite index or finite rank.
This extension is torsion-free since its kernel and quotient are.
Thus [Linnell, Theorem 1.3, p. 562](../audits/literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) gives a division ring between its complex group ring and affiliated ring.
Here we use the accepted division ring conclusion for a free normal subgroup with elementary amenable quotient.
Elimination over that division ring gives integer regular ranks, since multiplication by affiliated units preserves rank.
This applies also to one copy.
The integral determinant bound holds for the free kernel after taking its free product with \(\mathbb Z\) by [C693](Yin_C_A0693_v1.md#free-groups-and-finite-index).
Apply the [amenable quotient case of C695](Yin_C_A0695_v1.md#products-and-coset-actions) and restrict to the amalgam.

For the \(i\)-th block, [C2711 (2)](Yin_C_A2711_v1.md#a-finite-comparison) therefore costs at most \(q_i\log q_i\) plus twice the negative logarithmic integral of the integral test there.
That test has \(q_i(m+1)\) rows, \(q_i k\) columns and total coefficient sum \(q_i(\|A\|_{\ell^1}+q_i)\).
After zero padding, the negative part of the logarithm costs at most the positive part by the sign just obtained.
Using the order times the logarithm of the coefficient sum gives (3).

For a locally indicable group, start from the positive identity and multiply on the left and right by \(J_i P\) and its adjoint.
Take the subgroup expectation.
This is a fixed positive construction in [C1597 (2)](Yin_C_A1597_v1.md#statement), using \(P=I-A^\dagger A\) and the coefficients as integer parameters.
That estimate gives the claimed computable logarithmic bound after summing and maximizing over the finitely many patterns of the indicated sizes.

### Failure of ordering by input sites

The proof of (2) also covers cases where the path ordering used for trees is unavailable.
Take the torsion-free solvable group \(\mathbb Z^{(\mathbb Z)}\rtimes\mathbb Z\) with the shift.
It acts on \(\mathbb Z\times\{0,1\}\) by
\[
             (a,n)(j,\epsilon)=(j+n,\epsilon+a_{j+n}\bmod 2).
\]
Indeed the base coordinate of the product with \((b,m)\) on the right is \(a+b_{\cdot-n}\).
The base and quotient are torsion-free abelian.
For \(D=\mathbb Z\times\{0\}\), \(d(g)\) counts twice the number of odd lamps.
With the identity, the unit lamp \(u\) at zero and the shift \(t\) as labels, \(B\) contains \((0,0)\).
Every \((j,1)\) reaches it under \(ut^{-j}\) with displacement two.
Thus an input weight bounded by a fixed function of the displacement whenever the output lands in \(B\) must be bounded on all outside sites.
Simultaneous flips at arbitrarily many sites cannot then give the increasing weights on crossings used for a tree.

## Current assessment

[Selected decision](#decision-reviewed-mixed-displacements)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T10:42 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Mixed and identical displacements for commensurated sets, original torsion-free equivalences, elementary amenable and locally indicable estimates. |
| argument | [Argument](#argument) | Compressing the solution columns at the boundary, a second representation, integration, the stabilizer tests, classes with uniform bounds and the lamp example. |
| dependency | [C158 v3](Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | Restriction of the first moment bound to the countable support subgroup. |
| dependency | [C1372](Yin_C_A1372_v1.md#decision-reviewed-joint-cuts) | The diagonal representation, trace and Fourier calculations. |
| dependency | [C1238](Yin_C_A1238_v1.md#decision-reviewed-coset-scales) | Exponential Gram representation and an effective first moment for affine isometric displacement. |
| dependency | [C2726](Yin_C_A2726_v1.md#decision-reviewed-boundary-entropy) | The finite boundary, compression by stabilizers, and the reverse test on a line. |
| dependency | [C2711](Yin_C_A2711_v1.md#decision-reviewed-amalgam-support) | Conditional expectation estimates at integral ranks and the class-wide implication. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Trivial vertex stabilizers of the folding kernel and the free-action implication. |
| dependency | [Lin93, Theorem 1.3](../audits/literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) | The division ring for torsion-free extensions of free groups by elementary amenable groups. |
| dependency | [C693](Yin_C_A0693_v1.md#decision-reviewed-free-products) | The integral determinant bound on free groups. |
| dependency | [C695](Yin_C_A0695_v1.md#decision-reviewed-amenable-edges) | Passing this bound with a free factor through amenable quotients. |
| dependency | [C1597](Yin_C_A1597_v1.md#decision-reviewed-positive-expectations) | Logarithmic bound for fixed positive constructions in the locally indicable case. |

### Decision reviewed-mixed-displacements

| Field | Value |
| --- | --- |
| date | 2026-12-31T10:50 |
| status | proved |
| reason | The boundary columns suffice after a second unitary representation. The independent check confirms the two integrations, both class-wide equivalences and the unconditional estimates for the indicated integral inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Mixed and identical displacements for commensurated sets, original torsion-free equivalences, elementary amenable and locally indicable estimates. |
| argument | [Argument](#argument) | Compressing the solution columns at the boundary, a second representation, integration, the stabilizer tests, classes with uniform bounds and the lamp example. |
| dependency | [C158 v3](Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | Restriction of the first moment bound to the countable support subgroup. |
| dependency | [C1372](Yin_C_A1372_v1.md#decision-reviewed-joint-cuts) | The diagonal representation, trace and Fourier calculations. |
| dependency | [C1238](Yin_C_A1238_v1.md#decision-reviewed-coset-scales) | Exponential Gram representation and an effective first moment for affine isometric displacement. |
| dependency | [C2726](Yin_C_A2726_v1.md#decision-reviewed-boundary-entropy) | The finite boundary, compression by stabilizers, and the reverse test on a line. |
| dependency | [C2711](Yin_C_A2711_v1.md#decision-reviewed-amalgam-support) | Conditional expectation estimates at integral ranks and the class-wide implication. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Trivial vertex stabilizers of the folding kernel and the free-action implication. |
| dependency | [Lin93, Theorem 1.3](../audits/literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) | The division ring for torsion-free extensions of free groups by elementary amenable groups. |
| dependency | [C693](Yin_C_A0693_v1.md#decision-reviewed-free-products) | The integral determinant bound on free groups. |
| dependency | [C695](Yin_C_A0695_v1.md#decision-reviewed-amenable-edges) | Passing this bound with a free factor through amenable quotients. |
| dependency | [C1597](Yin_C_A1597_v1.md#decision-reviewed-positive-expectations) | Logarithmic bound for fixed positive constructions in the locally indicable case. |
| review | [R2712](../audits/reviews/Yin_R_A2712_v1.md#finding) | Full independent review including the stabilizer conventions, group classes and lamp example |
