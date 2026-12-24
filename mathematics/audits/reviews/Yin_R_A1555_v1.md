---
author: Yin
---
# Double cosets and coset intersections with semisimple coefficients

## Finding

At 2026-12-24T06:27 UTC I independently checked the full statement and argument of [C1595 v1 through its initial decision](../../claims/Yin_C_A1595_v1.md#decision-initial), including the group application.
I was a separate agent outside proof development and received the fixed proposal, its necessary inputs and the review instructions in isolation.
I formed this finding without prior reviews of the proposal, development discussions or defenses.

The proof of semisimplicity, injectivity in (1) and vanishing in (2) passes.
The proof of (3) and of the least coset assertion passes conditional on [C1594 v1, (1)](../../claims/Yin_C_A1594_v1.md#statement), open at its initial decision.
I checked that implication and the interfaces of the accepted inputs, without independently reviewing their proofs or assessing Task completion.

### Corner rings and resolutions

For a central idempotent \(e\), the element \(e(1-e^*)\) times its adjoint is zero, so properness gives \(e=ee^*=e^*\).
The range projection construction in [C822](../../claims/Yin_C_A0822_v1.md#recovering-the-full-regular-image) turns a nonzero proper subideal of a minimal projection's right ideal into a smaller nonzero projection, which proves primitivity.
In (4) conjugation need only carry a primitive idempotent to a primitive idempotent.
The map \(c\mapsto vcw\) on the \(b\)-corner has inverse \(d\mapsto wdv\) and takes the label \(j\) to \(qjq^{-1}\).
It transports the coefficient division ring, every cyclic quotient test and its subgroup division rings together.
Adjoints preserve the generated corner division ring because they preserve its generators and take inverses to inverses of adjoints.
Thus each product of orbit matrix rings is closed under adjoints even for nonunitary equivalences.
Its matrix rings are regular by semisimplicity and have proper involution by positive definiteness, so C822 gives the required relative inverses.
In the reverse direction, adjoining \(1-a\) to a corner unit realizes its inversion inside the full ring.
This proves equality with \(V_H\) and also justifies conjugating the closure by an arbitrary homogeneous unit.

For each row, left freeness of \(aR_H\) preserves exactness of the resolution and the right summand \(aR_H\subseteq R_H\) gives projective terms.
The column identification then gives (5) without any flatness hypothesis on \(V_J\).
In a common orbit the equality \((xc)w=(xw)(vcw)\) identifies its right action, and multiplication followed by \(w\) gives exactly the degree-zero product for \(L_a\cap H\) and \(L_a\cap qJq^{-1}\) in \(D_a\).
The stabilizer \(L_a\) is locally indicable, so [C1432, (1)](../../claims/Yin_C_A1432_v1.md#multiplication-in-the-locally-indicable-case) applies in all degrees required.
Other orbit pairs have zero middle module.
The cosets \(hgJ\) for distinct \(hK_g\) are disjoint, giving the direct sum before changing the balancing ring.
For a unit \(d\) used in generating \(V_{K_g}\), applying its balancing identity to \(xd^{-1},d^{-1}y\) gives the identity for \(d^{-1}\).
Both actions exist by inclusion and conjugation, so this change imposes no further relations.

### Cosets and the group application

Changing the representative of \(xH\) changes \(u_x\) by a right unit of \(R_H\).
In (6) fix the same \(q,v,w\) throughout the family.
When \(r\in xH\cap qL_b\), the maps given by \(s,t\) identify the entry with \(D_{b,H}\), and \(sD_{b,H}w=(sw)(vD_{b,H}w)\).
The translated label set is \(rq^{-1}(L_a\cap qHq^{-1})\), exactly the coset of this product.
An empty label set forces a zero entry by the orbit splitting.
The set operation \(C\mapsto(C\cap qL_b)q^{-1}\) commutes with arbitrary nonempty intersections.
The fixed entry isomorphism therefore allows C1594 (1) even for an infinite family with empty total intersection.
The finite diagonal decomposition and the bimodule property recover the entire intersection.
For \(0\ne y\in V\) the family of all cosets carrying \(y\) contains \(Q\), and (3) forces its intersection \(xH\) to be nonempty.
A finite expression for \(u_x^{-1}y\) uses only finitely many labels in \(H\).
If these generate \(H_0\), then \(xH_0\) carries \(y\), forcing \(H_0=H\) by minimality.

For the given unital conjugation-stable \(k\), the denominator hypothesis is exactly the finiteness required by [C1436, (3)](../../claims/Yin_C_A1436_v1.md#statement).
It supplies the embedded crossed product and the generated Hughes-free corners.
The [affiliated subgroup inclusions used there](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) preserve the relative inverse equations, hence each preimage closure contains the kernel closure and the lifts.
Those generators already contain the preimage group ring, giving the reverse inclusion.

### Source scope

The internal results supply the asserted interfaces.
The cyclic tests agree with the [Hughes-free definition in JZLA20, Sections 1.1 and 3.3](../literature/JZLA20/Yin_U001.md#hughes-free) used by C1436.
The initial C1595 statement should link that definition directly at its Hughes-free hypothesis.
This is a citation correction only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1595 statement](../../claims/Yin_C_A1595_v1.md#statement) | All hypotheses and conclusions, including arbitrary subgroups, infinite intersections and the finite denominator application. |
| [Finding](#finding) | [C1595 argument](../../claims/Yin_C_A1595_v1.md#argument) | Entire proof through the initial decision, with (3) and the least coset conclusion conditional on C1594 (1). |
| [Finding](#finding) | [C1436](../../claims/Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Orbit coordinates, actual crossed product and generated division corners in the group application. |
| [Finding](#finding) | [C822](../../claims/Yin_C_A0822_v1.md#decision-reviewed-central-descent) | Relative inverses in regular adjoint-closed subrings, including the matrix application. |
| [Finding](#finding) | [C1432](../../claims/Yin_C_A1432_v1.md#decision-reviewed-double-cosets) | Stabilizer multiplication, positive Tor and splitting the middle factor. |
| [Finding](#finding) | [C1594](../../claims/Yin_C_A1594_v1.md#decision-initial) | Statement (1) assumed for the generated Hughes-free ring of each stabilizer. |
