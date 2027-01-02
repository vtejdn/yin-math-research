---
author: Yin
---

# An integral enlargement with small excess loss for every list of distinct translates

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I tested on 2 January 2027 UTC the scale of the comparison of [C3009](Yin_C_A3009_v1.md#loss-for-weights-of-bounded-dimension) against the fraction of coordinates occupied by the original matrix.
The same group and the same integral matrix at each size must work for all translating elements of that group.
The free product makes this possible with just two additional generators.

## Statement

### The enlargement

Let \(B\in M_k(\mathbb Z G)\) for any discrete group \(G\), with \(\|B\|_{\ell^1}\le b\) in the sense of the [A0006 contract](../tasks/Yin_T_A0006_v2.md#contract), summing the absolute values of all coefficients.
Write \(\nu\) for the trace of the kernel projection of \(B\) with the matrix trace summed.
Take powers of two \(r\ge4,\ M_0\ge\max(1,\|B\|)\), and let
\[
 \begin{split}
      \Gamma&=G*F(a,z),\qquad z_j=a^j z a^{-j},\\
      T&=(z_1 I_k,\ldots,z_r I_k)^{\mathsf T},\qquad
                  c=r^2 M_0,\qquad P=TT^*/r,\\
      Y&=c I_{rk}+T(B-rM_0 I_k)T^*\in M_{rk}(\mathbb Z\Gamma).
 \end{split}
\]
Here \(T\) is the stack of the displayed blocks with no adjoints.
Then
\[
 \begin{split}
       \|Y\|&=c,\qquad \|Y\|_{\ell^1}\le r^2 b+2k r^3 M_0,\\
       \mathcal P_\Gamma(Y)
          &=\mathcal P_G(B)+(k-\nu)\log r+(r-1)k\log c .                \tag{1}
 \end{split}
\]
The nullity in summed trace is unchanged.
Here \(F(a,z)\) is the free group on these two new letters.
The group remains torsion-free when \(G\) is, and remains finitely presented for finitely presented \(G\).

Take any \(m\ge2\) distinct elements \(s_i\) of \(\Gamma\), with
\[
                           \gamma=3(m-1)/\sqrt r<1 .
\]
Use either \(Z=Y\) or \(Z=Y^*\).
For \(X=Z^*Z\), use the [regularization of C2951 (4)](Yin_C_A2951_v1.md#comparing-the-volumes) and form
\[
         K_n=X+(I-X/c^2)^{2n},\qquad
         C_i=s_i^{-1}K_{n_i}s_i/c^2,\qquad
         P_i=s_i^{-1}P s_i ,
\]
where the \(n_i\ge1\) are arbitrary integers.
Use the probability trace \(\tau\) on the \(rk\) coordinates.
Then
\[
 \begin{split}
    &\tau(P_i)=1/r,\quad 0\le I-C_i\le P_i,\quad
                               P_i C_i P_i\le (2/r^2)P_i,\\
    &\|P_iP_j\|\le3/\sqrt r,\qquad
    \frac1{r^2}\le \tau(P_iP_j)\le\frac{1+6/r}{r^2}
                                   \qquad(i\ne j).                    \tag{2}
 \end{split}
\]
There is also a lower bound before regularization,
\[
   \sum_i\|Zs_i\xi_i\|^2\ \ge\
                \frac{c^2(1-\gamma)}m\sum_i\|\xi_i\|^2
                            \quad\text{if }\sum_i\xi_i=0.            \tag{3}
\]

### The scale of the error

With \(E_d\) from C3009 and \(s=\min(m,d+1)\), allowing \(d=\infty\), we have
\[
  \frac{s}{4r^2(1+\gamma)}
            \left(\frac{1-2/r^2}{1+2(s-1)/r^2}\right)^2
    \le E_d(C)\le
                      \frac{s(1+6/r)}{4r^2(1-\gamma)} .               \tag{4}
\]
Thus for \(m=o(\sqrt r)\) the supremum of the excess loss over the separate spectral laws is asymptotic to \(s/(4r^2)\), uniformly in the size allowance \(d\), translations, precisions, input and group.
Dividing by the fraction \(1/r\) of coordinates carrying the original matrix still gives convergence to zero.

For every fixed \(m\) and arbitrarily small prescribed tolerance on this last normalized excess, testing the two torsion-free determinant questions just on the corresponding enlargements is sufficient.
The transformations of bounds can be made explicit in size and coefficient sum.
With torsion allowed even a fixed input with \(\mathcal P_\Gamma(Y)=-\infty\) admits (2)–(4).
On one finitely presented torsion-free group there are also sequences of boundedly invertible \(Y\) with \(r\to\infty\), \(m\to\infty\), \(m=o(\sqrt r)\), satisfying (2)–(4) while
\[
                           \mathcal P_\Gamma(Y)/(rk)\to-\infty.       \tag{5}
\]
The sizes in (5) grow.

## Argument

### One choice of conjugators for the entire group

Put \(V=T/\sqrt r\), so \(V^*V=I_k\) and \(VV^*=P\).
We need a uniform version of the [two sums over disjoint supports in C2009](Yin_C_A2009_v1.md#direct-products-and-the-remaining-obstruction).
There the conjugators were chosen after specifying a finite set.
Here use the above \(z_j\) for the entire group.
For each nonidentity \(g\in\Gamma\),
\[
         V^*gV=D(g)I_k,\qquad
                  D(g)=\frac1r\sum_{j=1}^r z_j^{-1}g z_j .
\]
I claim
\[
           \|D(g)\|\le\frac{2\sqrt r+2}{r},\qquad
           \frac1r\le\tau_\Gamma(D(g)^*D(g))\le\frac{r+6}{r^2}.       \tag{6}
\]

Use the exponent of \(a\).
Its kernel is the free product over \(h\in\mathbb Z\) of the groups
\[
              a^h G a^{-h},\qquad \langle z_h\rangle .
\]
This is the infinite cyclic version of the reduced word calculation in [C693](Yin_C_A0693_v1.md#subgroups-of-a-free-product).
Indeed one collects all powers of \(a\) to the right, and an alternating reduced product of the displayed factors stays nonidentity on expansion.
At a change of height the intervening power of \(a\) is nonzero, while at a fixed height consecutive factors alternate between the two types.

Write \(g=w a^p\), \(w\) in the kernel.
Before the common right factor \(a^p\) the terms in the sum are
\[
                            h_j=z_j^{-1}w z_{j+p}.
\]
For \(w\ne e\) discard an index if the first syllable of \(w\) is in \(\langle z_j\rangle\) or its last syllable is in \(\langle z_{j+p}\rangle\).
At most two indices are discarded.
For \(w=e\) one has \(p\ne0\) and none need be discarded.
Among the remaining terms, all first factors are distinct, and all last factors are distinct.

Work on the kernel by restriction over right cosets.
Let \(A_j\) project onto the words starting in the first factor of the retained \(h_j\), and \(B_j\) onto words starting in its last factor.
The empty word belongs to neither set.
Left multiplication by \(h_j\) sends the complement of \(B_j\) into \(A_j\), since no cancellation occurs at the join.
Therefore
\[
                   h_j=A_j h_j+(I-A_j)h_j B_j .
\]
Summing the first terms has norm at most \(\sqrt r\) by orthogonal outputs, and summing the second terms has norm at most \(\sqrt r\) by orthogonal inputs and Cauchy–Schwarz.
Adding back at most two terms proves the norm estimate.
The retained words are distinct.
For the trace estimate, count ordered coincidences of all the \(h_j\).
There are \(r\) diagonal pairs and at most six extra pairs, since each discarded word can equal at most one retained word and the two discarded words can agree with each other.
This proves (6).

### The determinant and the low part

The equality
\[
                    Y=c(I-P)+r V B V^*
\]
is an orthogonal decomposition.
The high part has trace \((r-1)k\) in summed trace, and the corner on \(P\) carries exactly \(r B\) under \(V\).
Indeed the trace on that corner after transport by \(V\) agrees with the original summed trace by cyclicity and \(V^*V=I_k\).
Inclusion into \(\Gamma\) preserves the regular laws by right cosets.
This proves the norm, nullity and omitted-zero determinant assertions, including infinite loss.
Each block of \(T(B-rM_0 I_k)T^*\) has coefficient sum at most \(b+krM_0\).
Adding the diagonal cost \(rkc\) proves (1).
The free product properties follow from cyclic reduction and the union of presentations as in [C1025](Yin_C_A1025_v1.md#rank-preserving-automorphisms-before-identifying-their-field).

For either orientation the Gram equals \(c^2 I\) on the complement of \(P\), and on \(P\) its norm is at most \(r^2 M_0^2\).
The regularization vanishes as an added term on the complement, and on \(P\) adds at most \(I\) while giving a strictly positive lower bound at each finite precision.
Dividing by \(c^2\) gives the support and order bounds in (2).
For \(V_i=s_i^{-1}V\) one has
\[
                   V_i^*V_j=D(s_i s_j^{-1})I_k .
\]
Thus (6) gives the norm bound on \(P_iP_j=V_i(V_i^*V_j)V_j^*\).
It gives the two trace bounds since
\[
          \tau(P_iP_j)=r^{-1}\tau_\Gamma(D(s_i s_j^{-1})^*D(s_i s_j^{-1})).
\]

### The hyperplane and the excess

On the direct sum of the \(P_i\) ranges the map \((x_i)\mapsto\sum_i x_i\) is bounded below by \(\sqrt{1-\gamma}\).
Indeed each cross term in the norm squared is bounded in absolute value by \(3\|x_i\|\|x_j\|/\sqrt r\) by (2).
Let \(D_0=\operatorname{diag}(P_i)\) and let \(Q_0\) project onto vectors of coordinate sum zero.
For \(x\) in the range of \(D_0\),
\[
               \|(I-Q_0)x\|^2=\frac1m\left\|\sum_i x_i\right\|^2
                               \ge\frac{1-\gamma}{m}\|x\|^2 .
\]
This gives \(\|Q_0D_0\|^2=\|D_0Q_0\|^2\le1-(1-\gamma)/m\).
On the range of \(Q_0\) the complementary projection \(I-D_0\) therefore retains at least the fraction \((1-\gamma)/m\) of the squared norm.
The unregularized translated Grams dominate \(c^2(I-P_i)\), proving (3).

Apply C3009 (1) with (2) to get (4).
All factors in the ratio of the two bounds tend uniformly to one under the stated growth condition.
The case \(d=\infty\) in particular has upper bound \(O(m/r^2)\).

### Original quantifiers

At fixed \(m\) choose a power of two \(r\) large enough for \(\gamma<1/2\) and for the right side of (4) multiplied by \(r\) to be within the prescribed positive tolerance even at \(s=m\).
Use as \(M_0\) the least power of two at least \(\max(1,b)\), which dominates \(\|B\|\) by the triangle inequality.
A common lower bound \(-F\) on the enlarged inputs gives
\[
           \mathcal P_G(B)\ge -F-k\log r-(r-1)k\log c .
\]
This holds with the same enlargement group for fixed \(G\).
In the other direction a bound on all inputs of the new size and coefficient budget applies directly, taking a finite maximum over smaller budgets if necessary.
Finiteness on single inputs transfers by (1).

Apply (1) to the [injective integral scalar with infinite loss in C1114](Yin_C_A1114_v1.md#statement) for the assertion with torsion.
For (5) take the [boundedly invertible pencils in C1222 (2)–(4)](Yin_C_A1222_v1.md#consequences) with at most three terms per row and column on the fixed finitely presented torsion-free group there.
Writing \(k\) for their size, along a sequence tending to infinity one has
\[
                      \mathcal P_G(B)/k\le -k^\theta
\]
for some \(\theta>0\).
Use \(M_0=4\), since the row and column bounds give \(\|B\|\le3\).
Take the first power of two \(r\ge\log k\) and \(m=\lfloor r^{1/4}\rfloor\) for sufficiently large \(k\).
By (1),
\[
                \frac{\mathcal P_\Gamma(Y)}{rk}
                       \le -k^\theta/r+\log c\longrightarrow-\infty .
\]
All these \(Y\) are boundedly invertible by the orthogonal decomposition.
No single torsion-free matrix of infinite loss follows from this varying-size assertion.

## Current assessment

[Selected decision](#decision-reviewed-integral-enlargement)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T03:04 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An integral enlargement retaining the two determinant questions. Uniform overlap, compression and excess bounds for any distinct group translates in both orientations, including dimension dependence and growing examples. |
| argument | [Argument](#argument) | A single list of conjugators controls the entire free product. The orthogonal decomposition keeps the original matrix on a specified trace fraction and allows the sharp comparison for small overlaps. |
| dependency | [C3009](Yin_C_A3009_v1.md#statement) | The two bounds on the excess for each dimension and for arbitrary finite tracial algebras. |
| support | [C2009](Yin_C_A2009_v1.md#decision-reviewed-direct-comparison) | Use of disjoint input and output subspaces in a free product average. |
| support | [C693](Yin_C_A0693_v1.md#decision-reviewed-free-products) | Free product normal form after grouping conjugates. |
| support | [C1025](Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Free product preservation of group properties. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Single divergent input when torsion is allowed. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Sparse invertible examples with a power lower bound on the loss per coordinate at growing size. |
| support | [C2951](Yin_C_A2951_v1.md#decision-reviewed-relative-index) | Regularization at the indicated power of two. |

### Decision reviewed-integral-enlargement

| Field | Value |
| --- | --- |
| date | 2027-01-02T03:10 |
| status | proved |
| reason | The common list of free conjugators gives both uniform overlap estimates. The original matrix acts on the corner of trace fraction one over r and the logarithmic loss on that corner has the exact stated correction. Both reductions and the growing example use the absolute coefficient budget of the Task. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An integral enlargement retaining the two determinant questions. Uniform overlap, compression and excess bounds for any distinct group translates in both orientations, including dimension dependence and growing examples. |
| argument | [Argument](#argument) | A single list of conjugators controls the entire free product. The orthogonal decomposition keeps the original matrix on a specified trace fraction and allows the sharp comparison for small overlaps. |
| dependency | [C3009](Yin_C_A3009_v1.md#decision-reviewed-weight-dimension) | The two bounds on the excess for each dimension and for arbitrary finite tracial algebras. |
| support | [C2009](Yin_C_A2009_v1.md#decision-reviewed-direct-comparison) | Use of disjoint input and output subspaces in a free product average. |
| support | [C693](Yin_C_A0693_v1.md#decision-reviewed-free-products) | Free product normal form after grouping conjugates. |
| support | [C1025](Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Free product preservation of group properties. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Single divergent input when torsion is allowed. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Sparse invertible examples with a power lower bound on the loss per coordinate at growing size. |
| support | [C2951](Yin_C_A2951_v1.md#decision-reviewed-relative-index) | Regularization at the indicated power of two. |
| review | [R3004](../audits/reviews/Yin_R_A3004_v1.md#finding) | Independent verification of the full statement and proof with the absolute coefficient convention, both orientations, all translates and both examples. |

I made the coefficient notation explicit in the first sentence in response to [R3004](../audits/reviews/Yin_R_A3004_v1.md#coefficient-budget).
The proof, the reduction in the contract and the review all use \(\|B\|_{\ell^1}\le b\).
The review also shows why the absolute value of a signed sum would not suffice.
The clarification changes no estimate or application.
