---
author: Yin
---

# Determinant sign for graphs with a common normal abelian subgroup at each vertex

## Finding

At 2026-12-30T07:44 UTC I independently checked the full [statement](../../claims/Yin_C_A2519_v1.md#statement) and [argument](../../claims/Yin_C_A2519_v1.md#argument) of C2519 v1 in the working copy identified by its [initial decision](../../claims/Yin_C_A2519_v1.md#decision-initial).
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I received the fixed candidate and the review scope, then inspected its mathematical inputs without development discussions, author defenses or prior findings on the candidate.

I find (1) and (3) proved under the stated hypotheses, including for singular integral matrices, and the example and exclusions justified.
The conclusion supplies the zero lower bound for both questions of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) on this family only.
I checked the direct dependencies at the uses below, taking their established results as inputs without repeating their full upstream proofs.

### The error term in (4)

The [height criterion of C676](../../claims/Yin_C_A0676_v1.md#statement) supplies the zero-price inequality for every integral map, including the scalar projections and addition used in the flag.
The [rank extension and nesting in C2352](../../claims/Yin_C_A2352_v1.md#integration-without-discrete-ranks) use submodularity and the height inequality here.
One can also choose a height satisfying C2352 (1) from the outset.
For any projection \(Q\) in the full block algebra, put \(D=\mathbb E_{\mathcal D}(Y^{-1})-I\).
The complementary compression logarithm is at most \(\mathrm t((I-Q)D)\le \mathrm t(D_+)\), by the scalar logarithm inequality in that corner and trace preservation.
In [C2369 (9)–(10)](../../claims/Yin_C_A2369_v1.md#using-the-angles-in-a-flag), a step changes one block, so the projected kernel increment \(B_i\) lies in that block even when the kernel meets several blocks.
Thus \(P_{S_*[C]}-P_B\) qualifies for the comparison.
The angle term is precisely the logarithmic correction from projecting this complement off the transformed kernel.
It is controlled by (10), leaving the rank integral and \(u(d(S_*)-d(W))\) for the initial parameter \(u<0\).
The error \(\mathrm t(D_+)\) occurs once for the whole flag and is uniform in the mesh and \(u\).
The term \(u(d(S_*)-d(W))\) vanishes as \(u\uparrow0\).
Only domination of the transformed Gram is needed from \(Y\) there, allowing the stated nondiagonal \(H\).

### Which groups carry the projections

For \(x\) of finite \(N\)-orbit, the commutator map in C2519 is the product of two homomorphisms into \(N\), by normality and commutativity.
Its finite image is trivial.
This and torsion-freeness of the centralizer verify [C1286 (2)–(3)](../../claims/Yin_C_A1286_v1.md#metrics-over-a-subgroup) for \(N\le J\).
The same hypotheses hold for inclusions within each torsion-free abelian \(A_i\).
No such condition on \(A_i\le J\) is used.
The [unique height](../../claims/Yin_C_A1286_v1.md#value-of-every-height-on-an-abelian-subgroup) gives the twist hypothesis in [C2352 (1)–(2)](../../claims/Yin_C_A2352_v1.md#statement), and [C676](../../claims/Yin_C_A0676_v1.md#invariance-and-restrictions) handles coordinate translations and subgroup restriction.
The fraction-field assertion in the third comparison concerns these torsion-free abelian groups.
The groups \(B_{i,k}\) may have torsion and are used only for actions and labels.

For metrics differing by \(o(1)\) in normalized trace norm, the trace derivative on every compression bounds the normalized objective difference by this norm divided by the common lower spectral bound.
Submodularity makes the meet and join of the two minimizers nearly minimizing too.
For error \(\epsilon\), the two secant bounds on normalized dimension have errors at most \(\epsilon/b\) at distance \(b>0\).
Taking the sequence limit first and then \(b\downarrow0\) gives the same dimension limit for meet and join.
Their dimension difference bounds the rank of the projection difference since it vanishes on the meet and the orthogonal complement of the join.
This checks both comparisons, first with \(m=1\) on restriction and then with \(m=m_k\) after twisting and conjugation.

### Permutation models and limits

Countable Fourier supports suffice because subgroup inclusion preserves distributions, and restriction of (2) keeps precisely the same coefficients after intersecting its subgroups.
The smaller quotient embeds in the original one.
In the [matching construction of C695](../../claims/Yin_C_A0695_v1.md#matching-two-actions-of-an-edge-group), a box times the torsion factor supplies the finite set \(F\), and a finite regular quotient separates the enlarged finite tests.
At a good center the additional inequalities are legitimate because \(gr=r'\) would imply \(g\in B_i\).
Each bad center costs at most \(|F|\) points, so the specified accuracy suffices.
Repeating to a common multiple preserves the same quotient permutations on the copies, while the identifications for matching can differ by block.

The original \(J\)-labels keep different Fourier terms orthogonal even on the copies.
Thus finite substitutions preserve the normalized square norm, and fixed products and adjoints have vanishing errors by the table tests.
In the product approximation the right sequence is uniformly bounded and the substituted left sum has a bound fixed before approximating the right factor.
Clipping a fixed symmetrized approximation passes by continuous functional calculus on its own bounded interval.
The order interval projection estimate then permits a diagonal choice with common bounds for \(H_k\).

For \(g\in A_i\), the label after conjugation maps to \(b_i(y)^{-1}q(g)b_i(x)=1\) at the good points within a part.
For \(g\notin A_i\), saturation \(q^{-1}(B_i)=A_i\) gives separation across parts.
This proves (5) on finite sums and contractivity extends it in square norm.
It also justifies replacing the conjugated metric by \(C'_k\) over \(N\).
Returning by \(U_k\) preserves the normalized trace, and the common positive bounds allow the logarithms and inverses to pass.
Bimodularity gives \(EZ\le I\), which survives restriction and exact twisting.
Testing the error against the positive spectral projection of the excess bounds its normalized positive trace by the normalized trace norm, tending to zero by the bounded trace mass.

The minimizing projections for \(C'_k\) agree over \(J\) and \(A_i\) through \(N\), including splitting by parts.
The rank comparison above gives vanishing normalized square error for the bounded projections.
The exact twists of the restricted projections represent the original projections by finite approximation.
For the returned products, the continuous Gram tests \(\min(1,l x)\) increase to the support off zero, giving the required lower limit of ranks.
Outside the countable exceptional set the ranks are decreasing in \(t\), so Fatou applies and gives (3) with the original summed trace.

### Graph and singular kernels

The [two-color calculation in C2354 v2](../../claims/Yin_C_A2354_v2.md#two-colors-of-vertex-rows) uses centering at every reversal, including the closing edge for opposite colors.
The [reduced path rule of C839](../../claims/Yin_C_A0839_v1.md#a-loop-and-a-graph) applies on finite configurations enlarged by tree paths.
An identity of group words uses only finitely many relations.
This also gives the vertex embeddings and the cyclic reduction test for torsion in arbitrary graphs.

By [C1287 (3)](../../claims/Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs) and the [private block cancellation](../../claims/Yin_C_A2354_v2.md#regularization-on-the-shared-inputs), each shared inverse expectation is the corresponding block of \(c^{-1}\).
On private inputs the bound \(s^{-1}I\) suffices even with expectation onto \(N\).
The shared projections agree by intrinsic edge minimization, irrespective of how the two inverse images of the normal subgroups compare.
After (6) the lower bound for \(\ell(T_*+sI)\) is
\[
 -(n_0+n_1)L+\ell(c)+(n_0+n_1-\nu)L+\int_0^L\mathrm t P_t\,dt
 \ \ge\ -\nu L
\]
by C1286 (4).
Empty shared inputs reduce to the vertex signs.
Removing the kernel term and taking the monotone limit gives \(2\mathcal P(Z)\ge0\).

In the [lift and chain](../../claims/Yin_C_A2354_v2.md#lifting-and-eliminating-a-path-matrix) identity words have even parity, giving two copies in the trace moments.
Dilation doubles the logarithm again.
At spectral value \(\lambda\ne0\) the length \(l\) chain has determinant \(\lambda^l\), while at zero the shift has one kernel coordinate and only ones as positive singular values.
Thus the factor \(4l\) and fixed kernel trace hold even before finiteness is known.
The repeated auxiliary pivot and shears have logarithm zero, with shear norms and inverse norms bounded independently of \(l\).
[C726 (4)](../../claims/Yin_C_A0726_v1.md#changes-of-metric) therefore charges only a bounded multiple of the fixed nullity.
This forces finiteness and yields (1) on division by \(l\).

### Example and scope of the references

The [selected nonhalting instance of C697](../../claims/Yin_C_A0697_v1.md#the-selected-groups) carries the [cyclic wreath and extra sofic factor bound](../../claims/Yin_C_A0697_v1.md#statement).
For that same input [C700 (3)–(8)](../../claims/Yin_C_A0700_v1.md#a-second-central-generator) supplies the residually finite torsion-free \(P_0\) and the action, and [C700 (9)–(12)](../../claims/Yin_C_A0700_v1.md#the-two-common-kernels-of-the-lift) applies before its later machine selection.
Abelianizing the free kernel sends \(X_qX_{qa}^{-1}\) to \(e_q-e_{qa}\), generating exactly the nonzero fiber-sum kernel.
Every sofic image kills these differences.
Keeping \(p\) as the extra coordinate makes the wreath embedding injective without requiring \(\pi(P_0)=Q\).
Separating the finite lamp support and reducing coefficients proves residual finiteness after passage to \(\bar Q\).
Translation moving the identity coset moves its cyclic lamp subgroup, verifying the nonnormal variant.
Arbitrary edge identifications onto \(N\) retain the sign and kill every edge in sofic images.

[C695](../../claims/Yin_C_A0695_v1.md#statement) requires detection on the edge.
In [C1288](../../claims/Yin_C_A1288_v1.md#a-translation-with-trivial-pointwise-stabilizer-of-its-axis), the vertex entry of \(w\) excludes membership in the translating cyclic subgroup, including negative powers by inversion.
In [C1601](../../claims/Yin_C_A1601_v1.md#group-calculations), the second factor meets the free end subgroup in \(\langle c\rangle\), excluding the square root \(bcb^{-1}\), whereas odd order puts its finite images in that cyclic image.
This last obstruction concerns finite quotients only.

I found no missing substantive proof input at these interfaces.
The [ES10 overview](../literature/ES10/readme.md) and [CD11 cyclic HNN comparison](../literature/CD11/Yin_U001.md#hnn-soficity) concern sofic vertex groups and serve as context.
I did not repeat the search or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2519_v1.md#statement) | All graph and vertex hypotheses, (1)–(3), torsion-freeness, zero lower bounds on the family and the nonsofic example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2519_v1.md#argument) | Whole proof including (4)–(6), the transfer of projections and ranks, singular chain elimination, the example, exclusions and all direct dependency uses. |
