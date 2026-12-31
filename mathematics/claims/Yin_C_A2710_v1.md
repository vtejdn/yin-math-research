---
author: Yin
---

# Approximating a scalar Schur complement on projections from a subgroup

For A0006 v2 on S49, a proposed transfer from [C2622](Yin_C_A2622_v1.md#statement) tests whether integral matrices can read a given smooth coefficient on small sets.
Here we allow a different approximation and a different set at every scale.
The test with the average error on those sets captures both torsion-free questions.

## Statement

### Integrated approximation

Let \(G\) be torsion-free and discrete, \(H\le G\) and \(\theta\) an automorphism of \(H\).
Use \(M_G=\mathcal N(G)\) with left convolution, regular probability trace \(\tau\) summed over matrix diagonals as \(\mathrm t\), and the algebra \(U_G\) of affiliated operators.
Write \(U_H^\theta\) for the affiliated elements of \(H\) fixed by the induced automorphism, and \(M_H^\theta\) for the bounded ones.
The induction of the automorphism uses the unitary permuting the group basis by \(\theta\).
Subgroup inclusions preserve the affiliated operations and trace laws as in [C1093](Yin_C_A1093_v1.md#producing-the-half-projection).
Use the trace Hilbert norm \(\|X\|_2^2=\tau(X^*X)\), allowing infinity.

For \(r\ge0\) take an integral matrix
\[
             W=\begin{pmatrix}a&c\\ b&K\end{pmatrix}
                  \in M_{1+r}(\mathbb ZG),\qquad R=a-c K^{-1}b,
\]
with \(K\) of order \(r\) invertible in matrices over \(U_G\).
With an empty pivot use \(R=a\).
Assume
\[
                               R\notin U_H^\theta .
\]
For \(t\ge0\) set
\[
 \eta(t)=\sup\left\{\tau(P):
  \begin{array}{l}
        P\in M_H^\theta\text{ a projection},\quad Y\in U_H^\theta,\\
        \|(R-Y)P\|_2\le e^{-t}\sqrt{\tau(P)}
  \end{array}\right\},
       \qquad I(R;H,\theta)=\int_0^\infty\eta(t)\,dt.                  \tag{1}
\]
The supremum includes zero and \(\eta\) is nonincreasing.
There is no compatibility requirement on the choices at different \(t\).

The individual finiteness assertion of A0006 for all torsion-free groups is equivalent to \(I(R;H,\theta)<\infty\) for every such test.
The uniform assertion over torsion-free groups is equivalent to a finite upper bound on (1) depending only on the order and total absolute coefficient sum of \(W\).
The reductions preserve effective bounds and require no parameters for \(G,H,\theta\).
For both equivalences it suffices to test the case
\[
       G=H\times\langle z\rangle,\qquad z\text{ infinite cyclic},\qquad
       \theta=\mathrm{id},\qquad R=z S,                                \tag{2}
\]
where \(S\) is any nonzero scalar Schur complement of the same kind over \(\mathbb Z H\), using multiplication of the first row by \(z\).
In (2) one can even restrict the approximation to \(Y=0\).

### Quantitative comparisons

For any finite matrix \(A\) write
\[
      b_A(s)=\mathrm t\mathbf1_{(0,s]}(|A|),\qquad
      L_-(A)=\int_0^\infty b_A(e^{-t})\,dt .
\]
Use \(\mathcal P(A)\) for the logarithmic integral on positive singular values, omitting zero, and \(\|A\|_1\) for the sum of absolute group coefficients across all entries of a group-ring matrix.

For (1) there is a square integral matrix \(M\) over a torsion-free group, of order \(1+2r\) and coefficient sum at most \(2\|W\|_1\), satisfying one of the following.

* Its nullity is strictly between zero and one.
  In this case [C1114](Yin_C_A1114_v1.md#statement) gives a torsion-free example of individual divergence.
* It is injective and
  \[
               \eta(t)\le 2 b_M(4 e^{-t}),\qquad
               I(R;H,\theta)\le\log 4+2L_-(M).                         \tag{3}
  \]

In reverse, for a given \(k\)-square integral \(A\) on a torsion-free group, \(k\ge1\), it suffices to have finiteness for (2) through order \(k+2\) and coefficient sum \(\|A\|_1+4\).
If \(B\) bounds these tests then
\[
                           L_-(A)\le k\log k+k^2 B .                   \tag{4}
\]
In fact the reverse proof only needs finitely many tests for each individual matrix.

## Argument

### Two copies and the small subspace

Use the double of \(G\) over \(H\) with the two inclusions related by \(\theta\), identifying \(h\) in the first copy with \(\theta(h)\) in the second.
Write subscripts for the copies and put \(Z=R_1-R_2\) in the affiliated algebra of the double.
The normal form of [C377 v4](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) gives injective vertex maps, intersection exactly the common subgroup, and torsion-freeness by cyclic reduction.

We have \(Z\ne0\).
Indeed if \(R_1=R_2\), their common bounded transform
\[
                        X=R_1(1+R_1^*R_1)^{-1/2}
\]
belongs to the intersection of the two group von Neumann algebras.
This intersection is the algebra of the common subgroup since the Fourier coefficients vanish outside the intersection of the groups, and subgroup expectation retains exactly its coefficients.
Recover the affiliated element as \(X(1-X^*X)^{-1/2}\) by polar calculus.
Equality of the two copies then says \(R\in U_H\) and \(\theta(R)=R\), contrary to the test assumption.

Take
\[
       M=\begin{pmatrix}
           a_1-a_2 & c_1&-c_2\\
           b_1 & K_1 &0\\
           b_2 & 0 &K_2
       \end{pmatrix}.
\]
It has the stated costs and its Schur complement is \(Z\).
Affiliated elimination gives \(\nu(M)=\nu(Z)<1\), since \(Z\) is a nonzero scalar.
Here \(\nu\) is the trace dimension of the kernel.
In detail, eliminating the last two components identifies the kernel module with the graph over the kernel of \(Z\), using the invertible diagonal pivot.
The first coordinate and the graph column are inverse on those modules, so the support dimensions agree by polar decomposition.
These are the affiliated dimension comparisons of [C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) and C1093.
If \(\nu(M)>0\), this is a failure of complex strong Atiyah for torsion-free groups, which suffices for the first alternative by C1114.

Suppose \(M\) is injective.
For \(P,Y\) as in (1), the two copies of \(P\) coincide, as do the two copies of \(Y\).
Hence
\[
                            \|ZP\|_2\le2e^{-t}\sqrt{\tau(P)} .
\]
The right support of \(ZP\) is under \(P\).
The trace of the spectral projection of \(|ZP|\) above \(4e^{-t}\) is at most \(\tau(P)/4\) by the square norm estimate.
Subtract this projection from \(P\) to obtain \(Q\le P\) of trace at least \(\tau(P)/2\) with \(\|ZQ\|\le4e^{-t}\).
Use the affiliated column
\[
             \big(Q,\ -K_1^{-1}b_1Q,\ -K_2^{-1}b_2Q\big)^{\mathsf T}.
\]
It has right support \(Q\) by its first entry and the right factor \(Q\).
Its closed image thus has dimension \(\tau(Q)\).
The product by \(M\) is the bounded column with first entry \(ZQ\) and remaining entries zero.
On the original domain the input column norm dominates the norm of the first component, so the operator norm of \(M\) on this closed image is at most \(4e^{-t}\).
This is the graph argument of C448, (4) and (5), using boundedness only after the cut by \(Q\).
It yields the required positive singular mass by injectivity.
Taking the supremum and integrating, using \(\eta\le1\) on \([0,\log4]\), gives (3).

### Nonzero scalar complements on the base

Let the input group in the reverse direction be \(H\).
For (2), a nonzero \(S\) gives a valid test, because the bounded transform of \(z S\) is \(z S(1+S^*S)^{-1/2}\), nonzero and supported at height one.
The first row multiplication preserves the order and coefficient cost.
Use
\[
                       P=\mathbf1_{[0,e^{-t}]}(|S|),\qquad Y=0 .
\]
This choice meets (1), including any zero eigenspace.
Thus finite cost implies \(\nu(S)=0\), so \(S\) has an affiliated inverse by polar decomposition and equality of the two support traces.
Also \(L_-(S)\le I(z S;H,\mathrm{id})\).

Choose a square submatrix \(C\) of \(A\) of maximal order \(l\) invertible in affiliated matrices.
The empty submatrix is allowed.
Permute to put it in a corner.
Every scalar entry of the remaining Schur complement is a test \(S\) using an order \(l+1\) submatrix if \(l<k\).
If nonzero it must be invertible by the preceding argument, making the corresponding larger submatrix invertible by triangular elimination.
Hence all such entries vanish.
It follows by the same elimination that \(A\) has rank \(l\).
In particular \(A=0\) when \(l=0\), so assume \(l\ge1\).

Write \(D\) for the \(l\) columns of \(A\) used in \(C\).
The ranks of \(A,D,C\) are the same, and
\[
                         AA^*\ge DD^*,\qquad D^*D\ge C^*C.
\]
Thus \(b_A(s)\le b_C(s)\) for every \(s>0\).
Indeed order gives the reverse inequality on the dimensions strictly above a threshold by the variational principle of C448, using polar decomposition for the positive spectra.
Subtract these dimensions from the common rank.

### Large entries of the inverse

For \(X=(C^{-1})_{ij}\), take the integral bordered matrix
\[
                        W_1=\begin{pmatrix}0&-e_i^*\\e_j&C\end{pmatrix},
\]
using coordinate vectors of length \(l\).
Its scalar complement is \(X\).
If \(X\ne0\), the tests through order \(l+1\) and cost \(\|A\|_1+2\) give its affiliated invertibility, so \(W_1\) is invertible.
Its top left inverse entry is \(X^{-1}\).
Apply the same bordering construction to \(W_1\) with both coordinate vectors at the first position.
The resulting scalar complement is \(X^{-1}\).
It uses order \(l+2\) and cost at most \(\|A\|_1+4\).
Consequently
\[
            \int_0^\infty \tau\mathbf1_{(e^t,\infty)}(|X|)\,dt
                           =L_-(X^{-1})\le B
\]
for each nonzero entry, by polar decomposition and inversion of the positive singular values.
The integral on the left is zero for a zero entry.

For any \(s>0\), in each input coordinate intersect the spectral subspaces through \(s\) of the absolute values of its column entries in \(C^{-1}\).
Take the direct sum across the columns.
The codimension is at most the sum of all the entry dimensions above \(s\).
On this subspace \(C^{-1}\) has norm at most \(l s\), by the triangle and Cauchy–Schwarz inequalities on each row.
Indeed all the entry actions there are bounded and the affiliated sum agrees with their ordinary sum on this common domain.
Thus the dimension strictly above \(l s\) for the matrix is bounded by the same sum, by the spectral comparison.
Taking \(s=e^t\) and integrating the logarithmic tail, including the cost at most \(l\log l\) before the shift of threshold, gives
\[
       L_-(A)\le L_-(C)
          =\int_0^\infty \mathrm t\mathbf1_{(e^t,\infty)}(|C^{-1}|)\,dt
          \le l\log l + l^2 B .
\]
Endpoint conventions in these integrals make no difference by integration in \(t\).
This proves (4).
For individual finiteness use the maximum over the finitely many nonzero tests actually employed, using zero if there were none.

For any square integral \(U\) of order \(k\), its positive logarithmic integral is at most \(k\log\max(1,\|U\|_1)\).
Hence negative log cost and the original lower bound translate into one another with this fixed allowance.
The positive universal individual assertion excludes the first alternative of the double construction.
The bounds (3) and (4) now prove both equivalences, including the restriction (2) and the assertions on effectiveness.

## Current assessment

[Selected decision](#decision-reviewed-projection-accuracy)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T08:52 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two equivalences on torsion-free groups, the projected trace norm criterion, restricted central tests and both explicit complexity comparisons. |
| argument | [Argument](#argument) | Twisted double, affiliated graph cut, maximal invertible submatrix, two borderings and the matrix inverse tail. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Normal forms, intersection of the two vertices and torsion. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral dimension and affiliated graph comparison. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Subgroup inclusions and dimension calculations for an affiliated graph. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Torsion-free individual divergence from failure of complex strong Atiyah. |
| support | [C2622](Yin_C_A2622_v1.md#decision-reviewed-single-dyadic-coefficient) | Motivation for comparing a complement with a coefficient on a subgroup. |

### Decision reviewed-projection-accuracy

| Field | Value |
| --- | --- |
| date | 2026-12-31T08:56 |
| status | proved |
| reason | The double detects precisely the failure of fixed subgroup membership. Its scalar complement controls every projected error at once. The central tests in the other direction include the zero atom and bound the required inverse entries with just two borderings. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two equivalences on torsion-free groups, the projected trace norm criterion, restricted central tests and both explicit complexity comparisons. |
| argument | [Argument](#argument) | Twisted double, affiliated graph cut, maximal invertible submatrix, two borderings and the matrix inverse tail. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Normal forms, intersection of the two vertices and torsion. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral dimension and affiliated graph comparison. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Subgroup inclusions and dimension calculations for an affiliated graph. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Torsion-free individual divergence from failure of complex strong Atiyah. |
| support | [C2622](Yin_C_A2622_v1.md#decision-reviewed-single-dyadic-coefficient) | Motivation for comparing a complement with a coefficient on a subgroup. |
| review | [R2694](../audits/reviews/Yin_R_A2694_v1.md#finding) | Independent review of both equivalences, domain and dimension arguments, rank alternative, fixed budgets and transfer of effective bounds. |
