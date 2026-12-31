---
author: Yin
---

# Passing a small commutator through an integral kernel projection

For A0006 v2 on S49, [C2721](Yin_C_A2721_v1.md#statement) tests the omitted logarithm on one family of graph projections.
Here we treat kernels of all polynomial matrices in the extra variable and arbitrary scalar projections on its circle.
The positive singular values in a finite compression give a comparison at every threshold.
The argument uses both sides of the height cut in [C2210](Yin_C_A2210_v1.md#the-two-spaces-of-initial-segments).

## Statement

### A distributional estimate

Use a countable discrete group \(J\), left convolution, regular trace on \(M_J\), and the sum trace over matrix diagonals.
Let \(\mathcal H=L^2(\mathbb T)\) with Haar probability, \(Z\) multiplication by the circle variable, \(\mathcal T\) the product with the usual operator trace on \(\mathcal H\).
Take \(L\) a rectangular matrix over \(\mathbb C[J\times\mathbb Z]\) with \(k\ge1\) inputs and powers of the last generator in \(0,\ldots,h\).
Identify that generator with \(Z\) by Fourier transformation.
Let \(P\) be the orthogonal projection onto \(\ker L\), and take \(m\ge\max(1,h)\) integral.
Write \(X=P^{[m]}\) for its compression to heights \(0,\ldots,m-1\), acting on these heights alone.
Use
\[
       b_X(v)=\mathrm t\mathbf1_{(0,v]}(X),\qquad
       L_-(X)=\int_0^1 b_X(v)\,\frac{dv}{v}
\]
with \(\mathrm t\) the finite sum trace over \(J\).
Zeros are omitted and \(b_X(0)=0\).

For every orthogonal projection \(Q\) on \(\mathcal H\) with compact \([Q,Z]\), let \(s_j=s_j([Q,Z])\), \(j\ge1\), be the ordinary decreasing singular numbers, padded by zeros.
Act by \(Q\) on the circle coordinate only.
For every \(u>0\),
\[
             \mathcal T\mathbf1_{(u,\infty)}(|[Q,P]|)
                    \ \le\ 4\sum_{j\ge1} b_X(36m s_j/u).                \tag{1}
\]
There are no restrictions on where the singular vectors on the circle are supported.
In particular, if \(s_j\le C_0 e^{-c_0 j}\) with \(c_0,C_0>0\), then for every \(p>0\)
\[
       \mathcal T|[Q,P]|^p\le \frac4{c_0}
          \left(L_-(X)+mk\left(\log^+(36m C_0)+1/p\right)\right).       \tag{2}
\]
Both estimates allow infinity.

### The two torsion-free questions

Consider all torsion-free groups or all finitely presented torsion-free groups.
On either class the individual and uniform lower-bound questions in [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) are each equivalent to the corresponding finiteness or uniform upper bound for
\[
                 \sup_Q\ \mathcal T\mathbf1_{(1/4,\infty)}(|[Q,P]|),
           \qquad s_j([Q,Z])\le2e^{-j/2},                              \tag{3}
\]
for all integral \(L\) as above on the product with base in that class.
The supremum is over scalar projections as in (1).
One may replace the spectral count by \(\mathcal T|[Q,P]|^p\) for any fixed \(p>0\).
Uniformity here fixes a bound on the matrix dimensions, \(h\) and the total absolute coefficient sum.
Even the projection of C2721 alone and height width one suffice.
Effective bounds transfer, for example at \(p=2\).
A single fixed countable base with integer ranks for complex group-ring matrices also admits these equivalences.
The assertion about all torsion-free groups allows arbitrary cardinality by restriction of the integral inputs to their support subgroups.

## Argument

### Both spaces at the cut

Write \(P_j\) for the Fourier coefficients in \(Z\), with \(P_{-j}=P_j^*\).
Identify the nonnegative and negative half-lines separately with nonnegative indices, using heights \(i\) and \(-1-i\).
Let \(F\) be the block of \(P\) from the negative half to the nonnegative half.
Its entries are \(P_{i+j+1}\) for \(i,j\ge0\).
Let \(V_+,V_-\) be the closures of the ranges of \(F,F^*\), respectively, with traces over \(J\) including the corresponding height coordinates.
They have the same finite dimension \(E\le hk\) by [C2210 (1)](Yin_C_A2210_v1.md#a-finite-compression).
Use the same symbol \(F\) for the map \(V_-\to V_+\).

The backward shift leaves each of the two spaces invariant, by the Hankel matrices just described or by the [half-line computation in C2210](Yin_C_A2210_v1.md#the-two-spaces-of-initial-segments).
Use \(S_+,S_-\) for its two restrictions, and \(B_\pm\) for height index zero extraction on those spaces.
Then
\[
           P_{i+j+1}=B_+ S_+^i F (S_-^*)^j B_-^*.                     \tag{4}
\]
Indeed \(B_+ S_+^i\) extracts index \(i\), and the adjoint of the analogous extraction at \(j\) on the negative side inserts at \(j\) and projects to \(V_-\).
The original block kills the orthogonal complement of that space.

For either sign write \(S=S_\pm,\ T=S^m,\ D=I-T^*T,\ D'=I-TT^*\) in its finite trace corner.
Both defects are injective in the corner, and
\[
                             b_{D'}(v)=b_D(v)\le b_X(v) .             \tag{5}
\]
In fact the two laws agree by polar decomposition in the finite corner.
On the plus side the proof of [C2210 (4)–(5)](Yin_C_A2210_v1.md#the-two-spaces-of-initial-segments) gives the comparison before integration.
With \(Q_0\) the projection in that proof and \(I_m\) restriction to the first \(m\) heights, it gives
\[
            0\le Q_0 X Q_0\le Y Y^*,\qquad Y=Q_0 I_m|_{V_+},
                         \qquad Y^*Y\le D .
\]
Here \(Q_0\) is under the support of \(X\) and has trace \(E\), so the compression is injective there.
All comparisons use equal trace dimensions \(E\) after compression.
A subspace with form at most \(v\) for the compression has the same bound in the support of \(X\), so its dimension is at most \(b_X(v)\).
This proves (5) with the kernel omitted.
On the minus side reflect heights by \(j\mapsto -1-j\), corresponding to inversion of \(Z\) and a scalar shift.
Multiplying the reflected system by \(Z^h\) puts it in the same height range without changing the kernel.
The compressed matrix on the negative heights through \(-m\) has the same law as \(X\), by translation of the interval and a reversal of order.
This proves (5) there as well.
Zero state spaces give zero contributions.

### Two bounded factors

For \(|z|<1\), on either side we have
\[
                   \|B_\pm(I-z S)^{-1}(D')^{1/2}\|\le3\sqrt m .        \tag{6}
\]
In fact, for \(x\) in the state space,
\(\sum_{j=0}^{m-1}\|B_\pm S^j x\|^2=\|D^{1/2}x\|^2\) by dropping the first \(m\) coordinates.
Take \(x=(I-z^m T)^{-1}(D')^{1/2}y\).
Using \(x=z^m T x+(D')^{1/2}y\), we have
\[
 \begin{split}
        \|D^{1/2}x\|^2
             &\le2\|(D')^{1/2}T x\|\,\|y\|+\|y\|^2\\
             &\le2\|D^{1/2}x\|\,\|y\|+\|y\|^2 .
 \end{split}
\]
The second inequality uses \(T^* D'T=T^*T-(T^*T)^2\le D\).
Hence \(\|D^{1/2}x\|\le(1+\sqrt2)\|y\|\).
Apply Cauchy–Schwarz to the sum \(\sum_{j=0}^{m-1}z^j B_\pm S^j x\), which is the left operator in (6) on \(y\) by the geometric identity.

### Resolvents and the singular numbers on the circle

For \(0<r<1\) set \(P_+(r)=\sum_{n\ge1} r^n Z^n P_n\) and \(P(r)=P_0+P_+(r)+P_+(r)^*\).
Tensor identities on the state and circle coordinates will be suppressed.
Expanding the commutator of \(Z^n\) and using (4) gives
\[
 \begin{split}
        [Q,P_+(r)]
             &=r\, U_+\big([Q,Z]\otimes F\big)U_-^*,\\
       U_+&=B_+(I-r Z S_+)^{-1},\qquad
       U_-=B_-(I-r Z^* S_-)^{-1}.                                    \tag{7}
 \end{split}
\]
Here the term \(Z^i[Q,Z]Z^j\) uses the coefficient \(P_{i+j+1}\).
All sums in (7) converge absolutely in norm at fixed \(r\).
By (6) the norms of \(U_\pm (D'_\pm)^{1/2}\) are at most \(3\sqrt m\) uniformly in \(r\).

Use singular vectors of \([Q,Z]\) on its input and output side.
For each \(j\) with \(s_j>0\), in these coordinates put
\[
             \delta_j=36m s_j/u,\qquad
             E_{j,\pm}=\mathbf1_{(\delta_j,\infty)}(D'_\pm).
\]
In the middle of (7), split \(s_jF\) into \(s_j E_{j,+} F E_{j,-}\) and the difference.
The direct sum of the differences has rank at most
\[
                        2\sum_j b_X(\delta_j)                           \tag{8}
\]
by (5), since the difference in each block is a sum with range in the deleted plus space or input in the deleted minus space.
Here and in (8) the trace on the circle coordinate is the ordinary trace, with one input and output line per singular pair.
The same upper bound holds after the outside multiplications, by polar decomposition and subadditivity of dimensions.

In the retained middle put \((D'_+)^{1/2}\) and \((D'_-)^{1/2}\) next to \(U_+\) and \(U_-^*\), respectively.
The remaining operator has norm at most
\[
                             \sup_j s_j/\delta_j\le u/(36m),
\]
since the inverse square roots on the selected subspaces have norm at most \(\delta_j^{-1/2}\), \(\|F\|\le1\) and this part is still a direct sum between the two orthonormal lists.
Thus (6) makes the retained contribution to (7) of norm at most \(u/4\).
The factorization uses only bounded products, even for an infinite list, as the remaining direct sum has the uniform bound just given.
For an empty list the commutator is zero.

Since \([Q,P(r)]=[Q,P_+(r)]-[Q,P_+(r)]^*\), the result is a sum of a term of norm at most \(u/2\) and one of rank at most twice (8).
The spectral subspace strictly above \(u\) for the absolute value has zero meet with the kernel of this latter term, so its trace is at most twice (8).

The Fourier weights \(r^{|n|}\) are those of the positive Poisson kernel of integral one by summing two geometric series.
Thus \(P(r)\) is a positive contraction and converges strongly to \(P\) as \(r\uparrow1\).
Indeed rotations act strongly continuously by conjugation by the diagonal phases on heights and the Poisson kernels concentrate at the identity.
The commutators and their adjoints therefore converge strongly with a common bound.
The upper bound on the trace of the open spectral tail passes to this limit.
To see this, approximate the tail indicator increasingly by nonnegative continuous functions bounded by it.
Continuous functional calculus gives strong convergence for each such function of the absolute value, and the trace is lower semicontinuous by taking finite diagonal sums in the circle basis.
This proves (1).

### Summing the estimate

For \(s_j\le C_0 e^{-c_0 j}\), a positive spectral value \(v\le1\) of \(X\) contributes at most
\[
                  c_0^{-1}\left(\log^+(36m C_0)+\log(1/u)+\log(1/v)\right)
\]
indices in (1) when \(0<u\le1\).
Integrate over the positive spectrum and then against \(p u^{p-1}\,du\) on this unit interval.
The latter measure has total mass one and integral \(1/p\) against \(\log(1/u)\).
The commutator of two projections has norm at most one by its off-diagonal form.
This proves (2).

For the forward implication of the torsion-free equivalences, individual finiteness on the stated class implies integer ranks for complex matrices there by [C1396](Yin_C_A1396_v1.md#statement) with trivial finite subgroup.
For one fixed base assume those ranks as stated.
Take \(m=\max(1,h)\).
By [the finite interval argument of C2210](Yin_C_A2210_v1.md#returning-to-integral-coefficients-on-the-base) the positive small singular counts of \(X\) are bounded by those of one integral matrix on the base.
Indeed the finite average \(Z_m\) there is dominated by \(X\) on their common support.
It is a fixed rational regular expression in the base labels, so its counts are bounded by those of an integral matrix by [C1093 (1)](Yin_C_A1093_v1.md#from-a-regular-expression-to-an-integral-matrix).
Pad this matrix by zero rows or columns to a square.
The dimension and coefficient cost are effectively bounded in terms of the indicated parameters.
This gives the required bound on \(L_-(X)\), since the positive part of the logarithm on the test square is bounded by the order times the logarithm of one plus the coefficient sum.
Now use (2), and bound the count in (3) by \(4^p\) times the moment.
All estimates are uniform over the allowed \(Q\).

Conversely the fixed projection of [C2721](Yin_C_A2721_v1.md#statement) satisfies the required decay.
Using just the row there gives the lower-bound questions from either test with the stated costs.
For uncountable bases one can pass to the countable subgroup generated by the positions in the coefficients, since the base operators and their projections act in identical copies on right cosets, and the circle operator is unchanged.
For the finitely presented assertion the proof uses the given base without passing to a possibly infinitely presented subgroup.

## Current assessment

[Selected decision](#decision-reviewed-kernel-commutator)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T10:17 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A distributional comparison for arbitrary scalar projection commutators with a polynomial kernel projection, all positive powers for exponential input decay, and the two torsion-free equivalences. |
| argument | [Argument](#argument) | Both halves of a Hankel matrix, the two defect distributions, resolvents, singular vectors on the circle, passage to the boundary and comparison with integral tests. |
| dependency | [C2210](Yin_C_A2210_v1.md#decision-reviewed-logarithmic-crossing) | The finite trace spaces at the cut, the defect comparisons and the finite integral test for the compression. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Integer ranks forced by individual finiteness on the corresponding torsion-free class. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Integral comparison for the finite regular expression. |
| dependency | [C2721](Yin_C_A2721_v1.md#decision-reviewed-fixed-commutator) | The fixed projection and graph giving the reverse implication. |

### Decision reviewed-kernel-commutator

| Field | Value |
| --- | --- |
| date | 2026-12-31T10:22 |
| status | proved |
| reason | The two backward shifts control the same defect laws through the finite compression. Orthogonality in both singular vector lists then gives a uniform norm bound outside the indicated trace and the open-tail estimate passes to the boundary. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A distributional comparison for arbitrary scalar projection commutators with a polynomial kernel projection, all positive powers for exponential input decay, and the two torsion-free equivalences. |
| argument | [Argument](#argument) | Both halves of a Hankel matrix, the two defect distributions, resolvents, singular vectors on the circle, passage to the boundary and comparison with integral tests. |
| dependency | [C2210](Yin_C_A2210_v1.md#decision-reviewed-logarithmic-crossing) | The finite trace spaces at the cut, the defect comparisons and the finite integral test for the compression. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Integer ranks forced by individual finiteness on the corresponding torsion-free class. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Integral comparison for the finite regular expression. |
| dependency | [C2721](Yin_C_A2721_v1.md#decision-reviewed-fixed-commutator) | The fixed projection and graph giving the reverse implication. |
| review | [R2708](../audits/reviews/Yin_R_A2708_v1.md#finding) | Independent review of both transfer estimates, singular lists, limit passage and the stated individual and uniform equivalences. |
