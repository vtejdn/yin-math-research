---
author: Yin
---

# A finite inverse along expanding abelian quotients

For A0006 v2 on S49, [C2756](Yin_C_A2756_v1.md#the-restriction-identity) tests restriction to a copy of the group.
An expanding height restricts where a divergent example can occur.
We show that the affiliated inverse has only finitely many heights.
The proof counts the dimensions of finite solutions extending past a cut, including how those dimensions add when several operators are composed.

## Statement

### Hypotheses

Let \(G\) be a discrete group with an injective homomorphism \(\alpha:G\to G\) of index \(d\ge2\).
Use the data of C2756 (1), with \(q\ge d\).
Thus \(\Phi\) is restriction to \(\alpha(G)\) with representatives \(g_1,\ldots,g_d\) of the left cosets, followed by \(\alpha^{-1}\) on entries.
For a \(k\)-square matrix \(A\) over \(\mathbb ZG\) we have
\[
                        \Phi(A)\oplus I_r=L(D\oplus Q_q(A))R,          \tag{1}
\]
where \(Q_q(A)\) has \(q\) alternating factors \(A,A^*\), with \(A\) the rightmost, \(D\) is boundedly invertible and \(L,R\) and their inverses are over the group ring as in C2756.
In particular \(A\) is injective.
Use left convolution, regular probability trace summed on matrix diagonals, affiliated algebras \(U_G\) and
\[
                       b_X(s)=\mathrm t\mathbf1_{(0,s]}(|X|).
\]

Take a nonempty finite family of initial real characters \(\chi_0\) of \(G\), meaning homomorphisms to the additive reals, each admitting a sequence \(\chi_i\) starting there with
\[
                  \chi_{i+1}\alpha=\chi_i,\qquad
                  \chi_i(G)=a_i\mathbb Z,\quad a_i>0.                \tag{2}
\]
For a matrix \(X\) of finite support let \(w_i(X)\) be the largest absolute \(\chi_i\)-height of a label of \(X\), using zero for an empty support.
Put
\[
      c_i=\max(w_i(L),w_i(R)),\qquad u_i=\max_j|\chi_i(g_j)|,
      \qquad
      M=\sum_{i\ge0}\big((q-1)w_i(A)+2c_i+2u_{i+1}\big).              \tag{3}
\]
Assume that \(M\) is finite for each sequence, with the constants in (2)–(3) computed separately for each.

### Finite support over the kernel

Let \(H\) be the intersection of the kernels of the initial characters.
Take \(F\) consisting of one representative per left \(H\)-coset satisfying \(|\chi_0(g)|\le M\) for each initial character with its own bound.
There are finitely many such cosets by discreteness of the images and the definition of \(H\).
Then
\[
                     A^{-1}\in M_k\Big(\sum_{f\in F} f U_H\Big).      \tag{4}
\]
No division ring hypothesis on any group is required.

Use the positive compression of \(A^*A\) to \(F H\) in these coordinates,
\[
                 B=(\mathbb E_H(f^{-1}A^*A f'))_{f,f'\in F},
\]
where \(\mathbb E_H\) is Fourier restriction to \(H\).
This is an injective \(k|F|\)-square over \(\mathbb ZH\).
For \(s>0\),
\[
         b_A(s)\le b_B(\sqrt{|F|}\,\|A\|s),\qquad
         b_B(s)\le 2 |F| b_A(\sqrt{2s}).                              \tag{5}
\]
In particular the logarithmic integral of \(A\) with zero omitted diverges to \(-\infty\) exactly when that of \(B\) does.

If \(G\) maps onto \(\mathbb Z^n\), \(n\ge1\), and \(\alpha\) induces on that quotient an integer matrix \(T\) all of whose eigenvalues have modulus greater than one, we can take \(H\) to be the kernel of this map.
In particular for \(G=K\rtimes\mathbb Z\) and a height multiplied by any integer of absolute value at least two we obtain a finite test over \(K\).
The action on \(K\) need not be trivial.

## Argument

### Finite columns and their dimensions

Fix a character \(\chi\) as in (2), and write \(K=\ker\chi\) and \(a>0\) for the generator of the image.
Work with columns over the ring \(S_\chi\) of finite sums of \(g U_K\) in \(U_G\).
It is a ring by normality and a direct sum over distinct heights.
For independence make a finite column \(z\) of coefficients over \(U_K\) bounded by a common right multiplier \((I+z^*z)^{-1/2}\) in that ring and use disjointness of Fourier supports.
The multiplier is invertible in \(U_K\).
Choosing representatives identifies the columns in a finite interval of heights with a finite free right \(U_K\)-module.
All matrices over the group ring have finite propagation in these coordinates with displacement at most their width.

Measure the dimension of a finitely generated right submodule of such columns by \(a\) times the summed \(K\)-trace of its range projection.
These dimensions are additive for maps and their kernels by polar decomposition, with the same statement for sums and intersections by the addition map.
Indeed all finite matrices over \(U_K\) have relative inverses giving the algebraic image and kernel projections, as in C398.
Every calculation on finitely many generators takes place in finitely many heights.
In what follows a finite submodule means a finitely generated one, and a finite column has finite support in height with arbitrary affiliated coefficients on its slots.
For an arbitrary submodule take the supremum of dimensions of finitely generated submodules.
This preserves monotonicity and gives zero only on the zero module.
Right translation by any group element preserves the dimension, as it permutes the height slots and applies a trace-preserving conjugation on \(U_K\) with changes of representatives by units.
It shifts the heights by the character of that element.

### Finite solutions for almost all right sides in dimension

For an injective square \(X\) of size \(p\) over the group ring let \(V=S_\chi^p\), and define
\[
             m_\chi(X)=\sup_E\big(\dim E-\dim(E\cap X V)\big),        \tag{6}
\]
over finitely generated submodules of \(V\).
Here and below \(\dim\) uses the weight \(a\).
If \(E\le E'\) are two such modules, the increase in intersection dimension is at most \(\dim E'-\dim E\).
Indeed pass from any finite submodule of \(E'\cap X V\) to its intersection with \(E\).
Consequently it suffices to take full finite intervals for \(E\).
For an interval with \(N\) consecutive slots, the middle \(N-2w_\chi(X)/a\) slots, if positive in number, map into it by \(X\).
The action is injective even on affiliated columns, by the affiliated inverse.
It follows that
\[
                           0\le m_\chi(X)\le2p w_\chi(X).             \tag{7}
\]
Adding a direct summand adds the corresponding \(m_\chi\), by the common increasing intervals.
Left and right multiplication by Laurent units, meaning invertible matrices over \(S_\chi\), leave (6) unchanged by transporting submodules and images.

For injective square matrices of the same size,
\[
                         m_\chi(YX)\ge m_\chi(Y)+m_\chi(X).           \tag{8}
\]
In (6) for \(YX\) take \(E+YF_0\) for two finite submodules \(E,F_0\).
For any finite submodule \(P\le(E+YF_0)\cap YX V\), project it modulo \(YF_0\).
Its image is contained in the image of \(E\cap YV\) and its kernel lies in \(Y(F_0\cap X V)\).
For the first bound, lift its finitely many generators to \(E\cap YV\) and include \(E\cap YF_0\) with these lifts.
Hence
\[
             \dim P\le\dim(E\cap YV)-\dim(E\cap YF_0)
                                  +\dim(F_0\cap X V),
\]
using injectivity of \(Y\) on the kernel term.
Subtract from \(\dim(E+YF_0)\) and take suprema to obtain (8).

### Restriction and the weights

For successive characters write \(\chi=\eta\alpha\), with image generators \(a_\chi,a_\eta\), and \(K_\chi,K_\eta\) their kernels.
Then \(\alpha(K_\chi)=K_\eta\cap\alpha(G)\), and
\[
           p_0=[K_\eta:\alpha(K_\chi)],\qquad
           p_0\,a_\chi/a_\eta=d .
\]
This follows by first taking the index of \(K_\eta\alpha(G)\) in \(G\) in the cyclic quotient.
The restricted coordinates \(v_j\) are identified with original coordinates by
\[
                          v\longmapsto\sum_{j=1}^d g_j\alpha(v_j).     \tag{9}
\]
This is an isomorphism of the finite-height column modules after restriction of scalars and renaming by \(\alpha\).
Indeed the cosets of \(\alpha(K_\chi)\) are represented uniquely by \(g_j\alpha(t_n)\) for representatives \(t_n\) of the \(\chi\)-heights.
Each original slot splits into \(p_0\) slots by the finite index expansion for affiliated operators of C399 v4.
The trace of a finite module projection is multiplied by \(p_0\) before weighting by \(a_\chi\) instead of \(a_\eta\), by the same coset matrix formula.
In particular the weighted dimension on the restricted side is \(d\) times the original one for any original submodule.
For the supremum definition every finite family in the restricted module is contained in the restriction of its finitely generated original span.

Consequently
\[
                        m_\chi(\Phi(X))=d\, m_\eta(X).                \tag{10}
\]
In computing (6) use on the restricted side the submodules corresponding to full intervals on the original side.
These are finite and cofinal, and (9) intertwines the two images, including the intersections in (6).
The representation also respects adjoints by the coset unitary.

Apply (8) and (10) to (1) and its adjoint, using that \(D,D^*,A,A^*\) are injective.
Together the two alternating products contain \(q\) copies each of \(A,A^*\).
With \(m_i=m_{\chi_i}(A)+m_{\chi_i}(A^*)\) this gives
\[
                              q m_i\le d m_{i+1}.
\]
By (7) and summability in (3), \(m_i\to0\).
Thus all \(m_i=0\) since \(q\ge d\).

### How far a finite solution can extend

For \(s\ge0\), let
\[
             f_\chi(X,s)=\dim\{u_{>s}:u\in V,\ (Xu)_{>0}=0\},        \tag{11}
\]
where the subscript keeps just the slots of height greater than the indicated number.
This is nonincreasing in \(s\), since further truncation is onto the smaller tail space.
Its value at zero is at most \(2p w_\chi(X)\).
Indeed \(X u_{>0}\) is supported in \((-w_\chi(X),w_\chi(X)]\), by the width on the lower side and \(X u_{>0}=-X u_{\le0}\) on the upper side.
Use injectivity of \(X\) on each finite submodule of these tails.

For \(m_\chi(X)=0\) we claim
\[
          f_\chi(YX,s)\ge f_\chi(X,s+w_\chi(Y))+f_\chi(Y,s+w_\chi(X)) .         \tag{12}
\]
On the space in (11) for \(YX\), send \(u_{>s}\) to \((Xu)_{>s+w_\chi(X)}\), which depends only on that tail.
For the kernel, take a finite column \(v\) with \((Xv)_{>0}=0\).
Choose \(h\) of height \(-w_\chi(Y)\).
Then \(X(vh)=(Xv)h\) has support at heights at most \(-w_\chi(Y)\), so \(YX(vh)\) has no positive part.
The tail \((vh)_{>s}=v_{>s+w_\chi(Y)}h\) therefore belongs to the domain of the map and is killed by it.
Right translation preserves dimension, so these tails contribute \(f_\chi(X,s+w_\chi(Y))\) to the kernel.
Take generators of any finite submodule in the target tail space for \(Y\) and lift them to finite columns \(v\) with \((Yv)_{>0}=0\).
Their span intersects \(XV\) in full dimension by (6).
A finite submodule of the intersection of codimension less than \(\epsilon\) in the span therefore produces all but at most \(\epsilon\) of the tested dimension after truncation.
Each of its generators has a finite preimage \(u\) under \(X\), so the produced tails belong to the image of the indicated map.
Combine the finite preimages in the tail space with any finite test in the kernel and use additivity of dimensions.
Taking suprema and letting \(\epsilon\) tend to zero proves (12).

For each \(i\) put \(f_i(s)=f_{\chi_i}(A,s)+f_{\chi_i}(A^*,s)\).
Peel off the rightmost factor in (12), always with (6) zero for that factor.
For a product of length \(l\) its contribution is evaluated at a cut increased by the width of the product of the other \(l-1\) factors, at most \((l-1)w_i(A)\).
For the remaining product the cut first increases by \(w_i(A)\) and then by at most \((l-2)w_i(A)\) in applying induction to that product.
Thus each factor can be counted at the common larger cut by monotonicity.
The alternating product and its adjoint together give
\[
 f_{\chi_i}(Q_q(A),s)+f_{\chi_i}(Q_q(A)^*,s)
                            \ge q f_i(s+(q-1)w_i(A)).                 \tag{13}
\]

### Passing a tail through the identity

For \(s\ge0\), (1) gives
\[
           f_{\chi_i}(Q_q(A),s+2c_i)\le f_{\chi_i}(\Phi(A),s).       \tag{14}
\]
Indeed for a finite column \(u\) with \(Q_q(A)u\) supported in heights at most zero, write \(R^{-1}(0,u)^{\mathsf T}\) in block column notation as \((v,z)^{\mathsf T}\).
By (1), \(\Phi(A)v\) and \(z\) are supported in heights at most \(c_i\).
Right translate \(v\) by an element of height \(-c_i\), possible since \(c_i\) is in the image.
This gives a test for the right side.
From the translated tail beyond \(s\) we recover \(v_{>s+c_i}\), and then \(u_{>s+2c_i}\) by multiplication by \(R\), since \(z\) has no tail there.
Thus on every finite family the dimension of the requested tails of \(u\) is bounded by the dimension of the corresponding translated tails, using trace preservation for the common right translation.
This proves (14).
Only the forward widths of \(L,R\) enter, since \(R^{-1}\) need only preserve finite support in height.
The same reasoning for the adjoint uses the widths of \(R^*,L^*\).

For restriction itself we have
\[
        f_{\chi_i}(\Phi(A),s+2u_{i+1})\le d f_{\chi_{i+1}}(A,s).     \tag{15}
\]
Put \(\chi=\chi_i,\ \eta=\chi_{i+1}\) and \(u'=u_{i+1}\).
By (9) every test for \(\Phi(A)\) has original output in heights at most \(u'\) for \(\eta\).
Right translate by height \(-u'\) for \(\eta\), giving a test for \(A\).
A restricted input coordinate of height greater than \(s+2u'\) has original height greater than \(s+u'\), by (9) and the definition of \(u'\).
Thus after undoing the translation the translated tail beyond \(s\) determines the required restricted tail.
More precisely, restrict the full original tail space for \(A\) to the conjugate of \(\alpha(K_\chi)\) by the inverse of the translating element.
This subgroup has index \(p_0\) in \(K_\eta\).
Undoing the translation identifies the actions up to this trace-preserving conjugation.
Taking the coordinates in (9) and dropping the unused slots are module maps after renaming by \(\alpha\).
The weighted dimension is therefore bounded by \(p_0 a_\chi/a_\eta=d\) times the dimension on the right before restriction, as claimed.

Combining (13)–(15) for both adjoints gives
\[
             q f_i(s+(q-1)w_i(A)+2c_i+2u_{i+1})
                                  \le d f_{i+1}(s).                   \tag{16}
\]
Put \(M_i\) equal to the sum in (3) starting at \(i\).
Then \(f_i(M_i)\le f_{i+1}(M_{i+1})\), whereas \(f_i(M_i)\le4k w_i(A)\to0\).
It follows that \(f_0(M)=0\).
Applying the argument also to the negatives of all the characters shows that every finite column \(v\) with \(Av\) at height zero is supported in \([-M,M]\).

### Returning to actual inverses

In (6) for \(X=A,\ \chi=\chi_0\), take \(E\) the entire height zero slot.
Its intersection with \(AV\) has full dimension since \(m_{\chi_0}(A)=0\).
By the two tail bounds this intersection is the image in height zero of the finite matrix on the interval \([-M,M]\) restricted to the kernel of all its output rows outside zero.
Only finitely many output rows occur.
This image is the range of a projection over \(U_{K_{\chi_0}}\), so full dimension gives the whole slot.
Solve for the identity columns there and use uniqueness of the affiliated inverse.
This gives (4) separately for each initial character with its own height interval.
Apply C1931 (2) to these finite lists of cosets, since every nonempty intersection has the same direction \(H\).
This gives (4) for the asserted \(F\).

### The compression and its two bounds

Let \(J\) insert the \(F\)-coordinates by \((v_f)_f\mapsto\sum_f f v_f\).
It is an isometry from the corresponding Hilbert spaces over \(H\) into those over \(G\), by the disjoint cosets.
On full \(G\) coordinates the same group-ring row has norm \(\sqrt{|F|}\).
The compression of \(A^*A\) by the isometry is \(B\).
Its form is strictly positive on nonzero vectors by injectivity of \(A\).
With \(C=(\mathbb E_H(f^{-1}A^*))_{f\in F}\) a block column of norm at most \(\|A\|\), (4) gives
\[
                               A^{-1}=J B^{-1} C .                    \tag{17}
\]
Indeed write \(A^{-1}=JZ\) over \(U_H\), and take the \(F\)-coordinates of \(A^*A JZ=A^*\).
The finite coefficient collection gives \(BZ=C\) by uniqueness of the coset expansion, without applying a bounded expectation to an unbounded operator.

For an affiliated product \(U X V\) with bounded exterior factors, the trace of the singular projection at or above \(t>0\) is at most that for \(X\) at or above \(t/(\|U\|\|V\|)\) when the exterior norms are nonzero.
Indeed the preimage by \(V\) of the strict low space of \(X\) has codimension at most that upper trace by polar decomposition.
There the output norm is strictly below \(t\) times the input norm on nonzero vectors, so this subspace meets the high spectral space of the product trivially.
One can first cap the high spectral interval at a finite endpoint and then use normality.
Equation (17) and the reciprocal singular laws of the injective squares give the first bound of (5).

For the second, on the spectral space of \(B\) through \(s\) the squared output norm under \(AJ\) is at most \(s\) times squared input norm.
Thus at least half the squared norm after the isometry lies in the spectral space of \(|A|\) through \(\sqrt{2s}\).
Compress this latter projection by the isometry.
Its summed \(H\)-trace is \(|F| b_A(\sqrt{2s})\) by the diagonal translates.
Compressing further by the first spectral projection cannot increase the trace, and gives at least half its dimension.
This proves (5), which gives the logarithm assertion by integration.

Finally use the coordinate characters of the free abelian quotient as initial characters.
For a row \(e\) of the identity use the rows \(e T^{-i}\) on the quotient.
These have rational entries and nonzero discrete images.
Their norms are summable by the eigenvalue hypothesis, since powers of each inverse Jordan block decay exponentially up to a polynomial.
This verifies (2)–(3) on the fixed finite sets of labels.

## Current assessment

[Selected decision](#decision-reviewed-height-tails)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T14:42 |
| status | open |
| reason | Both factors contribute width shifts in (12). The full proof, including the common cut in (13), is ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite support of the affiliated inverse over the common kernel for summable sequences of heights and the two spectral comparisons (5), including expanding abelian quotients. |
| argument | [Argument](#argument) | Weighted dimensions on finite columns, vanishing of the image deficit, propagation of finite solutions with both width shifts in (12), the two tails and the compression. |
| dependency | [C2756](Yin_C_A2756_v1.md#decision-reviewed-restriction-law) | Restriction setup (1), the coset unitary and injectivity. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | The algebraic images, kernels and relative inverses over affiliated algebras. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Coset matrices, affiliated expansion and trace scaling at finite index. |
| dependency | [C1931](Yin_C_A1931_v1.md#decision-reviewed-common-direction) | Equation (2) to pass from the individual finite sets of heights to the common kernel. |

### Decision reviewed-height-tails

| Field | Value |
| --- | --- |
| date | 2026-12-31T14:46 |
| status | proved |
| reason | The independent review verifies the shifted kernel injection in (12), the common cut in (13), weighted restriction and both spectral bounds. Both tail bounds make the full dimension at height zero an actual finite module surjectivity statement. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite support of the affiliated inverse over the common kernel for summable sequences of heights and the two spectral comparisons (5), including expanding abelian quotients. |
| argument | [Argument](#argument) | Weighted dimensions on finite columns, vanishing of the image deficit, propagation of finite solutions with both width shifts in (12), the two tails and the compression. |
| dependency | [C2756](Yin_C_A2756_v1.md#decision-reviewed-restriction-law) | Restriction setup (1), the coset unitary and injectivity. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | The algebraic images, kernels and relative inverses over affiliated algebras. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Coset matrices, affiliated expansion and trace scaling at finite index. |
| dependency | [C1931](Yin_C_A1931_v1.md#decision-reviewed-common-direction) | Equation (2) to pass from the individual finite sets of heights to the common kernel. |
| review | [R2744](../audits/reviews/Yin_R_A2744_v1.md#finding) | Full independent verification of this version, including every displacement in (12)–(16), the finite inverse and compression (5). |
