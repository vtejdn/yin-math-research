---
author: Yin
---

# Independent review of short trace prescriptions by permutation graphs with phases

## Finding

At 2027-01-01T00:25 UTC an isolated agent for Yin independently checked the entire statement and argument of C2855 v1 and found them valid.
The reviewer had no role in developing the proof and received its fixed mathematical text without prior findings, assessments or proposer discussion.
The only supplied proof input was the bounded polynomial calculation in C468 v1.
The [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) served only to distinguish the scope of the conclusion.

**Short walks and conjugacy.**
Removing the outside letters of a conjugation either cancels them in cyclic reduction or moves an end letter of the cyclic word to the other end.
Iterating gives the rotation criterion.
For a rotation of the inverse, the reflection \(j\mapsto c-j\) would either fix a letter or, for even length and odd \(c\), exchange \((c-1)/2\) and its successor.
Both possibilities contradict cyclic reduction.
The cycle gives partial permutations because two incoming or two outgoing edges of the same label would force adjacent inverse letters.
There are equally many missing slots of each kind for that label.

Every prefix of a reduced word of length at most \(2R+2\) stays in the auxiliary ball, including a negative step by reversal of a specified positive edge.
Thus each such nonempty word represents a nonidentity permutation, which acts without fixed points on the generated group by right multiplication.
The edge exchange fills precisely the missing slots and preserves all degrees in the copy.
A short excursion returning to the same endpoint would contain a reduced closed path of positive length, since a zero-length interior gives an immediate reversal.
An excursion between endpoints has interior length at most \(R-2\).
Restoring the deleted edge closes that path without cancellation by uniqueness of the labeled slots, contradicting the same length exclusion.
This reasoning also permits coincident attachment vertices on the original cycle.
The remaining cyclically reduced walks must continue in one direction on the cycle, including for a loop or two parallel edges.

**Phases and mixture.**
One circuit uses each cycle variable with exponent \(1\) or \(-1\), even for a proper power of a shorter word.
Under the indicated density, between \(1/2\) and \(3/2\), character orthogonality leaves just the two nonconstant moments of orders \(1,-1\), with values \(c,\bar c\).
The rotation criterion excludes reverse starts spelling \(w\).
Counting matching starts gives \(m_wc/n_w\), and traciality extends the computation to words with conjugating tails.
For target \(b_w\) the choice \(c=l n_w b_w/m_w\) obeys \(|c|\le1/4\) at the stated radius.
In (2) one may take \(\epsilon=\eta/(2(1+\eta))\), since the ratio \(\epsilon/(1/2-\epsilon)\) is then \(\eta\).
The identity retains trace one and the regular summand bounds the trace of \(a^*a\) below by half the squared coefficient norm.

**Inverse moments.**
The uniform arc estimate gives a convergent dyadic sum bounded by a constant times \(\sum_{j\ge1}2^{-j(1-\alpha h)}\) for the singular part of each root integral.
Hölder with \(h\) factors therefore allows any sufficiently small exponent also allowed by the leading coefficient, regardless of root multiplicity.
For a nonzero maximal minor \(D\) of order \(k\), almost everywhere
\[
 |D|\le s_1\cdots s_k\le \max(1,\|T\|_\infty)^{k-1}s_k
\]
with singular values in decreasing order and rank \(k\).
This controls every positive singular value, including at \(k=1\).
Identically zero models contribute nothing on \((0,\infty)\), and a common smaller positive exponent works over the finite mixture for each fixed matrix.

**Full logarithms.**
The positive words give a bounded operator polynomial on each disk with value \(P_0\) at zero.
For \(Y=\delta^{-1/2}P(z)\) the two Gram matrices have identical traced spectral measures, including equal kernel traces by polar decomposition in the square algebra.
The regularized function thus differs from the one in C468 by the constant \(p\log(\delta)/2\).
The traced derivative there is nonnegative by cyclicity and positivity of both inverse factors, with no commutation required among the coefficients.
The character action in the regular algebra and simultaneous rotation of the Haar variables in each model preserve the respective traces and fix the independent coefficient algebra.
The submean inequality therefore compares the value at one with that at zero.
For \(0<\delta\le1\) subtracting the regularizations from a common finite upper bound gives increasing nonnegative functions, justifying passage to the full logarithms even with kernels.
The fiber deficit \(p\log B-\ell(P)\) is nonnegative almost everywhere.
Its Haar integral is at most \(p\log B-\ell(P_0)\), so the density bound gives (1) with the external trace of mass \(p\).
A finite lower bound excludes a kernel projection of positive trace, hence excludes any kernel by faithfulness.

The inverse moment statement concerns the correcting law, and the logarithmic estimates concern that law and the regular law.
The arbitrary summand in (2) need not inherit either estimate.
This review covers the cited calculation at its stated use only and makes no finding on independent bibliographic completeness, the rest of C468 or the determinant questions for discrete groups.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2855_v1.md#statement) | All prescriptions, quantifiers, integrability and logarithmic conclusions, and the faithful mixture. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2855_v1.md#argument) | Entire proof, including graph completion, phase averages, singular values and the logarithmic comparison. |
| [Finding](#finding) | [A local logarithmic comparison](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Applicability of the supplied traced subharmonicity calculation for bounded operator polynomials. |
