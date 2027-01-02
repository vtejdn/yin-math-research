---
author: Yin
---

# Separating all but one group of positions by inverse shifts

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#route), I returned on 2 January 2027 UTC to the three positions at the end of C3026.
The two line entries need not be separated from each other in the translated equations.
One can project away the columns belonging to the line and estimate the remaining singular values using the other lamp coordinates.
This works under the quadratic inequality alone.

## Statement

### An internal product of abelian subgroups

Take an action of \(\Gamma=\langle a,b\rangle\) by automorphisms of a discrete group \(G\).
Let \(U,Z\le G\) be invariant abelian subgroups with \(U Z=U\times Z\) internally, and assume \(Z\) torsion-free.
There is no torsion restriction on \(U\).
Use the group von Neumann algebra in left convolution with the regular trace summed on matrix diagonals and divided by \(k\), denoted by \(\tau\).
Take
\[
           B=\sum_{i=1}^m B_i u_i z_i,\qquad P=B B^*\le I_k,
       \qquad B_i\in M_{k,w}(\mathcal N(G)),\quad u_i\in U,\quad z_i\in Z .
\]
Require that the tuple of coefficients have finite orbit of size at most \(b_0\) under \(\Gamma\), and that
\[
        \langle P\xi,\xi\rangle
           \le e^d\sqrt{\langle(aP)\xi,\xi\rangle
                              \langle(bP)\xi,\xi\rangle}
                                \qquad(d\ge0)                          \tag{1}
\]
for all vectors.
Among the \(z_i\), at most one value may occur more than once.
Whenever \(z_i\ne z_j\), require \(z_i z_j^{-1}\) to have infinite orbit.

For each value \(z\) put \(C_z=\sum_{i:z_i=z} B_i u_i\).
Write
\[
        Y=\sum_z C_z C_z^*,\qquad
        p_T(t)=\tau\mathbf1_{[0,e^{-t}]}(T)
\]
for the cut of a positive matrix \(T\).
Suppose \(Y\le I_k\).
Then for \(t\ge1\)
\[
                     p_P(t)\le p_Y(c t)+C e^{-c t},                   \tag{2}
\]
with positive constants depending only on \(m,k,w,d,b_0\).
The kernels of \(P\) and \(Y\) agree.
There is no assumption that the \(B_i\) commute with the positions.
No bounds are required on the group orders, supports or frequencies.

### The action on the line and the cosets

Use the groups of C3049 v2 with the action on the line and the cosets of \(H_+\), allowing additional infinite orbits.
Use distinct positions supported on these first two orbits only.
On the line allow entries in one abelian subgroup of \(B_0\), possibly with torsion.
On the coset orbit allow entries in any one torsion-free abelian subgroup of \(B_0\), at **arbitrary heights**.
Assume that among the restrictions of the positions to this coset orbit at most one function occurs more than once.

With \(B_i\) now over \(\mathcal N(J)\), suppose \(P\le I_k\) satisfies (1) and \(E_J P\ge\beta I_k\) for some \(\beta>0\).
Then
\[
                   p_P(t)\le C\exp(-c t^\epsilon)
                           \qquad(t\ge1)                              \tag{3}
\]
with positive constants depending only on \(m,k,w,d,\beta\).
For an original \(X=A A^*\) with the same positions and coefficients over \(\mathcal N(J)\), assume (1) for \(X\) without the contraction or average requirements.
The kernels of \(X,E_J X\) agree, and for each positive order their negative logarithms off zero have finite moments of that order together.
The relative loss \(D_0\) of C2987 (2) is bounded by a constant depending only on \(m,k,w,d\).
In particular for integral \(A\)
\[
              2\mathcal P_G(A)=\mathcal P_J(E_J X)-k D_0 ,
                 \qquad \|E_J X\|_{\ell^1}\le\|A\|_{\ell^1}^2,        \tag{4}
\]
where the logarithms use the summed trace and omit zero.
For an injective \(X\) satisfying the exact scaled identity of C2980 v2, the polar loss is \(d\).

This includes the positions consisting of the identity, one nonidentity lamp at zero on the line and a nontrivial central lamp of infinite order at \(H_+\).
No condition on the action of \(J\) other than commutation with \(\Gamma\) is used.
The proof of (3) does not assume the exact scaled identity.

## Argument

### Choosing the inverse words

Normalize the exceptional value of \(z\) to \(e\) by multiplying \(B\) on the right by its inverse.
If all values are simple, use any one of them.
This reindexes the sums \(C_z\) and changes neither \(P\) nor \(Y\).
List the other \(q\) values as \(z_1,\ldots,z_q\), relabeling these positions first, and put \(z_0=e\) for the normalized value.
For \(q=0\) the assertion follows from \(P=Y\), so assume \(q>0\).

Choose \(m\) words \(h_j\) in \(a^{-1},b^{-1}\), each fixing the coefficient tuple, such that the products
\[
                     \prod_{j=1}^m h_j(z_{i_j}^{-1}),
                      \qquad 0\le i_j\le q ,                         \tag{5}
\]
are all different in \(Z\).
Their maximum word length \(l\) can be bounded in terms of \(m,b_0\).
Indeed suppose the claim for \(j-1\) places has been arranged, starting with the empty product.
If the new choices agree, the earlier products already separate two distinct lists.
For unequal new choices \(i,i'\), equality forbids a single value of \(h_j(z_i z_{i'}^{-1})\) for the given earlier products.
There are at most \((q+1)^{2j}\) such tests.
For each tuple image choose an inverse word returning it to the original tuple.
The inverse letters generate the finite permutation image as a monoid, so a shortest return has length at most \(b_0-1\).
First seek an inverse word \(v\) satisfying the tests for \(h_j=fv\) for **all** the selected return words \(f\).
Each forbidden equation on \(v\) specifies an empty set or a left coset of an infinite-index subgroup by the orbit assumption.
C2983 (6) thus gives \(v\) of length at most \(36(b_0(q+1)^{2j})^2\).
Use the return word for the actual tuple image of \(v\).
This gives the induction and the uniform length bound, without any generation hypothesis on the full inverse monoid.

### Projecting out the repeated value

In the abelian subgroup take the matrix
\[
        R_{ji}=h_j(z_i^{-1}u_i^{-1}),\qquad R=[\,R_1\ \ R_0\,],
\]
where the last \(m-q\) columns use \(z_i=e\).
The orthogonal projection \(D\) off the closure of the range of \(R_0\) is over \(\mathcal N(U)\).
There are \(A_0,\nu>0\), depending only on \(m\), with
\[
        \mathrm t\mathbf1_{[0,s]}(|D R_1|)\le A_0 s^\nu
                                  \qquad(0<s\le1),                    \tag{6}
\]
where \(\mathrm t\) denotes the summed regular trace without division by \(k\).
This allows \(R_0\) to lose rank on a set of positive measure.

Indeed use the two finitely generated abelian subgroups given by the entries in \(U,Z\), respectively.
The regular traces are unchanged by right coset decomposition, and the dual Haar law on their product is a product.
At a fixed character on the first group the numerical projection \(D\) has rank at least \(q\).
Take \(q\) orthonormal rows in its range, written as adjoints of column vectors in that range, to form \(W\).
Then \(W W^*=I_q\), \(W^*W\le D\).
Expanding \(\det(W W^*)\) by minors gives a \(q\)-column minor of \(W\) of modulus at least \(\binom m q^{-1/2}\).

At this character consider \(\det(W R_1)\) as a Laurent polynomial on the torus of the second group.
By multilinearity the terms use injections of the \(q\) columns of \(R_1\) into the \(m\) rows.
A repetition of a row gives a repeated column from \(W\) and determinant zero.
Each injection gives the signed corresponding minor of \(W\) multiplied by phases from the \(U\)-entries and a character from (5), using zero at each unselected row.
Distinct injections therefore have distinct characters.
The number of terms is at most \(m!/(m-q)!\), and the largest coefficient modulus is at least the indicated minor bound.

All singular values of \(W R_1\) are at most \(m\).
A least singular value at most \(s\) forces determinant modulus at most \(m^{q-1}s\).
C1790 (4), after division by the largest coefficient modulus, gives the required power bound for the probability of this event, enlarging the constant away from zero and treating a single monomial by its constant modulus.
The Gram matrix of \(D R_1\) dominates that of \(W R_1\).
Thus the trace of its singular projection through \(s\), integrated in the second character, costs at most \(q\) times the same bound.
This last quantity is uniform in the first character.
The matrix \(D R_1\) is measurable by spectral calculus, so integrating proves (6) without needing a measurable choice of \(W\).

### Recovering the part with repeated value

Set \(Q=\mathbf1_{[0,e^{-t}]}(P)\), \(p=\tau Q\).
Write \(V\) for the column of the \(B_i^*Q\) and \(V_1\) for its first \(q\) blocks.
Use the squared norm \(\|F\|_2^2=\tau(F^* F)\) with divisor \(k\) in all sizes.
The inverse step in C2983, as in C2995 (6)–(7), gives
\[
    \| (R\otimes I_w) V\|_2^2
       =\sum_{j=1}^m\tau(Q(h_jP))
             \le m p \exp(2d-2^{-l}t).
\]
In fact the state with density \(Q/p\) when \(p>0\) satisfies (1) for the three state values by Cauchy–Schwarz.
Each inverse letter bounds the next value by \(e^d\) times the square root of the current one since every translate is a contraction.
The equality uses the order in the adjoint, with the labels on the left of the unchanged \(B_i^*\).
The case \(p=0\) needs no state.

Multiplying on the left by \(D\otimes I_w\) leaves only \((D R_1\otimes I_w)V_1\).
We have \(V_1^*V_1\le QYQ\le I\) since all these classes are singletons.
Split the output of \(V_1\) at singular value \(s\) of \(D R_1\otimes I_w\).
The part through \(s\) costs at most the normalized trace of that projection, by \(V_1 V_1^*\le I\).
The complementary part costs at most \(s^{-2}\) times the squared norm of the product.
Hence
\[
          \|V_1\|_2^2\le (w/k)A_0s^\nu+
                            s^{-2}mp\exp(2d-2^{-l}t).
\]
Taking \(s=\exp(-2^{-l}t/4)\) gives exponential decay.
In the original row, \(C_e^* Q\) equals \(B^*Q\) minus the \(q\) remaining terms.
Consequently
\[
      \|C_e^*Q\|_2\le \sqrt{p e^{-t}}+\sqrt q\,\|V_1\|_2,\qquad
      \tau(QY)=\|C_e^*Q\|_2^2+\|V_1\|_2^2\le C e^{-2ct}
\]
with \(c>0\) small enough.
The contribution to \(p\) from the spectrum of \(Y\) above \(e^{-ct}\) is at most \(e^{ct}\tau(QY)\), and the remaining contribution is at most \(p_Y(ct)\).
This proves (2).
Since \(P\le(q+1)Y\), the kernel of \(Y\) is contained in that of \(P\).
The limit in (2) gives the reverse inequality of their traces, hence equality of the kernels.

### Restriction to positions on the line

For the second assertion take the direct sums on the line and on the coset orbit of the two allowed subgroups as \(U,Z\), respectively.
They have the stated direct product property inside \(G\).
By the stabilizer calculation of C3049 v2, the group \(N\) acts with infinite orbits on the coset sites and fixes the line.
A nontrivial finitely supported function on the coset sites has infinite orbit under \(N\), since a finite orbit would give a nonempty finite invariant union of supports.
In particular (5) applies at arbitrary heights.

Put \(K_N=\{g\in G:|Ng|<\infty\}\).
The equality of the coset parts of two positions is equivalent to membership of their ratio in \(K_N\).
Since \(J\le K_N\), bimodularity gives
\[
        Y=E_{K_N}P\le I,\qquad E_J Y=E_J P\ge\beta I .
\]
Normality of \(N\) makes \(K_N\) invariant, so (1) passes to \(Y\) by compression on the right cosets and Cauchy–Schwarz as in C2983.
This is a row Gram on the line.
In fact assign each coset value a separate block of \(w\) columns and then merge repeated line positions.
The width is at most \(mw\), and there are at most \(m\) line positions.

Apply C2994 to this presentation in the ambient group.
The finite-orbit subgroup is \(J\), because all site orbits are infinite and a finite orbit of a lamp function would give a finite invariant union of its supports.
The tuples are fixed and the empty inverse word suffices in the average.
A nonidentity line ratio has stabilizer \(N\) by its last occupied coordinate.
With \(\Gamma_0=\Gamma\) and \(\mathcal L=\{\Gamma,N\}\), each \(J_T\) belongs to this family.
Take \(L_T=J_T\) so all transfers are identities.
Every required finite orbit size and finite relative index is one.
C3049 v2 (6) supplies the phases estimate uniformly, using the threshold for the actual number of line positions.
Thus \(Y\) has the bound in (3) uniformly.
Applying (2) with \(b_0=1\) and enlarging constants on a bounded initial interval proves (3) for \(P\).

### Original coefficients

Use the proof of C2987 through its normalization (5), which up to that point requires only the quadratic inequality, the distinct right cosets and the finite tuple orbit.
Here \(J\) is fixed pointwise, and the distinct positions give distinct right cosets.
The kernel of \(X\) agrees with that of \(E_J X\), since its projection is invariant under both generators and hence belongs to the algebra over \(J\).
Filling this kernel at one existing position and normalizing gives a row with the same positions, width \(w+k\), invariant coefficients, Gram at most \(I\) and expectation \(I/m\).
By (3) its negative logarithm has bounded moments of every positive order.
The loss and moment comparison of C2987, using C2986 (2)–(4) with this normalized Gram, now gives the assertions for \(X\).
Taking the Gram gives a coefficient sum at most the square of the original sum, and restriction deletes coefficients.
The positive squared singular values have twice the logarithms of the positive singular values, giving (4) with the summed traces, also for rectangular inputs by zero padding.

For injective \(X\) no kernel columns are necessary.
As in C2980 v2, the invariant normalization preserves the exact scaled identity and the loss of the product of the two polar factors.
By (3) the tail term on the left of the second inequality in C2980 v2 (7a) for the normalized form is zero.
Thus \(0\ge d-\eta\), and \(\eta\le d\) in the same display gives \(\eta=d\).

The example uses a cyclic subgroup on the line even when its single nonidentity value is noncentral in \(B_0\).
The two positions with trivial coset part are the exceptional class.
The argument only uses the new projection in the abelian calculation and the fixed inverse word, cut and normalization estimates cited above.

## Current assessment

[Selected decision](#decision-reviewed-repeated-value)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T08:14 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A uniform spectral comparison with one possibly repeated value, the action on the line and cosets at arbitrary heights, the original relative loss and the polar obstruction. |
| argument | [Argument](#argument) | Choice of inverse words avoiding collisions, projection onto a complement with possibly varying dimension, the determinant in the other variables, the common cut and the last restriction. |
| dependency | [C2983](Yin_C_A2983_v1.md#decision-reviewed-inverse-word) | Avoidance of a finite union of cosets, inverse step and compression by an invariant subgroup. |
| dependency | [C2995](Yin_C_A2995_v1.md#decision-reviewed-central-returns) | Testing translated rows on one cut and converting a lower singular estimate to a trace bound. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Uniform estimate for a Laurent polynomial after normalizing its largest coefficient. |
| dependency | [C3049 v2](Yin_C_A3049_v2.md#decision-reviewed-even-powers) | Height action, stabilizers and the bound (6) on line translates with arbitrary phases. |
| dependency | [C2994](Yin_C_A2994_v1.md#decision-reviewed-comparison-count) | Stretched exponential tail for the Gram on the line using two normal subgroups. |
| dependency | [C2987](Yin_C_A2987_v1.md#decision-reviewed-orbit-loss) | Invariance and filling of the kernel, normalization and return to the original trace. |
| dependency | [C2986](Yin_C_A2986_v1.md#decision-reviewed-relative-formula) | Relative logarithm and transfer of all positive orders off zero. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Normalization and (7a) for the loss in the exact identity. |
| support | [C3026](Yin_C_A3026_v1.md#decision-reviewed-coset-distributions) | Configuration at the end of the example involving the nonnegative lamp stabilizer. |

### Decision reviewed-repeated-value

| Field | Value |
| --- | --- |
| date | 2027-01-02T08:20 |
| status | proved |
| reason | A maximal minor survives at every character of the first factor, even if the discarded columns lose rank. The resulting uniform power estimate controls all the singleton terms on one cut. R3045 verifies both comparisons and the example, and the final citation now identifies the left side in C2980 v2 (7a) as indicated there. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A uniform spectral comparison with one possibly repeated value, the action on the line and cosets at arbitrary heights, the original relative loss and the polar obstruction. |
| argument | [Argument](#argument) | Choice of inverse words avoiding collisions, projection onto a complement with possibly varying dimension, the determinant in the other variables, the common cut and the last restriction. |
| dependency | [C2983](Yin_C_A2983_v1.md#decision-reviewed-inverse-word) | Avoidance of a finite union of cosets, inverse step and compression by an invariant subgroup. |
| dependency | [C2995](Yin_C_A2995_v1.md#decision-reviewed-central-returns) | Testing translated rows on one cut and converting a lower singular estimate to a trace bound. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Uniform estimate for a Laurent polynomial after normalizing its largest coefficient. |
| dependency | [C3049 v2](Yin_C_A3049_v2.md#decision-reviewed-even-powers) | Height action, stabilizers and the bound (6) on line translates with arbitrary phases. |
| dependency | [C2994](Yin_C_A2994_v1.md#decision-reviewed-comparison-count) | Stretched exponential tail for the Gram on the line using two normal subgroups. |
| dependency | [C2987](Yin_C_A2987_v1.md#decision-reviewed-orbit-loss) | Invariance and filling of the kernel, normalization and return to the original trace. |
| dependency | [C2986](Yin_C_A2986_v1.md#decision-reviewed-relative-formula) | Relative logarithm and transfer of all positive orders off zero. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Normalization and (7a) for the loss in the exact identity. |
| support | [C3026](Yin_C_A3026_v1.md#decision-reviewed-coset-distributions) | Configuration at the end of the example involving the nonnegative lamp stabilizer. |
| review | [R3045](../audits/reviews/Yin_R_A3045_v1.md#finding) | Independent review of both assertions, the uniformity of the singular bound, the final restriction, the normalization and the side of inequality (7a) used for the loss. |
