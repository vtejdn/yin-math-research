---
author: Yin
---

# Independent review of the inverse counts for conjugate cyclic subgroups

## Finding

At 2026-12-29T10:29 UTC I independently checked the full statement and argument of C2305 v1 through its initial decision of 2026-12-29T10:27 UTC, Git blob `626cb44cb1c9420362accbfaa8d55a01c12f32ba`.
I was an isolated reviewing agent for Yin and took no part in developing the proof.
I received the fixed proposal and checked its three declared inputs without proposer discussions, defenses or prior findings on the proposal.
I also compared the scope with the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).
Under the scaling hypothesis both counts hold without any length assumption.
Condition (2) then excludes scaling.
The exclusion for arbitrary distortion and the determinant questions remain open here.

### Principal parts and the third input

Finite generation supplies countability, and malnormality and the torsion hypothesis on the two generators give exactly the hypotheses for product recovery in C2283.
Its recovery and lift precede the extra restriction on conjugate moduli used to force a third row.
The proof here allows \(\Gamma=\varnothing\).
At an unpaired phase the two first coordinates are separated even if one of the second vectors is zero.
At a paired phase the whole row space lies on the same line.
The selectors act before translation, since \(g e_1=\xi e_1\) and \(h e_x=\xi e_x\) at that phase.
This realizes both decompositions in (3) with ordinary remainders.

In \(CK\) the \(x^{-1}\) on the right of the inverse in \(B\) cancels \(x\) in \(K\).
The first vector at a phase in \(\Gamma\) is then \(t_\xi k(\xi)/(k_\xi c'(\xi))=t_\xi/a'(\xi)\), with the same final label as in \(LA\).
All other principal parts vanish in both expressions.
The selector for \(F\) gives \(C\gamma(h)\in R\), so the inverse of \(k\) modulo \(\gamma\) reverses \(K\) on this input up to an ordinary term.
For empty \(\Gamma\) both corrections vanish with \(F=L=0\).
For each retained pole of \(Q\), the nonzero second vector forces \((b-a(v+F))e_x=0\) at that phase.
The map \(y\langle h\rangle\mapsto yxH\) identifies this condition with Laurent vanishing on each coset, giving the right factor \(c(h)\) by squarefreeness.
Applying the same test to \(\lambda d-c(u+L)\) gives the right factor \(a(g)\), with the multiplier on \(d\) as in (5).

### The two inductions

The identities \(I=\lambda zPW=WAb\), \(J=QW=\lambda zWBd\) and \(D=zSW\) give the coefficients in (6).
For a bimodule containing \(WA,WB,WC\), use \(W=(WA)a\) and expand \(IB,JA\) by (5) before reducing.
Both vanish in the quotient.
Comparing (6) on \(A,B\) now kills \(LIA,FJB\), respectively.
The other comparisons use \(\lambda DA=zI(\lambda QA)\) and \(DB=J(PB)\), retaining \(zICK\) and \(JC\) on their respective sides in (7).
Also \(aIA=\lambda zbWA,\ cJB=dWB,\ IAa=I,\ JBc=J\).
These steps require only ordinary left and right actions after reduction.

Normalization preserves a subsequence of the original phases, including when adjacent inverses meet.
Thus any violating term from prepending one inverse to an allowed word starts in \(\Gamma\).
At the highest violating level, translations preserve the phase list and leave all interior indices fixed.
The polynomial annihilators in (8) eliminate the infinite weighted shift orbits by finite support.
The remaining first label is \(H\) for \(IA\) and \(xH\) for \(JB\).
For each fixed list and remaining labels, \(L\) or \(F\) sends this one coordinate to a nonzero vector, so distinct lists or remaining labels cannot cancel it.
This contradicts the respective vanishing above.
With \(IA,JB\) zero, (7) kills \(ICK,JC\).
Reversing \(K\) costs only an ordinary right multiple of \(I\), which also vanishes.
This proves the final-position assertion for the whole triple.

For the second quotient, appending \(C\) to \(I,J\) adds no phase outside \(\Gamma\).
The commuting left and right actions split by the simple roots in (8).
On joint components, a nonzero value in (9) requires \(\lambda^n=u_{\rm right}/u_{\rm left}\) or \(\lambda^n=v_{\rm left}/v_{\rm right}\).
Two zero values contribute nothing and a lone zero forces the component to vanish.
The exceptional set is finite since the positive powers of \(\lambda\) are distinct.
At each exception only \(IA,JB\) can raise the preceding maximum, each by at most one, as seen by prepending \(P,Q\) and using (6).
The initial triple has at most one inverse per word.
Right multiplication by \(a\) preserves both bounds and \((QP)^n=\lambda^{n(n-1)/2}Z_n\), including the ordinary case \(n=0\).

### Length and arithmetic

The simple and integral bases span the same filtration, so at most \(2J_0\) inverses enter each balanced multiplication.
The joined label has length at most \(2N\).
For fixed \(k\), (2) gives \(\rho^{\circ k}(2N)=N^{1+o(1)}\), since every intermediate argument tends to infinity.
The dyadic estimate therefore bounds the logarithm of the maximum length through exponent \(n\) by \(O(n^{\log_2(3/2)})=o(n)\).
The two original orders have identical supports, and each end update adds only fixed words.
Applying C2281 (10) with this uniform length bound costs \(\exp(o(n))\) per step in absolute coefficient sum, hence \(\exp(o(n^2))\) through \(n\) steps.
The bound persists on each compact set used for specialization because zero coordinates are field identities.

Integral reduction of the original \(2n\) factors gives linear cleared degrees with a common denominator power.
The affiliated unit image guarantees a nonzero coordinate, so multiplication by a transcendental first variable to power \(n^2\) is impossible.
In the algebraic case the bounded inverse Vandermonde matrices, denominator clearing and coefficient extraction on fixed polydisks preserve the subquadratic logarithmic bound, also with no parameters.
The nonzero integer norms and the upper bounds at all embeddings give lower bounds \(\exp(-o(n^2))\) for the absolute values of both corresponding nonzero cleared coefficients.
The logarithm of their absolute ratio is therefore \(o(n^2)\).
The actual logarithm is \(n^2\log|\lambda|\), giving the contradiction for either sign.

### Source scope

The three fixed inputs below cover the substantive results used.
I checked their indicated arguments and applicability, without reauditing their upstream proofs.
The basis and reduction arguments are independent of the additional multiplier or common-denominator hypotheses of the exclusion theorems in C2303 and C2281.
I found no missing substantive source input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2305_v1.md#statement) | Both counts at every nonnegative exponent under scaling and the exclusion for every nonzero multiplier off the unit circle under (2). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2305_v1.md#argument) | Full three-input construction, bimodule congruences, two inductions, uniform support growth and arithmetic contradiction. |
| [Finding](#finding) | [C2283](../../claims/Yin_C_A2283_v1.md#decision-reviewed-conjugate-residues) | Ordinary case, simple product and formal lift, residue separation and Laurent divisibility at actual poles. |
| [Finding](#finding) | [C2303](../../claims/Yin_C_A2303_v1.md#decision-reviewed-separate-pole-sets) | Simple basis (5), phase subsequences, fixed-level translations and finite-support orbit test. |
| [Finding](#finding) | [C2281](../../claims/Yin_C_A2281_v1.md#decision-reviewed-double-coset-lengths) | Integral basis (9), reduction estimates (10) and arithmetic specialization for the two original orders. |
