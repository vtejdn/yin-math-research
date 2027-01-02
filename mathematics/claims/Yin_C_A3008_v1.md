---
author: Yin
---

# Simultaneous comparison of all correlated paths by one unit of the compressed spectrum

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I asked on 2 January 2027 UTC how much of the compression in [C3007](Yin_C_A3007_v1.md#positive-operator-weights) is needed when the number of powers grows.
Only a subspace of trace at most one can contribute negative logarithms to its normalized block comparison.
To construct the ordinary model, I use \(m\) phases and let the orbit of the lowest spectral coordinate account for the entire block of \(m\) coordinates.

## Statement

### A bound for positive operator weights

Use \(C_i,T_i,S(C),E(C;T)\) as in C3007 with \(m\ge2\) and \(\sum_i T_i=I\).
Write \(\mathrm t\) for the trace summed on the extra matrix indices, with the original traces normalized to probability.
Define
\[
          \beta(C)=\inf_{u\ge0}\left\{u+
                \mathrm t\left((-\tfrac12\log S(C)-uI)_+\right)\right\}.
\]
Thus \(\beta(C)\) integrates half the negative logarithm on the lowest one unit of the spectrum of \(S(C)\), whose total mass is \(m-1\).
Then
\[
                       0\le E(C;T)\le \beta(C).                           \tag{1}
\]
In particular a lower bound \(S(C)\ge\delta I\), \(\delta>0\), gives \(E(C;T)\le\tfrac12\log(1/\delta)\), with no separate factor depending on \(m\).

### All positions on a single table

Take all the hypotheses and notation in [C3006 v2 (1)](Yin_C_A3006_v2.md#data-on-one-finite-table), including distinct exponents and distinct residues when \(q\) is finite.
Use \(0\le i<m\) for the letter indices also in C3007 and set
\[
      C_i=G_i/R=s^{-e_i}g(X)s^{e_i}/R,\qquad
      g(x)=\max(x,\kappa),\qquad R=1+\|Y\|^2 .
\]
Let
\[
         c_m=\frac{1}{2m}\log\frac{m^m}{m!}<\tfrac12 .
\]
One may replace \(c_m\) by zero if the exponents are distinct modulo \(m\) and either \(q=\infty\) or \(q\) is finite and divisible by \(m\).

For each \(\eta>0\) and integers \(l\ge3,\ N_0\ge2\), there is one dyadic assignment and one set of identity columns with exact transport as in C3006 v2 (1), satisfying the arithmetic and spectral list bounds in the first two lines of [C3006 v2 (2)](Yin_C_A3006_v2.md#the-bounds).
These data satisfy
\[
 \left|v\left(\sum_i K_i\otimes T_i\right)-
            v\left(\sum_i A_i\otimes T_i\right)\right|
                      \le \beta(C)+c_m+\eta .                             \tag{2}
\]
Here \(v\) uses probability traces, \(K_i\) and \(A_i\) use the chosen functions \(f_i\) as in C3006 v2, and the bound is simultaneous for the whole compact family and **all** positive semidefinite weights in any finite von Neumann algebra with a faithful normal probability trace and with boundedly invertible sum.
In particular, at positions \(j=1,\ldots,N\) choose any \(f_{j,i}\) from that family and denote the resulting matrices by \(K_{j,i},A_{j,i}\).
For all \(N\ge1\) and all laws \(p\) on the \(m^N\) paths one has
\[
 \frac1N\left|
     v\left(\sum_\omega p_\omega\bigotimes_{j=1}^N K_{j,\omega_j}\right)
    -v\left(\sum_\omega p_\omega\bigotimes_{j=1}^N A_{j,\omega_j}\right)
           \right|\le \beta(C)+c_m+\eta.                                  \tag{3}
\]
The same bound works when subtracting the volume per factor of any one path on both sides before taking the difference.
Only the prescribed binary index differences through \(N_0\) are controlled.
No fixed choice of the ordinary data at all spectral precisions is asserted.

If on the original Hilbert space one has
\[
        \sum_i\|Y s^{e_i}\xi_i\|^2\ge d_0\sum_i\|\xi_i\|^2
               \qquad\left(\sum_i\xi_i=0\right),\qquad d_0>0,        \tag{4}
\]
one may use \(\tfrac12\log(R/d_0)\) for \(\beta(C)\), independently of the lower floor \(\kappa\).
The comparison in C3006 v2 for product weights does not assume (4).

## Argument

### Only one trace unit in the block comparison

Keep \(Y_i=(I-C_i)^{1/2}\), the two block matrices \(G,H\), the row now denoted by \(B_0\), the diagonal \(F\) and the isometry \(W=\operatorname{diag}(W_i)\) of the [compression in C3007](Yin_C_A3007_v1.md#recovering-the-normalized-matrix-by-compression).
Thus
\[
  H=F^{-1/2}(I-B_0^*B_0)F^{-1/2}=W^*(G\otimes I)W,\qquad
                   E(C;T)=-\tfrac12\mathrm t\log H.
\]
Use the map \(\Phi(Z)=W^*(Z\otimes I)W\) on the first algebra with its \(m\) matrix indices.
It is positive, unital and trace preserving by the block trace calculation in C3007.

Let \(P\) be the numerical projection onto the constant column and let \(Y'=\operatorname{diag}(Y_i)\).
The matrix
\[
     G=\operatorname{diag}(C_i)+mY'P Y'
         \ \ge\ G_0=I-Y'(I-P)Y'
\]
dominates a positive contraction bounded below by the least of the scalar lower bounds on the letters.
In summed trace, \(G_0\) has the law of \(S(C)\) with one additional unit at one.
Indeed \(I-P=UU^*\) in the notation of C3007.
Move the factor \(Y'U\) past its adjoint by polar decomposition in \(I-(Y'U)(Y'U)^*\).
The other product yields \(I-U^*(Y')^2U=S(C)\).
Only the mass at one changes.

By log monotonicity and the log compression inequality used in C3007,
\[
                     -\tfrac12\log H\le\Phi(-\tfrac12\log G_0).
\]
Both comparisons follow by integrating the inverse inequalities at positive shifts.
Let \(E_0=\mathbf1_{(0,1)}(H)\).
On the kernel of \(B_0F^{-1/2}\) the form of \(H\) is the form of \(F^{-1}\ge I\).
Thus the range of \(E_0\) meets this kernel trivially, so the row is injective on the range.
Polar decomposition into the single output gives \(\mathrm t E_0\le1\).
For \(u\ge0\), compress to \(E_0\), discard the nonpositive contribution off \(E_0\), and use
\[
 \begin{split}
      E(C;T)&\le u\,\mathrm t E_0+
              \mathrm t\,\Phi\left((-\tfrac12\log G_0-uI)_+\right)\\
             &\le u+\mathrm t\left((-\tfrac12\log S(C)-uI)_+\right).
 \end{split}
\]
This proves (1).
For a nonnegative decreasing list of mass \(m-1\), every expression \(u+\int (x-u)_+\) dominates its first unit integral.
Choosing \(u\) at the cut for one trace unit gives equality, also for atoms, and \(u=0\) suffices for \(m=2\).
This gives the interpretation of \(\beta(C)\) and the estimate under a gap.
The bound is nonincreasing under enlarging the \(C_i\) since all low spectral counts of \(S(C)\) can only decrease by subspace intersection.

### What the separate spectral laws force

Now the \(C_i=G_i/R\) have a common law.
Let \(c(t)\), \(0<t<1\), be its increasing rearrangement and put \(h(t)=-\tfrac12\log c(t)\).
For every \(u\ge0\),
\[
          m\int_{1/m}^1(h(t)-u)_+\,dt
                 \ \le\ \mathrm t\left((-\tfrac12\log S(C)-uI)_+\right).
                                                                        \tag{5}
\]
Indeed the spectral space of \(\operatorname{diag}(C_i)\) strictly below \(z>0\) loses at most one unit of trace on intersection with coordinate sum zero.
The sum map has only one output coordinate.
Every nonzero vector in that intersection has Rayleigh quotient strictly below \(z\) for the compression.
Intersecting with the complementary spectral space for \(S(C)\) gives the bound
\[
       \mathrm t\mathbf1_{(0,z)}(S(C))
                    \ge (m|\{t:c(t)<z\}|-1)_+ .
\]
Integrate at \(z=e^{-2x}\) over \(x>u\), using the initial intervals on the right, to obtain (5).

### An orbit spanning a full block

Choose an integer \(a\) equal to \(q\) when finite, or separating the exponents modulo \(a\) when \(q=\infty\).
Choose \(m\) complex \(a\)-th roots of unity \(\lambda_j\) so the matrix
\[
           M_{ji}=m^{-1/2}\lambda_j^{-e_i}
              \quad(1\le j\le m,\ 0\le i<m)
\]
has \(|\det M|^2\ge m!/m^m\).
Indeed for independent uniform roots the expectation of the squared modulus is exactly this number.
Expanding the two determinants, only identical permutations contribute by orthogonality of the different powers in each row.
In the special case allowing zero cost take all \(m\)-th roots, choosing \(a=m\) at infinite order.
Then the columns are orthonormal.
The bound \(c_m<1/2\) follows by bounding \(\sum_{j=1}^m\log j\) below by \(\int_1^m\log x\,dx\).

Take \(d\to\infty\) through multiples of \(mk\) with \(d\ge5\).
First use \(d\) equal cells for the spectral variable \(X\) as in C3006 v2, one entry per cell.
Use simultaneously for all \(f\) their cell means divided by \(R\).
Order the cells by increasing values of \(X\) and denote the means for \(g/R\) by \(c_1,\ldots,c_d\) in that order.
These are also the equal-cell means of \(c(t)\).
Split the \(d\) entries into \(d/m\) blocks of size \(m\) with one of the first \(d/m\) entries in each block, taking it as the first coordinate in the block.

In each block use the same unitary \(P_0\) with eigenvalues \(\lambda_j\) and an orthonormal eigenbasis in which the first coordinate vector has entries \(1/\sqrt m\).
This is possible by completing a unit vector to an orthonormal basis.
The vectors \(P_0^{-e_i}\) applied to the first coordinate vector have matrix \(M\) in that eigenbasis.
The sum \(Z\) of their rank-one projections satisfies \(\det Z=|\det M|^2\).
Use the direct sum \(P'\) of these unitaries as the shift on the whole list.
If \(q<\infty\), then \((P')^q=I\).

Denote the model tuples with these powers by \(B_i\) for the functions \(f_i/R\) and \(D_i\) for \(g/R\).
Thus \(I\ge B_i\ge D_i\).
For \(u\ge0\), set \(B_i^u=\min(e^{2u}B_i,I)\) and \(D_i^u=\min(e^{2u}D_i,I)\) by scalar functional calculus.
They obey \(B_i^u\ge D_i^u\) because at each letter the two matrices are diagonal in the same basis.
For weights of sum \(I\),
\[
    E(B;T)\le u+E(B^u;T)\le u+\Delta(D^u).                           \tag{6}
\]
Indeed \(L(B;T)\le L(B^u;T)\), while \(V(B;T)\ge V(B^u;T)-u\) by \(B_i\ge e^{-2u}B_i^u\).
Use [C3007 (1)](Yin_C_A3007_v1.md#positive-operator-weights) and monotonicity of \(\Delta\) for the other inequality.

On a block whose first coordinate has value \(x=\min(e^{2u}c_j,1)\) after truncation, \(j\le d/m\), one has
\[
             I+\sum_i((D_i^u)^{-1}-I)\ge I+(x^{-1}-1)Z
                          =x^{-1}(xI+(1-x)Z).
\]
The right side has volume on this block at least \(-\tfrac12\log x-c_m\).
Indeed \(v(Z)\ge-c_m\) by the root choice, and log concavity gives \(v(xI+(1-x)Z)\ge(1-x)v(Z)\).
Use zero instead of \(c_m\) for the orthonormal choice.
Averaging over the blocks cancels the entire contribution from the first \(d/m\) cells to the sum of the \(m\) individual losses in \(\Delta(D^u)\).
Consequently
\[
 \begin{split}
         \Delta(D^u)
          &\le c_m+\frac{m}{d}\sum_{j>d/m}
                                  (-\tfrac12\log c_j-u)_+\\
          &\le c_m+m\int_{1/m}^1(h(t)-u)_+\,dt .
 \end{split}
\]
The last step is scalar Jensen on each cell since \(x\mapsto(-\tfrac12\log x-u)_+\) is convex.
Taking the infimum in (6) and using (5) gives \(E(B;T)\le \beta(C)+c_m\), where \(\beta(C)\) denotes the spectral integral defined above.

### One assignment and all path distributions

Realify the entire model, including its shift.
This duplicates every diagonal entry and gives a real orthogonal of the required order when \(q<\infty\).
Order the repeated cells in the convention of C3006 v2 by a common permutation.
The proof of (6) applies to these real matrices with any complex weights as stated.
Indeed the order relations and truncations are preserved, and \(\Delta(D^u)\) is unchanged because each trace in its defining formula is preserved by realification.
There is no need to identify the product with an arbitrary complex weight with the realification of that product.

For the regular letters \(K_i/R\ge C_i\), (1) gives \(E((K_i/R)_i;T)\le \beta(C)\).
The ordinary model satisfies the upper bound \(\beta(C)+c_m\).
For \(L\) use the separate spectral lists as in the [proof of C3007 (3)](Yin_C_A3007_v1.md#passing-between-two-tuples).
The sum of their \(m\) errors tends to zero uniformly in the choices of functions by the [cell convergence in C3006 v2](Yin_C_A3006_v2.md#a-single-cycle-for-all-precisions).
For the two values of \(E\) only the larger upper bound is needed.
Thus the error for \(V\) is at most \(\beta(C)+c_m\) plus an arbitrarily small amount.
Rescaling both tuples by \(R\) preserves the difference.

Use the [transfer of C3006 v2](Yin_C_A3006_v2.md#transfer-of-a-prescribed-finite-model) with cell multiplicity two, including \(g\) in the family if necessary.
It meets the arithmetic bounds in the statement.
Its square norm error can be taken arbitrarily small after choosing \(d\), uniformly on the compact family.
By C3006 v2 (4) and its spectral list stability this adds arbitrarily little both to the weighted error and to each list error.
As in C3007 the positive congruence by the inverse square root of the total weight removes the normalization without changing the difference.
This proves (2).

Now replace successive factors in a mixture with any law on paths, exactly as in C3007 (3).
The coefficient sum at each replacement is boundedly invertible, giving (3) after division by \(N\).
To subtract one path also, take the total error beyond \(\beta(C)+c_m\) in (2) below \(\eta/2\) and each individual letter list error below \(\eta/2\).
A path volume per position is the arithmetic mean of the corresponding letter volumes.

Finally (4) is the compressed lower bound \(S((s^{-e_i} X s^{e_i})_i)\ge d_0 I\) under the isometry \(U\).
Enlarging to \(g(X)\) at each letter and dividing by \(R\) gives \(S(C)\ge(d_0/R) I\).
Apply (1) with its spectral gap bound.

## Current assessment

[Selected decision](#decision-reviewed-correlations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T02:51 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The lowest trace unit of the compressed spectrum bounds the excess loss. One dyadic assignment compares all correlated tensor path probabilities at all orders through this bound and an additive term below one half. |
| argument | [Argument](#argument) | Compression estimate restricted to the negative logarithms of the normalized comparison, interlacing, a phase choice by averaging squared determinants, cell truncation and the finite model transfer. |
| dependency | [C3007](Yin_C_A3007_v1.md#decision-reviewed-operator-weights) | Block compression and the trace-preserving map, monotonicity of the auxiliary deficit and comparison via separate spectral laws. |
| dependency | [C3006 v2](Yin_C_A3006_v2.md#decision-reviewed-mixed-precisions) | Full finite model transfer, cell convergence for a compact family, arithmetic costs and Hilbert norm stability. |
| dependency | [C2967](Yin_C_A2967_v1.md#decision-reviewed-spectral-pairing) | Concavity and monotonicity of the trace logarithm. |

### Decision reviewed-correlations

| Field | Value |
| --- | --- |
| date | 2027-01-02T02:57 |
| status | proved |
| reason | Only one unit of the normalized comparison can lie below one. Interlacing with the hyperplane and a choice of phases control the entire ordinary comparison by this same unit of the compressed spectrum up to the stated error. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The lowest trace unit of the compressed spectrum bounds the excess loss. One dyadic assignment compares all correlated tensor path probabilities at all orders through this bound and an additive term below one half. |
| argument | [Argument](#argument) | Compression estimate restricted to the negative logarithms of the normalized comparison, interlacing, a phase choice by averaging squared determinants, cell truncation and the finite model transfer. |
| dependency | [C3007](Yin_C_A3007_v1.md#decision-reviewed-operator-weights) | Block compression and the trace-preserving map, monotonicity of the auxiliary deficit and comparison via separate spectral laws. |
| dependency | [C3006 v2](Yin_C_A3006_v2.md#decision-reviewed-mixed-precisions) | Full finite model transfer, cell convergence for a compact family, arithmetic costs and Hilbert norm stability. |
| dependency | [C2967](Yin_C_A2967_v1.md#decision-reviewed-spectral-pairing) | Concavity and monotonicity of the trace logarithm. |
| review | [R3002](../audits/reviews/Yin_R_A3002_v1.md#finding) | Independent review of the trace restriction, the determinant of the orbit matrix, clipping, realification, transfer and all order and weight quantifiers. |
