---
author: Yin
---

# Simultaneous singular value scales in signed Gram strings

I obtained this result for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The Gram identities force different exponential rates on the **same** subspace for any finite interval of levels.
This leads to matrices with a single group element in each entry as in [C2234](Yin_C_A2234_v1.md#statement), now without conditional laws or any prescribed functional dependence.
The alternative to a small nonzero kernel here is a lower bound for the mass of strictly positive singular values near zero.
It applies already at the first row that fails to increase the rank of the preceding rows.

## Statement

### A common spectral interval

Take any infinite string of [C2074](Yin_C_A2074_v1.md#a-fixed-negative-factor-at-every-step) in a torsion-free group \(G\).
Use the regular representation, the group trace summed on matrix diagonals \(\mathrm t\), dimension for closed right invariant spaces and rank for the dimension of the closed range.
Write
\[
  A_i=I-T_i,\quad X_i=I-T_i^2=A_{i+1}^*D_i A_{i+1},\qquad
  aI\le D_i\le dI,\quad 0<a\le1\le d,\qquad L=1+K/q
\]
with the width \(k\), denominator \(q\) and bound \(K\) on the coefficient sum of \(qT_i\) as in C2074.
For a bounded rectangular matrix \(Y\) use
\[
          b_Y(t)=\mathrm t\,\mathbf1_{(0,e^{-t}]}(|Y|),\qquad
          \nu(Y)=\mathrm t\,\mathbf1_{\{0\}}(|Y|).
\]

Fix \(1<\mu<\rho<2\).
There are \(c,C>0\), uniform for the fixed data and these two numbers, as follows.
For any \(i,r\ge0\) and \(t\ge C(r+1)2^r\) there is \(t\le s\le Ct\) such that
\[
       P=\mathbf1_{(e^{-\mu s},e^{-s}]}(|A_i|),\qquad
                  \mathrm t(P)\ge c/t,                              \tag{1}
\]
and for every unit vector \(v\) in its range, simultaneously for \(0\le l\le r\),
\[
         e^{-\rho s/2^l}\le\|A_{i+l}v\|
                           \le (L/a)e^{-s/2^l}.                      \tag{2}
\]
In particular the lower estimates hold on the entire band chosen by the first matrix.

### When a row adds no rank

At finitely many levels take bounded matrices \(R_j\) with \(k\) inputs and any finite output sizes, satisfying
\[
      c_j\|A_j v\|\le\|R_j v\|\le C_j\|A_j v\|,
                        \qquad 0<c_j\le C_j<\infty                 \tag{3}
\]
for all vectors.
Use matrices over the group von Neumann algebra throughout.
Suppose
\[
                 R_j=(Y_j\otimes I_h) B                             \tag{4}
\]
for a fixed column \(B\) of \(m\) blocks with \(h\) outputs each and matrices \(Y_j\) with \(m\) columns.
The \(Y_j\) may have different numbers of rows.
Take nonempty earlier levels \(F\), let \(i=\min F,\ p=\max F\), and stack their \(Y_l\) to form \(Y\).
For any later level \(j>p\) represented in (4),
\[
 \boxed{\quad
     \operatorname{rk}\binom{Y}{Y_j}=\operatorname{rk}Y
      \ \Longrightarrow\
      \liminf_{t\to\infty}t\,b_Y(t)\ \ge\ c_*\,2^{i-p}/h>0 .
       \quad}                                                       \tag{5}
\]
Here \(c_*\) depends only on the fixed data of the string.
In particular the omitted-zero logarithm of \(Y\) is then \(-\infty\), even if it has a kernel.
One may pass to the square integral matrix \(Y^*Y\) when \(Y\) is integral.

Thus if there are more than \(m\) levels in (4), some prefix of the stack has nonintegral rank or a divergent omitted-zero logarithm.
One can compute these ranks and logarithms over any subgroup \(H\) such that the entries of all \(Y_j\) belong to its group von Neumann algebra.
No such restriction is placed on \(B\).

For example let all integral matrices over \(H\) have integer rank and finite omitted-zero logarithm.
At any \(n\) distinct levels take \(qA_j\), allowing independent left multiplication of **each output row** by a group element.
In input column \(l\) count the distinct right \(H\)-cosets \(Hu\) occupied by the resulting labels across all these matrices, and denote the count by \(m_l\).
Then
\[
                             \sum_{l=1}^k m_l\ge n .                 \tag{6}
\]
The same conclusion holds after replacing \(qA_j\) by any integral matrices satisfying (3).
The two hypotheses on \(H\) here concern integral matrices of arbitrary sizes and are not assumed for the general result.

### Single group elements in every entry

There is an infinite set \(J\) of levels, an integer \(3\le m\le K+1\), and rows
\[
          Y_j=(g_{1,j},\ldots,g_{m,j})\qquad (j\in J)
\]
of single group elements with the following properties.
One may start with any infinite set of levels and take \(J\) inside it.

1. For \(c\ne e\) all \(g_{c,j}^{-1}g_{e,j}\) are distinct as \(j\) varies.
   For some fixed \(B\) as in (4) with \(h=k\), we have \(A_j=(Y_j\otimes I_k) B\).
2. In every ordered finite selection of levels from \(J\), the first two rows, when present, have rank two.
   Each further row in increasing order strictly increases rank or gives (5) for the preceding rows.
3. For **every** finite \(F\subset J\) of size \(N>m(m-1)\) the matrix \(Y\) on these rows has either
   \[
        0<\nu(Y)\le m(m-1)/N<1,
        \quad\text{or}\quad
        \nu(Y)=0,\qquad \liminf_{t\to\infty}t\,b_Y(t)
                              \ge c_*\,2^{\min F-\max F}/k .         \tag{7}
   \]
   In the injective case the normalized positive matrices \(Y^*Y/N\) can be arbitrarily close to \(I\) in the trace square norm while having logarithm \(-\infty\), provided there is at least one such injective section.
   In the absence of an injective section of this size or larger, the arrays of group elements have nonzero nullities tending to zero.

For each \(F\), the rank and spectral conclusions about \(Y\) can be read in the group generated by
\[
       g_{1,j}^{-1}g_{c,j}g_{c,i}^{-1}g_{1,i},
                     \qquad j\in F,\quad 1\le c\le m,\quad i=\min F. \tag{8}
\]
Thus if integral ranks are always integers in \(G\), every group (8) for these large sections carries an injective positive integral counterexample to both torsion-free bounds.
Such groups cannot be sofic by the [integral determinant bound in C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes).

There is also a choice of rows satisfying the same conclusions with these changes.
Use the descending subgroups \(H_j\) and signs \(\chi_j\) of [C2075 (4)–(5)](Yin_C_A2075_v1.md#the-iteration).
One can take
\[
     g_{1,j}=1,\qquad g_{c,j}\in H_j,\qquad
               \chi_j(g_{2,j})=-1,\qquad h=k(K+1).
\]
Use \(R_j\) in place of \(A_j\) in part 1, satisfying (3) with uniform constants, and replace \(k\) by \(h\) in (7).
Here the fixed blocks of \(B\) are over the group ring of \(\bigcap_j H_j\) with rational coefficients.
The group (8) is contained in \(H_i\).

These are necessary tests.
They leave open the existence of an infinite string and give no unconditional example of divergence on a torsion-free group.

## Argument

### Recovering earlier levels on a thin band

Write \(F_i(s)=\mathrm t\,\mathbf1_{[0,e^{-s}]}(|A_i|)\).
By [C2074](Yin_C_A2074_v1.md#consequence-of-unbounded-length), uniformly for all levels and sufficiently large \(s\),
\[
                         c_0/s\le F_i(s)\le C_0/s .
\]
Choose an integer \(M\ge1\) such that \(C_0/\mu^M\le c_0/2\).
Telescope over \(s=t,\mu t,\ldots,\mu^{M-1}t\).
At one of these values \(F_i(s)-F_i(\mu s)\ge c_0/(2Mt)\), giving (1).

The forward inequality
\[
          a\|A_{u+1}v\|^2
             \le\langle X_u v,v\rangle\le L\|A_u v\|\|v\|
\]
gives the upper part of (2) by iteration.
For the reverse argument fix \(\mu<\sigma<\rho\) and \(1\le l\le r\).
Suppose the lower part fails for a unit vector \(v\) in the chosen band at \(i+l\).
Take \(d_0>0\) to be a sufficiently large constant multiple of \(l+1\).
Set
\[
     z_0=\sigma s,\qquad z_{j+1}=z_j/2+d_0
                                      \quad(0\le j<l).
\]
For \(s\ge C(r+1)2^r\) with sufficiently large \(C\) we have
\[
      z_l\le \sigma s/2^l+2d_0\le \rho s/2^l,\qquad
               z_j\ge d_0,\qquad s/2^l\ge d_0.                     \tag{9}
\]
Start with \(v_l=v\), so \(\|A_{i+l}v_l\|\le e^{-z_l}\).

Suppose at step \(j+1\) we have \(\|A_{i+j+1}v_{j+1}\|\le 2 e^{-z_{j+1}}\).
Put \(u=i+j\) and
\[
       Q=\mathbf1_{[0,e^{-z_j}]}(X_u),\qquad
             J_u=T_u(I-X_u)^{-1/2}\quad\text{in this corner}.
\]
The inverse square root is bounded there.
Since \(X_u\) is selfadjoint and commutes with \(T_u\), its spectral projections reduce \(T_u\).
On \(Q\), \(J_u^2=I\) since \(T_u^2=I-X_u\).
Define
\[
                          v_j=\tfrac12(I+J_u)Q v_{j+1}.
\]
This need not be an orthogonal projection.
On its image \(T_u\) agrees with \((I-X_u)^{1/2}\), so
\[
                       \|A_u v_j\|\le e^{-z_j}\|v_j\| .              \tag{10}
\]
The displacement from cutting to \(Q\) is at most
\[
    \|(I-Q)v_{j+1}\|\le e^{z_j/2}\|X_u^{1/2}v_{j+1}\|
                          \le 2\sqrt d\,e^{-d_0}.
\]
Also \(\|(J_u-T_u)Q\|\le C_1 e^{-z_j}\) by (9) and the uniform bound on \(T_u\).
Consequently if \(\|v_{j+1}\|\le2\), writing \(e_j=\|v_j-v\|\),
\[
 \begin{split}
 e_j&\le e_{j+1}+2\sqrt d\,e^{-d_0}
           +\tfrac12\|A_u v_{j+1}\|+C_1 e^{-z_j}\\
    &\le (1+L/2)e_{j+1}+C_2 e^{-d_0}.
 \end{split}                                                       \tag{11}
\]
The last line uses the forward estimate for the original \(v\) and \(s/2^l\ge d_0\).
Choose the constant multiplier in \(d_0\) so large that
\[
                C_2 e^{-d_0}\sum_{a'=0}^{l-1}(1+L/2)^{a'}<1/4
\]
for every \(l\ge1\), with \(d_0\ge2\).
Starting at \(e_l=0\), (10)–(11) justify the induction hypotheses and give \(e_0<1/4\).
But \(v\) belongs to the spectral band (1), so
\[
       \|A_i v_0\|\ge e^{-\mu s}\|Pv_0\|
                      \ge \tfrac34 e^{-\mu s}>2e^{-\sigma s}
\]
for large \(s\), contradicting (10).
The lower bound at \(l=0\) is immediate.
This proves (2).

### Projecting away the actual kernel

Fix \(\mu=5/4,\ \rho=3/2\) and use (1)–(2) through level \(j\) in (5), starting at \(i\).
If the rank does not increase then \(\ker Y\subseteq\ker Y_j\), by equality of the dimensions of nested kernels and faithfulness of the trace.
Put
\[
           V=((I-\pi_{\ker Y})\otimes I_h) B .
\]
On every unit vector \(v\) in (1),
\[
 \begin{split}
       \|(Y\otimes I_h)Vv\|
             &\le C_F e^{-s/2^{p-i}},\\
       \|Vv\|&\ge \|Y_j\|^{-1}\|R_j v\|
                  \ge c_j\|Y_j\|^{-1}e^{-\rho s/2^{j-i}} .
 \end{split}
\]
Indeed the projection removes no output in (4) for any of the chosen levels.
In particular \(Y_j\ne0\).
The image of the band under \(V\) is closed, is orthogonal to the kernel of \(Y\otimes I_h\) and has the full dimension of the band.
On this image the operator norm of \(Y\otimes I_h\) is at most
\[
        C_{F,j} \exp(-s\,2^{i-p}/4)
                       \le \exp(-t\,2^{i-p}/8)
\]
for all sufficiently large \(t\), since \(j\ge p+1\) and \(s\ge t\).
The threshold for \(t\) may depend on the whole finite choice.
Intersection with the complementary spectral projection now gives
\[
                         h b_Y(t\,2^{i-p}/8)\ge c/t .
\]
Indeed a nonzero vector in the image with spectral support strictly above that threshold in singular value would violate the norm bound.
This proves (5) with \(c_*=c/8\) by rescaling the real variable.
Integration of the tail gives divergence, and squaring the absolute value doubles the logarithmic depths.

If all prefix ranks are integers, each increase costs at least one.
The first rank is positive by (3), and there can be at most \(m\) positive increases including the first.
If the list is longer, the first failure to increase gives (5).
Subgroup computations give the same ranks and spectral masses by right cosets.
In (6) take \(h=1\), one block \(u e_l^*\) of \(B\) for each occupied coset in column \(l\), where \(e_l^*\) is the numerical coordinate row.
The coefficient of this block in the given output row is the sum of the corresponding integral coefficients times \(g u^{-1}\in H\) for labels \(g\in Hu\).
These choices give (4) for the translated matrices, which still satisfy (3) since the translations are unitary.
Applying the prefix argument proves (6).

### Selecting the single group elements

First use \(R_j=A_j\).
It has at most \(K+1\) terms, with a finite choice of numerical coefficients.
Keep an infinite set with the same number of terms and the same ordered coefficient list.
For each pair of positions \(c,e\) make the ratio of their labels, first inverted and multiplied by the second, constant or pairwise distinct on the set.
Use an infinite fiber if available, and otherwise take distinct values.
Only finitely many thinnings are needed.
Constant ratios give an equivalence relation.
Factor one representative label \(g_{c,j}\) on the left in each class, now numbering the classes \(1,\ldots,m\).
The right coefficients are fixed matrices \(B_c\) over the group ring.
This proves (4) with the indicated single group elements and distinct ratios.

Any single row \(Y_i\) has all nonzero singular values equal to \(\sqrt m\).
For \(m=1\) a second row contradicts (5).
For \(m\ge2\) any two rows have rank two and their positive singular mass near zero has a power bound.
To see this retain just the first two columns of the two-row matrix.
Multiply rows and columns by group elements to get
\[
                            \begin{pmatrix}1&1\\1&g\end{pmatrix}
                    \quad\text{with }g\ne1
\]
by distinctness of the ratios.
Subtract the first row from the second and then the first column from the second to get the diagonal entries \(1,g-1\).
The nontrivial \(g\) has infinite order, so the scalar singular mass through \(u\) for \(g-1\) is \(O(u)\) by the circle law on its cyclic subgroup.
Neither it nor its adjoint has a kernel.
Boundedly invertible row and column changes preserve these power bounds up to constants, by mapping a small singular subspace through the domain change and using the lower bound on the range change.
Restoring the other columns only increases the positive form on the two output coordinates.
The adjoint still has a power bound and zero kernel.
Polar decomposition gives the stated positive singular mass bound and rank for the two-row matrix.
If \(m=2\), the next row must leave this rank unchanged, contradicting (5).
Thus \(m\ge3\).

For every finite selection of \(N\) rows the distinct ratios give
\[
                    \mathrm t((Y^*Y/N-I)^2)=m(m-1)/N                 \tag{12}
\]
by summing squared Fourier coefficients in the off-diagonal entries.
This bounds the nullity from above.
When the nullity vanishes, adjoining any later row leaves the rank equal to \(m\), giving (7) by (5).
Every finite enlargement of an injective section stays injective, so (12) proves the asserted approximation.
Multiplying row \(j\) on the left by \(g_{1,j}^{-1}\) and column \(c\) on the right by \(g_{c,i}^{-1}g_{1,i}\) preserves the singular law and gives exactly the labels (8).
This proves the conclusion about the generated groups.

### Choosing the entries in the descending subgroups

For each level in the original infinite set split \(A_j\) over its occupied left cosets \(uH_j\).
Use the representative one on the identity coset and any occupied label on each other coset.
Stack the blocks \(u^{-1}(A_j)_{uH_j}\), padding by zero blocks to \(K+1\), to make \(R_j\).
Use the uniform chain of [C2075 (2)–(5)](Yin_C_A2075_v1.md#the-iteration).
It gives
\[
         (1+K)^{-1}A_j^*A_j\le R_j^*R_j
             = E_{H_j}(A_j^*A_j)\le (Ld/a)^2 A_j^*A_j.
\]
Thus (3) holds.
The entries now use labels of \(H_j\), with at most \(K+1\) terms overall when the numerical coefficient matrices include all output rows.
The numerical list still has finitely many possibilities.
The identity label occurs, with the top block equal to \(I\) at that label by the sign condition.
By C2075 there is a label of \(T_j\) in \(H_j\), giving an odd label in this top block.
Place the identity and one such odd label first and second before thinning.

Apply the same infinite selection to these matrices.
Every constant ratio lies in every \(H_j\) along the final unbounded set and hence in the whole intersection by descent.
In particular, identity and the chosen odd label cannot lie in the same class, since \(H_{j+1}\) lies in the kernel of \(\chi_j\) on \(H_j\).
Choose them as the first two representatives.
All fixed right coefficients now belong to the rational group ring of the intersection.
The proof of (5), (7) and (12) applies with the new \(h\) and the entries in (8) lie in \(H_i\), as claimed.

## Current assessment

[Selected decision](#decision-reviewed-common-band)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T03:28 |
| status | open |
| reason | The proposed estimates and consequences await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Common band, strict rank growth or a positive tail bound, coset counts and both choices of arrays. |
| argument | [Argument](#argument) | Backward projections, passage off the kernel, rank and coset arguments, selection of labels and subgroup compression. |
| dependency | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Signed identities, fixed data and uniform bounds for the singular mass. |
| dependency | [C2075](Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | Uniform expectation comparison, descending subgroups, odd labels and coset formula. |
| dependency | [C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | The integral determinant bound excludes soficity in the stated case. |
| support | [C2234](Yin_C_A2234_v1.md#decision-reviewed-cut-separation) | Comparison with the kernel test from local functional dependence. |

### Decision reviewed-common-band

| Field | Value |
| --- | --- |
| date | 2026-12-29T03:32 |
| status | proved |
| reason | Backward cuts and bounded involutions give simultaneous lower estimates on the whole band. Projection off the previous kernel preserves the later output whenever rank does not increase, forcing the stated positive tail. Both choices of group labels meet the test. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Common band, strict rank growth or a positive tail bound, coset counts and both choices of arrays. |
| argument | [Argument](#argument) | Backward projections, passage off the kernel, rank and coset arguments, selection of labels and subgroup compression. |
| dependency | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Signed identities, fixed data and uniform bounds for the singular mass. |
| dependency | [C2075](Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | Uniform expectation comparison, descending subgroups, odd labels and coset formula. |
| dependency | [C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | The integral determinant bound excludes soficity in the stated case. |
| support | [C2234](Yin_C_A2234_v1.md#decision-reviewed-cut-separation) | Comparison with the kernel test from local functional dependence. |
| review | [R2201](../audits/reviews/Yin_R_A2201_v1.md#finding) | Independent check of the uniform estimates, rank alternatives, both array constructions and input interfaces. |
