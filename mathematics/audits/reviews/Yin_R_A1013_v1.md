---
author: Yin
---

# Independent review of lifting finite-rank cycles through the scalar diagonal

## Finding

At 2026-12-20T22:58 UTC I completed the initial independent review for Yin of the [statement](../../claims/Yin_C_A1054_v1.md#statement) and [argument](../../claims/Yin_C_A1054_v1.md#argument) registered at [2026-12-20T22:55 UTC](../../claims/Yin_C_A1054_v1.md#decision-initial).
I worked in a separate context and had no part in developing the proof.
I received the fixed claim, the applicable rules and human scope, access to the named inputs and their dependencies, and the relevant Task contracts.
I examined the claim and its inputs without proposer discussion, author defenses or prior findings on this claim.
I used the earlier reviews of dependencies only at the unchanged interfaces identified below.

**Mathematical finding.**
The argument establishes (1)–(4) and the dimension and lifting assertions for every discrete group and generating set as stated.
The source qualification concerning star-subrings below holds in both applications.

### Exactness and the sign

Telescoping gives the product relation and \(-D_s(vs^{-1}\otimes s^{-1}w)\) gives the inverse relation.
Finite words suffice even for infinite \(S\).
Taking the cokernel thus imposes precisely rational group-ring balancing, and quotienting by \(I\) imposes complex balancing as well.
The map \(a\otimes b\mapsto b\,da\) obeys the product rule via multiplication \(B\to\mathbb C\).
On \(I\) it kills \(I^2\) and sends the generating difference \(c\otimes1-1\otimes c\) to \(dc\).
The inverse follows from the derivation rule for these differences modulo \(I^2\).

The two complex bases give one copy of \(B\) for each pair of basis elements, so the first-order identification applies to \(V\) and its direct sum over \(S\).
Consequently \(\Omega\otimes_{\mathbb C}P\) identifies with \(IV/(I^2V+D(\bigoplus_s IV))\).
The negative boundary of a lift gives a well-defined class there, zero exactly when adding a tuple in \(\bigoplus_s IV\) makes that lift a cycle modulo \(I^2\).
The map to \(IN/I^2N\) is onto and changing a representative in \(N\) by an element of \(IN\) changes the product by an element of \(I^2N\).
If \(y\in IV\) maps to zero then \(y=-Dt\bmod I^2V\) for a finite tuple \(t\), and reducing \(t\) modulo \(I\) gives the required cycle.
All actions on the outside commute with \(D\) and the scalar actions.

For finite coefficient spans \(E,L\), the two expressions for the additional identity term put it in \((U\otimes L)\cap(E\otimes U)=E\otimes L\) over \(\mathbb C\).
Independence gives the two matrix equations by comparing the \(w_j\) and the \(v_i\) separately.
In the reverse direction those equations suffice even for dependent lists.
With coefficients lifted on the left, the terms with \(v_i s_a\) in the negative boundary vanish by columns.
Subtracting the zero sum by rows leaves \(c^a_{ij}\otimes1-1\otimes c^a_{ij}\) acting on \(v_i\otimes s_a w_j\), giving the positive sign in (4).
The extra identity label has zero boundary even if the marking already contains the identity.

### The two bounds

For \(k=\mathbb Q,\mathbb C\) take the target of [Jaikin-Zapirain, Proposition 6.1](../literature/JZ19/Yin_U001.md#epic-rank-linearization) to be \(R_k(G)\).
By minimality this ring is its own star-regular closure of \(kG\).
In the reviewed wording “unital subrings” must be understood as unital star-subrings, as required by the proposition.
Both fields are conjugation-stable and group inversion preserves \(G\), so both inclusions meet it.
The equality \(r\otimes1=1\otimes r\) maps from that tensor square into \(U\otimes_{kG}U\) without any injectivity requirement.
Outer multiplication gives balancing, hence in the rational case every scalar in \(R_{\mathbb Q}(G)\) gives a difference killing \(N\).
Exactness gives the lower inclusion for the entire tensor product with \(P\).

By [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns), the kernel projections \(Q=I-XX^\dagger\) and \(P_X=I-X^\dagger X\) have entries in the actual complex regular closure.
The equations imply \(vQ=v\) and \(P_Xw=w\) on affiliated entries.
After substitution, moving the entries of \(Q\) from right multiplication on the first tensor factor to left multiplication on the second gives precisely \(QX'P_X\).
Here \(\mathbb QG\otimes_{\mathbb Q}\mathbb C\) identifies with \(\mathbb CG\) on the group basis.
Thus [C1048, (2)](../../claims/Yin_C_A1048_v1.md#coefficient-fields-and-derivations) kills this compression for each derivation vanishing on \(F(G)\), without imposing adjoint compatibility.
These derivations are the full annihilator of \(W\).
Testing the finitely many \(P\)-coordinates against them proves the upper inclusion.

For a nontrivial free product [C1025, (3)](../../claims/Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group) with \(k=\mathbb Q\) identifies the two bounding scalar spaces.
For \(J=G*\mathbb F_2\) the same equality gives \(F(J)=R_{\mathbb Q}(J)\cap\mathbb C=F(G)\), also for trivial \(G\) since \(\mathbb F_2=\mathbb Z*\mathbb Z\).
Taking the quotient in (1) therefore gives the stated tensor product with \(P\) formed on \(J\).

### The trace and the given marking

The [finite-rank identification in C131](../../claims/Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank) holds here directly.
The functional \(\xi\mapsto\tau(w\xi)=\langle\xi,w^*\rangle\) parametrizes the continuous dual linearly and bijectively.
Expanding a bounded finite-rank operator in a basis of its range gives the inverse tensor identification.
Trace cyclicity gives \(\tau(w\xi s)=\tau(sw\xi)\), so \(D_s\) corresponds to \([\rho_s,T_s]\) in this order.
This uses only finite support in the marking.
Products \(v_i s_a w_j\) lie in \(L^1(M)\) by the two \(L^2\) bounds, so after multiplication (4) lies canonically in \(\Omega\otimes_{\mathbb C}L^1(M)\).
No trace on all of \(U\) is used.

Writing \(v_i=\eta_i^*\) gives exactly the first-slot-linear kernel pairing of [C1048, (4)](../../claims/Yin_C_A1048_v1.md#recovering-the-differentials).
The generators together with their inverses generate the rational algebra, so those finite pencils suffice.
For the inverse-letter substitution the appended column and row solve the auxiliary equations since \(D'\) is diagonal unitary.
The two remaining equations reduce to the Schur complement equations.
Both lifts stay in \(L^2\).
On the lifted pair the coefficient variation is
\[
 v\bigl(\delta A-(\delta B)(D')^{-1}C\bigr)w
 =v\,\delta\bigl(A-B(D')^{-1}C\bigr)w
\]
for every scalar derivation, as the bottom blocks are fixed.
Thus the paired differentials agree, including for repeated coefficients, and the dependent-list formula realizes each value using only the original marks.
Linearity gives the full span on \(G\).

If every \(Z_H\)-cycle lifts then (3) forces \(W=0\), equivalent by the dimension formula to algebraicity of \(F(G)\) over \(\mathbb Q\).
Conversely \(W=0\) kills all of \(\Phi\) by (2), giving lifts for all of \(Z\), hence for \(Z_H\).
The lifts may use affiliated factors.
For a single cycle the criterion is vanishing of the full class in (1).

### Sources and limits

I checked [The Stacks Project, Commutative Algebra](../literature/The26b/readme.md#yin-on-scalar-differentials), revision `ed88ff78`, Definitions 131.1–2 and Lemma 131.3 on pp. 328–329, and Proposition 6.1 with its tensor argument on pp. 491–492 of the JZ19 journal edition.
These supply the universal property and multiplication isomorphism at the stated hypotheses.
I found no unresolved source dependency.
I checked the cited project arguments at their uses and relied on [R791](Yin_R_A0791_v1.md#finding), [R984](Yin_R_A0984_v1.md#finding) and [R1007](Yin_R_A1007_v1.md#finding) for unchanged coverage of matrix inverses, the group fields and the coefficient tests.
I did not re-audit their full supporting chains.
This review makes no rank-lattice or Task completion determination.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1054_v1.md#statement) | Both tensor quotients, the exact sequence and individual lifting criterion, image bounds, free products, finite-rank interpretation, trace image, dimension and universal lifting equivalences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1054_v1.md#argument) | Whole argument including both signs, finite support and dependent factors, both regular closures, compression and algebraic separation, integrability and inverse-letter elimination at the given marking. |
