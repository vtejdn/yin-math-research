---
author: Yin
---

# Independent review of sparse observations through a rectangular multiplier

## Finding

At 2026-12-27T08:27 UTC I found the full statement and argument of [C2051 v1](../../claims/Yin_C_A2051_v1.md#decision-initial) correct.
I reviewed for Yin as a separate agent with no role in the proof's development.
I formed my findings from the fixed mathematics, the relevant contracts and the cited mathematical inputs before checking the selected decisions and review coverage of the dependencies.
I had no development discussion, drafts, author defense or prior verdict on C2051.

### Separation on cosets

For a finite basis of the coefficient space the common right cutoff \(q=(1+\sum_v v^*v)^{-1/2}\) gives \((vq)^*(vq)\le1\) for each entry.
The cutoff is injective on the space by affiliated inversion.
The diagonal blocks of the Gram matrix of translates of an orthonormal basis of the resulting space are identities.
Every off-diagonal entry tends to zero by finite Fourier approximation, so the least eigenvalue of the Gram matrix is eventually at least \(1/2\), uniformly in the varying coefficients.
Adjoints reverse the quotient order as required in (9).

In (6) the mixed difference has one list, one independent lamp copy per target coset and common subgroup of index one in each stabilizer at the base position.
C1931 (13) with zero right side and measure closedness give precisely the needed kernel inclusion entrywise.
Conversely a coefficient on \(sH\) is fixed by the factor's involution for that coset since \(H\) fixes the base lamp.
For two terms of the expanded difference with the same \(a\), any varying preimage in the symmetric difference makes their quotient escape, as the copies are separate.
Thus the class of the empty subset consists of all subsets of the constant preimages.
Removing \(t_{a,j}\) leaves the same kernel test with these preimages as targets and unchanged base lamps.
Distinct targets have distinct preimages.
Uniqueness on left cosets makes each coordinate a linear image of the intersection with the fixed finite-dimensional space.
This verifies the finite-dimensional assertion used in (13), including the zero conclusion for an empty list.

### The quotient and the recurrence

The eventual expansions defining \(E_L\) survive a common period refinement and both shifts of the time index.
Left translation by a member of \(L\) conjugates each direction within \(L\).
Thus the quotient in (7) is a \(\mathbb CH\)-module with injective \(T\).
The localization in C2035 applies to this module before any factor is removed.
At each torsion character, \(d+1\) distinct observed iterates give a polynomial relation in the span of the \(d\) fixed vectors.
On a nonzero cyclic space the induced map is therefore invertible.
Projection uses fixed field entries, so clearing denominators preserves a uniform bound on the number of Laurent monomials.
The smaller free abelian subgroup in C2035 suffices since multiplication by a nonzero denominator in its ring is injective on every coset.
The lift of the annihilator, finite character cover and sum of denominator squares give the non-zero-divisor and product in (7), with the empty product allowed at a vanishing localization.

Each finite character component of that non-zero-divisor on its support subgroup is a nonzero Laurent polynomial.
Its almost everywhere inverse yields the affiliated inverse, which commutes with the directions in \(L\).
After passing to \(p\) divisible by \(q\), the difference of powers gives a finite sum of shifts of \(y\) multiplied on the left by powers of \(\lambda h\).
Dividing \(u_m\) by \((\lambda'h')^m\) works because \(h'\) centralizes every direction.
For infinite order \(g\) the coefficient at the highest remaining degree in the polynomial difference equation is multiplied by \(\alpha g-1\), invertible since its zero set on the circle has measure zero.
For finite order \(g\) each scalar mode has exponential polynomial partial sums, including a polynomial for base one.
Undoing the normalization combines commuting directions, and hence removes each factor without a sparsity assumption on intermediate vectors.

### The lift and the induction

Write \(Q=A^\dagger A\).
Invariance gives \(AX(I-Q)=0\), hence \(ZA=AX\) and (8) in the affiliated matrix ring.
In a right-translate class \(s_j=y t_j\) the coordinate tuple for \(s_j=g_{i,j}x\) is \(y c y^{-1}\) because the fixed \(x\) cancels.
Thus \(V_jv_{c_i}s_j=V_j y v_c t_j\) with the same signed coefficient \(V_j y\) as before the lift.
No unbounded coefficient changes sides.

For \(F=A^\dagger B\), (12) follows from \(Z^{n_j}PB=BX^{n_j}\).
Equality of the tuples \(c_i\) is exactly constancy of the left quotients \(g_{i,j}^{-1}g_{l,j}\).
Consequently (6) applies to \(R_{c,j}F\), and a constant preimage \(q'\) of \(p'\) gives \(t_{c,j}q'=p't_{c,j}\), the order in (13).
If \(I(p,J_0)\) is empty, one late zero of \(B_pX^{n_j}\) suffices for eventual vanishing.
In general (5) splits \(Y_j(I-Q)=0\) by the same classes, giving \(\widetilde Y_jQ=\widetilde Y_j\).
Since \(FX=QXF\), this proves \(ZD_j=D_jX\) even for a noninjective \(A\).
All products use finite matrix sizes.

For each fixed late \(j\), (14) is a new admissible input with distinct positions \(v_c p'\).
For a dropped class at \(p\), choose the offending \(l\) in (15).
Recurrence of \(l\) at \(v_c p\) forces constancy of \(g_{l,h}^{-1}c g_{l,h}\) along an infinite subset of indices \(h\).
The corresponding differences centralize all the coordinates of \(c\), which generate \(L_i(J)\).
This contradicts persistent failure of commutation on every infinite subset for a dropped class, including the self-pair.
Projection to \(N\) prevents new recurrent positions.
Thus induction applies separately to each dropped coefficient with a strictly smaller count and a subgroup of \(L\).
The retained differences lie in \(Z(L)\), so a fixed basis for the spaces in (13) supplies (7) with bounded coefficient supports.
No common expansion period for infinitely many dropped coefficients is required.

### Recovery, kernels and the logarithm

After refinement two coincidences of \(g_i^{-m}g_l^m\) imply equality of positive powers, already excluded.
Separating the combined list at observed times therefore places each \(C_i(m)\) in the group ring on a common subsequence.
The comparison giving (16) uses only fixed finite-dimensional spaces and holds on the full tail.
One sufficiently late observed index propagates group-ring membership forward by (16).
A basis chosen from the resulting tail values gives a common finite support, and linear coordinate extension preserves the exponential polynomials.
Right multiplication by \(X^a\) covers every residue, with a shift by one where the residue wraps.

The stack through \(d\) has observed supports contained in the union of \(\operatorname{supp}Y_j\operatorname{supp}X^i\) for \(0\le i\le d\).
Equality at \(d,d+1\) makes its kernel invariant.
Starting at dimension \(k\), strict descent through \(d=k\) would give \(k+1\) positive drops, impossible for integer dimensions.
This checks the conditional implication for [A0001](../../tasks/Yin_T_A0001_v1.md#contract).
The independent commuting lamps give exactly the identity coefficient \(2^{-d-1}\) in the projection, whereas \((1-a)(a+(1+a)t)=-(1-a)\) gives a constant kernel in the second example.

For injective \(A\) and integral \(X\), (3) on a residue containing infinitely many observations gives the second hypothesis of C2043.
The repeated disjoint support pattern there has total size at most the original \(b\), so the lattice dimension is at most \(kb\).
With \(h=k\) for injective \(X\), the loss is at most \(k(b-1)\log\max(1,\|X\|)\) in the summed trace convention.
If an observation vanishes, injectivity of \(A\) forces nilpotence of \(X\), giving the empty lattice and no positive radii.
The result gives a sufficient condition for [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) and leaves the unrestricted questions open.

### Sources and limits

I checked the selected proofs and their independent coverage at the uses below in [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring), [R1996](Yin_R_A1996_v1.md#finding), [R1897](Yin_R_A1897_v1.md#finding), [R2002](Yin_R_A2002_v1.md#finding), [R2001](Yin_R_A2001_v1.md#finding) and [R2010](Yin_R_A2010_v1.md#finding).
I found no missing substantive source at these interfaces.
I relied on the accepted inputs within their reviewed scopes, including the Brown measure comparison in C2043, without a new audit of their underlying literature.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2051_v1.md#statement) | All hypotheses and conclusions (1)–(4), kernel dimensions, examples and scope of the integral consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2051_v1.md#argument) | Whole argument through (5)–(16), the stack, strict drops, both lamp examples and the application of C2043. |
| [Finding](#finding) | [C2043](../../claims/Yin_C_A2043_v1.md#decision-reviewed-uniform-multiplier-bound) | Second alternative, original observation count, stable kernel, Brown radii, integer lattice and logarithmic bounds. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Affiliated subgroup inclusions, common right cutoff and independence on left cosets. |
| [Finding](#finding) | [C2029](../../claims/Yin_C_A2029_v1.md#decision-reviewed-sparse-powers) | Uniform separation on fixed finite-dimensional spaces and the adjoint form. |
| [Finding](#finding) | [C1931](../../claims/Yin_C_A1931_v1.md#decision-reviewed-common-direction) | Single list, common subgroup, index one, (13) and closedness at zero mixed difference. |
| [Finding](#finding) | [C2035](../../claims/Yin_C_A2035_v1.md#decision-reviewed-support-dichotomy) | Cyclic space (9), character localization and denominator argument of (10) before factor removal. |
| [Finding](#finding) | [C2034](../../claims/Yin_C_A2034_v1.md#decision-reviewed-unrestricted-gaps) | Simultaneous thinning and persistent failure of commutation, including self-pairs. |
| [Finding](#finding) | [C2040](../../claims/Yin_C_A2040_v1.md#statement) | Comparison with the commuting square multiplier only in C2051. |
| [Finding](#finding) | [C2044](../../claims/Yin_C_A2044_v1.md#statement) | Comparison with observation on a whole initial interval only. |
