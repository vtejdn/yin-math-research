---
author: Yin
---

# Independent review of the common quotient for stabilizers in a free factor

## Finding

At 2026-12-31T07:38 UTC, an isolated agent who took no part in developing the proof checked the whole statement and argument of [C2697 v1](../../claims/Yin_C_A2697_v1.md#statement).
The agent received the fixed mathematical texts listed below and the review instructions, with no development discussion, author defenses or prior findings.
I find the argument valid for the stated class, including the general finite-set hypothesis and both special cases.
I checked the uses of the three earlier results at their stated interfaces without reauditing their full dependency chains.

In the first completion let \(X\) denote the finite set of retained cosets and write a labelled permutation as a permutation \(\sigma\) of \(X\) with labels \(m_x\).
Following it by \((\tau,n)\) gives permutation \(\tau\circ\sigma\) and labels \(m_x n_{\sigma(x)}\).
This associative law gives an inverse with label \(m_x^{-1}\) at \(\sigma(x)\) and a normal subgroup of labels \(M^X\) of finite index, hence an amenable group.
The right coset equality puts \(r_x s r_y^{-1}\) in \(H\).
Along retained paths these elements telescope in path order, including inverse steps.
Every \(h\in H\) has a spelling by the retained loops and their inverses, so the root stays fixed and the label there is \(\rho(h)\).
Thus the kernel on \(H\) lies in \(\ker\rho\), precisely the direction needed to descend the action.

For the second completion a path between the specified pairs would spell \(w\in J\) with \(wg^{-1}\in H\), forcing \(g\in HJ\).
If the common multiplicity of full vectors is \(m\), each pattern on \(D\) and its transported pattern on \(R\) occur \(m2^{|Y|-|D|}\) times apiece.
The old edges match within these classes by component invariance.
Completing the bijections preserves the equality of bits also on reverse steps.
Only \(X\) needs completion, since words for \(J\) concatenate loops in the original \(Y\).
With the right action, \(H\) fixes \(x_0\) before \(J\) acts, so every product in \(HJ\) ends with bit one at \(y_0\), whereas \(g\) ends with bit zero.
Both constructions allow trivial subgroups and an infinite basis, since unused letters can act identically.
Right multiplication by \(a^{-1}\) reduces the double coset test to the product with the finitely generated conjugate \(aJa^{-1}\).

For ordered pairs with the same types, if \(a'^{-1}b'=h_i a^{-1}b h_j\), then \(a'h_i a^{-1}\) sends the first pair to the second.
Thus invariance separates edges from nonedges already in \(P\), including for \(i=j\).
Distinct sites in one orbit require \(a^{-1}b\notin H_i\).
In a reduced word containing \(U\), preserving the nonidentity internal \(F\)-syllables prevents mergers of \(U\)-syllables.
The two ends may disappear independently, exactly as allowed by the cosets \(H_i r_0\) and \(r_t H_j\).
Their inequalities, internal inequalities and the exclusions for words entirely in \(F\) need only finitely many finite quotient tests together.
No quotient of \(U\) is needed.

For each finite test the joint image \(M_*\) is amenable and projects onto the separating image of \(F\).
Consequently \(U*M_*\) retains the exclusions and the common kernel \(N\) gives the same quotient for \(P/N\) and \(P/(NN)\).
Each stabilizer image lies in \(M_*\), and \(\beta_i(\bar h)=\rho_i(h)\) is well defined for every \(h\in H_i\).
This gives C2696 (1) on the entire site group with injectivity required only on the chosen finite set.
The identity map works for amenable image.
For a finitely generated residually finite site group the bounded-index intersection is characteristic and finite index by the finite permutation count, so its separating quotient carries the full induced action with finite image.

Finite separation gives regular permutation tests for \(F\), and the finite union of the boundary errors for successive left translations gives the Følner tests for \(M_*\).
Adding sofic groups and taking edgeless graph products therefore supplies both position groups in the enlarged class.
C2696 applies simultaneously to finite lists with repetitions and unchanged entries.
Its bound zero uses the summed regular trace with zero omitted and covers both questions, including fixed templates, on these groups only.
The argument does not decide either question for arbitrary discrete groups or for all torsion-free groups.

**Source scope.**
I recognize the two-subgroup separation statement as the two-factor case of the Ribes–Zalesskii product theorem.
The local proof establishes it directly.
The inspected argument supplies no primary locator for that attribution, which remains to be checked separately against the literature.
I did not inspect external sources or certify bibliographic completeness.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2697 statement](../../claims/Yin_C_A2697_v1.md#statement) | All graph, group, transport and finite-list hypotheses, both special cases and conclusions. |
| [Finding](#finding) | [C2697 argument](../../claims/Yin_C_A2697_v1.md#argument) | Whole proof, including both finite completions, normal forms, the joint quotient and site actions. |
| [Finding](#finding) | [C2586 statement](../../claims/Yin_C_A2586_v1.md#statement) | Product condition (1) on separate shifts and the graph product and sofic operations. |
| [Finding](#finding) | [C2694 closure](../../claims/Yin_C_A2694_v1.md#closure-under-graph-actions) | Preliminary class enlargement with repetitions. |
| [Finding](#finding) | [C2696 conventions](../../claims/Yin_C_A2696_v1.md#graph-and-transport-data) | Graph action, stabilizers, transports and semidirect product. |
| [Finding](#finding) | [C2696 finite test](../../claims/Yin_C_A2696_v1.md#the-finite-test) | All three requirements, simultaneous adjunction and sign (2). |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted zero and the two restricted lower bounds only. |
