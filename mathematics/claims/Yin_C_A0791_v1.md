---
author: Yin
---

# Integer lifts of different monomial matrices force large arithmetic cost

On 16 December 2026 UTC a delegated researcher for Yin investigated whether the [matrix before linearization in C787](Yin_C_A0787_v1.md#the-loss-before-linearization) could give loss superlinear in the cost of a circuit of signed additions and translations for [A0006](../tasks/Yin_T_A0006_v2.md#contract).
Already one block on the grid forces a cost of the same order as the loss.
The obstruction persists under arbitrary changes of the integer representatives.
Its proof uses a rank test on the squares of linear forms restricted to short vectors of an integer lattice.

## Statement

For a square integer matrix \(M\) of size \(N\ge1\) put
\[
                 H(M)=\tfrac12\log\det(I+M^{\mathsf T} M).
\]
All logarithms are natural.
Let \(Q\) be squarefree with \(Q>(2N)^{45}\).
Suppose that \(M\) reduces to a monomial matrix at every prime dividing \(Q\), meaning that there is exactly one nonzero entry in each row and each column, of any nonzero value in that field.
Suppose that at two of the primes the two supports are disjoint.
Then
\[
                  H(M)\ \ge\
        \frac{N}{400}\log Q-\frac N2\log N-N\log 3.                 \tag{1}
\]
In particular no common choice of integer representatives can make the sum of the positive logarithms of the singular values \(o(N\log Q)\) when \(\log(2N)=o(\log Q)\).

For a bounded rectangular operator matrix \(A\) over a group von Neumann algebra define
\[
                  H(A)=\tfrac12\operatorname{Tr}\log(I+A^*A)
\]
with the sum of the group traces over the diagonal.
This agrees with the scalar convention.
Use left convolution.
Consider a finite linear computation with initial input coordinates over the regular Hilbert space of the group.
Each step forms one new coordinate by applying a row of integral group-ring coefficients to available coordinates.
Write \(b_i\) for the sum of absolute coefficients in the row of step \(i\).
Copies, individual signed translations by arbitrary group elements and permutations are free.
Outputs select available coordinates, with repetitions and signed translations allowed.
A matrix computed in this way may have a square submatrix \(Y\) of size \(N\) obtained by restricting both the input and the output coordinates.
Then
\[
                    H(Y)\le N\log 2+
                              \tfrac12\sum_i\log(1+b_i^2).          \tag{2}
\]

For the [matrices \(B_P\) in C787](Yin_C_A0787_v1.md#the-loss-before-linearization) with \(m',n',Q\) as there, every such computation of \(B_P\) satisfies
\[
                  \sum_i\log(1+b_i^2)\ \gg\ n'\log Q
                        \ \asymp\ -\mathcal P(B_P).                \tag{3}
\]
Here \(\mathcal P\) integrates the logarithm on the positive singular values, omitting zero.
The implied constants are independent of \(P\) and the group used for the computation may be any overgroup.
In particular the number of additions of at most two signed translates must be \(\Omega(n'\log Q)\) if these are the only charged operations.
The same lower bound on the cost on the left of (3) holds just to output the block \(T_a L\), even with arbitrary integer lifts of the prescribed grid residues in \(L\).

Thus computing the given \(B_P\) by a smaller circuit of bounded additions cannot by itself yield superlinear loss in the number of those additions.
This does not exclude different matrices obtained by determinant-preserving operations, other modular constructions, or a negative answer to the [separate linear coefficient question of C774](Yin_C_A0774_v1.md#the-separate-linear-coefficient-bound).

## Short vectors in the graph lattice

Use the rank \(N\) lattice
\[
              \Lambda=\{(x,Mx):x\in\mathbb Z^N\}
\]
in its real span with the Euclidean metric.
The volume of a fundamental parallelepiped is \(\exp H(M)\) by the Gram matrix of the basis with first components the standard basis vectors.
Put \(D=Q^{1/20}\).
Let \(W\subseteq\mathbb Q^N\) be the span of the first components of all lattice vectors of length at most \(D\), and let \(d=N-r\) be its dimension.

Take a cube of side \(D/\sqrt N\) in orthonormal coordinates of the real graph.
By the [averaging argument of Vaughan, Chapter 3, Lemma 3.7](../literature/pdf/VauND.pdf#page=4), the average number of lattice points in a translate, with translation uniform on a fundamental parallelepiped, is
\((D/\sqrt N)^N\exp(-H(M))\).
Indeed integrating the sum of the translated indicators tiles the graph by translates of the parallelepiped up to null boundaries.
Take a translate with at least this count and subtract one of its lattice points from every point counted.
The differences are distinct and have length at most \(D\).
Projection of \(W\) onto a suitable \(d\) of the input coordinates is injective, by choosing independent coordinate restrictions.
The projected differences have integer entries between \(-D\) and \(D\), so their number is at most \((3D)^d\).
Consequently
\[
                  H(M)\ge r\log D-\tfrac N2\log N-N\log 3.         \tag{4}
\]

## Different supports on a large subspace

We prove \(r>N/20\).
Assume \(r\le N/20\), and take as basis of \(W\) first components of \(d\) independent short lattice vectors.
The \(N\) input forms \(x_i\) and the \(N\) output forms \(y_j=(Mx)_j\) on \(W\) have integer coefficient vectors in this basis with entries bounded by \(D\).
The output forms span the dual since \(M\) is invertible over \(\mathbb Q\) by any one of the reductions.
Choose \(d\) independent input forms as a basis of the dual, and also choose \(d\) independent output forms.
Let \(t\) of these selected output forms have at least two nonzero coefficients when expressed in the chosen **input** forms.

The other \(d-t\) have the shape \(y_j=(a_j/b_j)x_{\sigma(j)}\) on \(W\) with relatively prime nonzero integers \(a_j,b_j\).
Their indices \(\sigma(j)\) are distinct by independence.
Form the integer matrix with these \(d-t\) rows
\[
                   b_j M_{j,*}-a_j e_{\sigma(j)}^{\mathsf T}.
\]
It has rational rank at most \(r\) because it vanishes on \(W\).
Its rank over any prime field is also at most \(r\), by minors.

At a prime dividing \(Q\) call a row mismatched if the nonzero entry of \(M_{j,*}\) modulo that prime is in a column other than \(\sigma(j)\).
A mismatched row of the displayed matrix stays nonzero, since the two coefficients \(a_j,b_j\) cannot both vanish modulo the prime.
Every column has at most two nonzero entries by the two injective assignments of columns to rows.
A basis chosen from the columns therefore covers at most \(2r\) nonzero rows, and must cover them all.
There are at most \(2r\) mismatches at this prime.
For the two primes with disjoint supports every row is mismatched at least once, so
\[
                         d-t\le4r,\qquad t\ge N-5r .              \tag{5}
\]
No comparison of nonzero scalars in different fields is needed.

## Squares of the restricted forms

Make an integer matrix \(C\) with \(2N\) columns, one for each input or output form restricted to \(W\).
For a form with coefficient vector \(v\) in the short lattice basis use the column \(v\otimes v\), retaining both orders of the coordinates.
All entries are at most \(D^2\) in absolute value.
Modulo every prime dividing \(Q\), each output column is a scalar multiple of the corresponding input column for that prime, so
\[
                            \operatorname{rank}_{\mathbb F_p} C\le N .
\]

Over \(\mathbb Q\) the rank is at least \(d+t/4\).
To see this, express all forms in the chosen basis of input forms, an invertible change on the tensor square.
The \(d\) chosen input columns are then the diagonal coordinate tensors.
Partition the \(d\) coordinates into two parts so at least \(t/2\) of the \(t\) output forms in (5) have nonzero parts on both sides.
Such a partition exists by assigning each coordinate independently to either part with equal probability, since any two fixed distinct indices of a support are separated with probability \(1/2\).

Project the tensors onto the first part in the first factor and the second part in the second factor.
The diagonal tensors vanish.
For the separated outputs the projected columns are \(l_j\otimes r_j\) where \(l_j,r_j\) are both nonzero.
Their span has dimension at least the larger of the dimensions spanned by the \(l_j\) and by the \(r_j\).
Indeed an independent sublist on one side gives independent tensor products by applying its dual forms on that side.
The sum of the two dimensions is at least the number of separated outputs, by independence of the chosen pairs \((l_j,r_j)\).
Thus the projected rank is at least \(t/4\), proving the rank assertion.

By (5) and \(r\le N/20\) the rank is at least
\(19N/20+3N/16>9N/8\).
Take a nonzero minor of size \(a=\lceil9N/8\rceil\).
At any prime dividing \(Q\) its determinant is divisible by \(p^{a-N}\).
In fact choose a maximal sublist of its columns independent modulo \(p\) and subtract suitable integer combinations of them from every other column to make each remaining column divisible by \(p\).
Squarefreeness now gives a lower bound \(Q^{a-N}\) for the absolute determinant.
[Hadamard's bound in Meckes, p. 58](../literature/pdf/Mec19.pdf#page=58) bounds it above by the product of the Euclidean column norms, giving
\[
                 Q^{a/9}\le Q^{a-N}\le
                          (\sqrt a\, Q^{1/10})^a .
\]
This requires \(Q\le a^{45}\le(2N)^{45}\), a contradiction.
Substitute \(r>N/20\) into (4) to obtain (1).
For each singular value \(\sigma>0\), the difference
\(\tfrac12\log(1+\sigma^2)-\max(0,\log\sigma)\) lies in \([0,\tfrac12\log 2]\), proving the stated consequence.

## The cost of adding a row

Restrict to the selected \(N\) inputs by setting all others to zero.
Keep the original \(N\) coordinates and the outputs of all charged operations so far in a stack, described by a matrix \(U\) on these inputs.
Free operations need no extra rows, since they can be folded into subsequent coefficients by translating and collecting, without increasing their absolute sums.
For the initial stack \(H(U)=(N/2)\log 2\).

Suppose the next output row is \(w=C_0U\) with \(\|C_0\|\le b\) in operator norm.
One can take \(b=b_i\), since every translation has norm one.
Write \(A=I+U^*U\) and \(z=wA^{-1/2}\).
Then \(\|UA^{-1/2}\|\le1\), so \(\|z\|\le b\).
For the enlarged stack \(U'\) we have
\[
                  I+(U')^*U'=A^{1/2}(I+z^*z)A^{1/2}.
\]
By [bounded multiplicativity of the logarithmic determinant](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation),
\[
        H(U')-H(U)=\tfrac12\operatorname{Tr}\log(I+z^*z)
                                          \le \tfrac12\log(1+b^2).
\]
Indeed the support of \(z^*z\) has trace at most one by [polar decomposition](../literature/pdf/AP18.pdf#page=39), since the target has one coordinate.

Append the \(N\) selected output rows as extra copies, using the bound \(b=1\) for each.
The final stack then contains \(Y\), so its height dominates \(H(Y)\).
For this monotonicity, if \(B_1\ge B_0\ge I\), the middle factor \(B_0^{-1/2}B_1 B_0^{-1/2}\) is at least \(I\) and has nonnegative trace logarithm.
Apply the same multiplicativity to recover the trace logarithm of \(B_1\).
Summing the bounds proves (2).

## The grid in the original matrix

Use the notation of [C786](Yin_C_A0786_v1.md#statement) for a single copy.
In particular \(R=2^{24}\) is fixed, the grid is \(\mathcal D=[s]^3\) and the set of sheets is \(\Gamma\), of size \(S\).
Here \([s]=\{0,\ldots,s-1\}\), \(d=s^3 S\) and \(n=Rd\).
The left point index is \((z,\sigma)\) for a point \(z\) and a physical sheet \(\sigma\in\Gamma\).
For a fixed row block \(u\), keep only the \(d\) columns with \(z\in\mathcal D\).
Before the edge multipliers in [C786 (3)](Yin_C_A0786_v1.md#statement), their integer vectors \(F_{(z,\sigma)}\) reduce modulo each chosen prime to
\[
                          e_{X_{p,z}^{-1}\sigma,z}.                \tag{6}
\]
This follows from [the matching (5)](Yin_C_A0786_v1.md#permutations-of-the-sheets) and [the interpolation values on the grid](Yin_C_A0786_v1.md#interpolation-and-the-identity).
Thus the square matrix of these columns reduces to a permutation matrix.
Two distinct primes give disjoint supports because, at each \(z\), their \(X_{p,z}\) are distinct elements acting by left multiplication on \(\Gamma\).
The conclusions hold for any lifts.
For the height bound alone the vectors in (6) could even be multiplied by arbitrary nonzero field scalars.

Use the [\(T\) disjoint copies of C787](Yin_C_A0787_v1.md#combining-the-two-incidence-constructions), with \(n'=Tn\).
Use this same row block and grid columns in each copy.
The direct sum \(M\) of the scalar matrices has size \(N=Td=n'/R\) and the monomial support hypotheses hold simultaneously on the direct sum.
By [the polynomial size bound of C787](Yin_C_A0787_v1.md#sizes-and-effectivity), \(\log(2N)=O(\log P)=o(\log Q)\) as \(P\) grows.

In the block \(T_aL\) of \(B_P\), write \(T_a=(1-a^{-1})t_a\) as in C787.
Multiply each column of the selected square submatrix \(Y\) on the right by its edge label \(\lambda_{j,u}\).
The resulting matrix is \((M_{ij}T_a)_{i,j}\).
These column multipliers form a diagonal unitary, so they do not change \(H(Y)\).
The same argument works in every overgroup.

By the [cyclic Fourier convention](../audits/literature/Den09/Yin_U001.md#group-fourier-convention), the singular value distribution of \(T_a\) is that of \(|1-e^{i\theta}|\) for uniform \(\theta\) on the circle.
Indeed \(t_a\) is unitary and \(a\) has infinite order, so all its nonconstant Fourier moments vanish.
The mean logarithm of this distribution is zero.
The singularity is integrable by the linear behavior at zero, and the factorization
\(1-e^{2i\theta}=(1-e^{i\theta})(1+e^{i\theta})\) equates this mean to twice itself by invariance of the circle measure.

Diagonalize \(M\) by scalar singular value decomposition.
For each singular value \(\sigma\) the function \(x\mapsto \tfrac12\log(1+\sigma^2 e^{2x})\) lies above its tangent at zero by convexity.
Integrating against the distribution of the logarithm of the singular values of \(T_a\) shows \(H(Y)\ge H(M)\).
Thus (1) and (2) give a lower bound of order \(N\log Q\) for the sum in (3).
Since \(R\) is fixed this proves the lower bound in (3).
The comparison with \(-\mathcal P(B_P)\) follows from [C787 (6)](Yin_C_A0787_v1.md#the-loss-before-linearization), where \(n'>5m'\) and the free group term has bounded logarithm per coordinate.
For a signed addition of at most two translates one has \(\log(1+b_i^2)\le\log5\).

The argument uses the original block as an actual input-output submatrix.
It gives no lower bound on the cost of a different system having \(B_P\) only as a Schur complement, since solving a system is not a step in (2).
Nor does (6) claim that changing the residues preserves the determinant identity in C787.

## Current assessment

[Selected decision](#decision-reviewed-cost)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T13:51 |
| status | open |
| reason | Check the rank test on restricted squares, the two different modular supports, height under a single operation and the precise submatrix retained in C787. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The arithmetic bound (1), the circuit estimate (2) and its application and limits in (3). |
| argument | [Graph lattice](#short-vectors-in-the-graph-lattice) | Counting short integer vectors by translating a cube. |
| argument | [Supports](#different-supports-on-a-large-subspace) | Clearing denominators separately in each row and comparing mismatches at two primes. |
| argument | [Restricted squares](#squares-of-the-restricted-forms) | Tensor projections, divisibility and the size of a minor. |
| argument | [Circuit](#the-cost-of-adding-a-row) | Height increment, output selection and monotonicity. |
| argument | [Grid](#the-grid-in-the-original-matrix) | Simultaneous supports in all copies, the edge unitaries and the circle integral. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Trace logarithms for products of bounded invertible factors. |
| dependency | [C786](Yin_C_A0786_v1.md#permutations-of-the-sheets) | Grids, distinct permutations and [common integer lifts](Yin_C_A0786_v1.md#interpolation-and-the-identity). |
| dependency | [C787](Yin_C_A0787_v1.md#the-loss-before-linearization) | Location of the block, infinite order of the free letter, the loss and [sizes](Yin_C_A0787_v1.md#sizes-and-effectivity). |
| support | [C774](Yin_C_A0774_v1.md#the-separate-linear-coefficient-bound) | Scope of the coefficient question left open by the obstruction. |

### Decision reviewed-cost

| Field | Value |
| --- | --- |
| date | 2026-12-16T14:01 |
| status | proved |
| reason | The restricted quadratic forms detect a positive fraction of independent constraints. The stack estimate and the exact grid compression transfer this to the circuit cost for every allowed lift. The determinant comparison is for the original matrix. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The arithmetic bound (1), the circuit estimate (2) and its application and limits in (3). |
| argument | [Graph lattice](#short-vectors-in-the-graph-lattice) | Counting short integer vectors by translating a cube. |
| argument | [Supports](#different-supports-on-a-large-subspace) | Clearing denominators separately in each row and comparing mismatches at two primes. |
| argument | [Restricted squares](#squares-of-the-restricted-forms) | Tensor projections, divisibility and the size of a minor. |
| argument | [Circuit](#the-cost-of-adding-a-row) | Height increment, output selection and monotonicity. |
| argument | [Grid](#the-grid-in-the-original-matrix) | Simultaneous supports in all copies, the edge unitaries and the circle integral. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Trace logarithms for products of bounded invertible factors. |
| dependency | [C786](Yin_C_A0786_v1.md#permutations-of-the-sheets) | Grids, distinct permutations and [common integer lifts](Yin_C_A0786_v1.md#interpolation-and-the-identity). |
| dependency | [C787](Yin_C_A0787_v1.md#the-loss-before-linearization) | Location of the block, infinite order of the free letter, the loss and [sizes](Yin_C_A0787_v1.md#sizes-and-effectivity). |
| support | [C774](Yin_C_A0774_v1.md#the-separate-linear-coefficient-bound) | Scope of the coefficient question left open by the obstruction. |
| dependency | [Meckes](../literature/pdf/Mec19.pdf#page=58) | Hadamard's determinant bound just before Theorem 6.14 for the real minor. |
| dependency | [Anantharaman and Popa](../literature/pdf/AP18.pdf#page=39) | Proposition 2.2.4 on pp. 33–34 for the equal traces of supports by polar decomposition in a matrix algebra. |
| dependency | [Deninger](../audits/literature/Den09/Yin_U001.md#group-fourier-convention) | Haar spectral measure on a cyclic subgroup, with the logarithm also computed directly. |
| support | [Vaughan](../literature/pdf/VauND.pdf#page=4) | Chapter 3, Lemma 3.7 for the averaging on a cube proved here. |
| review | [R743](../audits/reviews/Yin_R_A0743_v1.md#finding) | Independent review of (1)–(3), all five argument sections and the stated dependencies at their uses, including the [source checks](../audits/reviews/Yin_R_A0743_v1.md#sources-and-scope). |
