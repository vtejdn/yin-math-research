---
author: Yin
---

# Realizing both coefficient tables at the signed norm scale

Each of the two tables with factors supported on the primes two and three occurs at norm excess of order \(2^{-N/2}\) in all sufficiently large square sizes \(N\).
The size needed to start is linear in the logarithmic height.
The logarithmic cost at a kernel has a uniform error of order the nullity, even when the height varies.

I obtained the construction on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It reverses [the coefficient restriction of C1781](Yin_C_A1781_v1.md#statement) using a choice of order in [the series construction of C1779](Yin_C_A1779_v1.md#realizing-all-powers-at-bounded-cost-per-factor).

## Statement

Take elements \(a,b\) generating a noncyclic subgroup of a torsion-free group \(G\).
Use the scalar
\[
 T=u+va+wb+zab,\qquad
 \begin{pmatrix}u&w\\v&z\end{pmatrix}
              =\operatorname{diag}(p_0,p_1) M\operatorname{diag}(q_0,q_1)
\]
where the factors are nonzero signed integers with no prime factors other than two and three, \(\gcd(p_0,p_1)=\gcd(q_0,q_1)=1\) and
\[
    M=\begin{pmatrix}1&1\\1&-1\end{pmatrix}
             \quad\text{or}\quad
      \begin{pmatrix}-2&1\\-1&1\end{pmatrix},\qquad
    L=\sqrt{p_0^2+p_1^2}\sqrt{q_0^2+q_1^2}\ge2 .
\]
Use left convolution, regular nullity \(\nu\) and logarithm \(\mathcal P\) omitting zero, with the summed group trace.
Put \(\lambda=3/\sqrt2\).

There is an absolute \(C>1\) such that at **every** integer \(N\ge C\log L\) there is a square matrix \(F\) of size \(N\) over \(\mathbb ZG\) with
\[
 \begin{split}
       \|F\|_{\rm full}&\le \lambda+C L^C\,2^{-N/2},\\
       \nu(F)&=\nu(T),\\
       \mathcal P(T)+\nu(T)(\log(NL)-C)
             &\le \mathcal P(F)
             \le\mathcal P(T)+\nu(T)(\log(NL)+C).                  \tag{1}
 \end{split}
\]
The norm is the supremum over unitary representations.
The two logarithms can be simultaneously \(-\infty\).
Every edge has scalar coefficient \(1\) or \(-1\), in a simple connected bipartite graph of maximum degree three.
Only one edge each carries \(a,b\) and the other labels are trivial.
The pattern and signs are independent of the group and the two elements.

## Argument

### Ordering the blocks in one attachment

Use the graph and port order of [C1782](Yin_C_A1782_v1.md#statement).
Consider one coefficient pair, denoted for now by \(d_+,d_->0\) for the desired absolute factors of exponents zero and one.
The marked incidence is the one carrying the variable.
Use the finite graph \(K\) of [C1779](Yin_C_A1779_v1.md#realizing-all-powers-at-bounded-cost-per-factor) with the two terminal states there.
The first terminal is joined to the marked port and the second to the other port by paths of odd length, so choose the side of each terminal opposite its port.
At the first terminal, using the incidence deletes that terminal from the internal determinant.
Omitting the incidence retains the terminal by alternation along the path.
The status of the other terminal is then forced by balance, so the two factors have exactly the desired absolute values.

In detail, write \(d_+/d_-=2^p3^q\).
Use \(|p|\) squares of determinant modulus two and \(|q|\) six-vertex graphs of determinant modulus three from C1779, assigning each block to the numerator or denominator according to the sign of its exponent.
The two prescribed absolute factors are recovered since they are coprime.
Order the signed increments \(\pm\log2,\pm\log3\) from these assignments so that every partial sum is between
\[
              \min(0,S)-\log3\quad\text{and}\quad
              \max(0,S)+\log3,\qquad S=\log(d_+/d_-).              \tag{2}
\]
While both signs remain, use a negative increment if the current sum is positive and a positive one otherwise.
Until one sign is exhausted the partial sums stay within \(\log3\) of zero, and afterwards they move monotonically to \(S\).
As in C1779, odd joining lengths preserve the assignment and even ones reverse it, and an extra edge at either end allows both the initial status and the final side to be chosen.
We may exchange the sides of each finite block to fit.
Use the same two fixed lengths as there, so \(K\) with two rays has norm at most \(\lambda-\epsilon\) for a fixed \(\epsilon>0\).
For \(p=q=0\) use the single edge or two-edge path there.

### Size, determinant and norm

Build both attachments this way.
With length one at the four incidences the graph is square, of size \(N_0\le C_0\log L\) for an absolute \(C_0\).
Indeed the opposite-side connections have balanced internal sizes, and for the same-side pairs one graph has one extra row and the other one extra column.
The size bound follows from the fixed lengths and the sum of the numbers of prime factors counted with multiplicity.
The degrees are at most three in the two finite models including the connections, and the graph is simple and connected.

Take four integers \(r_i\) differing by at most one with sum \(N-N_0\).
Use lengths \(2r_i+1\) at the incidences, putting the two labels at the specified square ports of C1782.
For sufficiently large absolute \(C\) the minimum length \(l\) satisfies \(l-1\ge N/6\).
The matching tables have the required signs up to separate factor signs, since the four absolute values agree and the two products have the prescribed signed ratio.
Changing the sign at a marked incidence multiplies precisely the terms using its variable by \(-1\).
We can therefore obtain the required coefficients up to one overall sign.
The determinant with commuting variables has exactly the four indicated terms and we can use C1782.

To estimate the full norm, in any unitary representation eliminate the interiors of the four long paths in \(\lambda I\) minus the Hermitian dilation.
This is legitimate since those interiors have norm at most two, and the unitaries can be moved to one end of each path.
Compare with the forms after separately eliminating infinite rays at all eight endpoints.
The form at the square is positive semidefinite by [C1774 v2](Yin_C_A1774_v2.md#all-additions-to-the-square), and those on the two internal graphs are at least \(\epsilon I\) since the minimized extension includes the original coordinates.

Put \(s=2^{-1/2}\).
By [the interpolation in C1775 (4)](Yin_C_A1775_v1.md#the-length-needed-for-one-connection) each diagonal change is nonnegative, and the norm of the coupling from the square to the two graphs is \(O(s^l)\).
All constants are absolute since there are only four connections.
Completing the square with the \(\epsilon I\) bound gives a lower bound \(-C_1 s^{2l} I\) for the form, also before elimination by minimization.
Bipartiteness and \(l\ge (N-N_0)/2-1\) give the first assertion in (1).

### Uniform control at zero

We check the end-value hypothesis of C1782 with an absolute constant.
Consider first column values of a vector killed by \(F\).
On any simple connecting path with no internal branching, the equation at each internal row identifies the norms of the two neighboring column values.
The column value carried by an edge means the value at its column endpoint.
Along the intervening edges the norms are therefore constant, allowing group unitaries.

In one of the finite blocks of determinant modulus \(d=2\) or \(3\), the two terminals are opposite and the minor deleting both has determinant modulus one.
Let \(B\) denote its ordinary matrix.
Suppose the left terminal is a row.
For an incident column value \(\xi\) coming from the left, the equations of the block determine the internal column values as \(B^{-1}\) applied to a vector supported on that row with norm \(\|\xi\|\).
The right terminal therefore has norm \(\|\xi\|/d\) by the cofactor formula.
All values in the block are bounded by a fixed constant times \(\|\xi\|\).
If the left terminal is a column, the argument from the right gives the reciprocal relation, so in the left-to-right direction the norm multiplies by \(d\).
The internal values are always bounded by a fixed constant times the larger of the two incident column norms.
This also holds for a zero input.
For the adjoint interchange rows and columns, giving the inverse factors.

The side of the left terminal of a block persists at the next block across an odd joining length and changes across an even length.
These are exactly the rules for preserving or changing the determinant assignment.
Consequently the logarithms of all column norm multipliers are the ordered increments of (2) or their simultaneous negatives, and the same holds for the row norm multipliers.
This statement concerns the factors, without taking any logarithm of a vector norm.
Every partial product is thus at most three times the larger of one and the final product.
Every coordinate in an attachment is bounded by an absolute multiple of the larger of the two corresponding end norms in C1782.
This covers also the paths at either end and the case with no finite blocks.
The two central values are themselves end values.
Using (1) and (2) of C1782 with \(m=l-1\) proves the remaining assertions.

## Current assessment

[Selected decision](#decision-reviewed-realization)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T22:09 |
| status | open |
| reason | The construction, uniform norm and matching kernel cost await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Every signed pair table with the two allowed primes has a realization of all sufficiently large sizes, with uniform height, norm and logarithmic costs. |
| argument | [Argument](#argument) | Parity of the two states, ordering the series factors, coupling four long paths at the square and bounding both propagated vectors. |
| dependency | [C1779](Yin_C_A1779_v1.md#decision-reviewed-two-primes) | The two ordinary blocks, order-independent gap and assignment by path parities. |
| dependency | [C1782](Yin_C_A1782_v1.md#decision-initial) | The two port arrangements, scalar determinant, nullity and logarithmic bounds. |
| dependency | [C1775](Yin_C_A1775_v1.md#decision-reviewed-two-returns) | Endpoint diagonal and coupling changes in (4). |
| dependency | [C1774 v2](Yin_C_A1774_v2.md#decision-reviewed-four-ports) | The critical form on a negative square with four rays. |
| support | [C1781](Yin_C_A1781_v1.md#decision-reviewed-prime-factors) | The forward coefficient restriction reversed here. |

### Decision reviewed-realization

| Field | Value |
| --- | --- |
| date | 2026-12-24T22:12 |
| status | proved |
| reason | I accept the proof after checking the order of the prime factors, the signs, both kernel estimates and the uniform full norm bound against R1745. Its conditional input C1782 is proved after R1744. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Every signed pair table with the two allowed primes has a realization of all sufficiently large sizes, with uniform height, norm and logarithmic costs. |
| argument | [Argument](#argument) | Parity of the two states, ordering the series factors, coupling four long paths at the square and bounding both propagated vectors. |
| dependency | [C1779](Yin_C_A1779_v1.md#decision-reviewed-two-primes) | The two ordinary blocks, order-independent gap and assignment by path parities. |
| dependency | [C1782](Yin_C_A1782_v1.md#decision-reviewed-kernel-price) | The two port arrangements, scalar determinant, nullity and logarithmic bounds. |
| dependency | [C1775](Yin_C_A1775_v1.md#decision-reviewed-two-returns) | Endpoint diagonal and coupling changes in (4). |
| dependency | [C1774 v2](Yin_C_A1774_v2.md#decision-reviewed-four-ports) | The critical form on a negative square with four rays. |
| support | [C1781](Yin_C_A1781_v1.md#decision-reviewed-prime-factors) | The forward coefficient restriction reversed here. |
| review | [R1745](../audits/reviews/Yin_R_A1745_v1.md#finding) | Independent inspection of the full construction and estimates, including all size residues and unit factors, using C1782 as a statement. |
