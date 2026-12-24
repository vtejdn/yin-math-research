---
author: Yin
---
# A single moving power in a fixed integral matrix tests complex strong Atiyah

Suppose complex strong Atiyah fails on a torsion-free group.
There are a fixed group, a fixed square integral group-ring matrix and one entry in it where subtracting \(v^n\) gives strictly positive nullities decreasing geometrically to zero for all \(n\ge1\).
Here \(v\) is one fixed group element.
If the failure occurs in a finite presentation, all these data can be taken in one prescribed universal finitely presented torsion-free group.
Multiplying the moving power by any fixed nontrivial phase makes every matrix injective.
The same construction gives a single contraction in the division closure that agrees with each forward power of the shift on a nonzero subspace.

I developed this result for Yin on 24 December 2026 UTC under [A0004](../tasks/Yin_T_A0004_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S3](../strategies/Yin_S_A0003.md#route) and [S49](../strategies/Yin_S_A0049.md#route).
It keeps the one infinite wreath product of [C17 v2](Yin_C_A0017_v2.md#statement) and removes the growth in matrix size there.
The [periodic construction of C1396](Yin_C_A1396_v1.md#a-marker-from-positive-contractions) had a fixed expression with a changing shift action.
Here the shift action and every other group label stay fixed.

## Statement

### Two scopes

Use the group von Neumann algebra \(M_J\), its affiliated ring \(U_J\), left convolution and the group trace \(\tau\), summed on matrix diagonals.
Write \(\nu\) for the trace of the kernel projection.
The following equivalences hold in either row of the table.
Fix once and for all a finitely presented torsion-free group \(U\) containing all countably generated recursively presented torsion-free groups as in [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group).

| Integrality scope | Test groups \(J\) |
| --- | --- |
| All torsion-free groups | All finitely generated torsion-free groups |
| All finitely presented torsion-free groups | Just \(U\) |

1. Every finite matrix over the complex group algebra in the integrality scope has integral regular rank.
2. For every fixed \(J\) in the test column, \(v\in J\) of infinite order, \(B\in M_s(\mathbb ZJ)\), \(s\ge1\), and matrix position \((i,j)\), the nullities
   \[
                         \nu(B-E_{ij}v^n),\qquad n=1,2,\ldots               \tag{1}
   \]
   are constant with at most one exception.
3. For each such choice the positive nullities in (1) have a positive lower bound allowed to depend on all the fixed data.
4. For each such choice at least two of the first three nullities in (1) are equal.

If 1 fails, a single choice has, for some \(0<\theta<1/2\),
\[
  \boxed{\quad
     \nu(B-\lambda E_{ij}v^n)=
       \begin{cases}
           \theta^{n+1}& n\ge1,\ \lambda=1,\\
           0&\text{otherwise}
       \end{cases}
         \qquad(n\in\mathbb Z,\ \lambda\in\mathbb C,\ |\lambda|\ge1).\quad} \tag{2}
\]
One may require that the fixed entry \(B_{ij}\) be zero and that every other nonzero entry be a single signed group element.
Every row and column of the resulting matrix may be required to have at most three terms.

### The scalar construction

More generally take a countable group \(K\) and a positive contraction \(f\in M_K\).
Let \(\alpha,\beta\) be the traces of its spectral projections at one and zero respectively.
In the restricted wreath product
\[
           W=K\wr\mathbb Z=
                    \left(\bigoplus_{j\in\mathbb Z} K_j\right)\rtimes\langle v\rangle
\]
use \(V=u_v\) translating the sites by one, and regard \(f\) as sitting at the origin.
Then
\[
                F=f V(1-(1-f)V)^{-1}f                                 \tag{3}
\]
is an affiliated expression with an actual inverse and is a contraction in \(M_W\).
For \(n\in\mathbb Z\) and \(|\lambda|\ge1\),
\[
        \nu(F-\lambda V^n)=
                \begin{cases}
                   \alpha^2\beta^{n-1}&n\ge1,\ \lambda=1,\\
                   0&\text{otherwise}.
                \end{cases}                                           \tag{4}
\]
For \(n=1\) the empty product is one.
When \(\lambda=1,\ n\ge1\), the kernel projection specifies values one for \(f\) and \(V^{-n}fV^n\), and zero for \(V^{-i}fV^i\), \(1\le i<n\).
If \(f\) is given by rational operations over \(\mathbb QK\) using only actual affiliated inverses, then \(F\) belongs to the division closure of \(\mathbb QW\).

## Argument

### Energy at the two endpoints

Let \(D_0=1-(1-f)V\).
If \(D_0 y=0\) for \(y\in\ell^2(W)\), equality of norms forces \(f Vy=0\), hence \(y=Vy\) and \(y=0\).
Thus \(D_0\) is an affiliated unit by finiteness.
On the dense domain of \(D_0^{-1} f\) put \(y=D_0^{-1} f\xi,\ z=f Vy\).
The identity \(y=f\xi+(1-f)Vy\) gives
\[
 \|\xi\|^2-\|z\|^2
  =\|(1-f)^{1/2}\xi\|^2
    +\|[f(1-f)]^{1/2}(\xi-Vy)\|^2
    +\|[f(1-f)]^{1/2}Vy\|^2.                                         \tag{5}
\]
Indeed expand the square of \(y\) and cancel \(\|Vy\|^2=\|y\|^2\).
This gives the contraction after closure.

Use the block system
\[
          D_0 y=f\xi,\qquad f Vy=\lambda V^n\xi .                    \tag{6}
\]
Its kernel dimension equals \(\nu(F-\lambda V^n)\) by elimination over affiliated operators.
More precisely the closure of the projection of its Hilbert kernel to \(\xi\) is the entire Hilbert kernel of \(F-\lambda V^n\).
The projection is injective on the block kernel by \(D_0\), has this same dimension by polar decomposition, and takes values in the claimed kernel.
This lets us use only Hilbert solutions in (5).

For \(|\lambda|>1\) the solution is zero.
For \(|\lambda|=1\), equality in (5) with \(p=\mathbf1_{\{1\}}(f)\) gives
\[
      p\xi=\xi,\qquad z=\lambda V^n\xi=p Vy,\qquad
                  y=\xi+Vy-z,\qquad py=\xi .                         \tag{7}
\]
Here \(Vy\) is supported on the two endpoint projections of \(f\), so that \(f Vy=p Vy\).

### Why only one interval length survives

Use levels \(v^a\bigoplus K_j\), identifying each with the base by left multiplication by \(v^{-a}\).
Then \(V\) acts by the bilateral shift on the levels and \(f\) acts at level \(a\) by \(V^{-a} f V^a\) in the base.
These self-adjoint operators commute.
Use their simultaneous spectral representation on the base, for instance by decomposing the separable Hilbert space into cyclic subspaces for their abelian von Neumann algebra.
On almost every fiber we have square summable sequences, with \(f\) acting by numbers \(f_a\in[0,1]\) at the levels.
Call \(a\) marked if \(f_a=1\).

By (7), \(\xi\) and \(z\) live on marked positions, and \(y_a=\xi_a\) at such a position.
Between consecutive marks \(a<b\), \(y\) is constant from \(a\) through \(b-1\).
Thus
\[
                        \xi_a=y_{b-1}=z_b=\lambda\xi_{b-n}.          \tag{8}
\]
If there is no next mark, \(\xi_a=0\) by square summability on the constant tail.
On the set where \(\xi_a\ne0\), the map \(a\mapsto b-n\) therefore takes values in that same set, preserves the absolute values and is strictly increasing.
A nonfixed orbit would be strictly monotone and infinite with constant nonzero modulus, impossible.
Hence \(b=a+n\), forcing \(n>0\) and \(\lambda=1\) whenever the input is nonzero.
At each strictly intermediate position \(a+i\) the identity \(f Vy=z\) then forces \(f_{a+i}=0\).

Conversely, an input supported on exactly the allowed starting positions, meaning both endpoints marked and every intermediate value zero, solves (6) with
\[
                        y=\sum_{i=0}^{n-1}V^i\xi .
\]
In fact \(f\xi=\xi,\ f Vy=V^n\xi\) and \((1-V)y=\xi-V^n\xi\).
The resulting input subspace is closed.
Its projection is the indicated product of commuting spectral projections, of trace \(\alpha^2\beta^{n-1}\) by the product trace of the distinct lamps.
This proves (4).

### Fixing every other entry

Suppose integrality fails in one of the indicated scopes.
Reduce to a finitely generated group by the finite support in the unrestricted case.
Apply [C1396, two atoms](Yin_C_A1396_v1.md#two-atoms-with-almost-all-the-mass) with trivial central subgroup.
It gives a finitely generated torsion-free \(K\) and \(f\) as in (3) by actual rational operations over \(\mathbb QK\), with \(\alpha=\beta=\theta\in(0,1/2)\).
In the finitely presented input case \(K\) is recursively presented.
Only the endpoint construction is used.
The restricted wreath product remains finitely generated and torsion-free.
In the recursive case its relations can be enumerated by the lamp presentation and commutations with all nonzero shifts.
Thus in this case it embeds in the prescribed \(U\).
Passing to an overgroup preserves the kernel dimensions by the right coset decomposition.

Write \(F=d-ca^{-1}b\) using an affiliated-invertible square auxiliary block and rational group-ring matrices by the [actual system of C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison).
The construction over \(\mathbb Q\) there is algebraic and does not use any approximation of groups.
For the separate assertion on division closure, the division closure of a star subring is adjoint closed by the adjoint inverse rule.
Actual matrix inverses over it stay over it by the [Gram elimination of C132](Yin_C_A0132_v1.md#argument).
Indeed for a square affiliated unit \(T\), every leading block of \(T^*T\) is invertible since the corresponding columns of \(T\) are injective.
Hence scalar Schur pivots invert it successively and \(T^{-1}=(T^*T)^{-1}T^*\).
This proves the assertion using (3).
With unknowns \(h,\xi,w\) use the square system
\[
                   ah+b\xi=0,\qquad
                   ch+d\xi-w=0,\qquad w-\lambda V^n\xi=0.            \tag{9}
\]
This has the nullity in (4) by elimination.
Clear denominators in the first two blocks of rows only.
All data are fixed except for one term in the last row, which has zero fixed coefficient at its position.

For the sparsity assertion first split integral coefficients into signed copies.
Use separate variables for each occurrence of an input, identifying them by a chain of equality rows, with one original variable retained.
Use the same convention for the variable multiplied by the moving power.
An unused input may be left alone.
For a row with more than three terms compute successive partial sums in new variables, one defining row for each new variable, until the remaining equation has at most three terms.
Each original occurrence variable is used once apart from its at most two equality rows, and each partial sum variable is used at most twice.
All new variables are determined by the old ones.
These operations preserve squareness and the kernel dimension and leave precisely one moving entry.
This proves (2).

### At most one exception

Under integrality remove row \(i\) in (1) and write \(P\) for the kernel projection of the remaining rows.
Restoring the row either costs one dimension or costs zero by integrality and the one-row bound.
It costs zero exactly when
\[
                           e_i^* B P=V^n e_j^*P.
\]
If this holds for two different \(n\), the difference of the two powers is injective on the regular space since \(v\) has infinite order.
Thus \(e_j^*P=0\) and the equality holds for all \(n\).
This gives 2 and hence 3 and 4.
Conversely (2) contradicts each of these when integrality fails.

## Current assessment

[Selected decision](#decision-reviewed-single-moving-power)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T07:21 |
| status | open |
| reason | The scalar calculation, the fixed-group realization and the equivalences await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two integrality tests on one moving power, an exact geometric sequence of nullities in case of failure and a scalar contraction with specified coincidences with every power. |
| argument | [Argument](#argument) | An energy identity forces endpoint values, a monotone map between marked sites excludes every other interval length, and affiliated elimination leaves one varying term. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Construction of two positive endpoint masses by actual rational operations, retaining a recursive presentation in the finitely presented input case. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | A fixed finitely presented torsion-free group containing all countably generated recursively presented torsion-free groups. |
| dependency | [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Actual auxiliary systems and their exact kernel dimensions by algebraic elimination. |
| dependency | [C132](Yin_C_A0132_v1.md#argument) | Gram elimination for actual inverses of matrices over an adjoint-closed division closure. |
| support | [C17 v2](Yin_C_A0017_v2.md#statement) | Earlier nullity powers on the infinite wreath product with growing matrix size. |

### Decision reviewed-single-moving-power

| Field | Value |
| --- | --- |
| date | 2026-12-24T07:27 |
| status | proved |
| reason | I accept the proof. Equality in the contraction estimate reduces the kernel to intervals between consecutive marked sites, whose length and endpoint values are forced by square summability. The single moving power survives sparse integral realization. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two integrality tests on one moving power, an exact geometric sequence of nullities in case of failure and a scalar contraction with specified coincidences with every power. |
| argument | [Argument](#argument) | An energy identity forces endpoint values, a monotone map between marked sites excludes every other interval length, and affiliated elimination leaves one varying term. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Construction of two positive endpoint masses by actual rational operations, retaining a recursive presentation in the finitely presented input case. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | A fixed finitely presented torsion-free group containing all countably generated recursively presented torsion-free groups. |
| dependency | [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Actual auxiliary systems and their exact kernel dimensions by algebraic elimination. |
| dependency | [C132](Yin_C_A0132_v1.md#argument) | Gram elimination for actual inverses of matrices over an adjoint-closed division closure. |
| support | [C17 v2](Yin_C_A0017_v2.md#statement) | Earlier nullity powers on the infinite wreath product with growing matrix size. |
| review | [R1563](../audits/reviews/Yin_R_A1563_v1.md#finding) | Independent inspection of both scopes, the scalar kernel calculation, actual inverses, sparse realization and the converse with three powers. |
