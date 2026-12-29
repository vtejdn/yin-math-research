---
author: Yin
---

# Dispersion and modular losses for sampled maximal minors

## Finding

At 2026-12-29T02:26 UTC an isolated agent for Yin independently checked the entire statement and argument of [C2225 v1 as proposed](../../claims/Yin_C_A2225_v1.md#decision-initial).
The reviewer had no part in development and received the fixed proposal and its mathematical inputs without proposer discussion, defenses or prior findings.
**Pass** for (1)–(4) and the stated effectiveness, with the rational-integer specialization of (3) understood over \(\mathbb Q\).
The review checks the four declared inputs at their uses below.
It does not re-audit their full proofs or external sources, or establish any Task conclusion.

### The two lists and the conditional estimate

The right annihilator and \(x\ne0\) give \(0<r(x)<1\).
The transpose uses \(x^\vee=\overline{x^*}\), of the same regular rank.
For each list C1092 gives a finite right annihilator for the adjoint, so C2223 part 3 applied to that adjoint yields a four-point line for the intended columns.
The rank factorization makes the support of the two basis choices a Cartesian product and the weights multiplicative, including at \(t=0\).
For either orientation the rows meeting \(Ag\) have their full support in \(Bg\) on the specified interior.
The left Følner condition leaves \(n-o(n)\) centers, and intersecting copies of \(B\) have centers differing by left multiplication by an element of \(B^{-1}B\).
This gives a positive packing density independent of the sequence.

For fixed outside data, the local rows give \(Z_{:,J_0}=I\) with \(Z\) supported in \(B\).
Expanding the determinant of \(Z_{:,I_0\cap B}V_{I_0\cap B,J_0}\) bounds a replacement determinant from below by the stated \(\gamma\).
Each element of \(I_0\cap J_0\) gives a unit coordinate column in \(V\), so its row is forced into every nonzero replacement minor.
The replacement therefore keeps all outside data and gives weight at least \(\min(1,\gamma^2)\) times the maximum among at most \(2^{|B|}\) choices.
The earlier blocks are measurable outside the next one.
Conditioning successively gives the proposed exponential moment bound, and \(2c_0\le-\eta\log(1-p+p/e)\) suffices for the tail estimate.

### Dispersion and the determinant

If the six absolute values agreed, the indicated ratio \(\alpha\in k\) would satisfy \(\operatorname{Re}\alpha=1/2\) and \(|\alpha|=1\), hence \((2\alpha-1)^2=-3\).
Every active pair spans the same local space together with \(K\).
Consequently replacements preserve activation and multiply the global absolute determinant by the local ratios even when other pairs have already changed.
This proves the conditional product law.
The variance per active copy has a strictly positive minimum on the compact parameter interval, and the expected count is at least \(p\eta n\).
Replacing largest pairs by smallest ones on the successful copies gains a log ratio at least \(c_0 n\log(\max h_D/\min h_D)\) outside the exceptional event.
Both conclusions hold after decreasing the same positive constant.

For \(f=\log Z_F\), finite differentiation gives the claimed variance and the midpoint inequality for \(f(t)-cnt^2/2\) gives the factor \(1/8\) in (1).
Each endpoint tangent contributes \(2cn\), so together they give
\[
 f(2)\ge H(p_2)+2f'(0)+4cn .
\]
The sum of order-\(d\) principal minors of the Gram matrix equals its positive eigenvalue product and, by Cauchy–Binet, \(Z_F(2)\).
This verifies both normalizations in (2).

Embeddings preserve all vanishing minors, and the finite kernel limit in C1092 gives the common regular rank.
The uniform law \(p_0\) is common to all embeddings, so the mean of \(f_\sigma'(0)\) over embeddings is the \(p_0\)-expectation of \(D^{-1}\log|\operatorname N_{k/\mathbb Q}(\Delta_{IJ})|\).
For rational integer coefficients in a larger field the norm minimum is \(m_F^D\), giving the same normalized term as for \(k=\mathbb Q\).
The two squared-volume laws correspond to the image and the kernel complement.
Complementation gives exactly the entropy sum in C2168 v2 (6), and its estimates (7)–(10) and the bounds \(a/120\) and \(6a\) give the excess \((a/120)^2/(12a)=a/172800\) for each law per ambient site.
Since \(|SF|/n\to1\), their sum divided by \(2n\) has the stated lower limit bound.
C2165 v2 (7) bounds each upper limit of \(f_\sigma(2)/(2n)\) by the omitted-zero logarithm.
Taking the upper limit of the averaged tangent inequality therefore retains the upper limit of the norm term and the gain \(2c\) in (3).

### Reduction and effectiveness

Saturation preserves the local row rank on reduction over the discrete valuation ring, and vanishing minors still vanish.
Preservation of all independent sets would yield four distinct directions after contraction of \(K\), but \(\mathbb F_2^2\) has only three.
The resulting dependence on \(J_0\) annihilates every restriction of an integral vector of the global row space, since such restrictions belong to the local primitive lattice.
No surjectivity of restriction is needed.
Disjoint supports give independent relations on the sampled coordinates.
Using both orientations and a union bound allows one smaller \(b>0\) for both losses and the exceptional probability.

In the Smith factorization the two primitive factors admit unit maximal minors simultaneously by independent choice of their coordinates.
The middle determinant thus gives the minimum valuation.
Each selected outer determinant contributes at least its own rank loss, whereas the reduced product has rank at most that of either outer factor.
This proves the respective \(2bn\) and \(bn\) gains in (4), also at residue field \(\mathbb F_2\) with \(v_\pi(\pi)=1\).
The argument gives no corresponding bound for the full rectangular matrix.

For the finite search one can use words in the support, since convolution preserves the right cosets of the generated subgroup and a nonzero component of an annihilator translates into that subgroup.
The local ranks, row combinations, valuation tests and distinct size ratios then suffice for positive lower estimates under the stated computational assumptions.
The threshold along a particular Følner sequence is outside this effectiveness assertion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2225_v1.md#statement) | All hypotheses, uniform bounds (1)–(4), normalizations and effectiveness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2225_v1.md#argument) | Whole proof for both list orientations, conditioning, dispersion, limit passage and primitive lattices. |
| [Finding](#finding) | [C2223](../../claims/Yin_C_A2223_v1.md#decision-reviewed-prescribed-products) | Part 3 for the adjoint of each scalar, giving a four-point line after finite contraction. |
| [Finding](#finding) | [C1092](../../claims/Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Finite kernel densities, adjoint annihilators and equality of regular ranks across embeddings. |
| [Finding](#finding) | [C2168 v2](../../claims/Yin_C_A2168_v2.md#decision-reviewed-dpp-covolume) | Complementation and the individual torsion-free entropy estimates in the argument for (3). |
| [Finding](#finding) | [C2165 v2](../../claims/Yin_C_A2165_v2.md#decision-reviewed-covolume-entropy) | Equation (7) for each embedding with the positive Gram eigenvalue product. |
