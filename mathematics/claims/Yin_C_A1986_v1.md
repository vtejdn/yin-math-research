---
author: Yin
---

# Removing several scalar parameters with a power bound polynomial in the logarithm of matrix size

A matrix of fixed affine format may have arbitrary complex parameters multiplying group-ring matrices.
At fixed parameter count a power of the logarithm of the matrix size suffices for the number of copies in a rational rank test.
If each varying matrix is given as a short product through few coordinates, the bound depends only on those widths, regardless of the size of the remaining matrix.
The resulting tests use only the coordinate copies of the original labels.

I obtained the estimates for Yin on 26 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract) on [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions).
The starting points are [the arity argument of C96](Yin_C_A0096_v1.md#alternation-in-actual-affiliated-rings) and the [one-parameter bound of C1984](Yin_C_A1984_v1.md#statement).
In order to iterate the latter with the other parameters fixed arbitrarily, one needs tests that do not assume division over those parameters.
An independent coordinate in a common kernel keeps all the iterates of the tested operator in a prescribed prefix.
This allows us to avoid any coefficient extension in the equations for the moments.

## Statement

Let \(G\) be a torsion-free discrete group, with left convolution, regular trace summed on matrix diagonals, affiliated algebra \(U_G\) and actual division closure \(D_G^{\mathbb Q}\) of \(\mathbb QG\).
Rational integrality on \(G^j\) means integer rank for every finite matrix over \(\mathbb Q[G^j]\).
Take matrices over \(\mathbb QG\) giving
\[
             P(x)=P_0+\sum_{i=1}^{s} x_i L_i R_i,\qquad
             x\in\mathbb C^s,\qquad s\ge1,                          \tag{1}
\]
where \(L_i\) has \(d_i\ge1\) columns and \(R_i\) has \(d_i\) rows.
Let \(n\ge1\) be the smaller of the two dimensions of \(P\).
One can always take \(d_i=n\) using an identity on the smaller side.
For a parameter on a single row or column one can take \(d_i=1\).

### Recursive bound

Order the parameters in any chosen order, written \(1,\ldots,s\).
Set
\[
 \begin{split}
        F_0&=1,\qquad k_i=F_{i-1}d_i,\qquad
        m_i=2+\lfloor\log_2 k_i\rfloor,\\
        F_i&=F_{i-1}m_i k_i^{m_i-1},\qquad
                         J=\prod_{i=1}^s m_i .                     \tag{2}
 \end{split}
\]
If one matrix \(P(x)\) has noninteger rank, some matrix over \(\mathbb Q[G^j]\) has noninteger rank with \(1\le j\le J\).
Its labels are identities and single coordinate copies of labels in \(P_0,L_i,R_i,L_iR_i\).
In particular, taking the identity factorizations, there are no new nonidentity labels except for placing the original ones in separate coordinates.
No bound on rational coefficient heights is asserted.

Thus rational integrality on \(G^J\) suffices for integrality at every \(x\).
When \(d_i\le n\), we have
\[
                   J\le (2+\log_2 n)^{\,2^s-1}.                     \tag{3}
\]
For \(d_i=1\) throughout, the first three values of \(m_i\), when present, are \(2,3,6\).
Hence three such parameters need at most \(36\) copies even for unbounded matrix size.
The coordinates of \(x\) may satisfy arbitrary algebraic relations.

### An alternative power bound

For arbitrary coefficient matrices \(P_0,L_iR_i\) over \(D_G^{\mathbb Q}\) it also suffices to assume rational integrality on \(G^{J'}\), where
\[
                        J'=1+n\binom{ns}{s-1}.                      \tag{4}
\]
This test does not give the preceding statement about labels.
It is useful, for example, at small \(n\), and gives \(s+1\) for \(n=1\).
Thus for (1) either bound may be used, in particular the smaller one.
For a nonzero homogeneous linear combination of \(s+1\) fixed matrices, first divide by any nonzero coefficient and use \(s\) as in these tests.
Here the fixed matrices for the recursive bound must again be over the rational group ring.

The conclusions give explicit finite powers on which to look for rational failure.
They do not give rational integrality on those powers.

## Argument

### Choosing a square and removing the first variable

Use an arbitrary finite von Neumann algebra with a faithful tracial state, taken normal, and its affiliated algebra \(U\).
Use the projection modules of [C453](Yin_C_A0453_v1.md#conventions-on-modules-and-traces).
For a matrix with fractional rank there is a square submatrix of fractional rank.
Indeed choose a largest square submatrix invertible over \(U\), allowing size zero.
Move it to the leading position and eliminate it.
At least one residual entry is nonzero, since the rank is fractional.
No such entry is a unit by maximality, and hence each nonzero one has rank strictly between zero and one by finiteness.
Bordering the chosen invertible submatrix by its row and column gives the asserted square, of size \(p\) and rank strictly between \(p-1\) and \(p\).

Apply this at the specified parameter and restrict the whole pencil to these rows and columns.
Write the result
\[
                        B(t)=B_0+t L R
\]
where \(L,R\) use the original inner width \(k\) of the parameter being removed.
For the moment all other parameters are fixed at their given values.
If an integer \(a\ge0\) gives a fractional rank, we have already removed \(t\).
Otherwise there is such an \(a\) with \(B(a)\) invertible.
Indeed the supremum of ranks is greater than \(p-1\), and [C22](Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) bounds the sum of the deficits at any finite list of distinct parameters by \(p\).
Thus the ranks at the nonnegative integers cannot all be at most \(p-1\).

Write
\[
                     X=R B(a)^{-1} L\in M_k(U).
\]
At the original parameter \(t\ne a\) the matrix \(X-\lambda I_k\), \(\lambda=-1/(t-a)\), has fractional nullity.
Indeed \(R\) maps \(\ker B(t)\) onto this kernel, with inverse \(-(t-a)B(a)^{-1}L\) by the two equations.
The scalar \(\lambda\) will not appear in the final test.

### Moments without coefficients in a division ring

For \(0\le h\le k\), let \(P_h\) denote projection onto the first \(h\) coordinates.
Take the largest \(X\)-invariant module \(K_h\) contained there, the intersection of the kernels of \((I-P_h)X^q\) over \(q\ge0\).
Let \(X_h\) denote the restriction to \(K_h\).
Use
\[
 c_{\mu,j}(X_h)=\dim\ker(X_h-\mu)^j-\dim\ker(X_h-\mu)^{j-1}
\]
on this module for \(\mu\in\mathbb C,\ j\ge1\).
The zero module gives zero throughout.
Choose the first \(h\) with \(\dim\ker(X_h-\lambda)\) nonintegral.
It exists since \(K_k=U^k\).
Put
\[
                    u_{\mu,j}=c_{\mu,j}(X_h)-c_{\mu,j}(X_{h-1}).
\]
Then
\[
      0\le u_{\mu,j}\le1,\qquad
          \sum_{\mu,j}u_{\mu,j}\le k,\qquad
                            0<u_{\lambda,1}<1.                     \tag{5}
\]

For detail, use the argument of [C1984 (4)](Yin_C_A1984_v1.md#tracking-a-column-through-the-successive-kernels) on length \(j\) chains \(v_1,\ldots,v_j\) with all \(v_i\) in \(P_h\), satisfying
\[
           (X-\mu)v_1=0,\qquad (X-\mu)v_i=v_{i-1}\quad(i>1).
\]
Their span is invariant, so they lie in \(K_h\).
Here one can also see every iterate of each \(v_i\) lying in \(P_h\) directly from the equations.
The chain space is identified by its last entry with \(\ker(X_h-\mu)^j\).
The image on taking the \(h\)-th coordinate of each entry has dimension equal to the difference between the two corresponding order-\(j\) nullities, since its kernel consists of chains in the preceding prefix.
Prepending zero embeds the preceding length image, and deleting the last entry maps into that preceding image with kernel of dimension at most one.
These two bounds prove the first inequalities of (5).
The total bound follows by dropping the subtracted increments and using [C992 (1)](Yin_C_A0992_v1.md#two-independent-tensor-factors).
At \(\lambda\) the first increment for the preceding prefix is integral, giving the strict interior term.

For \(b\ge2\) take \(b\) independent copies in the spatial tensor product, with \(X_i\) acting in factor \(i\).
For \(h_i\in\{h,h-1\}\), impose just
\[
          X_i z=X_1 z\quad(2\le i\le b),\qquad
                 P_{h_i}^{(i)} z=z\quad(1\le i\le b) .              \tag{6}
\]
The superscript places the scalar projection on its factor.
In these equations \(z\) has \(k^b\) coordinates.
**All iterates needed for invariance are automatic.**
For \(i\ne j\), \(X_i^q z=X_j^q z\) by commutation, and the latter is in the \(i\)-th prescribed prefix since \(X_j\) acts elsewhere.
This puts \(z\) in the product of the \(K_{h_i}\), using preservation of countable meets by the normal factor embeddings.
The converse with the restricted operators is immediate.
By [the joint kernel formula C1984 (3)](Yin_C_A1984_v1.md#the-joint-kernel-on-independent-copies), the dimension of (6) is
\[
                        \sum_{\mu,j}\prod_{i=1}^b c_{\mu,j}(X_{h_i}).
\]
That formula for the joint kernel holds on arbitrary projection modules, independently of the extra division assumption used for integrality in C1984.

Set \(m=2+\lfloor\log_2 k\rfloor\).
If all the tests (6) for \(2\le b\le m\) had integer dimension, expansion with signs would give \(\sum_{\mu,j}u_{\mu,j}^b\in\mathbb Z\) at each of these powers.
The sums converge by (5).
This is impossible by the [moment argument of C1984](Yin_C_A1984_v1.md#tracking-a-column-through-the-successive-kernels).
Indeed for \(m=2\) the positive second moment is strictly below \(k=1\).
For odd \(m=2a'+1\ge3\) the sum of \(u[u(1-u)]^{a'}\) is a positive integer at most \(k4^{-a'}\).
For even \(m=2a'+2\ge4\), multiplying that polynomial separately by \(u\) and \(1-u\) gives two positive integer sums whose total is at most \(k4^{-a'}\).
Both cases require \(k\ge2^{m-1}\), contradicting the choice of \(m\).

### Keeping the remaining parameters affine

Choose a test (6) of fractional dimension.
For each factor \(i\) introduce an auxiliary column \(w_i\) with \(p k^{b-1}\) entries, replacing the \(i\)-th slot of size \(k\) by size \(p\).
Use the equations
\[
    B(a)^{(i)} w_i=L^{(i)} z,\qquad
     R^{(i)}w_i=R^{(1)}w_1\quad (i>1)
\]
where the first equation is imposed for **all** \(i\).
Keep the prefix equations in (6).
The lifts are unique by invertibility of \(B(a)\), and elimination gives exactly (6).
The expanded matrix thus has fractional rank.
Its entries are affine in the remaining parameters since only \(B(a)\) contains them.
If a remaining coefficient factored through \(d\) coordinates, after taking the submatrix it still does, and here it occurs in \(b\) separate blocks tensored with identities of size \(k^{b-1}\).
Thus it factors through \(b k^{b-1}d\) coordinates using just copies of the old two factors and zero padding.
All labels have been placed on individual coordinates.
In the earlier case of a fractional evaluation at an integer the same statement holds with multiplier one and with the label set of the product \(LR\) also allowed.

At the next step the new base group is the current one raised to power \(b\), or unchanged in the integer evaluation case.
After one expansion the remaining coefficient factorizations place their products in separate blocks too, so no multiplication of labels on different coordinates occurs at any later integer evaluation.
The bounds are nondecreasing in the widths.
Thus \(F_i\) in (2) bounds the accumulated width multiplier, and the total exponent is at most \(J\).
This gives a rational matrix after the last step, with fractional rank and the asserted support.
The coordinate inclusion of any smaller power preserves the group trace and all ranks.

To check (3) set \(u_i=2+\log_2(n F_{i-1})\), so \(m_i\le u_i\) when the original widths are at most \(n\).
Then
\[
           u_{i+1}\le 2+\log_2 u_i+u_i(u_i-2)\le u_i^2
\]
since \(u_i\ge2\).
Consequently \(\prod_i m_i\le u_1^{1+2+\cdots+2^{s-1}}\).
For widths one the first three effective widths are \(1,2,24\), giving the stated numbers.

### A second proof with scalar monomials

Assume rational integrality through power \(J'\) by subgroup inclusion.
Write \(D=D_G^{\mathbb Q}\).
By [C96](Yin_C_A0096_v1.md#alternation-in-actual-affiliated-rings), \(D\) is a division ring, and any nonzero complex linear combination of at most \(J'\) elements of \(D\) is a unit in \(U_G\).
If the list is dependent, first reduce to an independent sublist.
For the given \(x\) let \(V_l\) be the right \(D\)-span in \(U_G\) of the monomials \(x^\alpha\) of total degree at most \(l\).
Write \(v_l=\dim_D V_l\).

Order the monomials by total degree followed by lexicographic order, keeping a monomial precisely when its value is outside the right span of the preceding ones.
The resulting indices are closed downwards in the coordinate order.
In fact every multiple of a discarded monomial is discarded, by multiplying its relation by the same scalar monomial.
Let \(h_l\) be the number of kept monomials of degree \(l\).
Counting predecessors with weights \(\alpha_i\) for each kept index \(\alpha\) of degree \(l+1\) gives
\[
               (l+1)h_{l+1}\le(l+s)h_l .
\]
Each index \(\beta\) of degree \(l\) receives weight at most \(\sum_i(\beta_i+1)=l+s\).
Thus the fractions \(h_l/\binom{l+s-1}{s-1}\) are nonincreasing, and comparing the last one to the preceding weighted average gives
\[
               \frac{h_{l+1}}{v_l}\le
            \binom{l+s}{s-1}\Big/\binom{l+s}{s}
                         =\frac{s}{l+1}.                           \tag{7}
\]

Suppose now that some specialization over \(D\) gives fractional rank.
Take the square with an invertible block of size \(p-1\) as at the start of the argument, with \(p\le n\), and write it
\[
           \begin{pmatrix}A&b\\ c&e\end{pmatrix},\qquad
                  S=e-c A^{-1}b,\qquad 0<\operatorname{rk} S<1.
\]
Use the empty block convention for \(p=1\).
Set \(l=(n-1)s\).
Then (7) gives \(v_l>(p-1)h_{l+1}\).
The right \(D\)-space of \((u,w)\in V_l^{p-1}\oplus V_l\) satisfying \(Au+bw=0\) has dimension at least
\[
               p v_l-(p-1)v_{l+1}=v_l-(p-1)h_{l+1}>0 ,
\]
since every entry of the square lies in \(V_1\).
Any nonzero solution has \(w\ne0\) by invertibility of \(A\).
The element \(w\) is a unit in \(U_G\) since
\[
                v_l\le\binom{ns}{s}\le n\binom{ns}{s-1}<J' .
\]
Consequently the map \((u,w)\mapsto cu+ew=S w\) into \(V_{l+1}\) is injective on the solution space and every nonzero image has fractional rank.

The image has right codimension at most \(p h_{l+1}\) in \(V_{l+1}\).
If the image has dimension \(q\), impose zero on \(q-1\) monomial coordinates, retaining a nonzero vector.
This leaves at most \(1+p h_{l+1}\le J'\) monomials with nonzero right coefficients, since \(h_{l+1}\le\binom{ns}{s-1}\).
The vector must therefore be an affiliated unit by C96, contradicting its fractional rank.
This proves (4) without successively clearing denominators of the pivots.

## Current assessment

[Selected decision](#decision-reviewed-several-parameters)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T18:05 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Parameter elimination for (1), the support restriction, recursive bounds (2)–(3) and alternative bound (4) including coefficients in the division closure. |
| argument | [Argument](#argument) | All reductions to a square, invariant prefix moments, tensor lifting without changing the remaining variables, size recurrence and monomial calculation. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Rational integrality on powers gives division and the test for a nonzero combination of at most the specified number of entries. |
| dependency | [C453](Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Affiliated tensor copies, module calculus, dimension and independence of the coordinate factors. |
| dependency | [C22](Yin_C_A0022_v1.md#decision-exposed-coefficients) | Finite sum bound for all deficits of an affine pencil in choosing an integer evaluation. |
| dependency | [C992](Yin_C_A0992_v1.md#decision-reviewed-tensor-eigenmodules) | Total dimension bound for the increments of the root modules. |
| dependency | [C1984](Yin_C_A1984_v1.md#decision-reviewed-logarithmic-powers) | Common kernel formula on independent factors and the prefix and moment argument without its integrality conclusion for division coefficients. |

### Decision reviewed-several-parameters

| Field | Value |
| --- | --- |
| date | 2026-12-26T18:10 |
| status | proved |
| reason | I accept both proofs of the power bounds.
The recursive bound keeps the specified label restriction and needs no division condition over the remaining scalar parameters.
The separate monomial argument also permits coefficients in the rational division closure of the group. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Parameter elimination for (1), the support restriction, recursive bounds (2)–(3) and alternative bound (4) including coefficients in the division closure. |
| argument | [Argument](#argument) | All reductions to a square, invariant prefix moments, tensor lifting without changing the remaining variables, size recurrence and monomial calculation. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Rational integrality on powers gives division and the test for a nonzero combination of at most the specified number of entries. |
| dependency | [C453](Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Affiliated tensor copies, module calculus, dimension and independence of the coordinate factors. |
| dependency | [C22](Yin_C_A0022_v1.md#decision-exposed-coefficients) | Finite sum bound for all deficits of an affine pencil in choosing an integer evaluation. |
| dependency | [C992](Yin_C_A0992_v1.md#decision-reviewed-tensor-eigenmodules) | Total dimension bound for the increments of the root modules. |
| dependency | [C1984](Yin_C_A1984_v1.md#decision-reviewed-logarithmic-powers) | Common kernel formula on independent factors and the prefix and moment argument without its integrality conclusion for division coefficients. |
| review | [R1953](../audits/reviews/Yin_R_A1953_v1.md#finding) | Independent verification of the full statement and both arguments, all direct dependencies, the label restriction and the arithmetic of both bounds. |
