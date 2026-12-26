---
author: Yin
---

# Independent review of the two scalar matrix tests from conjugate involutions

## Finding

At 2026-12-26T04:54 UTC I found that the [initial C1907 v1 submission](../../claims/Yin_C_A1907_v1.md#decision-initial) of 2026-12-26T04:51 UTC proves the full statement, including (1)–(4), the three reductions and the example at the end of the argument.
I reviewed the proof for Yin in a separate agent context with no role in its development or repair.
I received the fixed input and scope without drafts, development discussions, defenses or prior verdicts on C1907.
I formed my mathematical findings from the statement, argument, relevant contracts and mathematical inputs before checking the selected decisions and review coverage of the five dependencies.
I used those earlier reviews for the unchanged inputs at the scopes below.

### The unitary and its coefficients

The two vertex classes have the same size, so the two degree deficits agree.
In the regular completion, counting all edges from a set of rows gives the neighbor inequality even with parallel edges.
If a maximum matching misses a row, all columns reachable from the missed rows by alternating paths are matched back to reachable rows, and these columns contain all neighbors of the reachable rows.
The missed rows then contradict the inequality.
Iteration gives the required matchings, including empty ones after the dummy edges are removed.
For a nonzero complex coefficient \(z\), the two unit numbers with arguments \(\arg z\pm\arccos(|z|/a)\) have mean \(z/a\).
Opposite phases on filler entries and \(m-2b\) extra matrices in cancelling pairs give sum \(2X/a\), with \(a=1\) for integral unit edges.
The sum of the \(b\) partial contractions bounds \(\|X\|\) by \(ab\le\lambda/2\).

Every entry of the first column of \(W_m\) has squared modulus \(1/m\), yielding (5).
Each row and column of a middle block has exactly one entry of coefficient norm one.
Thus each block of \(B\) costs at most one per row or column and the entire row or column costs at most \(m\).
In the integral case the two Walsh factors give denominator \(m\).

The least power of two \(D\ge 2N\) satisfies \(4km\le D<8km\).
The polynomial \(x^D-x\) has derivative \(-1\), and its roots are closed under addition, multiplication and nonzero inversion.
The multiplicative exponent is attained and is at least \(D-1\) by root counting.
The difference of a nonidentity multiplier and the identity is onto, so only the trivial character can be fixed.
The nontrivial orbit therefore has length \(D-1\).
The independent sign restrictions leave \(D/4-1\ge k\) nontrivial characters with signs \((+,+)\), \(D/4\) with \((+,-)\) and \(D/2\) with negative first sign.

Distinct selected translates of \(e\) are orthogonal, giving \(e_{ij}e_{lr}=\delta_{jl}e_{ir}\).
The diagonal trace is \(1/D\), off-diagonal traces vanish, and the independent \(G\) factor gives the normal matrix copy with trace \(\mathrm t/D\).
The [cylinder units](../../claims/Yin_C_A0138_v1.md#encoding-the-input-columns) in [R168's scope](Yin_R_A0168_v1.md#periodic-scalar-tests) supply a comparison only.
Each new unit has coefficient norm one and denominator \(D\).
Multiplying in the matrix algebra before taking the copy charges this denominator only once.
The correction to \(g\) in \(T\) uses \(2k\) outer products costing at most \(m^2\) each and \(2k\) diagonal units.
The correction to \(1\) in \(C\) uses at most \(k\) of each since the second diagonal block of \(A\) vanishes.
This proves both coefficient bounds and all three denominator claims, including the contribution of \(1-f_0\) to \(U\).

### Spectral measures and kernels

The two isometries \(I_0,S_0\) have cross Gram matrix \(A=A^*\).
Writing \(H=\left(\begin{smallmatrix}0&A\\A&0\end{smallmatrix}\right)\), the corner operator sends \(I_0\) to \(S_0A\) and \(S_0\) to \(I_0A\).
Since \(Z^*Z=I+H\ge I/2\), the isometry \(Z(I+H)^{-1/2}\) intertwines the restriction with \(H\).
Its range has summed trace \(4k\).
The absolute value of \(H\) contains twice each of \(|X|/\lambda\) and \(|X^*|/\lambda\), with equal laws including zero by finiteness and squareness.
On the remaining space the absolute value is one, also outside the matrix corner where \(T=g\).
The compression of \(BP_0B\) to \(I_0\) is \(A^2\), so \(C\) retains only \(X^*X/\lambda^2\) and is one elsewhere.
The traces of \(P,R\) follow from the nonidentity elements \(g,h,gh\), and conjugation preserves the trace of \(P\).

These calculations give (1) for bounded Borel functions.
Truncating the negative logarithm on the positive spectrum and setting its value at zero to zero gives (2) by monotone convergence, including the divergent case.
Only mass \(k-\nu(X)\) contributes to the scale correction.
For \(X=0\) the two kernel traces are \(4k/D\) and \(k/D\), and both omitted logarithms vanish.

For (3), \(X^*X+p_X\) is injective even when its inverse is unbounded.
The [Gram argument](../../claims/Yin_C_A0132_v1.md#argument) applies since the leading column Gram matrices of an affiliated unit are injective, so each scalar Schur pivot is a unit.
The resulting range projection of \(X\) recovers \(p_{\ker X^*}\) by complementation.
Now \(I+H\) acts identically on \(\ker H\), giving the two orthogonal summands of the stated kernel projection for \(T\).
Compressing by \(I_0\) kills the second summand because \(A p_A=0\).
The second \(k\) coordinates thus recover \(p_X\) for either test.
The forward implication uses the subgroup inclusion, which preserves affiliated inverses by right coset decomposition.

Conversely, multiplying by \(e_{1,k+i}\) and \(e_{k+j,1}\) extracts \(e(p_X)_{ij}\).
The subgroup \(J_0\) is normal of index \(D(D-1)\) since \(s^{D-1}\) acts trivially.
In the coset representation over \(J_0\), actual inverses stay in matrices over \(D_{J_0}\) by the same Gram argument, as checked in [R1864](Yin_R_A1864_v1.md#finding).
This precedes any coverage assumption in C1900.
In the first block column only the identity of \(E\) contributes to the identity block, giving \((p_X)_{ij}/D\).
On the central cyclic factor every finite rational expression specializes on a common conull set for all its inverses.
For a constant value this yields membership in \(D_G\), precisely the descent checked in [R166](Yin_R_A0166_v1.md#maximal-rank-fibers).

### The scope of the reductions

For torsion-free \(G\), the quotient by \(E\) is torsion-free and \(E\) itself has order \(D\).
Hence \(D\nu(C)=\nu(X)\) gives the exact [A0001](../../tasks/Yin_T_A0001_v1.md#contract) test.
Passing from a rectangular matrix to its Gram matrix preserves its kernel.
Taking all widths in [C137](../../claims/Yin_C_A0137_v1.md#the-number-of-auxiliary-vectors) allows every finite witness dimension and the enlarged markings used to recover individual projection entries, as checked in [R167](Yin_R_A0167_v1.md#finite-dimensional-tests).
This gives both directions for [A0003](../../tasks/Yin_T_A0003_v3.md#contract).
For [A0006](../../tasks/Yin_T_A0006_v2.md#contract), writing \(q=Dm^2\) and \(r_T=4,\ r_C=2\), one has
\[
 \mathcal P(qY)=\frac{r_Y}{D}\big(\mathcal P(X)-(k-\nu(X))\log\lambda\big)
               +(1-\nu(Y))\log q,\qquad Y\in\{T,C\}.
\]
At fixed \(k,b\) the slope is fixed and positive, the additive terms are uniformly bounded and (4) bounds the scaled coefficient norms.
The total input norm bounds every row and column sum and is at most \(kb\) under those individual bounds.
This proves both directions on the prescribed families.

For [C1114](../../claims/Yin_C_A1114_v1.md#statement) I used the unconditional scalar, its estimate for every sufficiently large \(t\) and the finite presentation preserving torsion orders checked in [R1068](Yin_R_A1068_v1.md#finding).
For either output, input values at most \(e^{-(t+\log q+1)}\) give strictly positive singular values below \(e^{-t}\) even after scaling by \(q\), up to a null set by injectivity.
The weights \(4/D,1/D\) preserve the tail exponent.
Integration diverges, while \(1+gUgU=2gT\) has zero kernel, excluding an atom at \(-1\).
The semidirect product \(L\) admits a finite presentation by the relations of \(E\) and the conjugation relations for \(s\).
Projection to the two factors gives exponent dividing two on every finite subgroup of the product, hence commutativity.
This example has torsion and leaves the torsion-free questions undecided.

### Source scope

For attribution I checked the bipartite multigraph version of König's edge coloring theorem in [de Werra, Theorem 2.2](https://www.numdam.org/item/10.1051/ro/2009020.pdf#page=3) and the finite field facts in [Conrad, *Finite Fields*, Lemma 1.6 and Theorem 2.2](https://kconrad.math.uconn.edu/blurbs/galoistheory/finitefields.pdf).
The local arguments above suffice independently for both steps.
The review covers the applications of the selected project results without repeating every earlier source audit or deciding any Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1907 v1 submission](../../claims/Yin_C_A1907_v1.md#decision-initial) | Fixed proposal and all five selected inputs. |
| [Finding](#finding) | [C1907 v1 statement](../../claims/Yin_C_A1907_v1.md#statement) | All quantifiers, (1)–(4), torsion, complexity and the three reductions. |
| [Finding](#finding) | [C1907 v1 argument](../../claims/Yin_C_A1907_v1.md#argument) | Whole proof through the divergent logarithm of the conjugate involutions. |
| [Finding](#finding) | [C138 v1](../../claims/Yin_C_A0138_v1.md#decision-periodic-scalar-test) | Comparison with the cylinder matrix units only. |
| [Finding](#finding) | [C137 v1](../../claims/Yin_C_A0137_v1.md#decision-two-vanishing-tests) | All widths and markings in the complete deletion equivalence. |
| [Finding](#finding) | [C132 v1](../../claims/Yin_C_A0132_v1.md#decision-maximal-fiber) | Actual matrix inverses, cokernel projection and constant descent from the central infinite cyclic factor. |
| [Finding](#finding) | [C1900 v1](../../claims/Yin_C_A1900_v1.md#decision-reviewed-finite-joins) | First block column for the finite quotient without coverage. |
| [Finding](#finding) | [C1114 v1](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Unconditional integral positive injective scalar, tail (1), finite presentation and finite subgroups. |
