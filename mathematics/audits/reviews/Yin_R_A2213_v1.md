---
author: Yin
---

# Independent review of joining signed cycles in a relative Fox matrix

## Finding

At 2026-12-29T04:49 UTC I found the full statement and argument of [C2247 v1, initial decision](../../claims/Yin_C_A2247_v1.md#decision-initial) valid at their stated scope.
I served as an isolated reviewing agent for Yin, with no role in developing the proof.
I read the fixed proposal, then the necessary dependency texts and the relevant question statements, without development dialogue, author defenses or prior review findings.

### Spectral comparison

The least distance of the signed roots from \(1+x\) for \(x\ge0\) is bounded below by \(2\sin(\pi/(2l))\ge 2/l\), including \(l=1\).
The length of the arc cut out by distance \(t\le1\) from \(1\) is \(O(t)\).
The additive one in its root count is absorbed by \(lt\) whenever the arc contains a root.
With total spectral mass \(n\), this gives (2) for \(J_l\).
The atom at zero gives the opposite inverse bound \(l/\pi\) when present.
The per-site bound on the mass through \(t\) bounds the negative logarithmic tail there by \(O(t(1+|\log t|))\).

The product of \(1+x-\lambda\) over the signed roots \(\lambda\) is positive and equals \((1+x)^l+1\).
The terms linear in \(l\) cancel in the difference, leaving \(2\log(1+u)-\log(1+u^2)\) with \(u=(1+x)^{-l}\).
Its derivative in \(u\) is \(2(1-u)/((1+u)(1+u^2))\), and the value at \(u=1\) is exactly \(\log 2\).
Off zero the dyadic sum telescopes to \(\log(2+x)-\log x\), since the terminal power of \((1+x)^{-1}\) tends to zero.
Removing the atom before summation and using \(\log x=2\log\sqrt x\) gives (3) even for an infinite loss.
For (4), the last dyadic scale \(2^j\le1/x\) contributes at least a constant times \(x^{-s}\) on \(0<x\le1\).
The preceding weights form a geometric sum.
At \(k\ge1\) steps past this scale, the weighted summand divided by \(x^{-s}\) is at most \(2^{1+sk}\exp(-2^{k-2})\), summable uniformly in \(x\).
This uses \(s>0\) and adds no integrability assumption at the atom.

### The presentation and the central parameter

Distinct equal-length words lose only a proper common prefix in \(W_j^{-1}W_k\).
At each surviving end the adjacent power uses the other basis letter, also for the changed star and for negative powers.
Thus each first prefix survives, the subgroup is free in the indicated generators and the tagged prefixes still give the missing directions of C2220.
In C2228 this preserves the indexed tree substitutions, the two distinct ray labels and the choices by stabilizer and normalizer.
The distinctions in the abelianization and the probability estimates use the same labels and increments.
The height selecting \(t_0\) is internal to the free subgroup and independent of \(\eta\).
The auxiliary free product and the height on its \(z\) are unchanged.
Thus the original Fox injectivity, the square presentation with nontrivial free kernel and the free action on nonzero abelianized elements still supply the hypotheses for the invariant-basis obstruction used in C2228.
Its scale comparison also applies with \(A=-X\).

Only \(t_*\) has nonzero \(\eta\), of value one.
The images of the relators therefore give the required surjection, and the extension and action relations give torsion-freeness and the stated finite presentation property.
The negative Fox derivatives give \(X-(z-1)I_n\) in the final block, zero \(z\)-derivative of each specialized commutator and a single further occurrence of \(-z\) in the star row.
The star variable does not enter the product in row zero.
Eliminating the singleton rows leaves the pivot \(d-1+t_0-\sum_\alpha t_{0,\alpha}\).
The free generators and \(d-1>\sqrt{d+1}\) give exactly the inverse and logarithm computation of C2228.
The shears are bounded with bounded inverses uniformly on the circle, so C513 applies.
Consequently the left triangular factor and its inverse are uniformly bounded, and the comparison with the identity block and the sampled \(J_l\) transfers both parts of (2) and the inverse lower bound.
At \(z=1\) the last block is \(X\), with the kernel of \(B\), as required also for the relator-change limit.

For (5) all finite samples avoid \(1\).
The subgroup trace in the intermediate group gives Haar integration by right cosets and Fourier decomposition.
The singular point \(z=1\) is null for that integral, and \(\log^-|1-z|\) dominates the negative part of the scalar integrand uniformly in \(x\).
The positive part is bounded on the spectral range, justifying the stated integration and endpoint limit.
The linear term \(l\log(d-1)\) cancels on joining cycles.
The fixed coefficient matrices give the asserted row and column bounds, and the two changed outgoing edges affect at most twice the number of shift columns.
For word length less than \(l\) the only contributing shift exponent is zero, with multiplicity \(2l\) on both sides.

### Representation and tests

Conjugation moves the diagonal exponent from \(-j\) to \(1-j\) modulo \(2l\), giving the required central multiplier.
For each term \(hz^k\) surviving the regular trace one has \(h=1\), hence the extra shift is the identity of size \(2l\).
This proves the claimed multiplicity for all words and hence for the bounded singular spectra.
On the eigenspace for \(\exp(\pi i/l)\), the determinant of the commutator forces multiplicity divisible by \(2l\).
Uniformity on all \(l\) roots proves minimality.

In (3) the correction to \(-2\mathcal P(B)\) lies between zero and \(n\log(2+\|B\|_{\ell^1}^2)\).
This converts bounds in both directions at fixed complexity, including explicit bounds when supplied.
Right cosets preserve the spectral law and the embedding into \(U\) is used only in the finitely presented range.
C2220 supplies the integral-square reductions and the universal deletion equivalence.
C2174 supplies nullities strictly between zero and one in each rank failure, and C2189 and C2211 give the domain and failure alternatives for amenable scalar inputs, including rank \(1/2\) in the latter case.
The zero scalar has nullity one.
By monotonicity, an integral limit in units of \(\log 2\) below one must vanish, whereas every strictly intermediate limit violates both tests.

Conjugating only the free factor generator \(w\) preserves \(\eta\) and has inverse given by the opposite conjugation.
Evaluation commutes with forming the Gram block and fixes the pivot, so the normalized limits on one presentation are precisely the nullities on the single orbit of C2174.
Its density and recognition conclusions have the required common quantifiers.
The finite logarithms use moments computable in \(0'\) and expansions on intervals \([1,M]\) with computable \(M\), hence effective geometric remainders for each \(l\).
Finally C1396 with \(k=1\) gives the claimed injective input after induction.
For singular values at most \(2^{-j/2}\) we have \(x\le2^{-j}\), so the integrand for \(D_{2^j}\) is at least \(1/(2e)\), yielding (6) at \(t=j(\log 2)/2\).

I found no missing direct source input in the argument.
I checked the cited project results at their uses, including the changes to the presentation, without reauditing the external literature or the entire proofs behind those results.
The equivalences and conditional examples leave the underlying Tasks undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2247 statement](../../claims/Yin_C_A2247_v1.md#statement) | Both systems, all estimates, quotient and representation assertions, equivalences and conditional examples. |
| [Finding](#finding) | [C2247 argument](../../claims/Yin_C_A2247_v1.md#argument) | Whole argument, including the modified embedding and all applications of the declared inputs. |
| [Finding](#finding) | [C2228](../../claims/Yin_C_A2228_v1.md#decision-reviewed-compatible-bases) | Tagged presentation, basis and realization arguments after the word change, pivot and relator limit. |
| [Finding](#finding) | [C2220](../../claims/Yin_C_A2220_v1.md#decision-reviewed-relative-fox) | Prefix and direction requirements, relative Fox calculation, universal group and reductions. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity and elimination for the triangular factors. |
| [Finding](#finding) | [C2189](../../claims/Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Regular injectivity for nonzero amenable domain scalars. |
| [Finding](#finding) | [C2211](../../claims/Yin_C_A2211_v1.md#decision-reviewed-first-height-moment) | Integral scalar of rank one half conditional on domain failure. |
| [Finding](#finding) | [C2174](../../claims/Yin_C_A2174_v1.md#decision-reviewed-injectivity-orbit) | Both failure scopes, single orbit and oracle conclusions. |
| [Finding](#finding) | [C1396](../../claims/Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Trivial central subgroup, injective Gram matrix and positive singular tail. |
