---
author: Yin
---

# Exact audit of the mixed-area obstruction for two cubic powers

<a id="double-cubic-mixed-whole-proof"></a>
## Independent whole-proof finding

At 2026-12-01T19:34 UTC a separately assigned reviewer for Yin checked the [fixed construction](../../claims/Yin_C_F0377_v1.md#statement).
I did not develop this construction, consult its working material, or receive author explanations or development discussion.
I had reviewed other terminal proofs involving a short power equal to two, without encountering this rational pair for the two cubic powers.
I find the exact deterministic obstruction, including its open shift set, whole three-dimensional kernels and punctured estimates, supported.
It supplies neither a random Wigner counterexample nor a failure of the original Task.

### Reconstructing the pair and the certificate

I used the original four diagonal entries, \(a,g_1,g_2\), rather than the two displayed residue matrices, to generate \(e,g,z,U,V,L,R,Y\) by arithmetic in \(\mathbb Q(i)\) at \((0,1)\).
For the parameterized construction the linear pairings give \(e^*a=a^*g=e^*Xg=0\), \(e^*g=1\), \(a^*Xg=\tau+ib\).
Since \(a\) is even under reversal and \(e,g\) are independent odd vectors at the base point, the Gram matrix of \((e,a,g)\) stays invertible nearby.
The prescribed \(3\)-by-\(3\) pairing \(U^*V\) is Hermitian: its \(12,13,23\) entries are \(1,0,\|g\|^2\) and the diagonal values \(0,0,-g^*Xg\) are real.
For the orthogonal projection \(E=I-R\) this ensures \(ELE=(ELE)^*\); also \(LR=0\).
Thus the two off-diagonal blocks of \(L+L^*R+R\) are each other's adjoints, and applying it to \(U\) gives \(V\).
I also checked the alternative rank-one expansion at the base point against the stated matrix.
It follows directly that \(Y^3 X^3a=Yg=za-Xg\) and \(XYa=Xg\), yielding the left eigenvalue and \(YX^3a=a\).

The exact computation gave \(z=35/9+i\), \(Y=Y^*\) and \(YU=V\).
Multiplying the resulting matrix by \(27084\) reproduces the displayed real and imaginary integer matrices, including the imaginary \(23\) entry \(-38272\).
Reducing the resulting \(Y\) and the newly formed \(X^3Y^3+YX-\bar zI\) by \(i\mapsto10\) modulo 101 gave the respective rows
\[
\begin{gathered}
 (80,25,48,52),\ (55,76,93,53),\ (98,59,76,96),\ (100,2,25,72),\\
 (70,45,94,8),\ (7,2,55,11),\ (26,69,74,76),\ (99,86,80,6).
\end{gathered}
\]
The evaluation is a field-compatible reduction on these Gaussian rational entries since \(10^2=-1\bmod101\) and the denominators are invertible there.
Conjugation was performed in \(\mathbb Q(i)\) before reduction.
The unspecialized-in-the-prime determinant at the selected rational parameter was exactly zero; the first adjugate column was annihilated exactly by the matrix and reduced to \((24,69,16,85)^\mathsf T\).
Hence its rank is three over \(\mathbb C\), and this nonzero column spans the right kernel.
I recomputed the two Krylov determinants modulo 101 as \(55,57\) and the determinant of \(\bar K-\bar z I\) as \(42\).
Thus the columns \(a,Xa,X^2a,X^3a\) and \(h,Yh,Y^2h,Y^3h\) are each genuinely independent in their respective sectors.
The two matrices in the realification of the pair are real symmetric and split unitarily after complexification as \((X,Y)\) and \((\bar X,\bar Y)\).
At \(w=1+\bar z\) the conjugated block is invertible, so there is one complex left and right kernel line, with no doubled multiplicity.
I found \(1+2g_1^\mathsf Tg_2=-8/9\); together with \(\Im z=b\) this gives a nonsingular real shift map, also after conjugating to form \(w\).
The rank-three minor, the nonzero adjugate vector, both Krylov determinants and the invertibility of the other sector persist continuously.
Shrinking to an open set with compact closure within that neighborhood yields uniform positive lower bounds for the second singular value, the two normalized Krylov maps and \(|1-w|\), and uniform upper bounds on all fixed polynomials with unit coefficient norm.

### Erasures, three copies and the actual fresh column

The flat embedding of a vector from the \(24\)-dimensional direct sum repeats its coordinates \(k\) times with scale \(1/\sqrt k\).
On its orthogonal complement the two compressed input matrices vanish, so \(P-wI\) is \((1-w)I\) there.
For a unit vector in the exact kernel, the squared norms of the relevant normalized pure polynomial images add across the three orthogonal copies.
Each component has squared norm at least a fixed multiple of its own squared amplitude by the corresponding Krylov lower bound.
Every image lies in the flat subspace, where at most a fraction \(|T|/k\le24/\log^2n\) of its squared norm is removed, uniformly in the chosen coordinates.
For an arbitrary unit near-vector, projection onto the full three-dimensional kernel followed by normalization changes it by \(O(\delta)\) if its residual is at most \(\delta\), using the uniform complementary singular gap on the whole embedded system.
The normalized pure polynomials have uniformly bounded norm on the whole system, so this preserves the lower bounds for sufficiently small fixed \(\delta\).
The same reasoning applies separately to the left \(X\) and right \(Y\) tests.

Expanding the \(JJ\) part of the cubed input gives its old cube plus \(YVV^\mathsf T+VV^\mathsf TY+VDV^\mathsf T\).
The two auxiliary linear functionals \(V^\mathsf Tf\) and \(V^\mathsf TYf+DV^\mathsf Tf\) yield precisely the two displayed correction columns after multiplication by \(X^3\), alongside the exterior \(V\) column.
The relation \(YX^3u=u\) holds on every left kernel vector of the three-copy system, including arbitrary complex linear combinations in any orthonormal frame.
Consequently \(u^*X^3Yg=u^*g\) for the actual shared real fresh vector, making the first and third projected columns identical.
I found no conditional probability assertion in this inference: the deterministic construction invalidates a proposed pure-to-mixed implication while leaving the frequency of such alignment for independent original Wigner samples undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole-proof finding](#double-cubic-mixed-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole-proof finding](#double-cubic-mixed-whole-proof) | [Deterministic obstruction](../../claims/Yin_C_F0377_v1.md#statement) | All quantifiers, open set of shifts, full kernels, both punctured near-vector tests and actual shared-column failure. |
| [Whole-proof finding](#double-cubic-mixed-whole-proof) | [Hermitian interpolation](../../claims/Yin_C_F0377_v1.md#argument) | Gram compatibility, exact completion, adjoint eigenvalue and mixed relation. |
| [Whole-proof finding](#double-cubic-mixed-whole-proof) | [Rational certificate](../../claims/Yin_C_F0377_v1.md#certificate) | Original Gaussian rational construction, both matrices modulo 101, right adjugate column, Krylov minors, conjugate block and open parameters. |
| [Whole-proof finding](#double-cubic-mixed-whole-proof) | [Real copies](../../claims/Yin_C_F0377_v1.md#copies) | Correct complexified sectors, dimension \(24k\), uniform erasure and near-vector bounds, and the identically vanishing projected determinant. |
