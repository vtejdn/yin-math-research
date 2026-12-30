---
author: Yin
---
# Finite strings with doubled Gram matrices and growing width

## Finding

At 2026-12-30T10:38 UTC a separate agent who took no part in developing the proof independently checked the entire statement and argument of [C2533 v1](../../claims/Yin_C_A2533_v1.md#statement).
This initial review used the fixed mathematical texts listed below and the applicable rules, without development discussions, author defenses or prior findings.
I found the argument valid for every \(n\ge2\), including the single-embedding option without (2) and the integral signed variation with a changed last link.

### Input and change of coordinates

For the indicator of the first unit interval, C1222 gives a logarithmic loss asymptotic to \(DL\) at size \(l=O(DL^{1-\eta})\).
Taking the Gram doubles the loss.
In C2013 at modulus \(M\) and \(\delta=1\) both kernel terms vanish, the rank is \(l\) and the added cost is \(O_M(l+\log(2l))\).
This permits the required strict inequality for each fixed modulus, even when the modulus is chosen after \(n\).
The finite direct power in C2013 makes the product finitely presented and torsion-free, so parts 1 and 3 of C561 give the required two-generator group.
Right cosets preserve the regular laws.
The scalar in \(B'\) has a geometric inverse and costs at most \(\log(1+2M)\).
The two block shears cost zero by C513, giving \(\mathcal P(B_c)<-r\) also at \(r=1\).

The four distinct labels of each translated difference give both generators by taking quotients.
Disjointness makes row zero detect each nonzero-index component of a common kernel vector of the nonidentity coefficients, and the adjoint entries then detect its remaining component.
For the regular kernel of \(H_c-I\), \(Lu=0\) removes \(L^*Lu\) and the identity component of \(B'\) forces \(L_1^*v=0\).
For every infinite-order label \(s\), both \(1-s\) and its adjoint are injective.
This kills \(v\), the middle component by the positive multiple of \((1-a)^*(1-a)\), the two triangular components in reverse order and finally the identity component by \(L_1\).

In the signed embedding, successive distinct indices leave a nonidentity \(Q\) syllable, and a separating \(P\) syllable survives as well.
The diagonal conjugation by \(V_t\) therefore realizes the indicated copies before the common change by \(W\Delta\).
Finite free products and finite direct products preserve finite presentability and torsion-freeness here.
Restriction to each free factor proves the representation assertions where required.
The two outer \(P\) syllables of an edge label specify its endpoints even when one syllable is absent.
The resulting matrix units and their adjoints connect all coordinates since each of the first \(h-1\) bits and the spare can be changed individually in two steps.
For the signed choice, killing \(P\) and all but one original factor leaves, after undoing \(W\), precisely one \(H_c\) and the other identity blocks.
The kernel at one on finite columns thus has odd free rank \((2^h-1)(d+1)\).
A similarity would descend under this ring map and split the kernel into two isomorphic summands.
Tensoring that isomorphism with the trivial left module preserves the direct sum and contradicts odd dimension, without any exactness assumption on tensoring.

### Recursion, integrality and support

At each step the unused bit carries two identical copies of \(X_j\).
Multiplication in (7) cancels the off-diagonal terms because \(X_j-X_j^2\) commutes with \(X_j\), and in (8) centrality gives the same square.
The diagonal traces cancel and the commuting factors of the positive invertible Gram product are invertible, also in the separate augmented calculation.
The final bit is unchanged by (6).
In (8) each label has odd \(z_j\) exponent since the later steps and the conjugation use none of that letter.
This remains true on using \(J_0\) throughout.
For \(M=4\) the two denominators of \(W\) cancel against \(B_c-I\), and they give at most denominator four for the signed matrices.

For (7) the difference from ordinary augmentation is divisible by four before conjugation.
The last link yields \(X_*\) at its predecessor, and \(X_*-X_*^2=I\bmod 2\) gives symmetry modulo two and propagates the same square modulo two.
At the first use of bit \(i\), conjugating its augmented block by \(F/\sqrt2\) takes half sums and differences of the two off-diagonal entries together with integral multiples of \(X_j\).
These halves are integral by the congruence, and subsequent steps use other bits.
The spare has no effect, including when \(n=2\) leaves an additional bit unused.

For (9), free reduction forces identity coefficients of the later \(A\) on both sides of a pure \(g\in J_j\setminus\{e\}\).
Replacing them by the augmentation costs a multiple of sixteen since \(M_g\) is divisible by four.
The augmented bit Gram is \(I\) or \(I-X_*\) modulo two, both invertible with first diagonal entry one.
Thus \(A_e'\) is invertible over \(\mathbb Q\).
On a row-zero edge only the matching bit string contributes to the leading parity, giving four times an odd integer on an unchanged edge and twice an odd integer on a mixed edge.
The error after conjugation is divisible by sixteen on an unchanged edge and by four on a mixed edge.
Starting at the identity endpoint, either orientation gives all of \(J_j\) by quotients, then the opposite endpoint, so connectivity supplies \(P\).
After undoing the change, every later nonidentity label \(k'\) of \(A\) occurs in a product \(gk'\) because some \(M_g A_{k'}'\ne0\) and left multiplication by \((A_e')^*\) preserves it.
This gives the next support subgroup and proves the descending induction from the last link.
Restriction to the recovered free factors now excludes sign characters on the actual support subgroups.

### Noncommutation, logarithms and scope

The next square is selfadjoint and commutes with the next \(A\) and its adjoint.
Commutation of adjacent squares would therefore imply commutation with \(D_j^\circ\) by cancellation of invertible factors.
The resulting finite identity survives killing later factors and central letters.
For any \(g\ne e\) with \(M_g\ne0\), the coefficient at \(g_jg_{j+1}^{-1}\) in \([D_j^\circ,I-(T_{j+1}^\circ)^2]\) after this projection is \(M_gM_g^*\) tensored with the invertible augmented bit Gram.
It is nonzero since the reversed product cannot yield these syllables in that order.
This also covers \(j=n-2\), when that Gram is the identity.
For the scaled signed construction \(M=b_n\) and \(b_{j+1}=b_j^2\) force \(X_j\) divisible by \(b_j^2\) and \(T_j^\circ\) divisible by \(b_j\) by descending induction.
Even \(b_0=4\) clears both denominators, and the scaled letters preserve parity and cancel in the square.

C2529 applies to the integral matrices before conjugation with positive square difference and zero summed trace.
Unitary invariance transfers the equal singular laws, so bounded multiplicativity with the doubled Gram gives the increment \(2\mathcal P(B)\) per step from terminal logarithm zero.
For the two unscaled constructions, writing \(v\) for the fixed size of \(V\) gives \(d+1=3+2rv\), hence \(r/(d+1)\ge1/(3+2v)\).
Minimal \(r\) gives \(d=O(n)\), and the row and column sums of \(W\) cost at most a factor four together in the coefficient norm.
This proves (4) with a uniform positive constant.
Neither fixed width nor a uniform bound on the coefficients of the strings follows, so the fixed-data tests and the full A0006 v2 contract remain outside this conclusion.

The cited project statements and relevant arguments supply the substantive inputs used here.
C2074 supplies the endpoint comparison and C2530 gives context for the quotient restrictions.
I found no missing substantive source for the deduction.
This review did not re-audit the underlying external proofs, the independent upstream constructions in full or the background searches.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2533 statement](../../claims/Yin_C_A2533_v1.md#statement) | All quantifiers, both choices, the single embedding, bounds and scaled variation. |
| [Finding](#finding) | [C2533 argument](../../claims/Yin_C_A2533_v1.md#argument) | Whole proof, including both support and similarity conclusions, the recursions, noncommutation and direct input use. |
| [Finding](#finding) | [C1222 statement](../../claims/Yin_C_A1222_v1.md#statement) | Equations (2)–(4) for the first unit interval on the finitely presented group. |
| [Finding](#finding) | [C2013 statement](../../claims/Yin_C_A2013_v1.md#statement) | Equations (3)–(4) for an invertible Gram at fixed modulus and parameter one. |
| [Finding](#finding) | [C561 statement](../../claims/Yin_C_A0561_v1.md#statement) | Parts 1 and 3 for the finite product and its two-generator overgroup. |
| [Finding](#finding) | [C513 logarithms](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Multiplicativity and unit shears on bounded invertibles with summed trace. |
| [Finding](#finding) | [C2529 single square](../../claims/Yin_C_A2529_v1.md#a-single-square) | Equation (1) before the common unitary conjugation. |
| [Finding](#finding) | [C2074 local realization](../../claims/Yin_C_A2074_v1.md#local-realizations-and-failures) | Doubled last link, alternative splittings and fixed-width comparison. |
| [Finding](#finding) | [C2530 statement](../../claims/Yin_C_A2530_v1.md#statement) | Comparison with quotient tests at bounded coefficient sum. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace normalization and limits of the finite constructions only. |
