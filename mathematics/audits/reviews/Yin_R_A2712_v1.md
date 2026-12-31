---
author: Yin
---

# Logarithmic displacement for commensurated sets

## Finding

At 2026-12-31T10:45 UTC an isolated agent for Yin who had no part in developing the proof independently checked the full statement and argument of [C2727 v1](../../claims/Yin_C_A2727_v1.md#statement).
The agent read the fixed mathematics and the interfaces below without prior findings, assessments or development discussions.
The estimates and both class-wide equivalences hold as stated.
The locally indicable estimate, like (3), is for integral \(A\).

### Boundary and displacements

Conjugating the amplification at group coordinate \(h\) by \(\rho(h)\) carries the kernel projection to \(\widetilde P\).
In \(Z^*Z=I_B\widetilde P I_B^*\) the entry from \(y\) to \(x\) retains exactly \(gy=x\).
Within an orbit this is \(r_x^{-1}g r_y\in H_i\), giving the stated conjugation to \(X\).
Polar decomposition bounds \(\mathrm t(R)\) by \(kb\).
On the kernel, \(Z^*=I_B\), so the complement of \(R\) there consists of vectors vanishing on \(B\).
An overlap \(sy=ty'\) with \(y\in D\) and \(y'\notin D\) requires \(y\in D\setminus s^{-1}tD\).
Thus the two cut pieces of such a kernel vector have disjoint output supports and are separately in the kernel.
This proves reduction by \(Q\).

Taking Fourier coefficients of the resulting commutator identity counts \(d(g)\) crossings, with weight \(p_g\) per site.
The two off-diagonal blocks of \(R_g\) give (4).
For the operator commutator the ranges of \(QR\) and \(RQ\) have trace dimension at most \(\mathrm t(R)\) each, and the off-diagonal blocks of \(2R-I\) give the norm bound \(1/2\).
Hence \(M\le 2\mathrm t(R)/4\), including \(B=\varnothing\).
For \(V\), right cosets reduce \(P\) to the countable support subgroup.
Each entry of \(I-A^\dagger A\) has norm at most one, and its expression in C1238 (6) has controlled letter multiplicities independently of scalar sizes.
The action restricts to that subgroup with the same displacements.
For empty support \(P=I\) and both moments vanish.

### Second representation and integration

The exponential Gram kernel with parameter \(\sqrt{2a}\) gives the coefficient \(f(g)=e^{-aw(g)^2}\) on any orbit.
The second conjugation acts on the added factor and leaves the old site operators unchanged.
Parseval gives \(\sum_g\|R_g\|_{\rm HS}^2=\mathrm t(R)\), so compression to \(e\) gives a square-integrable operator with coefficients \(f(g)R_g\).
Pairing it with \(R=R^2\) subtracts precisely \(\sum_g f(g)\|R_g\|_{\rm HS}^2\) from \(\mathrm t(R)\) in \(\|CR\|_2^2\).
Since \(RZ=Z\), the complementary projection kills \(\Psi(Z)J_e\).
The difference before projection costs \(2(1-f(g))\) times \(bp_g\) at \(g\) by orthonormality of the site columns.
These input traces avoid any finite multiplicity assumption on \(\sigma\).

The two positive spectral cuts of \(ZZ^*\) are orthogonal with sum \(R\).
By traciality their contributions to \(\|CR\|_2^2\) add, and contractivity bounds the contribution through \(v\) by the trace \(b_X(v)\), omitting zero.
The upper cut is dominated by \(ZZ^*/v\), giving the remaining term in (1) by (5).
All sums used in the integrations are nonnegative with at most countably many nonzero Fourier masses.
The substitution \(v=\sqrt t\) gives \(2L_-(X)\), allowing infinity.
Integrating \(tx/(1+tx)\) against \(dt/t\) gives \(\log(1+x)\) on \((0,1)\).
Integrating \(\min(1,tx)t^{-3/2}\) on the positive half-line gives \(4\sqrt{x}\) by splitting at \(1/x\) for \(x>0\), with zero integral for \(x=0\).
Thus \(a=t/b_0^2\) costs at most \(8bV/b_0\).
The indicator difference is a finite-support cocycle of squared norm \(d(g)\) even for infinite \(D\).
With \(a=t/b_0\) the linear estimate costs \(4bM/b_0\).
Restoring the logarithms costs at most \(2M\log b_0\) and \(M\log b_0\), respectively.

### Group classes and scope

In C2711 the matrix \(J_i\) has \(q_i=k|B_i|\) rows and coefficient sum \(q_i\).
The triangle inequality gives \(b\le2|S|^2\max_S d\), and integrality controls the term count by the coefficient sum.
This transfers the individual and uniform bounds to (2), including effectiveness.
For the converse the cocycle specializes the first test to the second, and \(d=2\ell\) on directed tree edges gives at least twice the weighted tree moment.
The line test in C2726 uses heights zero and one on the support and has the original group as edge stabilizer.
For finitely presented torsion-free groups this stabilizer is finitely generated, as required for individual finiteness.
Uniformity allows arbitrary stabilizers by C2711.
These reductions concern the respective classes in A0006 v2, with no assertion of a converse inside a single fixed group or resolution of the full contract.

For each amalgam of \(1\le l\le q_i+1\) copies of the torsion-free elementary amenable group, the folding map is injective on conjugates of vertex groups.
Its kernel acts freely without inversions and is free regardless of rank or index.
The quotient is elementary amenable and torsion-free, hence the extension is torsion-free.
Linnell's division ring conclusion gives integral nullities by elimination over affiliated units, including for one copy.
The free kernel remains free after adjoining a free cyclic factor, so C693 and the amenable quotient implication of C695 give the determinant sign after restriction to the amalgam.
The logarithm comparison on the common support in C2711 (2) costs at most \(q_i\log q_i+2L_-(T_{q_i})\).
Zero padding preserves positive singular values, with order \(q_i\max(m+1,k)\) and norm bounded by the coefficient sum \(q_i(\|A\|_{\ell^1}+q_i)\ge1\).
The sign bounds the negative logarithm by the positive one, giving (3).

For locally indicable groups \(J_iP(J_iP)^*=J_iPJ_i^*\) is bounded and fits C1597 (2) with trivial normal subgroup and integer parameters.
Open or closed upper endpoints give the same logarithmic integral by integration at each spectral value.
The dimensions, term count and \(b\) bound the finite list of construction patterns.
Finally the shift product gives the stated lamp action, and for each \(j\) the element \(ut^{-j}\) sends \((j,1)\) to \((0,0)\in B\) at displacement two.
This rules out the specified increasing input weights since arbitrarily many outside sites can cross at once.

### Sources

The cited interfaces suffice for these uses.
I checked the hypotheses against the accepted statement of Linnell's Theorem 1.3, printed p. 562, and used only freeness from the tree argument in C377 v4.
This review covers the applications of the listed inputs without re-auditing the original literature proofs or the full upstream chains of the other Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2727 v1 statement](../../claims/Yin_C_A2727_v1.md#statement) | All hypotheses, both displacements, constants, group classes and quantifiers. |
| [Finding](#finding) | [C2727 v1 argument](../../claims/Yin_C_A2727_v1.md#argument) | Whole proof of (1)–(5), equivalences and lamp example. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Individual and class-uniform determinant questions for the stated torsion-free classes. |
| [Finding](#finding) | [C158 v3](../../claims/Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) | Right-coset restriction to the support subgroup. |
| [Finding](#finding) | [C1372 v1](../../claims/Yin_C_A1372_v1.md#joint-input-and-output-spaces) | Diagonal conjugation, trace rank and commutator bounds. |
| [Finding](#finding) | [C1238 v1](../../claims/Yin_C_A1238_v1.md#displacements-and-a-fourier-bound) | Exponential Gram construction and (6) on each projection entry. |
| [Finding](#finding) | [C2726 v1 definitions](../../claims/Yin_C_A2726_v1.md#two-lists-of-masses) | Boundary sets, orbit blocks and omitted-zero convention. |
| [Finding](#finding) | [C2726 v1 compression](../../claims/Yin_C_A2726_v1.md#comparing-the-positive-spectrum) | Conjugation of the boundary compression to \(X\). |
| [Finding](#finding) | [C2726 v1 trees](../../claims/Yin_C_A2726_v1.md#trees) | Directed edge cut and weighted distance in (2). |
| [Finding](#finding) | [C2726 v1 tests](../../claims/Yin_C_A2726_v1.md#applying-the-two-tests) | Line converse, bounds on labels and stabilizers. |
| [Finding](#finding) | [C2711 v1 comparison](../../claims/Yin_C_A2711_v1.md#a-finite-comparison) | Integer nullity hypotheses, test dimensions and logarithm estimate in (2). |
| [Finding](#finding) | [C2711 v1 logarithms](../../claims/Yin_C_A2711_v1.md#low-values-after-expectation) | Common support and factor two in the logarithm comparison. |
| [Finding](#finding) | [C2711 v1 questions](../../claims/Yin_C_A2711_v1.md#the-torsion-free-questions) | Both forward transfers and the finitely presented restrictions. |
| [Finding](#finding) | [C377 v4](../../claims/Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank) | Free kernel from the action on the tree through the freeness step. |
| [Finding](#finding) | [Lin93](../literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) | Accepted division ring conclusion of Theorem 1.3 for the amalgams. |
| [Finding](#finding) | [C693 v1](../../claims/Yin_C_A0693_v1.md#free-groups-and-finite-index) | Determinant bound for free groups and restriction to subgroups. |
| [Finding](#finding) | [C695 v1](../../claims/Yin_C_A0695_v1.md#products-and-coset-actions) | Amenable quotient implication with a free cyclic factor. |
| [Finding](#finding) | [C1597 v1](../../claims/Yin_C_A1597_v1.md#statement) | Positive form and bounded expectation in the locally indicable case of (2). |
