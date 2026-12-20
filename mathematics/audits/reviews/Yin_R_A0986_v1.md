---
author: Yin
---

# Independent review of the free cyclic test for the field of rank invariance

## Finding

At 2026-12-20T20:48 UTC I completed an initial independent review for Yin of the full [statement](../../claims/Yin_C_A1027_v1.md#statement) and [argument](../../claims/Yin_C_A1027_v1.md#argument) of [C1027 v1 as registered at 2026-12-20T20:45 UTC](../../claims/Yin_C_A1027_v1.md#decision-initial).
I worked in a separate agent context and took no part in proof development.
I received the fixed claim, the governing rules, the scope of the research and the necessary mathematical inputs, without proposer discussion, author defenses or prior findings on C1027.
I checked the required part of [C1026 v1 as registered at 2026-12-20T20:43 UTC](../../claims/Yin_C_A1026_v1.md#decision-initial) directly from its argument, independently of any review of C1026.
After examining the mathematical inputs I compared the earlier findings on the established dependencies at the uses below.

**The four conditions are equivalent for every discrete group and every subfield of the complex numbers.**
I found no unresolved step in the argument, including the realization of a difference of exactly one on a single integral matrix in both settings.
No discreteness of rank values or conjugation stability of the ground field is needed.

### The field and the sufficient condition

By C1025 (1), condition 2 is the inclusion of \(\operatorname{Aut}(\mathbb C/k)\) in \(\operatorname{Aut}(\mathbb C/F(G))\).
The fixed field of the first group is \(k\).
Indeed an algebraic element outside \(k\) has a distinct conjugate in characteristic zero, and a transcendental element can be translated by one in a transcendence basis.
Both maps extend to automorphisms by algebraic closure, as in C7 v10, independently of its sofic hypothesis elsewhere.
This proves the equivalence with condition 1.
Ordinary minors give \(F(\{1\})=\mathbb Q\), and the same holds for the infinite cyclic group since the rank of a Laurent matrix is its fraction field rank by Fourier transformation.

For the free products in 3 and 4, the group rings are the coproducts of the indicated group rings over \(k\).
The scalar images agree and commute with every factor, and the group maps extend by the free product presentation.
The prescribed ranks agree on \(k\) by ordinary elimination, so C982 gives greatest ranks in both cases.
Under condition 1 the compositum in C1026 is already \(k\).

I checked the greatestness argument of C1026 for these finite trees with trivial edge groups.
The reduced trace of C839 is canonical by group normal form.
The added identity leaf of C983 leaves the ring and trace unchanged, and each crossing contributes an invertible pivot to the incidence matrix for every rank.
Filling the leaf input adds at most the missing input dimension to the root image and gives no other output.
Hence C981 has its greatest optimizing family with that leaf full, even for an infinite root group.
On the original edges only complex subspaces of finite coordinate spaces occur.
Transport by an automorphism over \(k\) preserves inclusions and dimensions, and the ranks of the concatenated vertex images by condition 2 and the cyclic rank calculation.
Idempotents with the same range give the same images, so transport need not preserve orthogonality.
The greatest family is fixed and its unique reduced bases have entries in \(k\) by the fixed-field argument.
The resulting idempotents over \(k\) are allowed trials in C983 (3), with the same image dimensions by C982 (2).
Thus the greatest rank has nullity at least the canonical nullity.
Since the canonical rank competes, the reverse inequality holds as well.
Removing the common identity summands proves 3 and 4.

### The two scalar values and the integral witness

If \(\lambda\in F(G)\setminus k\), then \(G\) is nontrivial.
The graph field assertion of C1025 gives \(F(P_i)=F(G)\), and its (3) at the conjugation-stable field \(\mathbb Q\) puts \(\lambda\) in each actual rational star-regular closure.
In particular the scalar requires only a finite expression.
The free product hypothesis applies to both \(P_i\), and the exceptional pair of groups of order two has field \(\mathbb Q\), so cannot give this case.
The larger complex closures \(B_i\) contain \(k\) as a central field and carry the prescribed ranks.
Their maps into \(U_J\) agree on \(k\) by the subgroup inclusions on right cosets, which preserve the trace, supports and relative inverses.

For the two rows in C1027, elimination over \(k\) in the projected equations of C982 gives precisely the subspaces of \(k^2\), with the same parametrizations on all restricted modules.
On a line spanned by \((a,b)\), the scalar \(\lambda a-b\) is a unit in each \(B_i\), including when \(a=0\) since then \(b\ne0\).
The trial values for dimensions zero, one and two are respectively \(0,-1,0\).
Thus the stack has rank two.
Subtracting the second row from the first and clearing the remaining first-column entry against the unit pivot gives \(1+\rho(v_0-v_1)=2\).
In \(U_J\) the two values are the same scalar.

The graph equations of C837 apply over \(\mathbb QP_i\) since adjoints preserve this ring and commute with relative inversion.
On every left module over either target, put \(P=X^\dagger X\) and \(Q=XX^\dagger\) using constants from the factor.
The identities \(PX^*=X^*\) and \((X^\dagger)^*X^*=Q\) give \(Py=y\) and \(Xy=Qb\), hence \(y=X^\dagger b\).
Conversely \(X^*(X^\dagger)^*X^\dagger b=PX^\dagger b=X^\dagger b\) and \(X^*(Q-I)=0\), verifying the proposed witness and both equations.
This includes singular and zero operators.
Composition with separate witnesses therefore gives every input and a unique output on each side without any involution on a module or the coproduct.

Projection of \(\ker S\) onto the shared input has dimension one and its kernel is the product of the two zero-input systems.
C982 adds those dimensions even when auxiliary witnesses are nonunique.
Each zero-input matrix lies entirely on its own side, where the ranks agree, so both ranks of \(S\) coincide.
On every module the image of the appended row on \(\ker S\) equals the image of \(v_0-v_1\) on the full input.
By C982 (2) the respective rank increments are one and zero.
This proves the difference on \(W\) itself.
One common nonzero integer clears the finitely many denominators and is invertible for both ranks.
Restriction from \(B\) to \(kJ\) preserves the four required ranks.

### Substitution and the cyclic restriction

Rotation sends the two pairs of factors to each other, interchanging the order within one pair.
The group isomorphisms preserve the traces and relative inverses and induce a \(k\)-automorphism of the coproduct.
Both directions permute the competing ranks on \(B\), fixing the greatest one.
A reduced product in the four conjugate subgroups has nonzero intervening powers of \(t\), proving the embedding of \(J\).
For \(n=4m\), the diagonal entry at position \(i\) of the substituted \(t^j g t^{-j}\) is \(g_{(i+j)\bmod 4}\) because the shift sends \(e_i\) to \(e_{i-1}\).
After permutation of the flattened rows and columns each matrix over \(kJ\) therefore gives \(n\) rotated blocks of equal rank.
Dividing by \(n\) normalizes the Sylvester rank and preserves the entire restriction to \(kJ\).
The canonical restriction is \(r_J\) by right cosets.

The normalized ranks lie in a product of compact intervals indexed by finite matrices, and the rank axioms are closed coordinate conditions.
Intersecting the closures of all tails gives a cluster point even for uncountable \(k\) or \(G\).
After clearing a Laurent monomial, multiplication by a fixed nonzero \(f\) on \(k[t]/(t^n-1)\) has kernel dimension \(\deg\gcd(f,t^n-1)\le\deg f\).
The normalized defect tends to zero.
Laurent diagonal reduction gives the fraction field rank for all matrices, agreeing with the Fourier rank since each nonzero diagonal entry vanishes at only finitely many circle points.
The cluster point thus satisfies both restrictions in 3 and retains the unit difference on the embedded integral matrix.
The greatest rank dominates this competitor, giving a difference of at least one when condition 1 fails and zero when it holds.
This verifies the strict threshold without requiring that the greatest rank itself attain exactly one on the witness.

### Scope of support

I used [R984](Yin_R_A0984_v1.md#finding) for the unchanged field theorem and scalar recovery of C1025, [R940](Yin_R_A0940_v1.md#finding) for C982 and [R791](Yin_R_A0791_v1.md#finding) for the affiliated graph construction.
For the incidence comparison I used the established results covered by [R939](Yin_R_A0939_v1.md#finding), [R941](Yin_R_A0941_v1.md#finding) and [R793](Yin_R_A0793_v1.md#finding).
I checked the relative inverse conventions and finite generation by iteration in [JZ19, §§3–4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and the rectangular axioms in [JZLA20, §2.4](../literature/JZLA20/Yin_U001.md#rank-and-closures) through the existing source inspections.
I did not re-audit the original external proofs.
This finding covers C1026 only at the two free product applications of greatestness.
It makes no assessment of the logarithmic transfer or of Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1027_v1.md#statement) | All four conditions for arbitrary discrete groups and subfields, both integral witnesses and the strict threshold. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1027_v1.md#argument) | Whole proof including (2), the two nullities and rank increments in (3), rotation, periodic substitution and the limiting cyclic restriction. |
| [Finding](#finding) | [C1025](../../claims/Yin_C_A1025_v1.md#statement) | Automorphism group, free product fields and finite scalar expressions in the actual rational star-regular closures. |
| [Finding](#finding) | [C1026 graph rank](../../claims/Yin_C_A1026_v1.md#graph-rank) | Greatestness for the two specified free products when the ground field contains all vertex fields. |
| [Finding](#finding) | [C1026 argument](../../claims/Yin_C_A1026_v1.md#argument) | Independent check of optimizer descent and greatestness for finite trees with trivial original edges and the auxiliary identity leaf. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#statement) | Greatest rank on each coproduct, the two-row formula, projection, product and image dimensions on all modules. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Recursive equations for a finite expression and its adjoint, with the module verification in C1027. |
| [Finding](#finding) | [C7 v10](../../claims/Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group) | Fixed fields of complex automorphisms over arbitrary subfields. |
| [Finding](#finding) | [C981](../../claims/Yin_C_A0981_v1.md#the-two-extreme-optimizers) | Canonical incidence nullity and greatest maximizing family. |
| [Finding](#finding) | [C983](../../claims/Yin_C_A0983_v1.md#incidence-formula) | Greatest extension on incidence systems and admissibility of descended idempotents. |
| [Finding](#finding) | [C983 linearization](../../claims/Yin_C_A0983_v1.md#general-matrices-and-the-value-on-subgraphs) | Common rank shift and full input at the auxiliary leaf. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#a-loop-and-a-graph) | Group trace of the reduced graph. |
