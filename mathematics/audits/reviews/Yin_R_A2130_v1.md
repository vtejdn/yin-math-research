---
author: Yin
---

# Finite equations for an inverse approximable on double cosets

## Finding

At 2026-12-27T23:20 UTC I independently reviewed the whole [statement and argument of C2161 v1](../../claims/Yin_C_A2161_v1.md#decision-initial) for Yin.
I was the isolated reviewing agent and took no part in developing the proof.
I formed my findings from the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the necessary inputs before checking the selected dependency decisions and their review coverage.
I received no prior verdict or development discussion on this claim.

The argument proves (1) equivalent to solvability of (10) under the other hypotheses, the factorization (2) under (1), the stated uniform estimates and the geometric application.
In particular, the graph assumptions alone give no assertion here that an arbitrary inverse satisfies (1).
The result covers a restricted class in the contract.

### Passing from measure convergence to Fourier support

The trace on each finite matrix corner is finite, and padding preserves positive counts.
At level \(r_j=2^{-j}/(8\sqrt d)\), it suffices to approximate \(Z\) by \(Z_j\) with summably small strict counts of the error at \(r_j/2\).
The next error has the same control there because \(r_{j+1}<r_j\).
Applying the two cuts in C2159 with \(s=2r_j\) to each supported difference costs at most \(32d F_{W_j}(r_j)\) in summed trace and leaves norm at most \(4\sqrt d\,s=2^{-j}\).
Taking joins only compresses these bounded differences further.
The cut series converges in norm, hence to the prescribed cut of \(Z\) by uniqueness in measure.
The coset blocks remain supported throughout.
For bounded \(Z\) the trace Hilbert norm of the discarded part is at most \(\|Z\|(\sqrt{\mathrm t(p)}+\sqrt{\mathrm t(q)})\).
This gives actual Fourier support for bounded members.
Bounded subgroup multipliers preserve the closure by the same block restriction on approximants and continuity of multiplication.

### Separation and the support of each summand

For \(i\ne j\) put \(a=a_i^{-1}a_j\) and \(e_{ij}=|H\cap aHa^{-1}|\).
On this finite intersection the ordinary matrix trace of the regular representation is \(e_{ij}\) times the summed group trace.
Positivity therefore bounds each expected projection in norm by \(e_{ij}\) times its original trace.
C2156 (6) bounds the norm of the product of the two translated projections by
\[
  \sqrt{d_{ij}e_{ij}}\big(\sqrt{\mathrm t(p_i)}+\sqrt{\mathrm t(p_j)}\big),
\]
where \(d_{ij}\) is the coloring bound for this pair.
With finitely many pairs the off-diagonal Gram norm is then at most \((h-1)/(2h)\) for sufficiently small costs.
For \(h=1\) there is no off-diagonal term.
For the addition map \(B\) the bounded left inverse \((B^*B)^{-1}B^*\) on this corner recovers each exceptional summand from their bounded sum in (6).
This identity holds on affiliated columns, so each \(Z_i(I-q)\) is bounded.

A coefficient of \(a_i Z_i(I-q)\) outside \(K\) must vanish unless another translate can contribute.
Inversion sends the coset \(zK\) to \(Kz^{-1}\), which is adjacent to \(Ha_i^{-1}\) exactly for \(z\in a_i\Omega\).
Thus the pairwise bound applies to distinct vertices and leaves at most \(1+(h-1)b\) cosets in (7).
The loss from \(Z_i q\) has rank at most \(\mathrm t(q)\).
On the resulting finite union the trivial first subgroup gives a red degree bounded by its number of cosets, so C2159 (2) extracts each coset continuously in measure.
Translation and completeness in \(U_K\) give (8) with the same trace as in \(G\).
An empty union gives the zero block.

### Equivalence over the second subgroup

Since \(LD=A\), the operator \(D\) is injective.
On the torus of its finitely generated support subgroup the kernel projection therefore has zero rank almost everywhere.
Hence \(p=\det(D^*D)\) is invertible in \(U_H\), and the adjugate gives \(p^{-1}N=I-DD^\dagger\).
This identity uses commutation only among the entries over \(H\).
It yields \(\ker N=\operatorname{im}D\) on affiliated columns over \(G\), where \(D^\dagger D=I\).
Consequently \(W\) has zero kernel there.

For any finite stack \(Y\) of affiliated coefficients over \(K\), right multiplication by \((I+Y^*Y)^{-1/2}\) makes every block bounded and is cancellable in the affiliated ring.
Disjoint Fourier supports now give independence for distinct \(zK\), and separately within each row block of \(J\).
Thus (9) is equivalent to (10) and \(Cv=0\) implies \(WJv=0\), then \(Jv=0\) and \(v=0\) for columns over \(U_K\).
A nonzero regular kernel projection would have a nonzero such column.
The Gram inverse for \(C\) can be taken over the finitely generated subgroup of \(K\) supporting \(C\), since the regular representation splits into copies on its right cosets.
This meets the countability hypothesis of C1985, and the same scalar inversions remain valid in \(U_K\).
The resulting \(C^\dagger E\) has entries in the actual division closure.

Under (1), (8) gives \(JZ'=DT\), hence (9).
Conversely (9) gives \(JZ'=Du\) and \(Au=I\), so \(D^\dagger JZ'=T\).
The prescribed cosets put \(JZ'\) in the closure, and bounded truncations of \(D^\dagger\) over \(H\) preserve it.
This checks both directions without assuming boundedness of the inverse.

### Uniform bounds and endpoints

The disjoint coefficient splitting gives \(h\le l\) and \(|D|_1\le l\).
Each determinant term of the Gram costs at most \(l^{2k}\), and each cofactor costs at most \((k-1)!l^{2k-2}\), including the empty minor for \(k=1\).
Submultiplicativity gives the stated bounds for \(R,N,WJ\).
The number of coset blocks of \(C\) is at most \(1+|WJ|_1\) by integrality, and \(E^*E=I\).
Only the counts of cosets, matrix sizes and coefficient sums enter these bounds.

Truncation of both relative inverses at \(1/u\) leaves product norm at most \(M/u^2\) and changes the product by rank at most \(b_D(u)+b_C(u)\), by telescoping.
The strict count above \(M/u^2\) for \(T\) counts the positive singular values of \(A\) strictly below \(u^2/M\).
As \(u\downarrow t\) these intervals decrease to \((0,t^2/M]\), and both right side counts decrease to the indicated closed endpoint counts.
This verifies (3) at atoms.
Writing \(I_X=\int_0^1 b_X(s)\,ds/s\), substitution gives
\[
               I_A\le 2(I_D+I_C)+k\log M .
\]
This is the omitted-zero negative logarithmic integral.
Bounds on the positive part follow from the coefficient norm and size, and zero padding leaves the positive law unchanged.

For an injective integral matrix \(X\) of width \(n\) over a torsion-free abelian group, a nonzero maximal minor exists by full rank almost everywhere and finiteness of the list.
Restriction to its rows can only decrease the norm on a minimizing unit vector.
Thus a smallest singular value at most \(t\) forces the determinant modulus to be at most \(t\|X\|^{n-1}\).
After collecting terms its largest coefficient has modulus at least one, and its number of terms is bounded by the determinant expansion.
C1790 (4), with the trivial probability bound above the normalized range and the direct monomial case, gives a uniform positive power.
Multiplying by \(n\) covers the summed count.
When both subgroups are torsion-free abelian, (3) at \(\sqrt{Mt}\) therefore yields (4), with the constant enlarged on the remaining range.

### Geometric hypotheses and sources

C1411 gives cyclic quasiconvexity and the asserted torsion-free malnormality.
Conjugation preserves quasiconvexity here by changing the base vertex and translating.
C2156 gives the required colorings, including for a pair with infinite intersection in the finite union, and C2159 combines them.
For distinct translates of \(Ho\), malnormality gives the uniform bound on neighborhood intersections in C1411.
Its closest-pair estimate places a fixed point of the first orbit uniformly near every connecting geodesic.
A common neighbor \(zK\) gives one point near each orbit in \(zKo\), with error at most the maximum displacement of the chosen double coset representatives.
Slimness of the quadrilateral with those two short sides and quasiconvexity of \(zKo\) put a point of \(zKo\) in a uniformly bounded ball about that fixed point.
Freeness makes these orbits disjoint for distinct cosets, so bounded valence bounds their number.
The empty union has no neighbors.

I checked the six selected claim decisions and the scope of their independent review bindings against the uses below.
The source identifications suffice for these uses.
I accept the finite-trace topology from FK86 §§1.2, 1.4–1.5 as inspected in U001 and the geometric background of C1411 at the [CO19 Section 2 inspection](../literature/CO19/readme.md#yin).
I did not re-audit the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2161 v1 statement](../../claims/Yin_C_A2161_v1.md#statement) | All hypotheses, (1)–(4), coefficients, sizes, uniformity, equivalent solvability, division closure and geometric case. |
| [Finding](#finding) | [C2161 v1 argument](../../claims/Yin_C_A2161_v1.md#argument) | Whole proof from the two cuts through separation, (7)–(10), rank, power and logarithmic estimates and the common neighbor bound. |
| [Finding](#finding) | [C2159 v1](../../claims/Yin_C_A2159_v1.md#decision-reviewed-double-coset-multipliers) | Block support, the two projections in the proof of (2), continuous single coset extraction and combining colorings. |
| [Finding](#finding) | [C2156 v1](../../claims/Yin_C_A2156_v1.md#decision-reviewed-coset-comparison) | Conditional norm bound (6) for the two projections and the coloring (1) for quasiconvex orbits. |
| [Finding](#finding) | [C1985 v1](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Affiliated support identities and scalar Gram inversion on the finitely generated support subgroup. |
| [Finding](#finding) | [C1867 v1](../../claims/Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Discarded rank at strict thresholds, corners and reciprocal positive singular laws. |
| [Finding](#finding) | [C1790 v1](../../claims/Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Estimate (4) for a normalized nonzero minor with a bounded number of terms and unrestricted exponents. |
| [Finding](#finding) | [C1411 v1](../../claims/Yin_C_A1411_v1.md#decision-reviewed-hyperbolic-amalgam) | Quasiconvexity of cyclic orbits, malnormality in the torsion-free case, uniform overlap and closest-pair estimate (3). |
| [Finding](#finding) | [FK86 U001](../literature/FK86/Yin_U001.md#measure-topology-interface) | Finite-trace measure topology, completeness, uniqueness and continuous multiplication at the recorded statement scope. |
