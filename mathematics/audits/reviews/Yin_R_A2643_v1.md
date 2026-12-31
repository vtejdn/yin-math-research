---
author: Yin
---

# Independent review of unitary transport by group elements

## Finding

At 2026-12-31T03:32 UTC an isolated agent outside proof development reviewed the complete statement and argument of [C2661 v1](../../claims/Yin_C_A2661_v1.md#statement).
The agent received the fixed mathematics and the inputs listed below without development discussion or prior findings on the proof.
I find all three assertions and the permutation example valid.
I read \(s_i\in G\) as specified by the title and introduction, with the internal unitaries arbitrary subject to (1).
Membership in \(G\) matters because conjugation must permute the group basis.

The columns in (1) give \(s_i q s_i^*=q\) by unitarity of \(D_i\) and \(U_i\).
In the corner coordinates \(x\mapsto(v_b^*xv_a)_{ba}\) the normalized trace is \(\operatorname{tr}_d\otimes\tau_p\) since \(\tau(q)=d\tau(p)\).
The invariant span of the matrix units has an orthogonal projection with summable diagonal constant on each \(H\)-orbit.
Its vectors thus vanish on infinite orbits, and restriction to finitely many finite orbits is injective by finite dimension.
The resulting finite conjugation image is exactly \(\bar P\), since numerical matrices commuting with all matrix units are scalar.

When \(P\) has no nontrivial abelian normal subgroup, the scalar kernel vanishes and every relation in \(H\) descends to \(P\).
For any finitely generated subgroup of the finite-conjugacy subgroup of \(H\), the center has finite index \(m\).
The determinant in C412 kills a commutator \(c\) and sends the central \(c^m\) to \(c^{m^2}\), so torsion-freeness forces \(c=1\).
Thus the finite-conjugacy subgroup has trivial image.
For \(D_w\ne I\) the coefficient of every \(e_{ab}\) at \(s_w^{-1}\) vanishes, forcing \(\tau_p(U_w)=0\).
For \(D_w=I\) the numerical trace factor is one.
All Gram moments therefore agree, including the total mass given by the number of columns.
Compact support yields identical singular measures including zero, hence equal omitted logarithms even at minus infinity.
For the cycle and neighboring swap the generated group is \(S_d\).
The exhibited commutator lies in any normal subgroup containing the moved permutation and is a three-cycle or a double transposition.
In either class the displayed pair of conjugates fails to commute for \(d\ge5\).

For finite \(\bar P\), the scalar subgroup has finite index, and when trivial it leaves \(P\) finite.
This permits the required choice of \(A\), including \(A=1\) if necessary.
Both \(K\) and \(J\) in the construction have finite coset graphs, so the tree argument in C2654 gives free abelianizations of finite rank.
From \(w^n\in[K,K]\) one obtains \(w\in[J,J]\subset K\) and then \(w\in[K,K]\).
The map to \(P\) factors through \(H\) because \(K\) maps to \(A\).
Intersecting the finite permutation kernels with finite-index abelian subgroups gives virtual abelianness in (3), and projection to the acting groups excludes torsion.
All factors are finitely generated.

The minimum events partition each torus up to null sets, also for singleton lists.
In the cyclic factor \(fu^jf=0\) for \(0<|j|<d\), giving the asserted matrix units.
Reindexing the other partition uses \(D_{\bar h\rho}=D_hD_\rho\) up to phase, which cancels in conjugation.
Consequently \(W_h\) commutes with the matrices and \(W_hW_k=W_{hk}\).
The coefficient at the identity of \(\iota(T)W_h\) is \(\mathbf1_{\{h=1\}}\operatorname{tr}_d(T)\) by the \(H\)-coordinate.
The compressed columns satisfy (1) with \(\tau(p)=\tau(q)/d>0\).

For \(A\ne1\), every conjugate of the chosen \(k\) has infinite order in \(\Lambda\) and hence Haar circle evaluation.
The logarithms are integrable with mean zero by rotation and the circle integral of \(\log|1-z|\).
If the multiplicity of one is \(m<d\), each difference near \(z=1\) equals \((m/d-1)\log|1-z|+O(1)\).
The finite orbit admits a common neighborhood of the trivial character where all differences are positive off null sets.
Their invariant average has mean zero and both signs on sets of positive measure.
No independence between conjugates is needed.
The coefficient identity gives product trace on the numerical algebra and \(W_\Lambda\), so conditioning on either invariant sign set gives exactly the mean of \(g_k\) there, equal to the conditional orbit average.
Both integrals remain finite, and the same word gives opposite strict inequalities on the two cuts.
This also disproves universal equality of word traces in this case.

For fixed \(r\), only the finite marked group tables and dimensions enter the countable presentation.
The action on each finite list is computable, the free group has no additional relations, and the direct sums and extensions preserve torsion-freeness.
The numerical lifts can therefore vary after embedding this one group via \(U\le V_*\le V_0\).
Right cosets give a normal trace-preserving inclusion.
The extra independent circle realizes all prescribed disjoint masses, and dividing by each mass restores the regular free word trace, also for \(q=1\).

The cited local inputs supply the stated arguments and embeddings at the scopes below.
I found no missing source input at these interfaces and did not re-audit the underlying universality theorems or their external sources.
The comparison with C1190 imposes no algebraic closure condition here.
These conditional corner comparisons decide neither lower-bound question of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2661 statement](../../claims/Yin_C_A2661_v1.md#statement) | All quantifiers, corner traces, three conclusions and permutation example. |
| [Finding](#finding) | [C2661 argument](../../claims/Yin_C_A2661_v1.md#argument) | Complete proof including both directions, strict comparisons and simultaneous realizations. |
| [Finding](#finding) | [C412](../../claims/Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) | Finite-index center determinant argument only. |
| [Finding](#finding) | [C2654](../../claims/Yin_C_A2654_v1.md#the-free-comparison) | Free subgroup argument on finite coset graphs. |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#the-two-universal-groups) | Inclusion of countably generated recursively presentable torsion-free groups in the fixed tester. |
| [Finding](#finding) | [C2590 embedding](../../claims/Yin_C_A2590_v1.md#embedding) | Embedding and preservation of torsion-freeness for the fixed tester. |
| [Finding](#finding) | [C2590 construction](../../claims/Yin_C_A2590_v1.md#keeping-the-determinant-and-generating-the-group) | Choice of the fixed ambient group containing the tester. |
| [Finding](#finding) | [C2590 consequences](../../claims/Yin_C_A2590_v1.md#consequences-for-the-logarithm) | Identity and scope of the torsion-free ambient group. |
| [Finding](#finding) | [C1190 statement](../../claims/Yin_C_A1190_v1.md#statement) | Comparison with algebraic matrix-unit relations only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention and limits of the application only. |
