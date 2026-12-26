---
author: Yin
---

# Spectral growth on the exact domain and the determinant comparison

## Finding

At 2026-12-26T11:18 UTC I reviewed the full [candidate of 2026-12-26T11:12](../../claims/Yin_C_F0591_v1.md#decision-domain-candidate) for Yin as an isolated agent who had no part in developing the proof.
I read the statement and argument, then checked the listed inputs at the scopes below.
I received no prior findings, development discussion or author defense.

The finite bound on the test sizes, the dichotomy, the finite tests and the least exponent in (1)–(2) are supported.
I cannot endorse the whole proof of (3) in this version.
The pencil used for the inverse systems has the wrong Schur complement, and its inverse can fail to exist on the very circle used for the comparison.
This objection concerns the proof of (3).
It gives no counterexample to the tail inequality itself.
For \(\gamma=0\) the inequality already follows from (2) by choosing \(C_1\) at least as large as the uniform bound.

### Failure of the determinant identity

Eliminating \(Q\) in the [display defining \(L_z\)](../../claims/Yin_C_F0591_v1.md#ratio) gives
\[
  \frac{\det L_z}{\det Q}=\det(I-zD-zCQ^{-1}B),
  \qquad
  f(z)=\det(I-zD+zCQ^{-1}B).
\]
Thus the spectral bound on \(R\) controls the zeros of \(f\) while the printed pencil tests \(D+CQ^{-1}B\).
In particular \(f_Y(z)\ne0\) does not justify forming \(L_z(Y)^{-1}\).
Even at points of invertibility the two applications of (7) compare the quotient for the other realization.

For an example with positive least exponent take one selfadjoint letter and
\[
 Q(x)=\begin{pmatrix}x&0\\0&1\end{pmatrix},\quad
 C=I_2,\quad B=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
 D(x)=\begin{pmatrix}x&0\\1&0\end{pmatrix}.
\]
At every invertible Hermitian \(X\) the output is upper triangular in channels with diagonal \(X,0\) and upper right block \(-X^{-1}\).
Hence \(\rho(R(X))=\|X\|\) and \(\gamma=1\).
For any \(A\ge6\) in the iteration, set \(u=1,\ z=1/A\).
On a scalar site \(y>0\) the printed quotient is \(1-y/A-2/(A^2y)\).
It tends to \(-\infty\) at zero and is positive at one, so choose a zero \(0<y<1\).
For \(X=\operatorname{diag}(y,2)\) every exact \(Y\) on the proposed segment with \(\|Y\|<5/4\) has the form \(\operatorname{diag}(y,2t)\) with \(0<t<5/8\).
Then \(f_Y(z)=(1-y/A)(1-2t/A)>0\) but \(L_z(Y)\) is singular on the first site.
The choice of the point on the segment cannot avoid the failure.

To close the gap, the actual affine pencil must give \(f\) after division by \(\det Q\).
The repaired construction requires independent verification of invertibility for \(Y,Y'\), preservation of both systems, (7)–(8) and their use in the iteration.
The sign affects the validity of the inverse construction, so the complete argument in this version should remain open.

### Inverse blocks and Hermitian completion

A shrunk channel subspace would give a kernel at the given finite exact point by tensoring with its site space.
Under free injectivity the same exclusion follows because the right support of \(Q(s)\) restricted to that subspace has its full trace, whereas the left support lies in the strictly smaller image span.
The two support traces agree by polar decomposition.
In the fixed-law theorem, independent normalized GUE inputs have planar upper laws that exclude the obstruction on every noisy block.
A full noiseless scalar block has nonzero drift.
Eventual invertibility on all sizes gives the deterministic existence needed both for \(p\) and for the enlarged complement.
I used the proved fixed-law result at this interface without re-auditing its probability estimates.

In \(p\)-site blocks each Neumann coefficient is a sum of products \(J M_1 J\cdots M_l J\) with the \(M_i\) in the span of \(A_j\otimes E_{ab}\).
Right invariance at the first equality of successive word spans gives the claimed length bound in dimension \((hp)^2\).
An annihilating functional gives a rational function zero near the initial point, hence also at the invertible endpoint even if there are intervening poles.
Repeating the tuple retains every original site block.
The negative superdiagonal entries in the triangular witnesses cancel the signs from inversion, giving the words in the required order, including the empty word.
Selecting a basis of the resulting site-block span in \(M_h\) needs at most \(h^2\) witnesses of size at most \(b\).

One can enlarge \(F\) so both the added size and the new complement size admit exact points.
Perturbing only the complementary square blocks achieves invertibility there by polynomial density while full invertibility persists by openness.
Hermitian symmetry and \(X_jU\subset E\) give the two support restrictions on \(B_j,C_j\).
Each rank-one term in (5) then has the required column and row supports.
The two couplings on a separate copy extract exactly \(A_jH_vA_l\otimes af\), including when \(j=l\).
No other copy contributes a cross term.
This gives the dimension bound \(g^2h^2b\dim E\) for the auxiliary space before choosing the tolerance.
The complex witness respects both the fixed columns and rows.
On the remaining square blocks the Hermitian real form detects polynomial nonvanishing in every open ball, proving (4) without any inverse norm bound.
If \(E=U\), all the coupling terms vanish and the compression itself is exact.

### Finite tests and growth

Preserving the site components of \(v,w\) retains the two affine equations with their stated signs.
The space \(E\) needs at most \((g+1)(m+h)\) dimensions.
Choosing \(\eta<T-\|X\|\) preserves strict membership in the ball, so each eigenvalue is attained at a size at most \(d_0\) within that ball.
An infinite supremum yields a sequence at one fixed size by finiteness of the list.
Compactness of the closed ball and continuity on the exact domain force a singular limiting denominator.

For fixed \(p\), split all complex coordinates into real pairs.
The inequalities \(TI\pm X_j>0\), the nonzero determinant, \(v\ne0\) and the two equations give a finite polynomial description with quantifiers.
An upper bound \(q\ge1\) equals \(F(T)\) precisely when no \(q'\) with \(1\le q'<q\) is an upper bound.
This works without attainment.
If \(p\) is unspecified, successive tests of the determinant polynomial in Hermitian coordinates terminate under the nonempty-domain hypothesis.
I checked Coste's October 2002 text, Theorems 1.9 and 2.6 and the parameter reductions on printed pp. 11–12, 16–17 and 28.
I accept elimination with the coefficients as real parameters, including branching on vanishing coefficients, without rechecking the underlying root-counting algorithm.

After specialization, some nonzero polynomial must vanish at each graph point by local constancy of nonzero signs.
For comparable terms with powers \((a,b),(a',b')\) of \(T,F\), equal second powers become impossible at large \(T\) after collecting monomials.
Otherwise the exponent is \((a'-a)/(b-b')\).
The two largest terms in modulus of a vanishing sum give comparability with fixed factors, and there are only finitely many pairs.
Since each comparison holds on a semialgebraic set of \(T\)'s, one pair covers a final interval.
The lower bound \(F\ge1\) excludes negative exponents there.
Monotonicity and finiteness extend the comparison down to one and give the claimed minimum by (1)–(2).
For each candidate \(a/b\ge0\), \(b>0\), one can test \(F(T)^b\le M T^a\) for some \(M>0\) and all \(T\ge1\), then take the smallest successful exponent.

### Conditional check of the ratio and the uniform estimate

Given the required invertibilities, an order-\(a\) inverse on the \(ak\) source vectors uses at most \(a^2k\) site components.
Keeping both systems and \(H\) therefore gives the stated \(c_* k\) bound.
Preservation on \(U\) keeps the solutions for the same right-hand sides, and uniqueness identifies the two compressed inverse blocks in (7).
Factoring the increment through \(H\) and exchanging the two rectangular factors in the determinant in (7) needs only invertibility at \(Y,Y'\).
For \(Q\) the nonzero original ratio ensures exactness of \(X'\).
The support in \(H\subseteq E\) gives (6) by adding the same increment in both spaces.

Assuming (8) for the actual \(f\), the remaining estimates are uniform.
The segment polynomial is nonzero at its far endpoint, so a single exact \(Y\) close to the truncation works for all \(z\).
The deleted subspaces can overlap, giving \(k\le k_X(u)\).
For \(\eta<u/4\), \(1+\|Y'\|\le3u\), so every factor of \(f_{Y'}\) has modulus at least \(1/2\) on the circle, and likewise for \(Y\).
The numerator estimate counts all \(mn'\) factors with multiplicity and remains an upper bound at a zero.
The induction drops at least one level because \(2(3/2)^{d-1}u-(3/2)^du\ge u/2\) for \(d\ge1\).
Compressing truncated singular value decompositions and padding by zeros works even for \(n'>n\).
The Lipschitz estimate thus costs at most \(C_3 g c_* k\,\eta/u\), which tends to zero for fixed original data.
This leaves an inequality for the original determinants alone before averaging, with no measurable selection of completions needed.

For \(0\le r<1\) the power series gives zero circular mean of \(\log|1-re^{i\theta}|\).
For \(1/2\le r\le1\) the squared modulus is at least \(2\sin^2(\theta/2)\) and at most four, giving an integrable logarithmic majorant up to \(r=1\).
Factoring out \(r\) handles \(r>1\).
The average of the logarithm of the modulus therefore gives \(M_X(u)\) for \(f_X\) and zero for \(f_Y\).
Each singular value above \(u\) contributes exactly \(\log 2\) to \(H_X(u)-H_X(2u)\), and the rest contribute nonnegatively.
Thus \(C_3\ge C_4/\log 2\) closes the conditional induction, and replacing \(u\) by \(2u\) yields the stated constants.

I found no additional unresolved source input at these scopes.
The polynomial estimate serves as a comparison.
This finding concerns exact finite evaluations only and makes no determination of convergence or completion of F0012.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0591_v1.md#statement) | All exact-domain hypotheses, size bounds, alternatives, least exponent, parameter tests and (3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0591_v1.md#argument) | Whole argument from the word span through summation, with the obstruction at the determinant identity above. |
| [Finding](#finding) | [Completion](../../claims/Yin_C_F0591_v1.md#completion) | Large sizes, Schur elimination, supports, complex witnesses, real form and tolerance. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_F0591_v1.md#growth) | Eigenvector compression, open balls, poles, semialgebraic tests and minimality. |
| [Finding](#finding) | [Ratio](../../claims/Yin_C_F0591_v1.md#ratio) | Failure of the displayed Schur identity and the consequent inverse and quotient issues in (7)–(8). |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_F0591_v1.md#iteration) | Full induction, perturbation, circular integral and endpoint conditional on the ratio for the required characteristic determinants. |
| [Finding](#finding) | [Free denominator](../../claims/Yin_C_F0418_v6.md#generic) | Injectivity and existence of finite exact points. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Exact-domain and denominator conventions only. |
| [Finding](#finding) | [Polynomial estimate](../../claims/Yin_C_F0588_v1.md#statement) | Comparison of exponents and tail bounds only. |
| [Finding](#finding) | [Fixed-law theorem](../../claims/Yin_C_F0385_v17.md#statement) | Absence of shrunk subspaces and of GUE obstructions for the existence assertion. |
| [Finding](#finding) | [Real formulas](../literature/Cos00/readme.md#ordered-real-field) | Coste, Theorem 2.6, parameterized semialgebraic graph and tests. |
| [Finding](#finding) | [Elimination](../literature/Cos00/readme.md#elimination-with-rational-coefficients) | Coste, Theorem 1.9 and its reduction to finite tests in parameters. |
| [Finding](#finding) | [Circular average](../../claims/Yin_C_F0588_v1.md#interpolation) | Angular identity including the boundary root and algebraic multiplicities. |
