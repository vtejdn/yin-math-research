---
author: Yin
---

# Exact right orbit count and monomial action for integral Gram matrices

## Finding

At 2026-12-31T04:49 UTC an isolated agent outside proof development independently checked the full statement and argument of C2673 v1.
The initial inputs were the mathematical text of C2673 v1 and its direct dependency C2672 v1, the A0006 v2 contract for scope and the applicable rules.
The reviewer saw no earlier findings or development discussion.

The proof is valid with the action of \(A\) on the group \(G\) by automorphisms as in the invoked C2672 construction.
This convention matters for the source Gram matrix.
Indeed, its entries are the inner products of the columns \((\alpha(g_j))_{\alpha\in A}\) over the group algebra.
The rectangular operator has range in \(L\) regular copies, so its Gram support has summed trace at most \(L\) by polar decomposition.
Faithfulness transfers adjoint relations and \(F(1)=LI_s\) by testing squared differences.
Expanding powers of each finite block matrix and using compact spectral support transfers its spectral measure with factor \(s\), hence positivity and the rank bound \(sL\).
The square root realizes the finite span equivariantly.
For right intertwiners the two diagonal trace sums agree by exchanging the coordinate indices and replacing \(h\) by \(h^{-1}\), which also verifies independence of dimension under equivariant isometries.
Finite coefficient supports give vanishing at infinity on the right.
On the left, taking one \(F(g)\) per orbit gives orthogonal vectors of bounded \(L^2\)-norm, so each fixed coefficient vanishes at infinity by Bessel's inequality and finiteness of the orbits.
Density extends both assertions to arbitrary vectors.

For \(m\ne n\), the difference orbit contributes \(L\) distinct coefficients of modulus one.
The squared \(L^2\)-norm of the target block is thus \(sL\) in the summed trace.
The diagonal blocks contribute \(sL^2\) each to the trace of the square.
Consequently the support trace is at least
\[
 \frac{(NsL)^2}{NsL^2+N(N-1)sL}=\frac{sNL}{L+N-1}\longrightarrow sL .
\]
This works also for \(L=1\), even with repeated labels.

All shifted limits pair in the coefficient lattice by taking one weak limit at a time, so the same holds for pairings of remainders with generators.
A fixed generator detecting infinitely many shifted remainders gives pairings of modulus at least one.
A weakly convergent subsequence in the separable span therefore has nonzero limit, even for uncountable groups.
If an old shift times the inverse new shift stayed constant along a further subsequence, the old weakly zero remainder would give limit zero there.
Thus each relative shift escapes finite sets, killing the other translated terms and justifying both the use of original vectors and the norm subtraction in (4).
Each extraction costs a positive integer from the total \(sL\).
At termination a finite list has only finitely many label and column tests, each allowing arbitrary right shifts, so all remainders are eventually orthogonal to its whole closed span.

For fixed \(E\), let \(T\) be the normalized column isometry followed by projection onto \(E'\ominus E\).
Since \(T\) is a contraction with range in this subspace, \(TT^*\le P_{E'\ominus E}\).
The trace comparison therefore bounds the total squared norm outside \(E\) by \(L(sL-\dim_H E)\).
Inside \(E\) the eventual absence of remainders and asymptotic orthogonality give \(\limsup_n\sum_j\|P_E v_{n,j}\|^2\le\sum_{j,a}d_{j,a}\).
Taking finite spans of dimension approaching \(sL\) after this estimate proves (5) without any uniform choice of the subsequence threshold over spans.
For fixed \(m\), projection commutes with right shifts, so the separated summands remain asymptotically orthogonal after projection.
Dropping the possible single index \(n=m\) gives (6) for every \(m\).
One can now choose \(m\) on the subsequence large enough for all finitely many designated pairings to equal their limits by discreteness.
The terms \(k=j,\ h=y_{m,j,a}^{-1}\) in (6) give \(\sum d_{j,a}^2\le sL=\sum d_{j,a}\), forcing every positive integer \(d_{j,a}\) to equal one.

Equality in Cauchy–Schwarz and the lattice give orthogonal lines with Gaussian unit phases, or signs for integral input.
Applying \(u_n^{-1}\) to (3) recovers each identity generator in the closed span by (5).
Line stabilizers on either side are finite because the absolute coefficient is one there, hence the right action on lines is free by torsion-freeness.
Transporting representatives by right translation gives the claimed basis and phases.
Projecting any \(q\) distinct regular summands into finite spans and passing to the strong limit gives \(q\le sL\), while the dimension supremum forces the reverse inequality for the total count.
For an orbit representative line \(\ell\), commutation gives \(xy\ell=\ell\rho(x)\rho(y)\) for its orbit stabilizer, and right freeness gives uniqueness.
Its kernel is the finite left line stabilizer.
Normality in a finite-index subgroup makes each kernel element have finite conjugacy class in \(G\).
The extra torsion hypothesis therefore gives injectivity, and the torsion-free target excludes every nonidentity torsion element from every point stabilizer.

The automorphism convention can be made explicit in the statement to avoid a different reading.
For a mere action on the underlying set, let \(A=C_2\) translate the first factor of \(G=C_2\times\langle z\rangle\), where \(H=\langle z\rangle\cong\mathbb Z\).
All orbits have size two, and \(u_n=(1,z^n)\) satisfies (1).
Fourier decomposition on \(C_2\) gives \(F(a,z^k)=\operatorname{diag}(2z^k,0)\) with exactly the normalized joint moments.
The kernel then has generators \(\sqrt2\,\delta_{z^kh}\) in the first column and zero in the second, giving one regular copy although \(sL=4\).
This example lies outside the group action by automorphisms used in C2672.

The cited local construction and trace calculation supply the substantive inputs used here.
I found no missing external source for these steps beyond standard Hilbert space and spectral facts.
This finding covers the realization obstruction only and settles neither lower-bound question in the contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2673 statement](../../claims/Yin_C_A2673_v1.md#statement) | All hypotheses with the automorphism convention of C2672, exact degree, phases, point stabilizers and torsion conclusions. |
| [Finding](#finding) | [C2673 argument](../../claims/Yin_C_A2673_v1.md#argument) | Whole argument including (1) through (6), the order of the limits, orbit counting and the stabilizer application. |
| [Finding](#finding) | [C2672 statement](../../claims/Yin_C_A2672_v1.md#statement) | Group actions, traces and joint moment hypothesis with denominator one. |
| [Finding](#finding) | [C2672 argument](../../claims/Yin_C_A2672_v1.md#argument) | Moment transfer, kernel, finite spans, vanishing of coefficients and rectangular trace comparison used in C2673. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Scope comparison only. |
