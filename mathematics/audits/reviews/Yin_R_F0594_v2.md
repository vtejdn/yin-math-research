---
author: Yin
---

# Spectral growth on the exact domain and the corrected determinant ratio

<a id="finding"></a>
## Independent finding

At 2026-12-26T11:27 UTC I completed an independent review for Yin of the [revised candidate of 2026-12-26T11:21](../../claims/Yin_C_F0591_v2.md#decision-domain-revised).
I worked in isolation and took no part in developing or repairing the proof.
I first examined the full statement, argument and listed inputs of v2 and formed my own findings.
I then compared [v1](../../claims/Yin_C_F0591_v1.md#ratio) and the [previous objection](Yin_R_F0594_v1.md#failure-of-the-determinant-identity), and checked the parameter elimination against the cited source.
I received no development discussion or author defense.

**The full argument of v2 supports (1)–(3), including the least exponent and the finite parameter tests.**
The revised pencil resolves the earlier objection and all its consequences for the inverse systems and the iteration.
I found no remaining proof gap at this scope.
The result concerns exact finite Hermitian evaluations of the given realization.
It assigns no values at singular denominators and decides no convergence or completion question for F0012.

### The determinant identity and the two inverse systems

For an exact tuple, left multiplication gives
\[
 \begin{pmatrix} I&zCQ^{-1}\\0&I\end{pmatrix}
 \begin{pmatrix} I-zD&-zC\\ B&Q\end{pmatrix}
 =
 \begin{pmatrix} I-zD+zCQ^{-1}B&0\\ B&Q\end{pmatrix}.
\]
The multiplier has determinant one, so the quotient by \(\det Q\) is exactly \(\det(I-zR)\).
In the earlier example with \(z=1/A\), the old quotient on the site \(y\) was \(1-y/A-2/(A^2y)\).
The new quotient there is \(1-y/A>0\) even at the chosen zero of the old one.
The second site contributes \(1-2t/A>0\) throughout the part of the segment with \(0<t<5/8\).
The old obstruction remains valid for v1.

In general, fix one exact \(Y\) on the segment close to the tuple with the large eigenvalues erased.
There are such points arbitrarily close since the determinant polynomial is nonzero at \(X\).
The deleted subspaces can overlap, so their sum has dimension \(1\le k\le k_X(u)\) in the induction step.
For \(\|Y\|<5u/4\), (2) gives \(|z|\rho(R(Y))\le1/2\) on the chosen circle.
Thus \(L_z(Y)^{-1}\) exists before the subspaces for compression are chosen.
For each fixed \(z\), the \(ak\) source vectors for a pencil of order \(a\) require at most \(a^2k\) site components of their solutions.
Including \(H\) and using both pencils in (4) gives \(n'\le c_*k\).
Every resulting \(Y'\) is exact and satisfies \(1+\|Y'\|\le3u\) for \(\eta<u/4\).
This gives the same spectral bound for \(Y'\), so the second inverse \(L_z(Y')^{-1}\) also exists.

For either pencil the original solution on each basis source belongs to the channel space tensored with \(U\).
Its image under the new pencil is the embedded source by (4), and uniqueness gives equality of the two inverse blocks on \(H\).
The increment factors through \(H\) with the same middle matrix in both dimensions.
Factoring out the invertible base and exchanging the two rectangular factors in the determinant therefore gives (7).
For \(Q\), the original ratio is nonzero, proving exactness of \(X'\) before invoking its Schur identity.
For \(L_z\), a zero numerator is allowed.
Dividing the two ratios gives (8) even at a zero of \(f_X\).
Adding the same increment supported on \(H\subseteq E\) to both sides of the approximation in (4) gives (6).

### Existence, inverse blocks and completion

Tensoring a shrunk channel subspace with the sites at an exact point would force a kernel.
Under free injectivity, if \(V\) were shrunk into \(W\), the restriction of \(Q(s)\) to \(V\) would have source support of trace \(\dim V/h\) and range support of trace at most \(\dim W/h<\dim V/h\), contrary to polar decomposition.
In the fixed-law theorem independent normalized GUE inputs have planar upper laws, excluding the sign obstruction on each noisy block.
A reduced block with drift alone must be scalar with nonzero drift, since an invertible drift makes every line tight.
Thus eventual invertibility holds through all sizes, giving the required deterministic existence.
I used the proved fixed-law result at this interface without re-auditing its probability estimates.

In \(p\)-site blocks the inverse expansion has terms \(J M_1 J\cdots M_l J\) with each \(M_i\) in the span of \(A_j\otimes E_{ab}\).
The first equality of successive word spans gives invariance under right multiplication by every letter, within dimension \((hp)^2\).
Every annihilating functional gives a rational function zero near the initial tuple and hence at the invertible endpoint, regardless of intervening poles.
Repeating the final tuple retains every original site block, even when the two decompositions of \(np\) sites differ.
The negative superdiagonal blocks in the triangular witnesses cancel the signs of inversion in the required order.
The empty word and all required products fit within \(b\) sites, and the site blocks span a space of dimension at most \(h^2\).

One can choose the added summand and the enlarged complement both large enough to admit exact points.
On the complement alone the determinant polynomial is then nonzero somewhere, while the full determinant stays nonzero near the direct sum.
Density permits the required perturbation without changing the columns on \(U\).
Hermitian symmetry gives \(\operatorname{ran} B_j\subset E\ominus U\) and \(C_j U=0\).
Consequently each \(B_j Z_v C_l\) has a decomposition into at most \(\dim E\) rank-one terms with both supports in \(E\ominus U\).
Each separate auxiliary copy contributes exactly \(A_jH_vA_l\otimes af\) to the sum in (5), since its two couplings select the indicated inverse block.
There are no cross terms, and the complex construction allows independent couplings even for \(j=l\).
This gives \(\dim F'\le g^2h^2 b\dim E\) before the tolerance is specified.
When \(E=U\) all couplings vanish and the compression itself is exact.

Both the prescribed columns and their adjoint rows agree with the complex witness.
On the remaining square blocks a real basis of Hermitian matrices is a complex basis of the unrestricted matrices.
Vanishing in any open Hermitian neighborhood would therefore force the determinant polynomial to be identically zero by successive one-variable restrictions, contradicting (5).
This proves (4) with arbitrarily small error and no assumption on inverse norms.

### Finite tests and the endpoint exponent

The \(m+h\) components of \(v,w\) and their images span at most \((g+1)(m+h)\) dimensions.
Preserving the actions on those components keeps both affine equations, so every eigenvalue has an exact witness of size at most \(d_0\) inside the same open ball by choosing \(\eta<T-\|X\|\).
This proves the equality of suprema without assuming attainment.
An infinite supremum yields a sequence of spectral radii tending to infinity at one fixed size.
Compactness of the closed ball gives a convergent subsequence whose limit must have singular denominator by continuity on the exact domain.

For fixed \(p\), the two strict matrix inequalities per letter, nonzero determinant, nonzero \(v\), affine equations and bound on \(|\lambda|\) are polynomial tests in real coordinates.
For each \(T>0\), \(F(T)\) is finite exactly when some upper bound \(q\ge1\) exists for the finite list of sizes.
The graph additionally excludes any such bound \(q'<q\).
If \(p\) is unknown, the successive determinant tests in Hermitian coordinates terminate under the assumed nonemptiness.

After specialization and removal of zero polynomials, at each graph point some remaining polynomial must vanish, since otherwise the signs would persist on an open set.
After collecting terms, its two largest monomials in modulus are comparable within a fixed factor.
Equal powers of \(F\) then become impossible at large \(T\).
For powers \((a,b),(a',b')\) of \(T,F\) the exponent is \((a'-a)/(b-b')\).
There are finitely many pairs and each comparison defines a semialgebraic set of \(T\)'s, so at least one holds throughout a final interval.
Two different powers cannot remain comparable on a final interval, and \(F\ge1\) excludes negative powers there.
Monotonicity and finiteness extend the comparison down to \(T=1\).
Substituting \(1+\|X\|\) gives (2), and any smaller nonnegative exponent would contradict the lower bound on \(F\).
For each candidate \(r/s\ge0\), \(s>0\), testing whether some \(M>0\) satisfies \(F(T)^s\le M T^r\) for every \(T\ge1\) thus suffices to select the minimum.

### Uniformity of the tail estimate

At depth zero (2) gives \(M_X(u)=0\), also for \(\gamma=0\).
In the induction step the factors of \(f_{Y'}\) have modulus at least \(1/2\).
Bounding each numerator factor by \((1+2^\gamma)\max(1,|\lambda|/(A(2u)^\gamma))\) costs at most \(mn'\log(2(1+2^\gamma))\) for the ratio in addition to \(M_{X'}(2u)\).
The depth drops because \(2(3/2)^{d-1}u-(3/2)^du\ge u/2>\eta\).
Compression of rank approximants and zero padding give the singular value comparison even for \(n'>n\).
Applying the \(1/u\)-Lipschitz function \(v\mapsto\log^+(v/u)\) to the singular values perturbed by (6) costs at most \(C_3 g c_*k\eta/u\) after induction.
The left side of the logarithmic comparison depends only on \(X,Y,z\), so the error can be sent to zero before integration.
No measurable choice of completions or limit of their inverses is needed.

The circular average used here is that of \(\log|f|\).
For one factor the power series gives zero mean inside the unit radius in the variable \(z\lambda\), and factoring out \(z\lambda\) treats the exterior.
To pass to radius one, the identity \(|1-r e^{i\theta}|^2=(1-r)^2+4r\sin^2(\theta/2)\) for \(1/2\le r\le1\) supplies an integrable logarithmic majorant.
Thus a root on the circle is allowed, and a zero eigenvalue contributes zero.
With algebraic multiplicities the original means are \(M_X(u)\) and zero.
Every singular value above \(u\) contributes \(\log 2\) to \(H_X(u)-H_X(2u)\), and the rest contribute nonnegatively.
Hence \(C_3\ge C_4/\log 2\) works at every depth and dimension, and replacing \(u\) by \(2u\) gives (3) with the stated constants.

### Source scope

I checked Coste's October 2002 text, Theorem 1.9 and the rational-coefficient remark, the parameter branches and general systems on printed pp. 11–13 and 16–17, and Theorem 2.6 on p. 28.
I accept the stated elimination result with the realization coefficients split into real parameters.
Disjunctions and complementation allow successive elimination, including cases of vanishing leading coefficients.
I did not re-audit the underlying Sturm algorithm.
The polynomial estimate serves as a comparison, and the circular identity was checked above.
I found no unresolved source requirement for these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0591_v2.md#statement) | All exact-domain hypotheses, size bounds, alternatives, parameter tests, least exponent and uniform tail estimate (1)–(3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0591_v2.md#argument) | Whole proof from the finite word span and triangular witnesses through the final summation. |
| [Finding](#finding) | [Completion](../../claims/Yin_C_F0591_v2.md#completion) | Large sizes, fixed actions, Schur complement, complex witnesses, Hermitian perturbation and dimension bound. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_F0591_v2.md#growth) | Eigenvalue witnesses, open balls, singular limits, quantifier elimination and the attained least exponent. |
| [Finding](#finding) | [Ratio](../../claims/Yin_C_F0591_v2.md#ratio) | Corrected sign, both inverse systems, exactness and determinant ratios (6)–(8), including zero numerators. |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_F0591_v2.md#iteration) | Circle bounds, simultaneous induction, uniform errors, averaging and threshold change. |
| [Finding](#finding) | [Free denominator](../../claims/Yin_C_F0418_v6.md#generic) | Free injectivity implies existence of finite exact points. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Denominator regimes and exact evaluation conventions only. |
| [Finding](#finding) | [Polynomial bound](../../claims/Yin_C_F0588_v1.md#statement) | Comparison of the least exponent and the logarithmic tail bound. |
| [Finding](#finding) | [Fixed-law theorem](../../claims/Yin_C_F0385_v17.md#statement) | GUE hypotheses, absence of obstructions and eventual invertibility for deterministic existence. |
| [Finding](#finding) | [Elimination](../literature/Cos00/readme.md#elimination-with-rational-coefficients) | Parameter sign tests and rational coefficients, including degree drops. |
| [Finding](#finding) | [Real formulas](../literature/Cos00/readme.md#ordered-real-field) | Semialgebraicity of the finite graph and comparison sets. |
| [Finding](#finding) | [Circular identity](../../claims/Yin_C_F0588_v1.md#interpolation) | Angular mean of the logarithm of the modulus, including boundary roots. |
