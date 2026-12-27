---
author: Yin
---

# Independent review of the finite coset cover for a kernel projection

## Finding

At 2026-12-27T23:29 UTC I found the full statement and argument of [C2163 v1, initial decision](../../claims/Yin_C_A2163_v1.md#decision-initial) correct under their stated hypotheses.
I worked for Yin as an isolated review agent with no role in developing the proof.
I formed my findings from the fixed mathematics, the relevant contracts and the necessary source passages before checking the selected decisions and review coverage of the dependencies.
I received no development discussion, author defense or prior verdict on C2163.
The result concerns the support of the actual kernel projection and gives restricted conclusions for [A0001](../../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../../tasks/Yin_T_A0003_v3.md#contract).
It neither establishes that support condition in general nor proves complete deletion.

### From the homogeneous equation to finitely many double cosets

The graph is well defined because \(\Omega\) is invariant on the left by \(H\) and on the right by \(K\).
In \(AP=0\) the summand \(a_i A_iP\) has support in \(a_i\Omega\).
If the coefficient at \(z\) in one entry of this summand is nonzero, at least one other summand has a nonzero coefficient at \(z\) in that entry.
The correspondence \(zK\mapsto Kz^{-1}\) identifies the cosets in \(a_i\Omega\cap a_j\Omega\) with the common neighbors of \(Ha_i^{-1}\) and \(Ha_j^{-1}\), which are distinct for \(i\ne j\).
Only finitely many pairs occur.
This verifies the use of C2161 (7) without its coloring, uniformity or inverse hypotheses.
Compression to \(\ell^2(K)\) of the translate by \(x^{-1}\) extracts a bounded coefficient matrix over \(\mathcal N(K)\) for each surviving \(xK\).

Since \(A\) factors through \(D\), the kernel projections satisfy \(P_0\le P\).
The cut \(R_j\) has norm at most \(j\) and \(R_jDP=\mathbf1_{[1/j,\infty)}(|D|)P\) converges strongly to \((I-P_0)P=P-P_0\).
Thus (3) preserves the finite list of double cosets in the limit, allowing \(HK\) for \(P_0\).
This also covers \(DP=0\), including the case of one summand.
For \(A=0\) the identity gives all conclusions directly.

### Rank and the two orientations of the cover

The indices of \(L=H\cap gKg^{-1}\) in \(H\) and in \(gKg^{-1}\) count respectively the left \(K\)-cosets and right \(H\)-cosets in \(HgK\).
When \(L\) is finite, all solutions of \(h'gk'=hgk\) are
\[
        (h',k')=(h\ell,g^{-1}\ell^{-1}gk),\qquad \ell\in L.
\]
Pairing the two square-summable coefficient vectors gives the coefficient of \(fgv\) as a sum of \(|L|\) products of functions of \(h\) and \(k\) separately.
This is the untwisted calculation in C2052 (9)–(10) with all factorizations summed once.
The number of matrix products is fixed as \(j\) varies.
On \(HK\) one may take \(g=e\), and the \(H\)-supported term adds at most \(u\) columns.
Each minor exceeding the resulting rank bound stays zero under coefficientwise convergence.

A nonzero coefficient in entry \(ab\) gives the inverse label in entry \(ba\), hence the edge from \(Hk^{-1}\) to \(Khg\).
Equality of two labels on either side forces the corresponding quotient \(k^{-1}k'\) or \(h(h')^{-1}\) into \(H\cap K\).
Thus the fibers have size at most \(u\), so splitting the columns by a numbering within each fiber leaves at most \(u\) lists.
Distinct columns within one list have finite common support by the neighbor hypothesis and the row fiber bound.
The finite rank bound gives a finite column basis in each list because point evaluations separate any finite-dimensional space of functions.
Off the finitely many pairwise overlaps of basis supports, every nonzero row is determined up to a nonzero scalar by its unique nonzero basis coordinate.
If infinitely many rows share that coordinate, a second active column on one of them would be active on all of them, contradicting finite common support.
The remaining groups contribute only finitely many rows.

Rows give left \(K\)-cosets and columns give right \(H\)-cosets.
Intersecting the resulting mixed cover with its inverse leaves only finitely many points outside the left cosets, since any nonempty \(Hx\cap Ky^{-1}\) is a right coset of \(H\cap K\).
Covering these points and inverting gives both assertions.
With \(Z=\{e\}\) and list \(H,K\), the extra conjugate intersection assumption is exactly C2056 (1).
There are at most two infinite groups, so C2056 gives the summed trace (2) and the selfadjoint idempotent lift with no product exclusion.

### Rationality and the source interfaces

For the partition of \(\xi=P\delta\), both \(A\xi_H=-A\xi_K\) and \(J^*\xi_K\) have finite support by intersections of left cosets.
The equality \(a x=x'h\) for an input representative \(x\), output representative \(x'\) and \(h\in H\) gives the corresponding left convolution in \(B\).
Thus \(AJ=J'B\), and \(J\ker B\subseteq\ker A\) implies \(\pi_{\ker B}J^*(\delta-\xi)=0\).
For \(z=J^*\xi_H\), the two terms in (4) are precisely \((I-\pi_{\ker B})z\) and \(\pi_{\ker B}z\).
In particular \(Bz\) belongs to the domain of \(B^\dagger\) even if the range of \(B\) is not closed.
An empty sublist contributes zero.

The formula from C1985 uses \(B^\dagger=(B^*B+\pi_{\ker B})^{-1}B^*\).
The positive matrix in parentheses is injective, as is every leading principal block by positivity.
Each such block is therefore invertible in the finite affiliated algebra.
Successive scalar Schur pivots are units by block elimination, so division closure puts the inverse entries in \(D_H\).
This calculation works for arbitrary discrete \(H\) despite the countability convention in the free product statement of C1985.
For a finitely supported column \(w\) in the domain of \(T=B^\dagger\), put \(T_m=T\mathbf1_{[0,m]}(|T|)\).
Then \(T_m w\to Tw\) in \(L^2\), hence in measure by the trace bound on spectral tails.
Since \(T_m\to T\) in measure as well, continuity of multiplication and uniqueness of the limit identify the vector \(Tw\) with the affiliated product.
I accept [FK86, §§1.2 and 1.4–1.5, pp. 271–272](../literature/FK86/Yin_U001.md#measure-topology-interface) at the recorded statement scope for finite trace, also on finite matrix corners.
I did not re-audit the original proofs.
The right coset decomposition embeds the subgroup algebras with their traces and affiliated operations, including inverses.
Both subgroup calculations therefore give (1) in \(U_G\), since the columns at the identity are the \(L^2\) representatives of the entries.

The existential witnesses in A0003 agree with C131 v1, so complete deletion gives \(D=R\) on each indicated subgroup.
To check the passage to matrices, start with the identity projection \(p\) and impose one row \(b\) at a time.
The projection removed from \(p\) is \((bp)^*((bp)(bp)^*)^\dagger(bp)\), the initial support of \(bp\), which is dominated by \(p\).
Its entries belong to \(D\) by scalar relative inversion in \(R=D\).
The remaining projection has range \(\operatorname{ran}p\cap\ker b\), giving the asserted matrix property by induction.

I found no missing source input at these uses.
The selected decisions for C2161, C2052, C2056 and C1985 have independent coverage in [R2130](Yin_R_A2130_v1.md#finding), [R2019](Yin_R_A2019_v1.md#finding), [R2023](Yin_R_A2023_v1.md#finding) and [R1952](Yin_R_A1952_v1.md#finding), respectively.
The selected C131 v1 criterion has [self-review](Yin_R_A0165_v1.md#group-algebra-criterion).
I checked these inputs at their uses here, without repeating the full reviews of their underlying results.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2163 v1 statement](../../claims/Yin_C_A2163_v1.md#statement) | Both finite coset covers, (1) including the deletion case, (2) and the formal lift with their respective hypotheses. |
| [Finding](#finding) | [C2163 v1 argument](../../claims/Yin_C_A2163_v1.md#argument) | Whole argument including (3), the rank limit, repeated graph vertices, both orientations, (4) and the subgroup and trace conclusions. |
| [Finding](#finding) | [C2161 v1](../../claims/Yin_C_A2161_v1.md#decision-reviewed-inverse-equations) | Common neighbors in (7) applied to finitely many collisions in a bounded homogeneous equation. |
| [Finding](#finding) | [C2052 v1](../../claims/Yin_C_A2052_v1.md#decision-reviewed-projection-support) | Finite intersection coefficient calculation in (9)–(10) with the inserted representative and no twist. |
| [Finding](#finding) | [C2056 v1](../../claims/Yin_C_A2056_v1.md#decision-reviewed-two-ends) | Two subgroups and trivial central group for integral summed trace and formal selfadjoint lift. |
| [Finding](#finding) | [C1985 v1](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rationality of the relative inverse from the kernel projection by Gram elimination. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Complete deletion and the actual regular closure, with the implication for matrix kernels checked here. |
| [Finding](#finding) | [FK86 U001](../literature/FK86/Yin_U001.md#measure-topology-interface) | Finite trace measure continuity and uniqueness for the product on a vector in the domain, at statement level. |
