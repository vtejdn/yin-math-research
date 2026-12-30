---
author: Yin
---

# Recombining all interval equations by rational matrices without prescribing a mean

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) for Yin.
The scalar test [C2574](Yin_C_A2574_v1.md#statement) treated the first output with a bounded number of terms in a left fraction over any group.
Here both outputs can be mixed by matrices with rational operations at arbitrary fixed sizes.
The auxiliary subgroup may use the shift and the propagation letter.
A restriction on its intersection with the data group lets us read terms from the second equation separately.

## Statement

### A choice of the measured system

Use [C2571 through (6)](Yin_C_A2571_v1.md#one-interval-system), with the word equations of [C2574](Yin_C_A2574_v1.md#statement).
We specify the choices needed below.
Use left convolution with trace summed over matrix diagonals, and the ordinary Hilbert space norm \(\|\cdot\|_2\) on columns.
Denote by \(G'_j\) the group of ordinary and bit input marks at level \(j\) in its original group \(G_j\).
Let \(Y_j\) be the fixed measured system there.
Use the base free product of the \(G_j\)'s with the two infinite cyclic groups on \(u,z\).
In the multiple HNN extension \(H\), the letters \(t_{ji}\) identify \(u\) by conjugation with infinite order elements of the base outside the \(u\)-factor.
Let \(B\) be the amalgam with the free group on \(a,b_i\) identifying \(t_{ji}=a^j b_i a^{-j}\), \(j\ge0\), as in C2571.
The notation \(p(v)\) denotes the positive spectral projection of \(v+v^{-1}\).

Write the formal nonconstant monomials of \(Y_j\) as in C2574 with separate copied operands and fresh outputs in one-letter equations.
Use a fresh index \(i\) at each occurrence of a conjugation, used for both ends of that conjugation only.
For an ordinary letter \(q\) use \((q z) z^{-1}\), including for an inverse by taking \(q\) itself to be that inverse.
For a bit use
\[
                            p(w)=z p(z^{-1}wz)z^{-1}.
\]
Thus every nonconstant monomial starts in order of application by sending its copied operand \(v_0\) through
\[
                  v_1=t_{ji}^{-1}v_0,\qquad
                  v_2=u^{-1}v_1,\qquad v_3=t_{ji}v_2 .               \tag{1}
\]
The designated letter has \(t_{ji}u t_{ji}^{-1}=z\) for all \(j\).
Only \(v_3\) is used later.
All the new conjugation targets are of infinite order by free product normal form or conjugacy.
The number of letters per scale is fixed.
These choices therefore give the same measured input equations after elimination and preserve the conclusions of C2571 about the small singular values.

In the resulting system \(M_j=A+a^j D a^{-j}\) of size \(n\), put the terms involving \(b_i^{\pm1}\) in \(D\) and the other terms in \(A\).
In particular the first and third equations of (1) have the indicated output variable in \(A\) and the **negative** of the multiplier on the operand in \(a^j D a^{-j}\).
The second equation belongs entirely to \(A\).
Use the direct factor \(\Lambda=\mathbb Z\wr\mathbb Z\) with shift \(t\), and set \(M=B\times\Lambda\).
Write \(s\) for the bit of the origin lamp, \(s_l=t^{-l}s t^l\) and
\[
   E_j=(1-s_{-1})s_0\cdots s_{j-1}(1-s_j),\qquad
                    \sigma_j=\tau(E_j)=2^{-j-2}.
\]
For \(j\ge1\) set
\[
   D_j=a^j D a^{-j},\quad
   \Theta_j=\sum_{l=0}^j t^l a^{l-j},\quad
   \delta_j=(t^{-1}-a)\Theta_j=t^{-1}a^{-j}-t^j a .
\]

Take any nonzero \(y_0\in\ell^2(G'_j)^{\operatorname{size}(Y_j)}\) with \(\|Y_j y_0\|_2\le\epsilon\|y_0\|_2\) for sufficiently small fixed \(\epsilon>0\).
Let \(x\) be its lift with all copied and intermediate coordinates evaluated as above.
Use the following interval input, with juxtaposition of data vectors and lamp vectors denoting tensor product.
\[
                \zeta_j=(\xi,\eta)^{\mathsf T}
                    =(\Theta_j x E_j,\Theta_j D_j x E_j)^{\mathsf T}.  \tag{2}
\]
There are such vectors with relative measured output at most \(e^{-c P_j}\) for all sufficiently large \(j\), with \(P_j=2^{10^{10}(j+j_0)}\) as in C2571.
We allow all inputs in (2) satisfying the displayed fixed tolerance.

### The replacements

Take any countable locally indicable group \(K\) in a discrete overgroup of \(M\), with
\[
                          K\cap M=\langle a,u\rangle\times\Lambda.    \tag{3}
\]
In particular one can take the right side itself, or, in a larger group, its product with an independent locally indicable group.
For a variable input \((\xi,\eta)^{\mathsf T}\), form the two columns
\[
    O=\binom{(t^{-1}-a)\xi}{(t^{-1}-a)\eta},\qquad
    C=\binom{A\xi+\eta}{t^{-1}(\eta-D\xi)} .
\]
The measured output of C2571 (6) is \(s O+(1-s)C\).
Replace this combination by
\[
                              T=R O+Q C                              \tag{4}
\]
as a linear operator on the input, with \(R,Q\) bounded matrix evaluations of fixed regular expressions over \(\mathbb Q K\) having \(2n\) columns and the same number of rows.
Allow group elements, rational scalars, adjoints, blocks, arithmetic and affiliated relative inverses.
The formulas, including all rational constants, are fixed, but the labels, group and coefficients obtained by their evaluation can change with \(j\).
There is no uniform bound required on the norms of the final evaluations or any intermediate inverses.

Suppose (4) is injective.
There is a constant \(C_0>0\) depending just on the construction and the formulas such that, for all sufficiently large \(j\), every input in (2) satisfies
\[
        \|\zeta'-\zeta_j\|_2\le e^{-C_0 2^j}\|\zeta_j\|_2
       \quad\Longrightarrow\quad
        \|T\zeta'\|_2\ge e^{-C_0 2^j}\|\zeta_j\|_2 .                \tag{5}
\]
The perturbation may be in the full ambient Hilbert space.
There is no hypothesis on a conditional mean or on either coefficient matrix being injective.
In particular the replacement of \(s\) by a rational matrix \(R\) with \(Q=I-R\) is covered when the resulting system is injective.
The same is true of a rectangular recombination with that property.

The estimate concerns the specified interval inputs.
It excludes their transfer at the accuracy \(e^{-cP_j}\) by (4).
The other spectral bits in \(A\) stay unchanged, so (4) can still have entries outside the integral group ring.
The result makes no assertion that a different lifting of the inputs or a different formulation of the equations is excluded.

## Argument

### Recovering a large operand

The graph of the additional equations in the measured operators is bounded with a common bound, since the finite list of monomials is fixed and its operations use unitaries, projections and fixed scalars.
The auxiliary equations have a unique solution at each input.
Consequently \(M_j x\) equals \(Y_j y_0\) in the original rows and zero elsewhere.
The same graph argument as in C2571 transfers the singular subspace estimates.
Using (2), \(a^jD a^{-j}=D_j\), and the shifts of \(E_j\), the measured combination is zero except for \(t^j M_j x E_j\) in the first block, by [C2574 (1)](Yin_C_A2574_v1.md#statement).
This proves the assertion about the available accuracies by [C2571 (4)](Yin_C_A2571_v1.md#making-all-bit-inputs-conjugates-of-one-letter).
Put \(V=\sqrt{\sigma_j}\|x\|_2\).
Different shift positions in (2) are orthogonal, so
\[
           \sqrt{j+1}\, V\le\|\zeta_j\|_2
                        \le \sqrt{(j+1)(1+\|D\|^2)}\, V .              \tag{6}
\]

By the [copied operand argument in C2574](Yin_C_A2574_v1.md#word-coordinates-of-definite-size), there is an occurrence (1) with
\[
                           \|v_0\|_2\ge c_0\|x\|_2.
\]
Indeed the fixed scalar part of the measured equations together with the list of inputs to the nonconstant monomials has zero common kernel by injectivity of \(Y_j\).
It has a positive least singular value.
The small fixed tolerance and the bounded remaining operations thus give the assertion.
In particular \(v_0\) is a vector supported in \(G'_j\), with no preceding word applied.

### Three independent families of cosets

Write \(b=b_i\) and \(d=t_{ji}=a^j b a^{-j}\) for this occurrence.
Let \(\pi:M\to F(a,b_1,\ldots,b_l)\) kill the original HNN base and the lamps and shift, and send every stable letter to its specified word.
This is a homomorphism by the defining amalgam and HNN relations.
On \(K\cap M\) the image is \(\langle a\rangle\).
Thus sets in \(M\) with images in distinct right cosets of \(\langle a\rangle\) stay disjoint after left multiplication by \(K\).
Their closed coordinate subspaces remain orthogonal under every matrix over \(M_K\).
Indeed the \(K\)-saturations are unions of right \(K\)-cosets.
All other occurrences use different letters \(b_{i'}\), and the \(b_i\) in (1) disappears from the projected data after the third step since \(v_3=z^{-1}v_0\).
The use of bits of \(u\) does not affect the free projection because their Fourier supports are in \(\langle u\rangle\).

For
\[
                  g_1=b^{-1},\qquad g_2=b u^{-1}d^{-1},\qquad
                  g_3=d^{-1}
\]
we have in addition
\[
                              K\cap g_i G'_j g_i^{-1}=1
                                      \qquad(1\le i\le3).             \tag{7}
\]
To see this, \(\langle a,u\rangle\) is free on these letters and meets \(H\) just in \(\langle u\rangle\).
In the amalgam, a nonzero power of \(a\) lies outside the amalgamating subgroup by its exponent.
A nonzero power of \(u\) also lies outside it, by the retraction of \(H\) onto the free stable letters killing the base.
Thus an alternating word involving \(a\) stays outside \(H\) by the normal form.
This proves both assertions and also proves that the group on the right of (3) is locally indicable, since free groups and \(\Lambda\) are locally indicable and a nontrivial finitely generated subgroup of a product projects nontrivially somewhere.
For \(\Lambda\) use the shift projection or its abelian lamp kernel.

Since \(g_i\in H\), it suffices to exclude nontrivial powers \(u^m\) in each of the conjugate groups in (7).
For \(g_1,g_3\) the elements \(g_i^{-1}u^m g_i\) are \(z^m\) by the two stable-letter relations, and \(z^m\notin G'_j\).
For \(g_2\) one gets
\[
                            d u b^{-1} u^m b u^{-1} d^{-1}.
\]
It is reduced in the multiple HNN extension because \(j\ge1\) gives distinct letters \(d,b\), and \(u^m\notin\langle z\rangle\) precludes the middle pinch.
This proves (7).

Consequently for any one of these \(g_i\) the map
\[
        \ell^2(K)\otimes\ell^2(G'_j)\longrightarrow\ell^2(L),
                 \qquad \delta_c\otimes\delta_v\longmapsto
                                  \delta_{c g_i v}                  \tag{8}
\]
is an isometry, where \(L\) denotes the ambient group.
It intertwines all left operators over \(K\).
This permits a trace estimate on a single nonzero column, since the second tensor factor retains the entire operand \(v_0\).

### Extracting a nonzero column

Write \(e_1,e_2,e_3\) for the coordinate inclusions of the three rows of (1) into a single block of size \(n\), and \(R=[R_1\ R_2]\), \(Q=[Q_1\ Q_2]\).
The indices \(1,2,3\) on the \(e_i\) are local to the chosen occurrence.
The row and variable positions agree.
Abbreviate \(\Theta_j,\delta_j\) to \(\Theta,\delta\).
The only parts of (4) whose free projection can contain \(b\) are the following terms, where we also retain components that become free of \(b\) at an endpoint.
\[
\begin{split}
   &L_0\, d^{-1}v_0 E_j,\\
   &Q_2 e_1\, t^{-1}b^{-1}\Theta v_0 E_j,\\
   &Q_2 e_3\, t^{-1}b\Theta u^{-1}d^{-1} v_0 E_j ,\\
 L_0={}&(R_1 e_1-R_2 e_1)\delta +R_1 e_2\delta u^{-1}
                  +Q_1 e_2(\Theta u^{-1}-u^{-1}\Theta)
                  -Q_2 e_1 t^{-1}\Theta .
\end{split}                                                          \tag{9}
\]
The support description refers to the data before applying the \(K\) coefficients, or to the \(K\)-saturations afterwards.
Indeed the three entries of \(x\) here are \(v_1,v_2,v_3\), and those of \(D_j x\) are \(-v_1,0,-v_3\).
Thus the first closed output has zero in rows one and three and the commutator term in row two.
The second closed output gives the last term of \(L_0\), the two terms with \(b^{\pm1}\), and a term in \(v_3\) with no \(b\) in its free projection.
The open contributions from \(v_3\) also have no such \(b\).
Of the three intermediate variables only \(v_3\) is used outside these equations.
This gives (9).

Modulo a power of \(a\) on the left, the three lines in (9) have free words respectively
\[
            b^{-1}a^{-j},\qquad b^{-1}a^{l-j},\qquad
                   b a^l b^{-1}a^{-j},\qquad 0\le l\le j .           \tag{10}
\]
For the last two lines take \(l=j\).
Both words then occur separately from all other terms by free reduction and \(j\ge1\).
There are three possibilities.

* If \(Q_2 e_1\ne0\), the component at the second word for \(l=j\) is, under (8) at \(g_1\),
  \[
                          (Q_2 e_1)t^{j-1} E_j\otimes v_0 .
  \]
* If \(Q_2 e_3\ne0\), the third word for \(l=j\) gives the same formula with \(Q_2 e_3,g_2\).
* If both columns vanish, the first word gives \(L_0 E_j\otimes v_0\) under (8) at \(g_3\).
  In this case \(L_0\ne0\).
  Otherwise take only the following nonzero slots of an input column, applied to the identity vector.
  \[
               \xi=e_1\Theta+e_2\Theta u^{-1},\qquad
               \eta=-e_1\Theta .
  \]
  The copied operand is zero in this new input.
  Direct substitution gives zero output by the formula for \(L_0\), since the extra term in the third row of the second closed output has zero coefficient \(Q_2 e_3\).
  The column is nonzero by the distinct shift powers in \(\Theta\).
  This contradicts injectivity.

Thus in every case an orthogonal component of the result is
\[
                          S\, t^q E_j\otimes v_0                      \tag{11}
\]
with \(S\) a nonzero single column over \(M_K\) and \(q=j-1\) or zero.
Its formula has bounded size even as \(j\) grows.
Indeed
\[
                      \Theta=(1-(ta)^{j+1})(1-ta)^{-1}a^{-j},
\]
and the power words here are single substituted group labels.
The inverse exists in the affiliated algebra since \(ta\) has infinite order.
The evaluated sum is a bounded group polynomial at each \(j\).
There are finitely many formula choices across the three cases and the possible chosen operands.

### Singular values on the auxiliary subgroup

By [C1436](Yin_C_A1436_v1.md#statement) for the trivial normal subgroup, the regular closure of \(\mathbb Q K\) is a division ring.
Hence \(S\) has zero kernel, since a nonzero entry has an affiliated inverse.
By [C1597 (2)](Yin_C_A1597_v1.md#statement) applied to \(S^*S\), the negative logarithmic integral of \(S\) is bounded by a fixed constant.
Apply the same theorem to the Gram matrix of the relative inverse of \([R\ Q]\).
It bounds the positive logarithmic integral of \([R\ Q]\) by polar decomposition and reciprocation.
Fixed rational coefficients use integer operations and relative inverses of fixed nonzero integers.
These estimates are uniform over all the choices of marks.

Set \(N_j=\exp(c_1/\sigma_j)\) with \(c_1>0\) sufficiently large and fixed.
The trace of the spectral projection of \(|S|\) through \(N_j^{-1}\) and that of \(|[R\ Q]^*|\) strictly above \(N_j\) are each at most \(\sigma_j/4\) by the two integral estimates.
Let \(P\) be the complementary output projection for this second test.
Then \(\|P[R\ Q]\|\le N_j\).
The trace of the spectral projection of \(|P S|\) through \(N_j^{-1}\), **including zero**, is at most \(\sigma_j/2\).
Indeed the perturbation has rank at most \(\mathrm t(I-P)\), by intersecting the spectral space with its kernel and comparing dimensions as in [C448 (4)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold).

Since \(P\) is over \(K\), (11) remains separate after applying \(P\).
The vector \(t^q E_j\) is a partial isometry in \(M_K\) with range projection of trace \(\sigma_j\).
Pair that projection with \(|PS|^2\).
At least \(\sigma_j/2\) of its weight lies above \(N_j^{-2}\), giving
\[
           \|P T\zeta_j\|_2\ \ge\
           \|P S t^q E_j\|_2\,\|v_0\|_2
                     \ \ge\ c_0 V/(\sqrt2 N_j).
\]
The norm of the map with outputs \(O,C\) is bounded by a constant \(C_2\) independent of \(j\), since \(A,D\) are fixed finite formulas on group unitaries and projections.
Thus \(\|P T\|\le C_2 N_j\).
By (6) and \(\sigma_j=2^{-j-2}\), both
\[
               C_2 N_j e^{-C_0 2^j}\|\zeta_j\|_2,\qquad
                  e^{-C_0 2^j}\|\zeta_j\|_2
\]
are bounded by \(c_0 V/(2\sqrt2 N_j)\) for sufficiently large \(C_0\) and \(j\).
The triangle inequality now proves (5).

### Scope

I used the interval calculations and group normal forms of C2571 and C2574, the small mass estimate of C1597 and the [public discovery check](Yin_C_A2516_v1.md#argument).
The loss in (5) depends on the trace of the actual interval event.
The shift \(a\) is allowed in both coefficient matrices, so orthogonality of different powers of \(a\) is not used after applying them.
Instead the extra term of the second closed equation gives the distinct cosets in (10).
The proof uses the stated encoding with separate occurrences and does not apply to a new representation which shares their conjugation letters.

## Current assessment

[Selected decision](#decision-reviewed-matrix-intervals)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T19:10 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The stated interval encoding, arbitrary fixed rational matrix recombinations and the bound stable under full input perturbations, with no mean constraint. |
| argument | [Argument](#argument) | An exposed operand, the three group positions, isolation by the second closed equation, injectivity in the last case and logarithmic cutoffs. |
| dependency | [C2571](Yin_C_A2571_v1.md#decision-reviewed-single-modulus) | The measured systems, separate HNN letters, free product normal form and the propagation and boundary equations. |
| dependency | [C2574](Yin_C_A2574_v1.md#decision-reviewed-interval-fractions) | Choice of copied operands, interval lifting, norm comparison and group projections. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Division ring for the locally indicable auxiliary subgroup. |
| dependency | [C1597](Yin_C_A1597_v1.md#decision-reviewed-positive-expectations) | Absolute logarithm estimates for bounded formulas and relative inverses. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral dimension comparison under the output cut. |

### Decision reviewed-matrix-intervals

| Field | Value |
| --- | --- |
| date | 2026-12-30T19:19 |
| status | proved |
| reason | The isolated check confirms (5) for both equations together. I checked the three positions, the final injectivity test and the trace discarded before the perturbation bound. The text makes the fixed rational constants explicit. Other lifts and other intersections remain open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The stated interval encoding, arbitrary fixed rational matrix recombinations and the bound stable under full input perturbations, with no mean constraint. |
| argument | [Argument](#argument) | An exposed operand, the three group positions, isolation by the second closed equation, injectivity in the last case and logarithmic cutoffs. |
| dependency | [C2571](Yin_C_A2571_v1.md#decision-reviewed-single-modulus) | The measured systems, separate HNN letters, free product normal form and the propagation and boundary equations. |
| dependency | [C2574](Yin_C_A2574_v1.md#decision-reviewed-interval-fractions) | Choice of copied operands, interval lifting, norm comparison and group projections. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Division ring for the locally indicable auxiliary subgroup. |
| dependency | [C1597](Yin_C_A1597_v1.md#decision-reviewed-positive-expectations) | Absolute logarithm estimates for bounded formulas and relative inverses. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral dimension comparison under the output cut. |
| review | [R2574](../audits/reviews/Yin_R_A2574_v1.md#finding) | Independent check of both outputs, the three cosets, the uniform rational estimates and all stated consequences. |
