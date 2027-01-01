---
author: Yin
---

# Independent review of the shear character obstruction in C2892 v1

## Finding

At 2027-01-01T07:58 UTC an isolated agent for Yin independently checked the entire statement and argument of C2892 v1.
The reviewer had no part in proof development and received the fixed claim, the contract and the mathematical inputs below without development discussion or prior findings on the claim.
The argument establishes both restriction bounds, the real dimension bound and the exclusions for the specified overgroups.

### The label and the derivative

Conjugating by \(U\) gives the indicated \(C'=I-T^2\) over \(\mathbb ZE\).
Thus \(T\) commutes with \(C'\), and left and right multiplication by \(C'\) preserve each double coset separately.
At augmentation the symmetric matrix in the two halves has rows \((1,-1)\) and \((-1,2)\).
Both the normalized column defining \(P\) and its eigenvalue \(h^2\) follow from \(h^2=h+1\).
Every augmented component preserves this eigenspace and its orthogonal complement.
If all the lower left columns \(u\) vanished, the sum would act by a real scalar on \(P e_s\) whose square was \(1-h^2<0\).
Thus one component with \(u\ne0\) can be fixed before choosing any matched pair of characters.

For two expressions of one label, the difference in the two left character values is \(\chi(c'^{-1}c)=\psi(d''(d')^{-1})\), exactly the compensating difference on the right.
The resulting finite sum differentiates termwise without extending either character to \(G\).
In C2532 the pair terms in \(F\) have vanishing derivative by inversion symmetry, while \(R\) and \(N\) evaluate to identities.
At zero only the factors \(g_{\nu,j}-1\) contribute to the derivative of the shear, giving its row and the negative transpose in the Gram derivative after removing \(i\).
The unnormalized column maps to \((h^2,-h)^{\mathsf T}\), so the two derivatives of the outer factors each contribute \(-h\) and the middle derivatives have weights \(h^4,h^2\).
Division by \(1+h^2\) gives (3).
In the compression of (2) the two terms in \(X'(0)\) coincide, and the reducing eigenspace gives (4) with the stated signs.

Write \(M=r_g^{-1}(l_g V)\).
The lower right block of (4) forces \(w(\psi)=0\) for any match with \(\chi\in V_0\).
Subtracting a right character in \(V_0\) therefore gives \(r_g^{-1}(r_g V_0+l_g V_0)=V_0\).
The other preimage is \(V_0+M\).
A row with \(u_i\ne0\) puts \(w(M)\) in the real span of \(b\), including the zero case.
On a nonzero such line one nonzero coordinate is injective and takes \(w(M)\) into \(\mathbb Q(\sqrt5)\).
The two quotient dimensions are consequently \(d\) and \(d-\dim_{\mathbb Q}w(M)\ge d-2\).
For \(g\in E\) all characters match themselves, giving the asserted exclusion whenever the real span has dimension at least two.
The selection of this component is independent of the label test in C2889.

### Attachments and the singleton test

The two shear lists extend freely to rational characters by taking zero on \(D_*\) and the remaining generators, even for coincident tensor markings.
Since \(-2h\) and \(4h+3\) are rationally independent, the dimensions are \(2(m-1)\) over the rationals and \(m-1\) after taking the real span.
Here \(s>15\), so (1) requires a label outside \(E\) with right restriction rank at least \(2(m-1)\).

In C561 (4) the list stays free after killing \(Q\), so the projection is injective on the edge group and every conjugate of it inside \(A\).
Its kernel contains \(Q\).
This excludes a nontrivial intersection along the first edge out of \(A\), while inside \(A\) free product reduction gives malnormality of \(Q\).
At an intermediate vertex of type \(J\) on a path between distinct central vertices, the two path edges project to the same edge of the defining graph and correspond to distinct cosets of the same \(Q\).
Their stabilizers have trivial intersection, proving malnormality of \(E\) in \(G_0\).

For \(g\) outside \(G_0\) in the HNN extension, \(g^{-1}L_g g\) fixes the first edge from \(G_0\) toward \(g^{-1}G_0\).
Its edge stabilizer is \(k B k^{-1}\) for one of the two associated groups and \(k\in G_0\).
A nontrivial intersection forces \(k\in E\).
The restriction then factors through \(\operatorname{Hom}(k B k^{-1},\mathbb Q)\) before restriction to the possibly smaller intersection, so the strict dimension hypothesis suffices.
A trivial intersection gives rank zero.
Both possible base groups for the last C561 construction are finitely generated, since the tensor markings generate \(D_*\), the input and \(J\) have finite markings and an HNN extension adds one generator.
Malnormality of the entire previous group excludes every new label there.
All edge maps are injective, and the tree actions without inversions preserve torsion-freeness by the finite orbit center argument.

Retractions onto the four pair generators or four selected shear generators give the two free groups of rank four, below the strict bound.
With \(x\) conjugating the latter onto the former, \(F\le E\cap xK_s x^{-1}\).
The indices in C2889 are one since \(q_0(F)=Q_0\), and every pair fixes \([x]_*\), so the unit point mass has walk norm one after every power.
This tests only a proposed singleton support.

### Source coverage and limits

The cited input constructions and orbit definitions support the uses above.
The normal form and coset tree inputs recorded in C377 v3 and v5 cover these graphs with arbitrary associated subgroups, including both orientations of the HNN edge.
No missing mathematical input or attribution was identified at this scope.
The review takes the specified upstream results as given and checks their applicability without reauditing the original DW13 source or the upstream proofs in full.
It gives no general realization verdict or completion finding for either lower-bound question of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2892 v1 statement](../../claims/Yin_C_A2892_v1.md#statement) | All hypotheses, bounds, attachments and singleton assertion. |
| [Finding](#finding) | [C2892 v1 argument](../../claims/Yin_C_A2892_v1.md#argument) | Whole proof, including both restriction dimensions, tree intersections and the HNN example. |
| [Finding](#finding) | [C2532 v2 statement](../../claims/Yin_C_A2532_v2.md#statement) | Embeddings, matrix and real predecessor equation. |
| [Finding](#finding) | [C2532 v2 argument](../../claims/Yin_C_A2532_v2.md#argument) | Tensor block, pair factor, lower blocks, shear and conjugation by \(U\). |
| [Finding](#finding) | [C2889 v1 statement](../../claims/Yin_C_A2889_v1.md#statement) | Placements, quotients, \(K_s\), indices and walk. |
| [Finding](#finding) | [C2889 v1 argument](../../claims/Yin_C_A2889_v1.md#argument) | Component commutation, orbit stabilizers and singleton comparison. |
| [Finding](#finding) | [C561 v1 statement](../../claims/Yin_C_A0561_v1.md#statement) | Finite marking, embedding and finite subgroups. |
| [Finding](#finding) | [C561 v1 argument](../../claims/Yin_C_A0561_v1.md#argument) | Construction (4) and edge injectivity after projection. |
| [Finding](#finding) | [C377 v3 normal forms](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Amalgam and HNN vertex injections. |
| [Finding](#finding) | [C377 v5 tree interfaces](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Cosets, stabilizers and actions without inversions for the indicated graphs. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only. |
