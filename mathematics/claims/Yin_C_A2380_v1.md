---
author: Yin
---

# Signed addition costs and the exact nullity of sparse tensor selections

The tensor amplification in [C2372](Yin_C_A2372_v1.md#statement) is governed by the derivative of a probability.
The same derivative counts the nullity at the ends of the finite section and gives a lower bound for signed addition cost.
In the section construction the logarithmic loss per addition is bounded for a fixed input, even when the fraction of coordinates retained tends to zero.
The key is to compute a periodic convolution by copying inputs of one section and using only the outputs unaffected by the boundary.
This avoids any loss proportional to the number of output coordinates.

I obtained the estimates on 29 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They complement [C2375](Yin_C_A2375_v1.md#statement), which gives a spectral estimate and permits errors at positive density.
Here the computation is exact.

## Statement

Take a square integral matrix \(A\) of positive size over a discrete group \(J\), with finite omitted-zero logarithm \(\mathcal P_J(A)\).
Use regular traces summed on matrix diagonals.
Write \(k=\mathrm t(\ker A)\) for the trace of the kernel projection and \(L_+(A)\) for the integral of the positive part of the logarithm on the positive singular values.

Use [C2372](Yin_C_A2372_v1.md#a-principal-block-of-a-unimodular-change-of-coordinates) with \(n\ge1\) copies, any increasing family \(\mathcal U\), its probability polynomial \(f=f_{\mathcal U}\), first block proportion \(p=a/m\) and
\[
             \rho=m^{n-1} f'(p),\qquad w=m^n f(p),\qquad
             D=\max_{|z|=1}\|B(z)\|\ge1 .
\]
Thus \(w\) is the selected width before taking sections and \(\rho\ge0\), by coupling the Bernoulli sets with independent uniform variables.
Let \(X(t)\) be the selected polynomial and \(Y_l=R_l^*\Pi_l R_l\) the section after reversing outputs.
The ambient size is \(N=l m^n\).
When explicitly using the constant construction take \(A\) injective, \(B(0)\) throughout and \(l=1\).

In the polynomial construction for every \(l>6n\),
\[
 \begin{split}
             \mathrm t(\ker Y_l)&=4k\rho ,\\
             \mathcal P_{J^n}(Y_l)&\ge
             2l\rho\,\mathcal P_J(A)-4k\rho n\log D .                 \tag{1}
 \end{split}
\]
For \(k=0\) the logarithm is exactly the first term.

Count only additions of two earlier coordinates in a linear circuit, allowing signs, unitary left multipliers, reuse, copies and zero at no charge.
Use the group von Neumann algebra or a trace-preserving inclusion in another finite von Neumann algebra.
If \(s\) additions suffice to compute \(Y_l\) exactly in the polynomial construction, then for every \(l>2n\)
\[
                     s\log 5\ \ge\ 4(l-2n)\rho L_+(A).              \tag{2}
\]
In particular there is a constant \(C_A<\infty\) such that \(\mathcal P(Y_l)\ge-C_A s\) for all \(l>6n\), independently of the selection.

In either construction suppose instead that \(s_R\) additions suffice to compute the matrix \(R_l\).
For the selector \(C_0\) called \(C\) in C2372 let \(\alpha=\log\det(I+C_0^* C_0)\).
Then
\[
         s_R\log 5+N\log 2\ \ge\ \log\det(R_l^* R_l)
                                  \ \ge\ l\rho\alpha .               \tag{3}
\]
Here the determinants are ordinary scalar ones.
The second inequality is equality for the constant construction.
For nonzero \(A\) this bounds the logarithmic loss by \(O_A(s_R+N)\) in both constructions, using \(l>6n\) for sections.

For a separate bound on the constant construction suppose a unitary representation of \(J\) in a finite tracial algebra of trace one takes \(A\) to an injective \(A'\) of finite logarithm.
If the circuit for \(Y_1\) uses only group translations and signs as multipliers, then
\[
                          s\log 5\ \ge\ 4\rho\,\mathcal P(A').      \tag{4}
\]
A positive logarithm in one such representation thus suffices for a linear bound in \(s\) for that construction.
We do not assume there is always such a representation.
In particular (2) concerns sections and need not be applied to the separate constant construction.

## Argument

### Nullity as an additive order

Use the logarithmic ring of [C2372](Yin_C_A2372_v1.md#laurent-series-and-the-two-ends-of-a-finite-section), with the unit and triangular calculus recorded there from [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
For a square power series \(S\) over that ring with Laurent inverse of lowest degree at least \(-d_S\), write \(S_l\) for its section modulo \(t^l\).
For \(l>d_S\) the kernel is supported on the last \(d_S\) positions and the image contains all vectors supported there if \(l\ge2d_S\), by the Laurent inverse.
Here images are taken with closure, or equivalently on affiliated columns.
The kernel dimension \(\kappa(S)\) is independent of \(l>d_S\), since the equations on the last \(d_S\) positions are identical after translation.

For such series \(T,S\) take \(l>d_T+d_S\).
The kernel of \(T_l\) is contained in the image of \(S_l\), which contains all vectors vanishing on the first \(d_S\) positions.
Rank addition on affiliated columns gives
\[
                          \kappa(TS)=\kappa(T)+\kappa(S).
\]
Since \(\kappa(tI)\) is the size, extend this formula to Laurent units by shifting the series into nonnegative degrees and subtracting the shift times the size.
This order is zero on shears by sign conjugation and additive on direct sums.
It obeys the tensor formula of [C2372 (5)](Yin_C_A2372_v1.md#laurent-series-and-the-two-ends-of-a-finite-section), by factoring into separate amplified units, since tensoring by a tracial unit of trace one preserves kernel dimensions.

Put \(H(t)=Y+t^2 I\), where \(Y\) has off-diagonal entries \(A,A^*\) and zero diagonal blocks.
On its kernel \(Y\) contributes \(2k\) dimensions with order two, and on the complement \(H\) is a power series unit.
Thus \(\kappa(H)=4k\).
The full \(B(t)\) has order zero, so its remaining Schur pivot has order \(-4k\).
Compressing the tensor factorization to the increasing family preserves the triangular factors with zero order and the selected diagonal pivots, as in [C2372 (6)](Yin_C_A2372_v1.md#keeping-an-increasing-collection-of-coordinate-blocks).
Each retained set \(S\) contributes
\[
      4k\,a^{|S|}(m-a)^{n-|S|}
                      \left(\frac{|S|}{a}-\frac{n-|S|}{m-a}\right).
\]
The sum is \(4k\rho\).
The inverse of \(X\) has no power below \(-6n\), giving the nullity in (1).

### A bound for the constant term of the section formula

In the factorization of [C2372 (3)](Yin_C_A2372_v1.md#laurent-series-and-the-two-ends-of-a-finite-section), successively remove \(I-P+tP\) on the right, with \(P\) the kernel projection of the current constant term.
Each step lowers the bound on the pole of the inverse by one and preserves polynomiality for a polynomial input.
This gives
\[
                        X(t)=F(t)U(t),
\]
where \(F(0)\) is invertible in the logarithmic ring and \(U\) is a product of at most \(6n\) such factors.
On the unit circle \(U(z)\) is unitary.
Thus \(\|F(z)\|=\|X(z)\|\le D^n\), so \(\|F_l\|\le D^n\) by compression of multiplication on circle polynomials.
Moreover \(F_l\) is triangular with invertible constant diagonal in the logarithmic ring.
Its logarithm is \(2l\rho\,\mathcal P(A)\) by the slope computation in C2372, since each factor removed has slope zero.

For \(l>6n\) the section \(U_l\) is a partial isometry.
Indeed \(U\) acts isometrically by multiplication on nonnegative Fourier positions.
Its range contains all vectors supported from position \(6n\) onward, since multiplication by \(U^*\) then creates no negative positions.
With \(Q_l\) the projection onto the first \(l\) positions, the range projection commutes with \(Q_l\), and \(Q_l U=Q_l U Q_l\) on nonnegative positions.
Hence \(U_l U_l^*\) is a projection.
Its complementary dimension is \(4k\rho\), since \(F_l\) is injective and \(X_l=F_l U_l\).

The logarithm off the kernel of \(X_l\) is therefore the logarithm of \(F_l\) on the range of \(U_l\).
The remaining diagonal block, from the orthogonal complement to the orthogonal complement of the first image, has logarithm at most \(4k\rho n\log D\).
Both blocks have inverses on their supports in the logarithmic ring by triangularity of \(F_l\) in these decompositions and compression of its inverse.
Subtracting the second logarithm gives (1), unchanged by output reversal.

### A square output with dense range

If a circuit of cost \(s\) computes a square matrix \(T\) with dense range and finite logarithm, then
\[
                            2\mathcal P(T)\le s\log 5 .              \tag{5}
\]
Indeed store the input rows and each newly computed sum, absorbing unary operations into uses.
For the resulting stack \(Z\), [C2375 (8)](Yin_C_A2375_v1.md#signed-additions-and-inverse-moments) bounds the logarithm of \(Z^*Z\) by \(s\log5\) before appending outputs.
A dense-range output cannot have a zero row or use two unitary translates of the same stored row, since either would impose a bounded nontrivial row relation.
Therefore \(T^*T\le Z^*Z\) directly.
Monotonicity of the singular integral, or regularization by adding a positive scalar to both matrices, proves (5).

### Periodic inputs to one section

For almost every \(z\) on the unit circle, \(H(z)\) is injective with finite logarithm and
\[
                  \int_{\mathbb T}\mathcal P(H(z))\,dz=2L_+(A)       \tag{6}
\]
for normalized Haar measure.
Indeed for each real spectral value \(x\) of \(Y\) the average of \(\log|x+z^2|\) is \(\log^+|x|\), taken as zero at \(x=0\).
For \(|x|\ne1\) expand the logarithm after removing the larger modulus.
For \(|x|=1\) the same average follows by letting the smaller radius tend to one, since near the possible zero the negative part is bounded by a constant plus the absolute logarithm of the angular distance, using the imaginary part there.
The positive parts are uniformly bounded on the bounded spectrum, so the negative parts have uniformly bounded integrals as well.
Integrating the scalar identity over the spectral measure gives (6) and excludes a kernel almost everywhere, counting a zero as log minus infinity for this argument.

For these \(z\) both pivots in [C2372 (6)](Yin_C_A2372_v1.md#a-principal-block-of-a-unimodular-change-of-coordinates) are units in the logarithmic ring.
The full \(B(z)\) has logarithm zero by its shears and the signed permutation, evaluating the formal adjoint as \(V(\bar z)^*\).
The same triangular tensor computation as for the order gives an injective matrix with
\[
                          \mathcal P(X(z))=\rho\mathcal P(H(z)).
\]
In particular the logarithm here is finite.

Let \(h=l-2n>0\) and let \(S_\omega\) be the shift on \(h\) positions sending each position to the next and the last to the first with multiplier \(\omega\in\mathbb T\).
Take the square matrix \(T=X(S_\omega)\).
For almost every \(\omega\), Fourier diagonalization gives a direct sum of the \(X(z)\) over the roots \(z^h=\omega\), with dense range and finite logarithm.
Consequently
\[
                       \int_{\mathbb T}\mathcal P(T)\,d\omega
                                  =2h\rho L_+(A).
\]

A single circuit for \(Y_l\) computes \(T\) at the same addition cost with arbitrary unitary multipliers.
Undo the output reversal and supply positions \(-2n,\ldots,h-1\) by extending the \(h\) inputs according to \(v_{i-h}=\omega v_i\).
Take only the outputs in positions \(0,\ldots,h-1\).
Since \(X\) has degree at most \(2n\), these outputs are precisely the cyclic convolution, including the wraparound phases even for \(h<2n\).
The input operations are copies and scalar unitaries.
Averaging (5) now proves (2).

If \(L_+(A)>0\), (1) and (2) give the asserted linear bound since \(n<l/6\).
Otherwise \(\|A\|\le1\), so every row and column has at most one signed group element by the integral squared norms on delta vectors for \(A,A^*\).
In this case diagonal group unitaries on the two halves of \(Y\) remove the group labels of every matched pair.
Give the second and fourth blocks of \(B\) the same diagonal unitaries as the first, and give the third block the entries copied by \(C_0\).
This makes the shears unchanged under conjugation and removes the labels in \(D_0\).
The tensor selection and sections thus reduce to ordinary integer matrices, of nonnegative logarithm by the sum of squares of the maximal minors, including the zero matrix by convention.

### The selector and other representations

In the constant construction \(R_1^* R_1\) is the selected compression of \((V(0)^* V(0))^{\otimes n}\).
This full factor has determinant one and its first pivot is \(I+C_0^* C_0\).
The tensor calculation gives logarithm \(\rho\alpha\).
In a polynomial section, project each output position orthogonally onto the range of the constant coefficient of the selected \(V(t)^{\otimes n}\).
After this projection the section is a square triangular operator in orthonormal coordinates with the same constant diagonal map at every position.
Its Gram logarithm is \(l\rho\alpha\).
Projection only decreases the Gram matrix, proving the second inequality of (3).
The first follows from the stack estimate [C2375 (8)](Yin_C_A2375_v1.md#signed-additions-and-inverse-moments), appending the \(N\) outputs and using \(R_l^* R_l\le I+R_l^* R_l\).
For nonzero input \(\alpha>0\), and the loss bound follows from (1) or the constant logarithm formula.

Finally a computation with group labels and signs gives an identity of matrices over the group ring by faithfulness of left convolution there.
Map each copy into a separate tensor factor of the given representation.
The constant tensor formula gives logarithm \(2\rho\mathcal P(A')\) and an injective matrix, by the logarithmic inverses of \(A'\) and its adjoint.
The trace is finite, so the range is dense.
Apply (5) to obtain (4).

## Current assessment

[Selected decision](#decision-reviewed-cyclic-inputs)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:21 |
| status | open |
| reason | Independent verification is pending for the order calculation, the section boundary, periodic inputs and the two other circuit comparisons. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Nullity, section logarithm and circuit costs for arbitrary increasing selections, the selector and a separate representation test. |
| argument | [Argument](#argument) | Additive order, inner polynomial, dense range, cyclic inputs, scalar Gram matrix and change of representation. |
| dependency | [C2372](Yin_C_A2372_v1.md#decision-reviewed-tensor-selection) | Construction, formal factorizations, slopes and tensor compression. |
| dependency | [C2375](Yin_C_A2375_v1.md#decision-reviewed-signed-additions) | Cost of the Gram matrix of a circuit before and after appending outputs. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Additivity for logarithmic units and in matrix corners. |

### Decision reviewed-cyclic-inputs

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:25 |
| status | proved |
| reason | The review verifies the additive order, the bound at the section ends, periodic input recovery, the selector estimate and the additional representation test, including degenerate inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Nullity, section logarithm and circuit costs for arbitrary increasing selections, the selector and a separate representation test. |
| argument | [Argument](#argument) | Additive order, inner polynomial, dense range, cyclic inputs, scalar Gram matrix and change of representation. |
| dependency | [C2372](Yin_C_A2372_v1.md#decision-reviewed-tensor-selection) | Construction, formal factorizations, slopes and tensor compression. |
| dependency | [C2375](Yin_C_A2375_v1.md#decision-reviewed-signed-additions) | Cost of the Gram matrix of a circuit before and after appending outputs. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Additivity for logarithmic units and in matrix corners. |
| review | [R2349](../audits/reviews/Yin_R_A2349_v1.md#finding) | Independent verification of the full statement and argument at the specified dependencies. |
