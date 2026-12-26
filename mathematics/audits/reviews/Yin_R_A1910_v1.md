---
author: Yin
---

# An exact representative in the least coset for the three-period equation

## Finding

At 2026-12-26T11:06 UTC I found that the full [argument](../../claims/Yin_C_A1943_v1.md#argument) establishes the [statement](../../claims/Yin_C_A1943_v1.md#statement) of [C1943 v1 dated 2026-12-26T11:03 UTC](../../claims/Yin_C_A1943_v1.md#decision-initial) under the global [A0001](../../tasks/Yin_T_A0001_v1.md#contract) hypothesis.
I reviewed this version for Yin as an isolated agent with no role in developing the proof.
I formed my findings from the fixed mathematics, the relevant contracts and the necessary mathematical inputs before checking the selected decisions and review coverage of the dependencies.
I received no prior verdict on C1943, development discussion, draft or author defense.

### Coefficients and the two intersections

I checked [Lück and Linnell, arXiv v3, pp. 9–10](https://arxiv.org/pdf/1602.06906v3#page=9), including Definition 2.2 and Theorem 2.3(3).
I accept the division criterion with \(F=\mathbb C\) for torsion-free groups without reauditing the cited proof.
Taking adjoints turns the row equation \(xA=0\) into \(A^*x^*=0\), with the same summed kernel trace, and inversion of the group basis exchanges the regular conventions.
The kernel projection generates the algebraic kernel over the von Neumann algebra.
Thus the hypothesis concerns precisely the actual complex division closure in the affiliated ring.
In particular \(u,\alpha(u)\) are units there.

Subgroup representations are repeated on right cosets, so they preserve spectral supports and reflect inverses, also for inclusions in groups with torsion.
Finite families of realizing groups can be amalgamated successively over \(H\).
A finite-order element fixes a vertex of the amalgam tree by the center of the finite hull of an orbit and absence of inversions.
Thus torsion-freeness persists, and rational expressions agree on the common \(U_H\).
In a common realization \(\Lambda\) the division closure of \(\mathbb Q\Lambda\) is a division ring, since every nonzero element already has an inverse in the complex division ring.
This proves closure of \(E_H\) under the division operations.
Restriction of an embedding gives \(E_G\cap U_H\subseteq E_H\), and amalgamating a realization with \(G\) over \(H\) proves the reverse inclusion.
Composing embeddings transports these rings under isomorphisms.
Conjugation by coefficientwise complex conjugation fixes rational expressions and their affiliated inverses.
In the complex division ring \(x^2+x+1\) splits over central scalars, and neither root is fixed by conjugation.

Write \(w=ua_0\) in the free extension of C1937.
The three translates of \(b_0^{-1}Xa_0\) cancel the inserted letters in the prescribed order.
The two free splittings obtained by replacing \(a_0\) or \(b_0\) by \(b_0^{-1}s_0a_0\) give the adjacent intersections \(J'=a_0^{-1}Ja_0,\ K'=b_0^{-1}Kb_0\).
For \(2\alpha(w),w\), C1939 uses the cyclic product to obtain the nonzero equation of C1938 before any local indicability hypothesis.
All array submatrices have integer rank by A0001 on the torsion-free amalgam, since rank is column count minus nullity.
The selected square inverse is over the division closure of \(\mathbb Q\Omega\) for that amalgam \(\Omega\), as its entries are obtained by scalar pivots starting with integral coefficients.
For \(t'=b_0^{-1}ta_0\) from the two supports, write C1939 (4) as
\[
 b_0^{-1}(X/2)a_0=t'\widetilde d\,\widetilde c^{-1}.
\]
The two entries \(\widetilde c,\widetilde d\) are affiliated over \(J'\) and \((t')^{-1}K't'\), respectively.
Hence \(c=a_0\widetilde c a_0^{-1}\in E_J^\times\) and \(k=b_0t'\widetilde d(t')^{-1}b_0^{-1}\in E_K^\times\) give (5).
This only uses separate transport of the two entries.

Since \(K\le A,\ J\le B\), solving for \(t\) places it in \(U_A s_0=s_0 U_B\), hence in \(\mathcal C\) by Fourier restriction.
The same holds for \(r\) in any other factorization \(X/2=k'r(c')^{-1}\) with \(k'\in U_K^\times,\ c'\in U_J^\times\).
The common nonzero element \((k')^{-1}kt=r(c')^{-1}c\) has bounded transform supported on \(Kt\cap rJ\) by covariance under unitary translations, proving the double coset assertion for arbitrary affiliated units.
The factorization carries \(X\) on \(r\langle J,r^{-1}Kr\rangle\), a subset of \(rB\) since \(rBr^{-1}=A\).
Minimality forces equality.

### The residual subgroup and the finite-order element

With \(V=\beta^2(k)\) and \(Z=c^{-1}V\), the three translates of \(Y=\beta(V)tZV^{-1}\) cancel up to conjugation by \(V\).
In the auxiliary group the convention \(f=b^{-1}t\) gives \(f^3=p\), \(\gamma=\operatorname{Ad}(f^{-1})\) and
\[
  1=(fZ)^3=p\gamma^2(Z)\gamma(Z)Z
    =\gamma^{-1}(Z)p\gamma(Z)Z.
\]
Here \(B_{-1}=\beta^2(tBt^{-1})=\beta^2 A\), so \(J,\gamma J\le B\).
Thus \(\gamma^{-1}(Z)p\in U_B\).
Each bounded-transform label \(z\) of \(Z\) lies in \(J\) and satisfies \(zp\in B_1\) because \(\gamma(p)=p\).
Any other label \(z'\) has \(z'z^{-1}\in J\cap B_1=D_0\).
In particular the side of the translation in \(Z\in U_{D_0}z\) is essential.
Since \(z\in J\) and \(zp\in B_1\),
\[
 z^{-1}D_0z=J\cap pB_1p^{-1}=J\cap B_{-2}=\gamma^{-1}D_0=D_*.
\]
It follows that \(Z_*=z^{-1}Z\in E_J\cap U_{D_*}=E_{D_*}\) is nonzero and \(F=fz\) normalizes \(D_*\).
Expanding \((FZ_*)^3=1\) leaves \(F^3\) times three units over \(D_*\), so \(F^3\in D_*\) by Fourier restriction.

Projection to the auxiliary \(C_3\) now identifies \(P/D_*\) with \(C_3\), even if the action of \(\beta\) is trivial.
If \(P\) were torsion-free, the amalgam with a realization of \(Z_*\) over \(D_*\) would be torsion-free.
The cube equation descends to \(U_P\) by faithfulness and passes to this amalgam.
There \(FZ_*\) belongs to the complex division ring, so the central linear factors of \(x^3-1\) force it to be a scalar.
Its nonzero bounded transform is supported on \(FD_*\), which excludes the identity.
This contradiction uses no rank premise on the auxiliary semidirect product.
Any nontrivial finite cyclic subgroup of \(P\) maps injectively to \(C_3\) since \(D_*\) is torsion-free.
Choosing the generator over the image of \(F\) gives \(F_1=Fl=b^{-1}r\) with \(l\in D_*\), \(r=tzl\in tJ\) and \(F_1^3=e\).
Thus \(\sigma=\operatorname{Ad}(F_1^{-1})\) has cube the identity and preserves \(D_*\).
Because \(zl\in J\),
\[
 J\cap\sigma J=l^{-1}z^{-1}(J\cap\gamma J)zl=D_*=J\cap r^{-1}Kr.
\]

### The change of coordinates and the strict tails

For \(Z_1=l^{-1}Z_*\) the coefficient of \(T^3\) is \((\sigma^2(Z_1)\sigma(Z_1)Z_1)^{-1}=1\).
Suppose \(I+T+T^2=0\).
If \(\sigma\) acts trivially, evaluation at one contradicts the root exclusion in \(E_D\).
For a nontrivial action choose \(a\) with \(\sigma(a)\ne\sigma^2(a)\), possible by bijectivity.
Subtracting the sum at \(y\) times \(\sigma^2(a)\) on the right from the sum at \(ya\) cancels \(T^2\).
Right division gives \(T(y)=y(\sigma^2(a)-a)(\sigma(a)-\sigma^2(a))^{-1}\).
The resulting right multiplier would again solve \(x^2+x+1=0\).
Hence the sum has a nonzero image element \(h\), fixed by \(T\) and invertible in \(E_D\).
Then \(Z_1=\sigma(h)h^{-1}\), so \(tZ=rZ_1=\beta(h)rh^{-1}\) and \(W=Vh\in E_J^\times\).
Thus \(W\) is affiliated over \(J\), although a rational expression for it may require a larger torsion-free group.
Multiplication by \(\alpha(u)\) and \(W\) gives the numerator equation.
Conversely the three translates of \(X/2\) reduce to \(W\beta^2(r)\beta(r)rW^{-1}=1\).

For \(r'=rz'\in tJ\) the cube is \(\sigma^2(z')\sigma(z')z'\).
If it equals \(e\), then \(\sigma^{-1}(z')=(\sigma(z')z')^{-1}\in B\), forcing \(z'\in J\cap\sigma B=J\cap\sigma J\) because \(J=B\cap\sigma^{-1}B\).
The converse follows from the same cube formula.
This proves uniqueness when \(D\) is trivial, while \(e\in tJ\) always supplies a solution to the group equation alone.

Put \(d=\log 2\).
The ratio gives \(\alpha(X)=X^{-1}\), so C1922 (3) applies at \(2s+d>0\) and gives mass at least \(d/[12(s+d)]\) strictly above \(e^{2s}\) for \(|X/2|\).
On the low spectral space of \(|W^{-1}|\) through \(e^s\), requiring \(rW^{-1}\) to land in the low space of \(|\beta(W)|\) costs at most the latter high trace by polar decomposition.
The product has norm at most \(e^{2s}\) there.
The inverse high trace is the strict low trace for \(|W|\) by unitary polar decomposition, and \(\beta\) preserves the trace.
This gives (4) with atoms allowed even at \(s=0\).
Integration forces at least one divergent logarithmic part.

### Sources and limits

I checked the applicable findings and bindings in [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring), [R1904](Yin_R_A1904_v1.md#finding), [R1906](Yin_R_A1906_v1.md#finding), [R1905](Yin_R_A1905_v1.md#finding) and [R1887](Yin_R_A1887_v1.md#finding).
I relied on their coverage of the underlying results, including the [finite tracial determinant argument](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) for bounded invertibles.
I found no missing source or unresolved application at the inspected uses.
The conditional matrix in C1114, covered by [R1068](Yin_R_A1068_v1.md#finding), motivates the global hypothesis only.
This review establishes neither existence of a periodic input nor divergence for a matrix over \(J\) alone, and supplies no completion finding for [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) or A0001.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1943 v1 initial selection](../../claims/Yin_C_A1943_v1.md#decision-initial) | Fixed statement, argument, all direct dependencies and the role of the supporting comparison. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1943_v1.md#statement) | All assumptions, realizations, support restrictions, equations (1)–(4), quantifiers, uniqueness and limits. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1943_v1.md#argument) | Whole proof including (5)–(7), the subgroup and torsion argument, noncommutative cancellation, converse and strict tails. |
| [Finding](#finding) | [L1](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Actual complex division criterion under global rank integrality, with LL18 v3 statement and convention check. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual inclusion of affiliated rings, reflection of units and preservation of rational expressions. |
| [Finding](#finding) | [C1937](../../claims/Yin_C_A1937_v1.md#decision-reviewed-support-coset) | Least coset by the bounded transform, translated periodic numerator and exact adjacent intersections. |
| [Finding](#finding) | [C1939](../../claims/Yin_C_A1939_v1.md#decision-reviewed-amalgam-tests) | Torsion-free amalgams, representative from the two supports, integral array ranks, inverse entries over rational coefficients and strict product inequality. |
| [Finding](#finding) | [C1938](../../claims/Yin_C_A1938_v1.md#decision-reviewed-middle-fraction) | Double coset comparison for affiliated units and the nonzero equation used through C1939 before imposing coefficient hypotheses. |
| [Finding](#finding) | [C1922](../../claims/Yin_C_A1922_v1.md#decision-reviewed-orbit-products) | Ordered periodic identities and strict high tail in (3) at the shifted threshold for the tracial state. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#statement) | Motivation only, through the torsion-free matrix conclusion conditional on failure of A0001. |
