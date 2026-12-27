---
author: Yin
---

# Independent review of observed columns and the quotient of two lattices

## Finding

At 2026-12-27T19:57 UTC I independently reviewed for Yin the [initial decision of C2127 v1](../../claims/Yin_C_A2127_v1.md#decision-initial) dated 2026-12-27T19:53 UTC.
I had no part in developing the proof.
I formed my findings in an isolated context from the fixed statement, argument, [Task contract](../../tasks/Yin_T_A0006_v2.md#contract) and necessary mathematical inputs before checking the selected decisions and review coverage of the four dependencies.
I found the full statement correct and the argument sufficient, including the two different support hypotheses and the failure of automatic algebraicity.
The nonnegative logarithm conclusion is restricted to the indicated groups and the test on whole Gram powers.
It leaves the unrestricted bounds of A0006 v2 open.

### The two modules and the annihilator

Every finitely generated subgroup of \(G\) with finite abelianization maps trivially under \(\chi\).
Its division closure is a division ring by subgroup inclusion in \(D\), so C513 applies with complex coefficients.
The involution preserves rational expressions, and adjointing common left denominators of the adjoint entries gives common right denominators in \(R\).
For \(Bx=0\), right multiplication of \(Vx\) by the common injective cutoff of C2051 gives a bounded column \(u\) with \(u^*u=0\).
Cancelling the cutoff yields \(Vx=0\), hence \(x=0\).
Thus \(B\) is invertible, and \(\pi\) is a selfadjoint idempotent, bounded by spectral calculus.
Writing \(TV=VS\) gives \(V^*T=S^*V^*\), so the image and kernel of \(\pi\) are invariant.

For \(x=Vt\in M^\sharp\) testing the columns of \(V\) gives \(Bt\in R^\ell\).
Consequently \(W\) is a subquotient of \(R^\ell/BR^\ell\) via \(VB^{-1}u\mapsto u\bmod BR^\ell\).
The right denominators of \(B^{-1}e_i\) give the indicated diagonal submodule of \(BR^\ell\).
After shifting an individual denominator to degrees \(0,\ldots,w\), cancellation at a top degree by a right multiple is possible because the endpoint is a unit and \(\sigma^w\) is onto.
Eliminating negative degrees first, then degrees at least \(w\), never reintroduces negatives in the second step.
This gives finite right dimension, including a zero quotient for \(w=0\).

Right multiplication by \(s^{-1}\) is invertible on both modules and twists scalars by \(\sigma\), giving (2).
The monic minimal polynomial over \(F\) is unique by subtraction, hence fixed by \(\sigma\) by similarity.
Its coefficients and their adjoints commute with \(D\) and \(s\), hence with \(K\).
Therefore \(q=f^*f\) acts on \(W\) as zero and \(q(T)\) is selfadjoint.
For \(y\in M\) we have \(\pi y=y\), so \(y^*\pi x=y^*x\in R\) for \(x\in R^k\).
This gives (3), including \(q=1\) if \(W=0\).
Finite dimension of \(D\) over \(F\) suffices by linear dependence of the powers in the matrix algebra.

### The count, the trace and the radius

Each fixed expression for \(Qe_i\) covers the heights of \(T^{n_j}Qe_i\) by a fixed finite number of translates of those of \(T^{n_j}v\).
The cutoff \(c\) is central because the affiliated coefficients commute with every group unitary.
It has zero kernel and \((cq_i)^*(cq_i)\le 1\), so \(P=cQ\) is bounded, selfadjoint and commutes with \(T\).
For each \(a\) between the extreme degrees of nonzero \(P\), averaging its twists with weights \(z^{-a}\) over all \(m\)-th roots of unity for \(m\) greater than its width isolates the bounded homogeneous term.
Removing \(s^a\) gives a bounded coefficient affiliated with \(\mathcal N(H)\).
Injectivity of \(c\) preserves the heights of every \(T^nQ\).

Thus the twisted matrices meet the bounded trace hypotheses of C2120.
Write \(p_P\) for the radius of \(P\), taken to be zero for \(P=0\).
If \(n\ge1\) and \(T^nQ\) has \(h>0\) heights, symmetry and the commuting gap estimate bound the radius of \(T^nQ\) by \((d+p_P)(h-1)\).
Empty support gives radius zero.
In either orientation each nonzero starting column of \(Q\) therefore has upper degrees bounded by \(o(n_j)\) at the selected times.
In the cyclic argument a positive maximal slope \(r\) would force weighted degree \(nr\) eventually, since the least maximizing recurrence index prevents cancellation from a lower shift.
The fixed basis inverse costs only an additive constant in degree, contradicting this upper bound.
This step permits arbitrary Laurent starting columns and gives uniform bounds in both orientations.

Multiplication by \(v\) adds at most \(p\) to the uniform radius, and \(\pi v=v\).
The monic identity for \(T^n q(T)v\) bounds the next iterate by the maximum of this uniform bound and the preceding radii, since all scalar coefficients have height zero.
For \(q=1\) the bound is direct.
Reapplying the cyclic estimate to \(v\) gives the maximum over at most the first \(k\) iterates in each orientation, proving (1).
The path example has endpoint height determined by net displacement and a unique shortest walk to the last vertex.
A zero lower limit would give exactly the excluded subsequence when heights are unbounded under either test.

### The kernel action

Iteration uses the fixed intertwiner \(C\sigma(C)\cdots\sigma^{m-1}(C)\) and its inverse.
The finite rational expressions put all entries of \(A^n\) in \(D_N\) and their shifted entries in \(D_{V_0}\).
At each stage \(V_i\) maps onto \(L_i\), and the chosen lift normalizes both next kernels.
The fraction embeddings agree on the smaller ring by their common generator and coefficient inclusion.
All allowed conjugates of the original entries remain in \(D_N\) by normality, so the first expression gives an upper degree bound independent of \(n\).
For upper bounds \(u_*,b_*,w_*\) in (6), the zero sum forces \(l\ge-b_*-w_*\) and corresponding lower bounds for the other two indices.
The product rule for left coefficients twists the middle coefficient by \(\alpha^l\) and the last by \(\alpha^{l+h}\).
In recovering the first expression at degree \(h\), the two outer indices sum to \(h\) and again have fixed upper bounds.
The additional twists preserve the next coefficient rings and compose the allowed conjugations.
At the last stage \(D_{V_r}\) commutes with all rational expressions over \(\mathbb CH\).
Hence all entries of all powers belong to the \(F\)-span of finitely many fixed products of multipliers, proving algebraicity.

For the restricted sum, projection to a nontrivial coordinate and then to the first nontrivial cyclic image gives local indicability.
A disjoint shift of the finite coordinate support supplies (5), and a finite product inherits the cyclic chain one factor at a time.
The integral Heisenberg group has such a chain through \(\langle y,c\rangle\) and \(\langle c\rangle\).
In the Klein bottle example the commutator with \(b_i\) selects a proper nonempty subset of any minimal relation involving different memberships of \(i\).
The common left factor \(b_i^{-1}-b_i\) is invertible in \(D\), contradicting minimality and proving unbounded dimension over \(F\).

### Compression and the logarithm

A nontrivial finitely generated subgroup of an outer coordinate kernel either has nonzero image in \(G/L\), lies in \(L\) with nonzero image in \(L/H\), or lies in the torsion-free abelian group \(H\).
In each case it maps onto an infinite cyclic group.
C2120 bounds each outer coordinate simultaneously, with just the identity coset for rank zero.
The block \(r_i^{-1}gr_j\) is the action in the chosen left cosets.
Compression retains every observed power because its next value already lies in the retained space.
For a vector label \(g\) only its unique coset contributes the coordinate \(r_i^{-1}g\), so label counts cannot increase.
This applies first at the identity coset, then inside \(L\) using (1) on those columns, with no conjugation of \(H\) by outside elements required.
The last finite matrix uses a finitely generated free abelian group, where (1) bounds every coordinate.
For the shift example the first compression includes the support of \(v\), and the finite product of the Klein bottle groups has the stated free abelian subgroup of index two per factor since \(a_i^2\) centralizes \(b_i\).
Using all cosets preserves the same count.

Lifting through the finitely many representatives gives finite total support on each observed column.
For all standard columns this puts all powers in a fixed finite-dimensional complex space, so selfadjointness gives finite spectrum.
Both groups are torsion-free by extension.
C2120 then identifies the regular and augmented spectral laws with summed traces.
For \(X=B^*B\), twice the omitted-zero logarithm is the log of the absolute value of the lowest nonzero coefficient of the characteristic polynomial of \(\varepsilon X\).
This absolute value is a positive integer and equals one for the zero matrix.
In the Heisenberg extension the action matrix has determinant one and its difference from the identity has determinant minus one.
Thus it lifts as stated and every torsion-free abelian image kills \(L\).
In a proposed chain (3) of C2120 the commutator of \(x^m,y^m\) forces \(c\) to survive in every successive kernel, contradicting trivial intersection.

### The example with nonalgebraic action

A nontrivial projected subgroup acts freely without inversion on the free group's Cayley tree, so the free-action result in C377 v4 gives a nontrivial free group mapping onto \(\mathbb Z\).
Conjugating a nontrivial coordinate by the indicated generator gives infinitely many distinct reduced words.
Thus the square-summable coefficients of the bounded transform of any central affiliated element vanish off the identity, and inverting the transform gives \(F=\mathbb C\).
In the constant symmetric and antisymmetric basis \(U\) is diagonal with entries the unit and \(-x\), hence unitary.
Thus \(T^n=U^*\operatorname{diag}(\lambda^n,\mu^n)U\) has height radius at most one from the two outer factors.
Dependence of the first two transformed columns would force \((\mu-\lambda)g=0\), impossible in \(K\).
Hence \(R^2/M\) embeds in \(W\) since \(E=K^2\) and \(M\subseteq R^2\).

The first transformed coordinate modulo \(hR\) is onto by \(U^*\), vanishes on \(M\) because \(\lambda h=h\lambda\), and intertwines \(T\) with left multiplication by \(\lambda\).
Since \(-ha=s-a\), constants give unique representatives by width, and \(ds=sd\equiv ad\) for \(d\in D\).
Thus a joint polynomial annihilator would vanish at \((b+b^{-1},a)\).
The highest power of \(b\) from its leading term in the first variable has nonzero coefficient in \(\mathbb C[a]\) by independence of the two group generators.
This excludes even an annihilator on this subquotient.
The first transformed entry has \(2(n+1)\) distinct labels by the binomial expansion and the two different heights, forcing at least \(n+1\) original labels.

### Source coverage

I found no missing substantive source for these steps.
I checked the selected inputs against [R2089](Yin_R_A2089_v1.md#finding), [R456](Yin_R_A0456_v1.md#finding), [R2018](Yin_R_A2018_v1.md#finding) and [R304 v4](Yin_R_A0304_v4.md#finite-graph-finding) at the scopes below.
In particular the [tree input](../../claims/Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank) is DW13 arXiv v3, Corollary 3.20, p. 31, requiring no finite quotient graph for freeness.
I reused the recorded source inspections and checked applicability here without reauditing the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A2127_v1.md#decision-initial) | Fixed proposal of 2026-12-27T19:53 UTC and its four direct dependencies. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2127_v1.md#statement) | All hypotheses and conclusions, including sharpness, (5), finite spectrum, the integral consequence and failure of automatic algebraicity. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2127_v1.md#argument) | Whole proof, including both cutoffs, the two cyclic estimates, (6), both compressions and every example. |
| [Finding](#finding) | [C2120 v1](../../claims/Yin_C_A2120_v1.md#decision-reviewed-height-gaps) | Commuting trace estimate, cyclic degree recurrence, coset compression, outer height box, comparison with (3), and torsion-free consequences (5)–(6). |
| [Finding](#finding) | [C513 v1](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Part 1 for the cyclic extension and locally indicable kernels, subgroup embeddings, common denominators and both orientations of skew Laurent series. |
| [Finding](#finding) | [C2051 v1](../../claims/Yin_C_A2051_v1.md#decision-reviewed-rectangular-observations) | Common bounded right cutoff for positivity and cancellation on affiliated columns. |
| [Finding](#finding) | [C377 v4](../../claims/Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Freeness from a free action without inversion on a tree for the projected subgroup. |
