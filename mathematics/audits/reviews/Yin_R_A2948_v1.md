---
author: Yin
---

# Independent review of the simultaneous logarithmic lists in C2958

## Finding

At 2027-01-01T21:02 UTC an isolated agent for Yin reviewed the complete [statement](../../claims/Yin_C_A2958_v1.md#statement) and [argument](../../claims/Yin_C_A2958_v1.md#argument) of C2958 v1.
The reviewer had no part in development and received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and applicable rules without development discussion, defenses or prior findings.
The argument establishes the stated conclusions, including uniformity over all nonidentity elements in each group.

### Fixed group and graph

[C1222 (2)–(3)](../../claims/Yin_C_A1222_v1.md#a-list-measured-in-units-of-trace) allows a single generating pair of the finitely presented torsion-free group for every input function.
Its [direct sum](../../claims/Yin_C_A1222_v1.md#prescribing-all-depths-together) gives \(D=n\lceil L\rceil\le M\) with \(n\ge1\), including for \(f=0\).
In [C2955 (1)–(2)](../../claims/Yin_C_A2955_v1.md#law-and-inverses) the input occurrence bound is \(b=3\), independently of \(M\).
The summand on the kernel of the incidence map has trace multiplicity one, and the remaining singular law is supported in \([1,B]\), so the negative list is preserved exactly.
The construction uses no multiplier on the input.
The free rank, cyclic factor and possible labels of this extension are fixed by \(p_0\) and the original pair.
Adjoining the [table group](../../claims/Yin_C_A2951_v1.md#a-fixed-table-of-products) keeps the product finitely presented and torsion-free.
Its inclusion preserves the orders and products in the table.

The number of marks in [C2929](../../claims/Yin_C_A2929_v1.md#marking-and-lengths) is consequently fixed before choosing \(f,L\).
With \(\epsilon=1/2\) the code length is \(O(N+1)\), and the [matrix tests](../../claims/Yin_C_A2929_v1.md#matrix-tests) apply at their stated strict thresholds.
For \(a,b_1\) the [commutator argument of C2953](../../claims/Yin_C_A2953_v1.md#commutators) uses the same amalgam and applies to this marking.
Inside the free vertex group one strips powers of the chosen letter, and outside it the cyclic groups fix distinct unique vertices.
This supplies the free pairs required by C2956 for every translate outside the respective cyclic subgroup.

The canceling pairs in [C2930](../../claims/Yin_C_A2930_v1.md#signed-occurrences-and-positive-paths) add bounded degree, join the old vertices by identity transports and realize each generator on a closed walk.
The [parallel splits of C1483](../../claims/Yin_C_A1483_v1.md#sparse-signed-equations-and-positive-paths) keep these transports and take boundedly many rounds with \(O(M)\) total variables.
On each path the parity of \(h\) gives the sign and the successive forward labels give the ordered word.
The strictly upper part of its internal pivot vanishes to power \(h\), with at most one unit per row and column in each lower power.
The simultaneous inverse thus costs \(O(N+1)\) in both sums, and the bounded attachment degrees give polynomial bounds for the shears and their inverses.
The resulting graph has degrees two and three and a connected cover.

[C2956 (2)–(4)](../../claims/Yin_C_A2956_v1.md#the-changed-graph) now supplies the cubic graph, both gaps and all selection estimates and finite tests in both orientations, adding only allowed labels.
Substituting \(n=O(M(N+1))\) into \(m\le222(1+3l)n\) and multiplying its change bounds by the polynomial path cost gives C2958 (5).
For the integral tests, the [finite-vector criterion](../../claims/Yin_C_A2930_v1.md#finite-vectors-and-common-input-slots) passes through right cosets, stabilizations and integral unit changes at every prime.
The [two completions](../../claims/Yin_C_A2956_v1.md#quantitative-elimination) preserve those injections by polynomial elimination.
For the coefficient estimates, the left inverses from C2955 extend by direct sums over right cosets with unchanged bounds, including at \(p=1\).
For \(Y=U(H\oplus I)V\) a left inverse is \(V^{-1}(L_H\oplus I)U^{-1}\), where \(L_HH=I\).
The adjoint uses the reversed adjoint factors and the separate left inverse of \(H^*\).
The two sums defining \(K\) bound these changes on every indicated space.

### Growth and logarithmic laws

By [C2954 (1)](../../claims/Yin_C_A2954_v1.md#statement), \(12c_0\log 3\le\eta/8\) suffices for \(l+1=O(L^{\eta/8})\).
With either or both parameters growing as prescribed, the size multiplier costs \(O(L^{\eta/4})\) and \(1+\log K=O(L^{\eta/4})\).
Against \(M/(DL)=O_f(L^{-\eta})\) this gives the claimed \(O_f(L^{-\eta/2})\).
Taking \(m\le L^A\) eventually with \(A>0\), one may use \(c<c_0/A\) and \(\kappa<\eta/(8A)\), both positive, to absorb the floors.
Only \(N\) affects the group in this choice.

The [two-sided comparison](../../claims/Yin_C_A1483_v1.md#matrix-comparison) follows from the actual factors and their inverses, independently of the group used to obtain them.
It bounds the discrepancy of log singular quantiles by \(2\log K\) almost everywhere.
Taking negative parts reverses their order in both lists, and the identity padding contributes only zeros.
Integration in the specified units costs at most \(2m\log K/(DL)\).
The adjoint law agrees by polar decomposition.
The positive log integral is at most \(m\log 3\), giving (3) with the summed trace.
For \(f\ne0\) the integral is strictly positive, so eventually \(-\mathcal P(Y)/m\) dominates a positive multiple of \(L^{\eta/2}\).
Any \(0<\gamma<\eta/(2A)\) then works, which also rules out uniformly bounded Hilbert inverse norms for these inputs.
For growing girth, [C1484 (3)](../../claims/Yin_C_A1484_v1.md#the-common-local-law) applies because each fixed closed-walk moment eventually agrees with the tree moment in trace units \(2m\).
The tree log integral belongs to the weak limit and does not require convergence of these logarithmic moments.

### Uniformity and volumes

Write \(P=|Z|\), \(W=ZP^{-1}\) and \(U_s=PsP^{-1}\).
For the selected rows \(R_s\) and corresponding square \(B_s\), the identity behind [C2953](../../claims/Yin_C_A2953_v1.md#uniform-tails-and-comparison-with-the-inverse) is
\[
 P^{-1}=B_s^{-1}R_s\,\operatorname{diag}(W,W)
                      \operatorname{diag}(I,U_s)\binom I I .
\]
The inverse of the selection is taken in the affiliated algebra and need not be bounded.
For \(J(T)=\mathrm t\log^+|T|\), injectivity and nonnegative logarithm give \(J(B_s^{-1})=J(B_s)-\mathcal P(B_s)\le m\log(3\sqrt2)\) since \(\|B_s\|\le3\sqrt2\).
The [directed product estimate of C1312 (4)](../../claims/Yin_C_A1312_v1.md#comparing-without-a-change-of-scale) needs no minimality hypothesis.
The copy column adds \(m\log\sqrt2\), the contractions add zero and the identity summand adds no strict tail above \(e^r\) for \(r\ge0\).
The reverse direction uses \(U_s=(Ps)P^{-1}\) and costs \(m\log3\).
The sum is \(m\log18\), independent of the row choice and \(s\).
Unitary conjugation by \(W\) gives \(ZsZ^{-1}\).
The nested superlevel intervals convert the absolute tail difference to the distance of the lists with factor \(1/(DL)\).
Inversion interchanges positive and negative lists and permutes the nonidentity elements via \(s\mapsto s^{-1}\).
This proves both uniform conclusions on the same matrices, including the step function rate after adding the error of C1222.

The stack Gram dominates \(B_s^*B_s\), whose full trace logarithm is \(2\mathcal P(B_s)\ge0\).
At the embedded infinite-order \(\zeta\) this verifies [C2951 (5)](../../claims/Yin_C_A2951_v1.md#comparing-the-volumes).
In its (8) the averaged term lies in \([-\tfrac12\log2,\tfrac12\log10]\) for either orientation.
The limit uses that formula's balanced arrays and vanishing transport and rank errors at each fixed input before the size varies.
Thus the power growth for nonzero \(f\) also excludes a subpower upper bound on this difference at fixed \(g,N\).

### Sources and limits

The cited fixed results supply the inputs used above, with no missing external step identified in the new argument.
This review checked their applicability and the relevant derivations, taking the upstream results as given without a fresh review of their complete proof chains or original literature.
Here \(m\ge D\ge L\) and the coefficient sum is \(3m\).
The conclusion gives neither divergence at one fixed matrix nor a failure at bounded size and coefficient sum, and does not complete A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2958_v1.md#statement) | All hypotheses and conclusions, including both orientations, all nonidentity translates, the growing parameters and the volume comparison. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2958_v1.md#argument) | Complete new argument, quantitative bounds, limit order and applicability of the cited fixed mathematical inputs. |
