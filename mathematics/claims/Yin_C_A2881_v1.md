---
author: Yin
---

# Complete translated columns can agree at finitely many places while their mean entropy increases separate

For Yin on 1 January 2027 UTC a strategic investigation on [S49](../strategies/Yin_S_A0049.md#route) proposed using the scored bases in [OpenAI, Theorem B.1, p. 97](../literature/pdf/Ope26j.pdf#page=97) on all the translated columns.
It supplied an eight-coordinate rotation and a way to match valuations at two.
I use a single parameter, two independent ordinary factors around each rotation, and an even lowest power to match relative precision including the units at two and at any prescribed finite set of odd primes.
The comparison applies directly to the entropy in [C2880](Yin_C_A2880_v1.md#statement).

## Statement

### Arithmetic data of two words

Let \(T\in M_k(\mathbb ZG)\) and take a word \(Q_0\) in the sense of [C2870 v2](Yin_C_A2870_v2.md#collecting-coefficients-and-splitting-the-spectral-law) on \(N=kd\ge9\) coordinates over its allowed group \(J\).
For a word \(Q\), with \(T_d=T^{\oplus d}\), form the full site matrices
\[
           A(Q)=\binom{Q}{T_d Q},\qquad A(Q)^*A(Q),\qquad
                  Q^*T_d^*T_d Q .                                     \tag{1}
\]
Use **all** translates in the rows and columns, indexing sites by types and elements of \(J\).
Every specified square submatrix is finite.
For a prime \(\ell\), normalize \(v_\ell(\ell)=1\) and use \(v_\ell(0)=+\infty\).

Fix a finite set of primes \(\mathcal S\) containing two, positive integers \(b,h\), and \(\epsilon>0\).
There are words \(Q_+,Q_-\) in the same dimension and group, and a monomial matrix \(M\) with signed group entries, such that
\[
            \|Q_+-M\|<\epsilon,\qquad \|Q_--Q_0\|<\epsilon               \tag{2}
\]
in operator norm.
For every minor of order at most \(b\) of any matrix in (1), at the same indices on both sides, the two values \(a_+,a_-\) are both zero or both nonzero with
\[
       v_\ell(a_+)=v_\ell(a_-),\qquad
       v_\ell(a_+/a_--1)\ge h\qquad(\ell\in\mathcal S).                 \tag{3}
\]
The same conclusion holds simultaneously for any additional prescribed finite list of rational polynomials in entries of (1) and their translates.
The supports of the two words can be kept in one fixed finite set depending only on the chosen pattern for \(Q_0\), independently of the precisions, places, order and extra tests.

There is also a growing order range at two.
For fixed data above one can take the approximations along a sequence satisfying (2), with fixed ordinary factors except for powers of one matrix.
More precisely, there are a constant \(\kappa>0\) and unbounded positive integers \(n\) such that at every order at most \(\kappa n\) all corresponding minors in (1) have equal valuations at two, including zeros.
The common least nonnegative exponent \(D\) clearing the coefficients of the words by \(2^D\) is at most \(C n\) with \(C\) fixed along this sequence.
Thus equality of valuations at two holds also through order at least a fixed positive multiple of \(D\), rounding down.
The constants can depend on the target word and the initial data.
We require the relative precision in (3) only for the prescribed tests.

### Consequences for real costs

For injective \(T\) write
\[
 \begin{split}
   L(Q)&=\frac1N\sum_{i=1}^N \log\|T_d Qe_i\|_2,\\
   B(Q)&=\frac1N\sum_{i=1}^N
                    \big(\phi_1(T_d Qe_i)-\phi_1(Qe_i)\big),\qquad
        \phi_1(q)=\log(\|q\|_1/\|q\|_2).
 \end{split}
\]
There are positive integers \(k\) tending to infinity and boundedly invertible integral inputs \(T\) on one fixed finitely presented torsion-free group, with at most three signed terms per row and per column, for which a choice of \(d,Q_0\) gives
\[
                 L(Q_+)-L(Q_-)\longrightarrow+\infty,\qquad
                 B(Q_-)-B(Q_+)\longrightarrow+\infty .                \tag{4}
\]
Here the places, \(b,h\) and extra tests can be prescribed separately **after** each target word.
For instance \(b\) may exceed the total number of columns in any prescribed number of translates of all types.
The conclusion holds with the real tolerance taken sufficiently small for each target.

For every finite submatrix with smaller dimension at most the order bound, the labeled column bases agree over the rationals by the common pattern of nonzero minors.
Thus at the same placements and scores the expected maximum on the right of [Theorem B.1, (B.1)](../literature/pdf/Ope26j.pdf#page=97) agrees.
Indeed the maximum for each realization of the linear functional uses just the labeled bases.
This observation uses the displayed expression only.
It gives no equality of real norms or of spectral values at a specified finite tensor power.
Formula (4) excludes recovery of these two real means up to a bounded error depending only on the row and column term bounds from the common data of bases, valuations and relative residues in (3).
It leaves open the [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) bounds depending on matrix size and total coefficient sum.

## Argument

### An eight-coordinate matrix

Use
\[
   B_0=\begin{pmatrix}0&-1&-1&-2\\1&0&-2&1\\1&2&0&-1\\2&-1&1&0\end{pmatrix},
   \quad D_0=\begin{pmatrix}B_0&3I_4\\-3I_4&-B_0\end{pmatrix},
   \quad W=(I_8+D_0)/4 .
\]
Then \(B_0^2=-6I_4,\ D_0^*=-D_0,\ D_0^2=-15I_8\) by multiplication, so \(W\) is orthogonal.
Its eigenvalues \(z,z^{-1}\) are the roots of \(2x^2-x+2\), of modulus one and infinite order since their sum is a nonintegral rational.
Let \(K=\mathbb Q(z)\).
Embed it in \(\mathbb Q_2\) by choosing \(v_2(z)=1\).
Indeed iteration of \(x\mapsto2(1+x^2)\) from zero converges to a root of valuation one, since this map contracts \(2\mathbb Z_2\) into itself.

For the two spectral projections \(P,\bar P\) of \(W\) in this order put
\[
                       X(t)=tP+t^{-1}\bar P .
\]
Their entries belong to \(K\), by interpolation at the two eigenvalues.
Extend \(X(t)\) by the identity off its eight chosen slots in dimension \(N\).
On the complex unit circle \(X(t)\) is a real special orthogonal matrix, \(X(z^n)\) is the extension of \(W^n\), and \(X(-t)=S X(t)\) for \(S\) negating just those eight slots.
There is an ordinary \(U\in SO(N)\) conjugating \(X(t)\) to \(X(t)^{-1}\).
In fact \(D_0/\sqrt{15}\) is an orthogonal complex structure, so its space splits into four orthogonal planes by taking a unit vector and its image successively in the orthogonal complements.
Reversing one axis in each plane has determinant one and negates this complex structure.
The identities extend as Laurent identities from the unit circle.

Every ordinary dyadic orthogonal matrix here is an allowed word.
For a unit column with least denominator \(2^j>1\), the number of odd numerators is divisible by four by the squared norm modulo four.
Partition the odd numerators into fours and choose signs giving residues \(1,1,1,-1\) modulo four on each.
The reflection on each such four subtracts half their sum, an odd integer, from the four numerators.
The resulting denominator exponent decreases.
Iterate until reaching a signed coordinate vector and clear successive columns on the unused coordinates, using orthogonality.
This proves the assertion, including when fewer than four coordinates remain because then a nonintegral unit column is impossible.

### A fixed shift pattern

Write the ordinary gates of \(Q_0\) as products of signed permutations and coordinate plane rotations, by orthogonal elimination.
Keep every shift and signed permutation fixed but allow an independent matrix \(G_i\in SO(N)\) at each rotation slot \(i\), with target \(R_i\).
Replacing every rotation by the identity gives \(M\).
We may insert a trivial rotation so there is at least one slot.
The product of these factors and its image under the convolution have fixed finite support bounds since only the fixed shifts and \(T\) affect group labels.
All site entries in (1) consequently come from a finite list of polynomials in the ordinary matrix entries, including zero.
For products and adjoints this follows by group-ring multiplication and inversion with ordinary transpose, since the coefficients are real.
Hence the minor and extra tests give just finitely many polynomial functions \(F((G_i)_i)\) on \(SO(N)\) in each slot.
Ignore those vanishing identically on this product.

For an angle \(\theta_i\) giving \(R_i\), choose the eight slots in \(X_i\) to include one axis of the plane and exclude its other axis.
Let \(S_i,U_i\) be the corresponding matrices above.
If \(H_i^0\) is the rotation of the same plane by \(-\theta_i/2\), then
\[
                        S_i H_i^0 S_i (H_i^0)^{-1}=R_i .
\]
Use independent ordinary factors \(Y_i,H_i,Z_i\in SO(N)\) and replace \(G_i\) by
\[
              Y_i X_i(t) H_i X_i(t)^{-1} Z_i .                         \tag{5}
\]
The parameter \(t\) is common to all slots.
Choose the ordinary factors close to \(I,H_i^0,(H_i^0)^{-1}\), respectively.
When \(t\) is sufficiently close to one at the complex place, specialization at \(t\) then approximates \(M\), and at \(-t\) approximates \(Q_0\).
Indeed the factors in (5) approach \(I,R_i\), respectively, as the ordinary and circle errors tend to zero.
Operator norm errors add under telescoping since all factors are orthogonal.

### The lowest power is even at generic factors

For each retained \(F\), let \(d_F\) be the least Laurent exponent occurring with a nonzero coefficient for some choice of ordinary \(Y_i,Z_i\) in
\[
                          F((Y_i X_i(t) Z_i)_i) .
\]
This is finite since degrees are bounded and at \(t=1\) every tuple is possible.
For (5), first use separate variables \(t,v\) in \(X_i(t)\) and \(X_i(v)^{-1}\).
Each \(t\)-exponent is at least \(d_F\).
Indeed with \(v\) fixed on the unit circle absorb the right factors into \(Z_i\).
A forbidden coefficient vanishes at every such \(v\), hence identically.
The same reasoning bounds every \(v\)-exponent below by \(d_F\), using conjugation by \(U_i\) to replace the inverse by \(X_i(v)\).
Setting \(v=t\) now gives lowest exponent at least \(2d_F\).

This bound is attained for some factors.
Taking \(H_i=U_i\) changes the middle three factors to \(X_i(t)^2 U_i=X_i(t^2)U_i\).
The \(U_i\) can be absorbed on the right, and the substitution \(t^2\) doubles the least possible exponent.
Thus the coefficient of \(t^{2d_F}\) at \(H_i=U_i\) is a nonzero function of the ordinary factors \(Y_i,Z_i\).
So is \(F((Y_i Z_i)_i)\).

Choose the \(Y_i,Z_i\) simultaneously dyadic in the required real neighborhoods with both of these functions nonzero for every retained \(F\).
This is possible since each nonvanishing condition is open and dense by real analyticity on the connected product of special orthogonal groups.
For a complex coefficient one may take its squared modulus.
Connectedness also follows from products of plane rotations, and the [rotation construction of C2870 v2](Yin_C_A2870_v2.md#realizing-plane-rotations-with-the-fixed-four-coordinate-operation) gives dense dyadic words there.

### Odd places and the common specialization

For each prescribed odd \(\ell\), choose an exponent \(a_\ell\) so large that if all \(H_i\) are the identity modulo \(\ell^{a_\ell}\), then at both \(t=z^n,-z^n\), for every positive integer \(n\),
\[
        v_\ell\big(F((G_i)_i)-F((Y_i Z_i)_i)\big)
                            \ge h+v_\ell\big(F((Y_i Z_i)_i)\big) .     \tag{6}
\]
Indeed \(X_i(\pm z^n)\) and its inverse are dyadic.
Thus (5) is congruent to \(Y_iZ_i\) at that precision, and the finite list of rational polynomials costs at most a fixed number of digits by clearing their coefficients.
The base values are nonzero, so (6) suffices for (3).

The dyadic rotations congruent to the identity modulo the product of those odd powers are dense in \(SO(N)\).
For the irrational plane rotation constructed by two reflections in C2870 v2, take a positive power reducing to the identity, possible in the finite matrix group modulo that product.
This power still generates a dense subgroup of the same circle.
Its signed permutation conjugates satisfy the same congruence, and the averaging of generators and product limit in that proof give all coordinate plane rotations in the closure.
Without odd places use ordinary density.

Choose \(H_i\) in these kernels and in the required neighborhoods keeping the coefficient of \(t^{2d_F}\) nonzero for every retained \(F\).
Indeed after the choice of \(Y_i,Z_i\) these coefficient functions are nonzero at the tuple \((U_i)_i\), so use open density again.
All ordinary factors are now fixed.
The Laurent polynomials have coefficients in \(K\) and lowest exponent \(2d_F\).
For \(n\) sufficiently large in the embedding at two the terms above this first exponent have valuation at least \(h\) more than the first term at \(t=\pm z^n\), simultaneously for the finite list.
The first term itself is identical at both signs because its exponent is even.
This proves (3) at two as well, including the relative precision.
Any discarded test vanishes at both signs.
There are arbitrarily large \(n\) with \(z^n\) as close to one as needed at the complex place by the infinite order of \(z\).
The dyadic orthogonal factors at both specializations give actual words, proving (2)–(3).

### A linear range in the exponent

Keep all choices in (5) fixed except the specialization.
Each of the three symbolic site matrices has finitely many Laurent entries up to index changes and a fixed bound on nonzero entries per row.
For Gram matrices, use transpose with group inversion on the symbolic entries without conjugating the parameter.
This agrees with the actual adjoint upon all the real specializations on the unit circle.
Let \(A\ge1\) be an integer clearing the coefficients of the Laurent entries into algebraic integers in \(K\).
Let \(D_1\ge1\) bound the sum of absolute values over each row of all Laurent coefficients after this clearing, in either complex embedding.
These are finite constants by the propagation bound.

For an order \(j\) minor multiply its Laurent polynomial by \(A^j\).
In both complex embeddings every coefficient has absolute value at most \(D_1^j\), by expansion over permutations and allowing repeated column choices in the absolute sum.
For a nonzero such coefficient its field norm is a nonzero integer of absolute value at most \(D_1^{2j}\).
Its two conjugates have nonnegative valuations at two since they are integral there.
Consequently in the chosen embedding each nonzero coefficient of the cleared polynomial has valuation between zero and \(2j\log_2 D_1\).
For \(j\le n/(2+4\log_2 D_1)\), at \(t=\pm z^n\) the lowest nonzero Laurent power strictly dominates all higher ones at two.
Even if the exponent is odd its two leading terms have the same valuation.
This proves the growing range after removing the common factor \(A^j\), also for identically zero minors.

The denominators contributed by each of \(W^n,W^{-n}\) divide \(2^{2n}\), and all other ordinary factors and the number of slots are fixed, proving the upper bound on \(D\).
In fact if a coefficient of the word is a nonconstant Laurent polynomial, its least power is negative, since it is real on the unit circle and hence the opposite coefficients are complex conjugates.
Its valuation at two then tends to minus infinity linearly in \(n\).
When the two real targets have disjoint tolerance neighborhoods such a coefficient necessarily exists.
In all cases equality of the valuations of the entries of \(Q_\pm\) gives the same least clearing exponent.

### Separating both real means

Use [C1222 (2)–(3)](Yin_C_A1222_v1.md#a-list-measured-in-units-of-trace) with \(f=\mathbf1_{(0,1)}\) and its fixed finitely presented torsion-free group.
Writing \(L_0,D',k\) for the parameters there called \(L,D,M\), the negative part of the logarithm in summed trace is \((1+o(1))L_0D'\) and \(k/D'=O(L_0^{1-\eta})\) for \(\eta=10^{-10}\).
This follows by integrating the decreasing rearrangement.
The positive part per coordinate is at most \(\log3\), since the row and column sums in absolute value are at most three, giving operator norm at most three by Cauchy–Schwarz.
Thus \(\mathcal P(T)/k\to-\infty\).
The sizes must tend to infinity along this sequence after passing to a subsequence, since a fixed finite generating list and bounded sizes give only finitely many pencils of the displayed form in C1222.

By [C2880 (1)](Yin_C_A2880_v1.md#a-single-coefficient-at-two-sites) with \(p=1,\ s=0\), choose \(Q_0\) with
\[
            B(Q_0)\ge\log K_1(T)-\mathcal P(T)/k-1,
\]
where \(K_1(T)\) is the largest absolute column sum.
Here \(1\le K_1(T)\le3\).
Repeat the word on more copies if necessary for \(N\ge9\), without changing either mean.
Since the absolute norm ratios are at most \(K_1(T)\),
\[
             L(Q_0)\le\log K_1(T)-B(Q_0)\le\mathcal P(T)/k+1.
\]
At the monomial word \(M\), the output columns are signed translates of nonzero integral columns.
Thus \(L(M)\ge0\), while \(B(M)\le\log3\).
Both means are continuous at these words on the fixed finite support bound of the construction.
Indeed operator norm controls every coefficient error and only finitely many positions are available, with nonzero Hilbert norms at the limits.
Choose the neighborhoods sufficiently small to lose at most one in each comparison.
This proves (4), with no choice of the arithmetic tests required before \(Q_0\).

## Current assessment

[Selected decision](#decision-reviewed-scored-bases)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T05:45 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Agreement of translated minors and any prescribed finite polynomial tests at finitely many places, the extra order range at two, the common scored basis data and the two unbounded real differences. |
| argument | [Argument](#argument) | One Laurent variable in the rotation pattern, the even lowest exponent, generic ordinary matrices in congruence kernels, coefficient norms and the sparse example. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | The word class and the ordinary rotation construction, applied also in an odd congruence kernel. |
| dependency | [C2880](Yin_C_A2880_v1.md#decision-reviewed-single-column) | The supremum of the mean single-column price increase at scale two. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | A fixed finitely presented torsion-free group with sparse invertible pencils and unbounded negative logarithms per type. |
| support | [Ope26j](../literature/pdf/Ope26j.pdf#page=97) | The scored basis expression on the right of Theorem B.1 only. |

### Decision reviewed-scored-bases

| Field | Value |
| --- | --- |
| date | 2027-01-01T05:57 |
| status | proved |
| reason | The lowest powers can be made even at all prescribed tests, while a common variable controls valuations through a growing order range. The two real separations concern increasing sizes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Agreement of translated minors and any prescribed finite polynomial tests at finitely many places, the extra order range at two, the common scored basis data and the two unbounded real differences. |
| argument | [Argument](#argument) | One Laurent variable in the rotation pattern, the even lowest exponent, generic ordinary matrices in congruence kernels, coefficient norms and the sparse example. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | The word class and the ordinary rotation construction, applied also in an odd congruence kernel. |
| dependency | [C2880](Yin_C_A2880_v1.md#decision-reviewed-single-column) | The supremum of the mean single-column price increase at scale two. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | A fixed finitely presented torsion-free group with sparse invertible pencils and unbounded negative logarithms per type. |
| support | [Ope26j](../literature/pdf/Ope26j.pdf#page=97) | The scored basis expression on the right of Theorem B.1 only. |
| support | [AGR20](../literature/pdf/AGR20--arxiv-v3.pdf#page=10) | Theorem 5.5 for attribution of exact generation of ordinary dyadic orthogonal matrices. |
| support | [LRS21](../literature/pdf/LRS21--arxiv-v2.pdf#page=2) | Definitions 2.4–2.6 and Theorem 3.5 on the following page identify the four-coordinate gate and the same generation statement. |
| review | [R2870](../audits/reviews/Yin_R_A2870_v1.md#finding) | All arithmetic comparisons, both real means and the scored basis interpretation. The attribution raised in this review is supplied below. |

For the ordinary generation step I checked [Amy, Glaudell and Ross, (2) and Theorem 5.5, pp. 9–10](../literature/pdf/AGR20--arxiv-v3.pdf#page=9) and [Li, Ross and Selinger, Definitions 2.4–2.6 and Theorem 3.5, pp. 211–212](../literature/pdf/LRS21--arxiv-v2.pdf#page=2).
Negating the last three rows and columns of the reflection and then interchanging rows two and three gives their normalized four-coordinate Hadamard matrix.
This supplies the attribution requested in R2870.
The local proof of generation remains self-contained.
