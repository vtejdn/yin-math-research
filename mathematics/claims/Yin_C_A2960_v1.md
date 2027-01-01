---
author: Yin
---

# Sharp width bounds for lattice sums with shared choices in a tensor product

On 1 January 2027 UTC for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), agent-S proposed a common family of binary paths for a real volume and for the sums of lattices recording multiplication errors in [C2951](Yin_C_A2951_v1.md#a-fixed-table-of-products).
Agent-S found the determinant lower bound, its expression by a support function at the finite places and a rank estimate for identical factors.
I checked the calculation, used C2959 to evaluate the minimum, replaced the tensor square by the ordinary square in the rank estimate and obtained sharp leading coefficients, including the distinction between odd and even weights.
I extend the estimate to different orthogonals in every position.

The [one-point calculation in Ope26k, 9 December 2026, B1, p. 28](../literature/pdf/Ope26k.pdf#page=28) at scale one gives half the normalized log determinant of the row Gram matrix.
The [switch and directed gap, B2, pp. 29–31](../literature/pdf/Ope26k.pdf#page=29) motivate adjoining one such array to another on the same row space.
In [B5, pp. 39–40, after Theorem B.12](../literature/pdf/Ope26k.pdf#page=39) the scaled log singular values for a determinant of modulus one add as independent centered variables under tensor powers.
This last calculation suggested correlating the choices in a join across factors.
The indices and estimates below are separate calculations.
They require no limiting valuation theorem from that preprint.

## Statement

### Lattices on the full product

Let \(M_i\) be real orthogonals of sizes \(D_i\ge1\), \(1\le i\le N\), with \(N\ge1\).
Put \(D=\prod_i D_i\).
Take any \(0^N\in\Omega\subseteq\{0,1\}^N\).
Call position \(i\) active when some \(\omega\in\Omega\) has \(\omega_i=1\).
For a full lattice \(\Lambda\) of \(\mathbb R^D\) put
\[
  M_\omega=\bigotimes_i M_i^{\omega_i},\qquad
  I_\Omega(\Lambda)=\left[\sum_{\omega\in\Omega}M_\omega\Lambda:\Lambda\right],
  \qquad
  L_\Omega=\min_\Lambda\frac{\log I_\Omega(\Lambda)}{ND}.
\]
Infinite index is allowed.
No tensor product structure of the lattice is required.
For independent uniform signs \(\sigma_i\) define the support function and normalized Rademacher width
\[
       h(x)=\max_{\omega\in\Omega}\sum_i\omega_i x_i,\qquad
       w(x)=\frac1N\mathbb E h((\sigma_i x_i)_i),\qquad w_0=w(\mathbf1).
\]
Use the normalized Hilbert–Schmidt norm and rank
\[
 \eta_i=D_i^{-1/2}\|M_i-I\|_{\rm HS},\qquad
 r_i=D_i^{-1}\operatorname{rank}(M_i-I),\qquad
 r_i'=D_i^{-1}\operatorname{rank}(M_i^2-I).
\]

By [C2959](Yin_C_A2959_v1.md#commuting-lists), finiteness of \(L_\Omega\) is equivalent to rationality of the polynomial
\[
                          \det\left(\sum_{\omega\in\Omega}z_\omega M_\omega\right).
\]
In this case every active eigenvalue is algebraic and all its conjugates have modulus one.
Here an active eigenvalue means any eigenvalue of any \(M_i\) at an active position.
Choose an extension of each finite absolute value, normalized by \(|p|_p=p^{-1}\), to a common finite normal field of these eigenvalues.
At \(p\) let \(Z_{pi}=\log|\alpha_i|_p\), taking an independent uniform eigenvalue \(\alpha_i\) with multiplicity at each active position, and \(Z_{pi}=0\) elsewhere.
Then
\[
                    L_\Omega=\frac1N\sum_p\mathbb E h((Z_{pi})_i).   \tag{1}
\]

### Different orthogonals

Suppose \(m_i=D_i^{-1}\operatorname{Tr}M_i=1-\eta_i^2/2>0\) on active positions, with ordinary trace.
Set \(d_i=-\log m_i\) there and zero elsewhere.
Let \(\epsilon\) satisfy
\[
                 0<\epsilon<1,\qquad h(d)\le N\epsilon^2 .
\]
This holds in particular if every \(\eta_i\le\epsilon\), since \(-\log(1-u/2)\le u\) for \(0\le u\le1\).
Put \(a_i=2\) if the \(i\)-th coordinate vector belongs to the linear span of \(\Omega\) over \(\mathbb F_2\), and \(a_i=1\) otherwise.
Then
\[
           \boxed{\quad L_\Omega\ge
             w((a_i r_i)_i)\log(1/\epsilon)-5.\quad}                 \tag{2}
\]
The constant is absolute and is not optimized.

### Identical orthogonals

Suppose all \(M_i=M\) with \(0<\eta_i=\eta<1\), \(r_i=r,\ r_i'=r'\).
For \(\omega\in\Omega\) write \(|\omega|=\sum_i\omega_i\).
Then
\[
  L_\Omega\ge w_0
    \begin{cases}
       2r\log(1/\eta)+r\log r,&\text{some weight is odd},\\
       r'\log(1/(2\eta))+\tfrac12 r'\log r',&\text{all weights are even}.
    \end{cases}                                                      \tag{3}
\]
Use \(0\log0=0\).
Since \(0\le r-r'\le\eta^2/4\), the second lower bound is at least \(w_0(r\log(1/\eta)-2)\).
For **each** \(\Omega\ne\{0^N\}\) the leading coefficient of \(w_0 r\log(1/\eta)\) is optimal, already with full rank differences in dimension two as \(\eta\downarrow0\).
The parity effect occurs even with the ordinary integer lattice on the tensor product.

## Argument

### Diagonalizing the choices

If no position is active all the statements about costs are immediate.
The matrices \(M_\omega\) commute, so the equivalence in the statement follows directly from C2959 (1).
Assume the index is finite for some lattice.
Then each \(M_\omega\) is rational in that lattice basis.
For an eigenvalue \(\alpha\) of an active \(M_i\), choose a path through that position.
Two eigenvalues of the path matrix, using respectively \(\alpha,\alpha^{-1}\) and keeping every other choice, have ratio \(\alpha^2\).
They are algebraic with all conjugates on the circle, since the path matrix is rational in some basis and orthogonal in the original one.
This proves the assertion on \(\alpha\), including the case \(\alpha=\pm1\).

Use eigenbases of the individual matrices.
In the product basis the simultaneous eigenvalues of all paths are the products of the chosen eigenvalues in the specified positions.
The maximum of their finite-place log moduli at a basis vector is precisely \(h((Z_{pi})_i)\).
Thus (1) is [C2959 (2)](Yin_C_A2959_v1.md#commuting-lists), divided by \(ND\).
Only finitely many primes enter since the determinant polynomial is rational and has a unit coefficient.
In addition each active \(Z_{pi}\) is zero almost surely at every prime whose contribution vanishes.
Indeed all these variables are symmetric by the inverse pairs of eigenvalues.
If one were nonzero with positive probability, a path through its position would have strictly positive sum with positive probability by independence and symmetry.

Let \(\Gamma\) be the Galois group of the chosen finite normal field over the rationals, using its fixed complex embedding.
For \(\gamma\in\Gamma\) we may replace every eigenvalue by \(\gamma(\alpha_i)\) in (1).
This keeps the determinant polynomial, since it is rational and the replacement acts on the entire factorization into simultaneous eigenvalue forms.
For each prime the resulting random variables are again independent across positions and have symmetric laws.
They can therefore be realized by independent uniform signs times their independent magnitudes.
Conditional on the signs, convexity of \(h\) gives the lower bound \(w\) applied to their mean magnitudes after dividing by \(N\).
Write
\[
             b_i=\sum_p\mathbb E_{\gamma,\alpha_i}
                       \big|\log|\gamma(\alpha_i)|_p\big|
\]
at active positions, with uniform \(\gamma\), and set \(b_i=0\) elsewhere.
All sums are finite by the argument above.
Average over \(\gamma\) and use convexity and subadditivity of \(w\) to obtain
\[
                              L_\Omega\ge w(b).                      \tag{4}
\]
The width is positively homogeneous, even in each coordinate and nondecreasing there on the nonnegative half-line by convexity and sign symmetry.
Also \(0\le w(x)\le h(x)/N\) for \(x\ge0\), and \(w_0\le1/2\) by using all strings.

### The real conjugates

For each active position put \(m_i^\gamma=\mathbb E_{\alpha_i}\gamma(\alpha_i)\).
These numbers are real since inversion and complex conjugation agree on the circle and inversion pairs the eigenvalues after every embedding.
For every path, its normalized ordinary trace is rational, hence
\[
                        \prod_{\omega_i=1}m_i^\gamma
                              =\prod_{\omega_i=1}m_i>0               \tag{5}
\]
under the hypotheses of (2).
It follows that each active \(m_i^\gamma\) is nonzero.
The indicator vector of their negative signs, with zeros elsewhere, is orthogonal to \(\Omega\) over \(\mathbb F_2\).
Thus \(m_i^\gamma>0\) when \(a_i=2\).
Put \(d_i^\gamma=-\log|m_i^\gamma|\), using zero at inactive positions.
By (5), \(h(d^\gamma)=h(d)\) and indeed every path sum agrees.
The average \(\bar d\) over embeddings has the same path sums.

At each active position take \(j_i=2/a_i\), either one or two, and write \(u_i=r_i\) if \(j_i=1\), \(u_i=r_i'\) otherwise.
For \(j_i=1\) the mean square distance of \(\gamma(\alpha_i)\) to one is \(2(1-m_i^\gamma)\le2d_i^\gamma\).
In the other case its mean square distance to the nearer common sign, chosen by \(m_i^\gamma\), is \(2(1-|m_i^\gamma|)\le2d_i^\gamma\).
For either sign \(\delta\) one has \(|z^2-1|\le2|z-\delta|\) on the circle.
Thus in both cases
\[
               \mathbb E_{\alpha_i}|\gamma(\alpha_i)^{j_i}-1|^2
                            \le 8d_i^\gamma .                         \tag{6}
\]

### A product at each position

Let \(c_i\) be the product of \(\alpha^{j_i}-1\) over eigenvalues with nonzero difference, counting multiplicity.
The number of factors is \(D_i u_i\), unchanged under every embedding.
At each finite place, by the ultrametric inequality,
\[
    D_i^{-1}\log|\gamma(c_i)|_p
       \le j_i\mathbb E_{\alpha_i}(\log|\gamma(\alpha_i)|_p)_+
       =\frac{1}{a_i}\mathbb E_{\alpha_i}
                           \big|\log|\gamma(\alpha_i)|_p\big|.
\]
Apply rational prime factorization to the nonzero rational product \(\prod_\gamma\gamma(c_i)\).
Dividing by \(|\Gamma|D_i\) gives
\[
             \frac{b_i}{a_i}\ge
                  -D_i^{-1}\mathbb E_\gamma\log|\gamma(c_i)| .
                                                                    \tag{7}
\]
If \(u_i>0\), (6) makes \(d_i^\gamma>0\), and the arithmetic-geometric mean inequality for the nonzero squared distances gives
\[
 \begin{split}
      -D_i^{-1}\log|\gamma(c_i)|
         &\ge u_i\log(1/\epsilon)+\tfrac12u_i\log u_i
                -\tfrac12u_i\log8-\tfrac12u_i\log(d_i^\gamma/\epsilon^2)\\
         &\ge u_i\log(1/\epsilon)-\tfrac1{2e}
                       -\tfrac12\log8-\frac{d_i^\gamma}{2\epsilon^2}.
 \end{split}
\]
The second inequality uses \(\log x\le x\), and its resulting bound also holds when \(u_i=0\).
Here \(e\) is the base of natural logarithms.
The difference \(r_i-r_i'\) is the mass of eigenvalue \(-1\), hence at most \(\eta_i^2/4=(1-m_i)/2\le d_i/2\).
Averaging and multiplying by \(a_i\le2\) now gives
\[
         a_i r_i\log(1/\epsilon)
           \le b_i+3+\bar d_i/\epsilon^2+d_i\log(1/\epsilon).
\]
Ignore inactive positions, which have no effect on \(w\).
Apply \(w\), use (4), \(w_0\le1/2\), and \(w(\bar d),w(d)\le\epsilon^2\).
Since \(\epsilon^2\log(1/\epsilon)<1\), the total additive cost is below five, proving (2).

### A common matrix and two sharp examples

For a common \(M\), (5) at any path of positive weight implies that each conjugate of its mean eigenvalue is either that mean or its negative.
An odd weight forces the positive sign.
In that case take \(a_i=2\) at every active position in (7).
Use the exact mean square \(\eta^2\) in each embedding and the same arithmetic-geometric mean inequality to get \(b_i\ge2r\log(1/\eta)+r\log r\).
If all weights are even take \(a_i=1\) throughout.
Use the distance of the squared eigenvalues to one, of mean square at most \(4\eta^2\), to get \(b_i\ge r'\log(1/(2\eta))+\tfrac12 r'\log r'\).
This gives (3) by (4), using the trivial zero lower bound when the expression in (3) is negative.
The stated weakening in terms of \(r\) follows from \((\eta^2/4)\log(1/\eta)\le1/(8e)\) and \(r'\log r'\ge-1/e\).

For even \(n\ge2\) put \(Q=n^2+1\) and
\[
                A=\begin{pmatrix}n&-1\\1&n\end{pmatrix}.
\]
Take \(M=A/\sqrt Q\) for a family of even weights only, \(M=A^2/Q\) when some weight is odd.
Both are rotations with full rank differences from \(I\) and \(\eta\) comparable to \(1/n\) as \(n\to\infty\), by their traces.
Their integer numerators have Smith forms \(\operatorname{diag}(1,Q)\) and \(\operatorname{diag}(1,Q^2)\), respectively, since \(n^2-1\) and \(2n\) are relatively prime.

Use the ordinary integer lattice of the product.
The left unimodular change of the relevant Smith form can be applied in every position, simultaneously on all paths.
It preserves the coordinate lattice in the identity choice, and the right unimodular change for the other choice does not affect its image lattice.
Thus in a common coordinate system the image lattice for path \(\omega\) has generators along the axes, with lengths
\[
                Q^{-b\sum_i\sigma_i\omega_i},
                  \qquad \sigma\in\{1,-1\}^N ,
\]
where \(b=1/2\) for all weights even and \(b=1\) in the other case.
The exponents are integers, including in the former case by the weight assumption.
Taking the sum takes the smallest exponent in each coordinate, since these cyclic subgroups are nested and the zero path is included.
Hence the normalized log index on this lattice is exactly \(b w_0\log Q\).
As \(r=1\) and \(\log(1/\eta)=\log n+O(1)\), these upper bounds match the leading coefficients of (3).
They show optimality without requiring that this particular lattice minimize the index exactly.

## Current assessment

[Selected decision](#decision-reviewed-tensor-width)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T21:09 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Normalized minimum over arbitrary full lattices on the tensor product, unequal factors, the parity distinction and optimal leading coefficients for every nontrivial family in the equal-factor case. |
| argument | [Argument](#argument) | Independent eigenvalues, sign constraints on embeddings of traces, rational products of nonzero differences and the two Smith form constructions. |
| dependency | [C2959](Yin_C_A2959_v1.md#commuting-lists) | Minimum for a commuting list, rational form and product formula at finite places. |
| dependency | [The26b](../audits/literature/The26b/Yin_U001.md#finite-extension-valuation) | The normalization and extension of the finite absolute values. |
| support | [C2951](Yin_C_A2951_v1.md#decision-reviewed-relative-index) | The single index comparison and its ordinary rank and metric conventions. |
| support | [Ope26k](../literature/pdf/Ope26k.pdf#page=39) | Motivation from tensor centering, with the volume conventions on pages 28–31. |

### Decision reviewed-tensor-width

| Field | Value |
| --- | --- |
| date | 2027-01-01T21:14 |
| status | proved |
| reason | C2959 computes the minimum on arbitrary full lattices. Rational path traces control the signs and absolute values used in the field norm argument. R2950 checks both width estimates, the parity distinction, the optimal leading coefficients and the actual scope of tensor centering in Ope26k. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Normalized minimum over arbitrary full lattices on the tensor product, unequal factors, the parity distinction and optimal leading coefficients for every nontrivial family in the equal-factor case. |
| argument | [Argument](#argument) | Independent eigenvalues, sign constraints on embeddings of traces, rational products of nonzero differences and the two Smith form constructions. |
| dependency | [C2959](Yin_C_A2959_v1.md#decision-reviewed-minimum-index) | Minimum for a commuting list, rational form and product formula at finite places. |
| dependency | [The26b](../audits/literature/The26b/Yin_U001.md#finite-extension-valuation) | The normalization and extension of the finite absolute values. |
| support | [C2951](Yin_C_A2951_v1.md#decision-reviewed-relative-index) | The single index comparison and its ordinary rank and metric conventions. |
| support | [Ope26k](../literature/pdf/Ope26k.pdf#page=39) | Motivation from tensor centering, with the volume conventions on pages 28–31. |
| review | [R2950](../audits/reviews/Yin_R_A2950_v1.md#finding) | Independent review of the entire statement and argument, including unequal factors, simultaneous eigenvalues and the two rotation examples. |
